"""Genera l'immagine di copertina di un articolo con l'API di Google AI Studio (Gemini).

Uso:
    python genera_immagine.py <slug> "<descrizione del soggetto>"

- Legge la chiave dalla variabile d'ambiente GEMINI_API_KEY (mai scriverla nei file).
- Aggiunge da solo lo stile fisso del blog di Studio MoveOn al soggetto.
- Salva assets/images/blog/<slug>.webp (1200x675, 16:9) e una copia
  dell'originale in <cartella temporanea>/<slug>-originale.<ext>.
- Modello: variabile GEMINI_IMAGE_MODEL, predefinito gemini-nano-banana-3 (1K, ~0,03 $).

Codici di uscita: 0 ok · 2 chiave mancante · 3 errore API · 4 nessuna immagine nella risposta.
"""
import base64
import json
import os
import sys
import tempfile
import urllib.error
import urllib.request
from io import BytesIO
from pathlib import Path

API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
API_REVISION = "2026-05-20"
MODELLO = os.environ.get("GEMINI_IMAGE_MODEL", "gemini-nano-banana-3")

STILE = (
    "Modern flat editorial illustration for a physiotherapy clinic blog. "
    "Clean shapes, soft gradients, generous white space, friendly and calm mood. "
    "Colour palette: royal blue #4479d9, deep blue #2150a5, teal #40b0bf, "
    "a small accent of warm yellow #ffe161, on a very light background #f6f8fd. "
    "Stylised, non-photorealistic people with simple faces; anatomically plausible bodies and hands. "
    "No text, no letters, no numbers, no logos, no watermarks, no medical equipment brand names. "
    "No blood, no surgery, no needles, no X-ray of a real patient. Wide 16:9 composition, subject centred."
)

RADICE = Path(__file__).resolve().parents[4]  # cartella del sito
CARTELLA_IMMAGINI = RADICE / "assets" / "images" / "blog"


def chiama_api(prompt: str, chiave: str) -> dict:
    corpo = {
        "model": MODELLO,
        "input": prompt,
        "response_format": {
            "type": "image",
            "mime_type": "image/png",
            "aspect_ratio": "16:9",
            "image_size": "1K",
        },
    }
    richiesta = urllib.request.Request(
        API_URL,
        data=json.dumps(corpo).encode("utf-8"),
        headers={
            "x-goog-api-key": chiave,
            "Content-Type": "application/json",
            "Api-Revision": API_REVISION,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(richiesta, timeout=180) as risposta:
            return json.loads(risposta.read().decode("utf-8"))
    except urllib.error.HTTPError as errore:
        dettaglio = errore.read().decode("utf-8", "replace")[:2000]
        print(f"ERRORE API {errore.code} con il modello {MODELLO}:\n{dettaglio}", file=sys.stderr)
        print(
            "Suggerimento: se il modello non esiste più, imposta GEMINI_IMAGE_MODEL con un modello "
            "immagini attuale (vedi https://ai.google.dev/gemini-api/docs/models).",
            file=sys.stderr,
        )
        sys.exit(3)
    except urllib.error.URLError as errore:
        print(f"ERRORE di rete: {errore}", file=sys.stderr)
        sys.exit(3)


def trova_immagine(nodo):
    """Cerca nella risposta il primo blocco immagine in base64, qualunque sia la forma esatta."""
    if isinstance(nodo, dict):
        mime = nodo.get("mime_type") or nodo.get("mimeType") or ""
        dati = nodo.get("data")
        if isinstance(dati, str) and len(dati) > 1000 and (mime.startswith("image/") or nodo.get("type") == "image"):
            return dati, mime or "image/png"
        for valore in nodo.values():
            trovato = trova_immagine(valore)
            if trovato:
                return trovato
    elif isinstance(nodo, list):
        for elemento in nodo:
            trovato = trova_immagine(elemento)
            if trovato:
                return trovato
    return None


def salva_webp(dati_immagine: bytes, destinazione: Path) -> tuple[int, int]:
    try:
        from PIL import Image
    except ImportError:
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "pillow"])
        from PIL import Image

    immagine = Image.open(BytesIO(dati_immagine)).convert("RGB")
    larghezza, altezza = 1200, 675
    # ritaglio centrale a 16:9 esatto, poi ridimensionamento
    rapporto = larghezza / altezza
    w, h = immagine.size
    if w / h > rapporto:
        nuova_w = int(h * rapporto)
        immagine = immagine.crop(((w - nuova_w) // 2, 0, (w - nuova_w) // 2 + nuova_w, h))
    else:
        nuova_h = int(w / rapporto)
        immagine = immagine.crop((0, (h - nuova_h) // 2, w, (h - nuova_h) // 2 + nuova_h))
    immagine = immagine.resize((larghezza, altezza), Image.LANCZOS)
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    immagine.save(destinazione, "WEBP", quality=82, method=6)
    return larghezza, altezza


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    slug, soggetto = sys.argv[1], sys.argv[2]
    chiave = os.environ.get("GEMINI_API_KEY", "").strip()
    if not chiave:
        print(
            "GEMINI_API_KEY non impostata: immagine non generata. "
            "Lascia l'immagine segnaposto e segnalalo nel riepilogo.",
            file=sys.stderr,
        )
        sys.exit(2)

    prompt = f"{soggetto.strip()}\n\nStyle: {STILE}"
    risposta = chiama_api(prompt, chiave)
    trovato = trova_immagine(risposta)
    if not trovato:
        print("Nessuna immagine nella risposta. Inizio della risposta:", file=sys.stderr)
        print(json.dumps(risposta)[:1500], file=sys.stderr)
        sys.exit(4)

    dati_b64, mime = trovato
    dati = base64.b64decode(dati_b64)
    estensione = "jpg" if "jpeg" in mime else mime.split("/")[-1]
    originale = Path(tempfile.gettempdir()) / f"{slug}-originale.{estensione}"
    originale.write_bytes(dati)

    destinazione = CARTELLA_IMMAGINI / f"{slug}.webp"
    w, h = salva_webp(dati, destinazione)
    peso = destinazione.stat().st_size // 1024
    print(f"OK {destinazione.relative_to(RADICE).as_posix()} {w}x{h} {peso} KB (modello {MODELLO}; originale: {originale})")


if __name__ == "__main__":
    main()
