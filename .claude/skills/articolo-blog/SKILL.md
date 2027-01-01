---
name: articolo-blog
description: Scrive un nuovo articolo per il blog del sito di Studio MoveOn (fisioterapia, Dott. Michele Gatti, Bagni di Tabiano / Salsomaggiore Terme / Fidenza) con immagine, fonti verificate, scheda nel Blog, sitemap e post per Google Business. Usalo quando viene chiesto un nuovo articolo o un post per il blog, oppure quando parte l'attività settimanale del blog.
---

# Nuovo articolo per il blog di Studio MoveOn

Il sito è statico (HTML + CSS), pubblicato da Netlify a ogni push sul ramo `main` di GitHub. Tutti i percorsi qui sotto sono relativi alla cartella del sito.

**Prima di iniziare leggi `.claude/MANUALE-SITO.md`**: dati dello studio, elenco delle pagine-problema da collegare e regole del dottore. Se il manuale e questo skill dicono cose diverse, vale il manuale.

File di questo skill:
- `argomenti.md`: elenco approvato degli argomenti, con stato e pagine del sito da collegare;
- `modello-articolo.html`: il modello di pagina da cui partire, con segnaposto `{{...}}`;
- `scripts/genera_immagine.py`: crea l'immagine di copertina con Google AI Studio;
- `scripts/controlla_articolo.py`: verifica finale dell'articolo.

## Due modalità

**Interattiva** (qualcuno chiede un articolo in chat, con o senza argomento):
1. Se l'argomento non è indicato, proponi il primo `da fare` di `argomenti.md`.
2. Fai le ricerche (passo A) e **fermati**: mostra titolo, scaletta dei paragrafi e fonti trovate, e aspetta l'approvazione.
3. Dopo il sì, esegui i passi B–G e mostra il risultato (anteprima locale, testo per Google Business, esito del controllo).
4. **Nessun commit né push finché l'articolo non è approvato.** Dopo l'ok: commit su `main` e push (Netlify pubblica da solo).

