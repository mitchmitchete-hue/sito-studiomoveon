"""Controlla che un nuovo articolo sia completo e corretto prima di proporlo.

Uso:
    python controlla_articolo.py <slug>

Stampa ERRORI (da correggere sempre) e AVVISI (da valutare). Esce con 1 se ci sono errori.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

RADICE = Path(__file__).resolve().parents[4]
DOMINIO = "https://www.studiomoveon.it/"

# Espressioni da evitare in un sito sanitario (promesse, toni pubblicitari).
DA_EVITARE = [
    r"guarigione (garantita|sicura|certa)", r"guarisc\w* (sicuramente|definitivamente|per sempre)",
    r"miracol\w*", r"\b100\s?%", r"risolv\w* (definitivamente|per sempre)", r"senza dubbio",
    r"\bil migliore\b", r"\bi migliori\b", r"garantit\w*", r"elimina\w* (il|ogni) dolore",
    r"cura (definitiva|risolutiva)", r"\bsconto\b", r"\bofferta\b", r"\bpromozione\b",
]


class Raccoglitore(HTMLParser):
    def __init__(self):
        super().__init__()
        self.link, self.risorse, self.jsonld, self._in_jsonld = [], [], [], False
        self.title, self._in_title, self.meta = "", False, {}
        self.fonti, self._in_fonti, self._profondita_fonti = [], False, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.link.append(a["href"])
            if self._in_fonti:
                self.fonti.append(a["href"])
        if tag in ("img", "script", "link") and (a.get("src") or a.get("href")):
            self.risorse.append(a.get("src") or a.get("href"))
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_jsonld = True
            self.jsonld.append("")
        if tag == "title":
            self._in_title = True
        if tag == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.meta["canonical"] = a.get("href", "")
        if tag == "div" and "mo-sources" in (a.get("class") or ""):
            self._in_fonti, self._profondita_fonti = True, 1
        elif tag == "div" and self._in_fonti:
            self._profondita_fonti += 1

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_jsonld = False
        if tag == "title":
            self._in_title = False
        if tag == "div" and self._in_fonti:
            self._profondita_fonti -= 1
            if self._profondita_fonti == 0:
                self._in_fonti = False

    def handle_data(self, data):
        if self._in_jsonld:
            self.jsonld[-1] += data
        if self._in_title:
            self.title += data


def raggiungibile(url: str) -> tuple[bool, str]:
    richiesta = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    try:
        with urllib.request.urlopen(richiesta, timeout=20) as r:
            return r.status < 400, str(r.status)
    except urllib.error.HTTPError as e:
        # Alcuni siti (es. editori scientifici) bloccano i controlli automatici: 401/403/429 = da verificare a mano.
        return e.code in (401, 403, 429), f"HTTP {e.code}"
    except Exception as e:  # noqa: BLE001
        return False, type(e).__name__


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    slug = sys.argv[1].removesuffix(".html")
    errori, avvisi = [], []
    pagina = RADICE / f"{slug}.html"
    if not pagina.exists():
        print(f"ERRORE: {pagina.name} non esiste")
        sys.exit(1)
    html = pagina.read_text(encoding="utf-8")
    p = Raccoglitore()
    p.feed(html)

    if "{{" in html or "}}" in html:
        errori.append("restano segnaposto {{...}} del modello")
    titolo = p.title.replace(" | Studio MoveOn", "").strip()
    if not 30 <= len(titolo) <= 65:
        avvisi.append(f"titolo SEO di {len(titolo)} caratteri (ideale 30-65): {titolo!r}")
    descrizione = p.meta.get("description", "")
    if not 120 <= len(descrizione) <= 160:
        avvisi.append(f"meta description di {len(descrizione)} caratteri (ideale 120-160)")
    if p.meta.get("canonical") != f"{DOMINIO}{slug}.html":
        errori.append(f"canonical errato: {p.meta.get('canonical')!r}")
    for blocco in p.jsonld:
        try:
            json.loads(blocco)
        except json.JSONDecodeError as e:
            errori.append(f"dati strutturati JSON-LD non validi: {e}")

    # Risorse e link interni
    for rif in p.risorse + p.link:
        if rif.startswith(("http", "mailto:", "tel:", "#", "//")):
            continue
        percorso = rif.split("#")[0].split("?")[0]
        if percorso and not (RADICE / percorso).exists():
            errori.append(f"collegamento interno rotto: {rif}")
    immagine = RADICE / "assets" / "images" / "blog" / f"{slug}.webp"
    if not immagine.exists():
        errori.append(f"immagine mancante: assets/images/blog/{slug}.webp")
    elif immagine.stat().st_size > 250 * 1024:
        avvisi.append(f"immagine pesante: {immagine.stat().st_size // 1024} KB (ideale < 250 KB)")

    # Collegamenti ad altre pagine del sito (oltre a menu, blog, contatti, privacy)
    comuni = {"index.html", "prestazioni.html", "chisono.html", "blog.html", "faq.html", "contatti.html", "privacy.html"}
    interni = {l.split("#")[0] for l in p.link if l.endswith(".html") or ".html#" in l} - comuni - {f"{slug}.html"}
    if not interni:
        avvisi.append("nessun collegamento a pagine-problema o ad altri articoli del sito")

    # Blog, sitemap, pagine collegate
    blog = (RADICE / "blog.html").read_text(encoding="utf-8")
    if f'href="{slug}.html"' not in blog:
        errori.append("manca la scheda in blog.html")
    sitemap = (RADICE / "sitemap.xml").read_text(encoding="utf-8")
    if f"<loc>{DOMINIO}{slug}.html</loc>" not in sitemap:
        errori.append("manca la voce in sitemap.xml")

    # Fonti
    if len(p.fonti) < 3:
        errori.append(f"solo {len(p.fonti)} fonti con link (servono almeno 3)")
    for url in p.fonti:
        ok, stato = raggiungibile(url)
        if not ok:
            errori.append(f"fonte non raggiungibile ({stato}): {url}")
        elif stato.startswith("HTTP"):
            avvisi.append(f"fonte che blocca i controlli automatici ({stato}), verificare a mano: {url}")

    # Linguaggio
    testo = re.sub(r"<[^>]+>", " ", html.split('id="contenuto"', 1)[-1]).lower()
    for schema in DA_EVITARE:
        for m in re.finditer(schema, testo):
            avvisi.append(f"espressione da rivedere: «{testo[max(0, m.start() - 40):m.end() + 40].strip()}»")
    parole = len(testo.split())
    if not 700 <= parole <= 1600:
        avvisi.append(f"lunghezza di circa {parole} parole (obiettivo 800-1300)")

    for e in errori:
        print(f"ERRORE: {e}")
    for a in avvisi:
        print(f"AVVISO: {a}")
    print(f"\n{len(errori)} errori, {len(avvisi)} avvisi · {parole} parole · {len(p.fonti)} fonti")
    sys.exit(1 if errori else 0)


if __name__ == "__main__":
    main()