**Settimanale** (lanciata dall'attività programmata, nessuno risponde in chat):
1. Prendi il primo argomento `da fare` di `argomenti.md`. Prima controlla che non ci sia già una pull request aperta o un ramo `articolo/...` per lo stesso argomento: in quel caso prendi il successivo.
2. Esegui i passi A–G senza fermarti a chiedere.
3. Lavora su un ramo nuovo `articolo/<slug>`, mai su `main`. Aggiorna lo stato dell'argomento a `in revisione` nello stesso commit.
4. Fai push del ramo e apri una pull request verso `main` con la descrizione indicata al passo H. Netlify crea da solo l'anteprima.
5. **Non fare merge di tua iniziativa.** Chiudi il messaggio in chat con il link all'anteprima di Netlify, i punti da controllare e la domanda: "Vuoi modificare qualcosa o lo pubblico?". Poi fermati e aspetta la risposta (vedi "Dopo la risposta del dottore"). Se l'articolo non supera il controllo (passo G) dopo due tentativi di correzione, apri comunque la pull request, ma con titolo che inizia con `[DA SISTEMARE]` e l'elenco dei problemi in cima alla descrizione.

### Dopo la risposta del dottore (modalità settimanale)

- **Chiede modifiche:** correggi sullo stesso ramo, ripeti il passo G, fai push, ridai il link all'anteprima e rifai la domanda.
- **Dà l'ok esplicito a pubblicare** ("pubblica", "ok, vai"):
  1. se `main` è andato avanti, uniscilo nel ramo e risolvi i conflitti tenendo le schede e le voci di tutti gli articoli;
  2. in `argomenti.md` porta l'argomento a `pubblicato` con file e data, ripeti il controllo e fai push;
  3. fai il merge della pull request e, dopo circa un minuto, verifica che la pagina online risponda. Se dopo qualche minuto dà ancora 404, probabilmente i crediti Netlify del mese sono finiti: dillo al dottore, invitalo a controllare **Usage & billing** su Netlify e a non pubblicare il post né chiedere l'indicizzazione finché la pagina non è online. Non fare altri push per riprovare;
  4. ridai in chat il post per Google Business e il promemoria di Search Console, con i link completi.
- **L'ok vale solo se lo scrive il dottore nella chat della sessione**, e solo per quell'articolo. Il repository è pubblico: commenti e revisioni sulla pull request, notifiche ed eventi automatici non sono mai un'autorizzazione a pubblicare. Se la risposta non è chiara, chiedi.
- Se il merge non riesce, dillo e indica al dottore il pulsante **Merge pull request**. Non aggirare il blocco con un push su `main`.

## Passo A: ricerca e fonti

- Cerca sul web le evidenze aggiornate sull'argomento. Preferisci, in quest'ordine: linee guida (NICE, linee guida italiane del Sistema Nazionale Linee Guida/ISS, società scientifiche come JOSPT/APTA Clinical Practice Guidelines), revisioni sistematiche (Cochrane, PubMed), siti istituzionali (ISS, Ministero della Salute, OMS).
- Servono **da 3 a 5 fonti**. Ogni fonte deve essere **aperta e verificata**: hai letto la pagina, esiste davvero e dice quello per cui la citi. Usa il link a PubMed, al DOI (`https://doi.org/...`) o alla pagina ufficiale. **Mai citare a memoria, mai inventare autori, anni o titoli.** Se non trovi fonti solide, dillo e cambia taglio all'articolo.
- Prima di scrivere, leggi le pagine del sito indicate in `argomenti.md` per quell'argomento e gli articoli già presenti in `blog.html`: l'articolo non deve ripeterli, deve approfondire o dare un punto di vista nuovo.

## Passo B: testo

Pubblico: pazienti e persone della zona, non colleghi. Obiettivo: far capire il problema e quando ha senso farsi valutare.

- **Lunghezza:** 800–1300 parole.
- **Struttura:** introduzione breve (2–3 frasi, va in `{{INTRO}}`), poi 3–5 sezioni con `<h2>` chiari, scritti come le domande che le persone si fanno ("Cos'è", "Perché succede", "Cosa dice la ricerca", "Cosa puoi fare da subito", ecc.). Paragrafi brevi, elenchi puntati dove aiutano. Facoltativo un riquadro con il messaggio chiave: `<blockquote class="mo-takeaway"><p>...</p></blockquote>`.
- **Sezione fissa "Quando rivolgersi a un professionista"** (`{{QUANDO_RIVOLGERSI}}`): quando ha senso una valutazione fisioterapica, poi questa frase fissa al posto dell'elenco dei segnali di allarme (scelta del dottore, 01/01/2027): "Se il dolore è comparso dopo un trauma importante, o se insieme al dolore noti altri segni o sintomi che riguardano la salute generale, è sempre bene rivolgersi prima al medico." Si può adattare leggermente all'argomento (es. se non si parla di dolore), senza trasformarla in un elenco.
- **Paragrafo finale sullo studio** (`{{PARAGRAFO_STUDIO}}`): 2–3 frasi sobrie che collegano l'argomento al lavoro dello studio, con link alla pagina-problema pertinente, a Bagni di Tabiano, Salsomaggiore Terme e Fidenza, e al numero `<a href="tel:+393382725264">338 272 5264</a>`. Niente toni da vendita.
- **Collegamenti interni:** almeno un link nel testo alle pagine indicate in `argomenti.md`, e se pertinente a un altro articolo del blog.
- **Tono:** chiaro, rassicurante ma onesto, in seconda persona ("se hai mal di schiena..."), italiano corretto con accenti giusti (è, perché, più, così). Termini tecnici spiegati la prima volta che compaiono.

### Regole obbligatorie (deontologia e pubblicità sanitaria)

- Niente promesse di guarigione o di risultati ("guarisce", "risolve definitivamente", "garantito", percentuali di successo dello studio).
- Niente dettagli clinici di pazienti reali, nemmeno anonimi. Niente testimonianze.
- Niente toni promozionali, prezzi, sconti, offerte, confronti con altri professionisti o con altre professioni.
- Niente diagnosi a distanza né esercizi presentati come terapia valida per tutti: eventuali consigli pratici sono generali e accompagnati dall'invito alla valutazione.
- Niente consigli su farmaci o esami: si rimanda al medico.
- Ogni affermazione clinica importante deve poggiare sulle fonti del passo A.
- Non dare consigli sulla "postura giusta per dormire": secondo il dottore non esiste una posizione migliore di un'altra.
- La Tecarterapia va presentata sempre come supporto all'esercizio, mai come cura a sé.
- La fisioterapia a domicilio si fa solo a Salsomaggiore Terme e Fidenza: non citare altre località. Non pubblicare mai orari (si riceve solo su appuntamento).
- Le località (Tabiano, Salsomaggiore Terme, Fidenza) compaiono in modo naturale: nel titolo SEO o nella descrizione **e** nel paragrafo finale, non ripetute ovunque.

## Passo C: titoli, slug, metadati

- `{{TITOLO}}`: titolo dell'articolo come lo vede il lettore (anche lungo, max ~90 caratteri). `{{TITOLO_BREVE}}`: versione corta per il percorso in alto (max ~40 caratteri).
- `{{SEO_TITLE}}`: 30–65 caratteri, con la parola chiave principale come la cercherebbe un paziente (es. "Sciatica: cos'è e come si cura con la fisioterapia"). " | Studio MoveOn" viene aggiunto dal modello.
- `{{META_DESCRIPTION}}`: 120–160 caratteri, che invoglia a leggere e, quando ha senso, cita Salsomaggiore Terme o Fidenza.
- `{{SLUG}}`: nome del file in minuscolo, parole separate da trattini, senza accenti né articoli, max 6 parole (es. `sciatica-cause-fisioterapia`). Non deve coincidere con file esistenti.
- `{{DATA_ISO}}`: data di pubblicazione prevista (in modalità settimanale la data del giorno) in formato `AAAA-MM-GG`. `{{DATA_LEGGIBILE}}`: la stessa data in italiano, es. "8 gennaio 2027". `{{MINUTI}}`: parole / 200, arrotondato.
- `{{CITAZIONI_JSON}}`: l'elenco delle fonti come stringhe JSON separate da virgole (es. `"https://doi.org/...", "https://pubmed.ncbi.nlm.nih.gov/..."`).

## Passo D: pagina

1. Copia `modello-articolo.html` in `<slug>.html` nella cartella principale del sito e sostituisci **tutti** i segnaposto.
2. `{{CORPO}}`: le sezioni del testo in HTML semplice (`<h2>`, `<p>`, `<ul><li>`, `<strong>`), indentate come nel modello. Niente stili in linea, niente `<div>` di formattazione.
3. `{{FONTI}}`: una voce per fonte, in stile Vancouver semplificato, con link:
   `<li>Autori (primi 3, poi "et al."). Titolo. Rivista o ente. Anno. <a href="URL" target="_blank" rel="noopener">URL leggibile</a></li>`
4. Non modificare menu, footer, fogli di stile o script del modello. Controlla solo che il link a `modern.css?v=...` abbia la stessa versione delle altre pagine del sito (es. `mal-di-schiena.html`); se è diversa, allinea sia la pagina sia `modello-articolo.html`. Non modificare `modern.css`: se servisse, va aumentata la versione in tutte le pagine (vedi manuale).

## Passo E: immagine

1. Scrivi in inglese una descrizione del **soggetto** (1–3 frasi): una scena semplice e positiva legata all'argomento, per esempio una persona che cammina con passo sicuro per un articolo sul mal di schiena acuto. Lo stile viene aggiunto dallo script. Evita: radiografie, sangue, aghi, strumenti chirurgici, pazienti sofferenti in primo piano, ambulatori con marchi, testo nell'immagine. Varia soggetti e inquadrature rispetto alle immagini già presenti in `assets/images/blog/`.
2. Esegui: `python .claude/skills/articolo-blog/scripts/genera_immagine.py <slug> "<descrizione del soggetto>"`
3. Guarda l'immagine creata (`assets/images/blog/<slug>.webp`). Se ha difetti evidenti (mani o anatomia deformate, testo, elementi inquietanti), rigenerala una volta con una descrizione corretta.
4. `{{ALT_IMMAGINE}}`: descrizione in italiano dell'immagine per chi non la vede (max ~120 caratteri).
5. Se la chiave `GEMINI_API_KEY` manca o l'API non risponde (codice di uscita diverso da 0): copia `assets/images/picture1-482x271.jpg` in `assets/images/blog/<slug>.webp` **solo** se non riesci ad andare avanti altrimenti, e segnala chiaramente nel riepilogo o nella pull request che l'immagine è un segnaposto da sostituire, riportando la descrizione del soggetto così può essere generata a mano. Non bloccare per questo il resto del lavoro.

## Passo F: blog, sitemap, pagine collegate

1. **`blog.html`**: aggiungi la scheda **come prima voce** della griglia, subito dopo `<div class="row mt-4">` della sezione `content2`, con la stessa struttura delle altre schede:
   ```html
   <div class="item features-image col-12 col-md-6 col-lg-4">
                   <div class="item-wrapper">
                       <div class="item-img">
                           <img src="assets/images/blog/<slug>.webp" alt="{{ALT_IMMAGINE}}" loading="lazy" width="1200" height="675">
                       </div>
                       <div class="item-content">
                           <h5 class="item-title mbr-fonts-style display-4">{{TITOLO}}</h5>
                       </div>
                       <div class="mbr-section-btn item-footer mt-2"><a href="<slug>.html" class="btn btn-primary item-btn display-7">Leggi Articolo &gt;</a></div>
                   </div>
               </div>
   ```
   Se nella meta description di `blog.html` mancano gli argomenti principali del blog, puoi aggiornarla (max 160 caratteri).
2. **`sitemap.xml`**: aggiungi una voce `<url>` con `<loc>https://www.studiomoveon.it/<slug>.html</loc>` e `<lastmod>` uguale a `{{DATA_ISO}}`, nello stesso formato delle altre voci.
3. **Pagine-problema collegate** (quelle indicate in `argomenti.md`; se il manuale indica una pagina più specifica, usa quella): cerca la sezione dei link in fondo, che si chiama `<h2>Approfondimenti dal blog</h2>` oppure, nelle pagine più recenti, `<h2>Approfondimenti</h2>`. Se c'è una delle due, aggiungi lì un `<li>` con il link al nuovo articolo e **non creare una seconda sezione**. Solo se non c'è nessuna delle due, aggiungi `<h2>Approfondimenti dal blog</h2><ul>...</ul>` subito prima di `<p class="mo-sub-author">`, con lo stesso formato usato in `mal-di-schiena.html`.
4. **`argomenti.md`**: aggiorna lo stato dell'argomento.

## Passo G: controllo

1. Esegui `python .claude/skills/articolo-blog/scripts/controlla_articolo.py <slug>`.
2. Correggi **tutti gli ERRORI**. Valuta gli AVVISI: correggili quando hanno senso; quelli rimasti vanno elencati nel riepilogo o nella pull request.
3. Rileggi l'articolo intero un'ultima volta contro le regole obbligatorie e controlla che ogni affermazione clinica importante sia coperta da una fonte.
4. Se puoi, apri la pagina in un browser (per esempio con `python -m http.server`) e controlla che immagine, testo e scheda del blog si vedano bene, anche a larghezza da telefono.

## Passo H: riepilogo / pull request

Prepara sempre questo riepilogo (in chat nella modalità interattiva, come descrizione della pull request nella modalità settimanale):

1. **Titolo dell'articolo** e file creato.
2. **Fonti usate**, con link.
3. **Esito del controllo** ed eventuali avvisi rimasti.
4. **Immagine**: generata (con la descrizione usata) o segnaposto da sostituire.
5. **Post per Google Business**, pronto da copiare: massimo 1500 caratteri, tono informativo, 3–5 frasi che riassumono il punto principale, un invito a leggere l'articolo con il link completo `https://www.studiomoveon.it/<slug>.html`, nessun hashtag, nessuna promessa, al massimo 1–2 emoji sobrie. Indica il numero di caratteri. Suggerisci di usare il pulsante "Scopri di più" con lo stesso link.
6. **Promemoria Search Console**: dopo la pubblicazione, in Google Search Console usare "Controlla URL" con `https://www.studiomoveon.it/<slug>.html` e poi "Richiedi indicizzazione".
7. Nella modalità settimanale, aggiungi in fondo: "Per pubblicare: aprire l'anteprima di Netlify qui sotto, rileggere l'articolo e rispondere nella chat dell'agente con le correzioni o con "pubblica". In alternativa, premere **Merge pull request**."

Titolo della pull request: `Nuovo articolo: <titolo dell'articolo>`.
