# Manuale del sito Studio MoveOn

Promemoria di cosa è stato fatto sul sito (SEO locale e visibilità nelle risposte delle AI) e regole da seguire per chi lavora sul sito, compreso l'agente che scrive gli articoli del blog e i post per Google Business (`.claude/skills/articolo-blog/`).

Ultimo aggiornamento: 31/12/2026.

Questa cartella `.claude/` **non è pubblica**: `_redirects` e `robots.txt` la escludono dal sito.

---

## 1. Dati dello studio (da scrivere sempre identici)

Nome, indirizzo e telefono devono essere **uguali ovunque**: sito, Google Business, Bing Places, Apple, MioDottore, Pagine Gialle, Facebook, sito dell'Ordine. Google e le AI lo usano come segnale di affidabilità.

- **Nome:** Studio MoveOn – Dott. Michele Gatti, Fisioterapista (OMT)
- **Indirizzo:** Via delle Terme 6/A, Bagni di Tabiano – 43039 Salsomaggiore Terme (PR)
- **Telefono:** 338 272 5264 (`<a href="tel:+393382725264">`)
- **Email:** michelegattifisio@hotmail.it
- **Albo:** iscritto all'Albo dei Fisioterapisti dell'Ordine interprovinciale di Parma e Piacenza, n. 66
- **Domicilio:** solo a **Salsomaggiore Terme** e **Fidenza**
- **Orari:** **non pubblicarli mai.** Si riceve solo su appuntamento: il dottore non vuole che le persone si presentino quando lo studio è vuoto.
- **Scheda Google Business:** https://share.google/1FFUqtqF8oY8K6WKq (kgmid `/g/11rpchh_pk`)
- **Collega osteopata:** affitta uno spazio nello studio e non fa parte della scheda Google dello studio. Nelle recensioni compare come "Gloria".

## 2. Cosa è stato fatto (dicembre 2026)

- **SEO di base su tutte le pagine:**
  - title e meta description locali;
  - canonical;
  - `lang="it"`;
  - testi alternativi delle immagini;
  - footer con nome, numero d'Albo, indirizzo e telefono.
- **Dati strutturati (JSON-LD):**
  - in `index.html`: `Physiotherapy` con indirizzo, `containedInPlace` Salsomaggiore Terme e `areaServed` Salsomaggiore, Fidenza e Tabiano;
  - sempre in `index.html`: servizi, collegamento alla scheda Google (`sameAs`, `hasMap`) e `Person` per il Dott. Gatti con `hasCredential` (Albo n. 66);
  - in ogni pagina-problema: `MedicalWebPage`, `BreadcrumbList` e `FAQPage`;
  - in `faq.html`: `FAQPage`.
- **Pagina `faq.html`:** 11 domande frequenti.
- **Sezione "Fisioterapia a domicilio":** `prestazioni.html#domicilio`.
- **Logo e colori originali ripristinati:**
  - navbar gialla;
  - omino come logo;
  - sfumatura dal giallo al blu nell'intestazione della home.
- **Le tre schede di `prestazioni.html` sono cliccabili:** Sportiva, Ortopedica, Neurologica.
- **Pagine per problema (22):** ogni voce delle liste delle prestazioni porta a una pagina dedicata. Ognuna ha il pulsante "← Torna a…" in alto e in fondo. Elenco nella sezione 3.
- **`sitemap.xml`:** contiene tutte le pagine (38 indirizzi al 31/12/2026). È già registrata in Google Search Console.
- **CSS:** `assets/moveon/modern.css`. Il link nelle pagine ha un parametro di versione (`modern.css?v=...`). **Se modifichi il CSS, aumenta la versione in tutte le pagine**, altrimenti i browser continuano a usare quella vecchia.
- **Revisione del 31/12/2026:**
  - ogni pagina principale e ogni articolo ha un solo titolo `<h1>`;
  - i 7 articoli più vecchi hanno `BlogPosting` e `BreadcrumbList`, firma con numero d'Albo e sezione "Approfondimenti" con link alle pagine-problema;
  - `prestazioni.html#problemi`: elenco con link a tutte le pagine-problema. **Se nasce una nuova pagina-problema, aggiungila anche qui;**
  - immagini pesanti di `blog.html` e `curriculum.html` convertite in WebP;
  - nelle meta description **non usare virgolette doppie** (`"`): troncano il testo.
- **Search Console, pagine non indicizzate (dicembre 2026):** "Pagina alternativa con tag canonical appropriato" e "Pagina con reindirizzamento" sono normali. Netlify risponde sia a `/pagina` sia a `/pagina.html` e il canonical indica quella con `.html`. Non serve chiedere la convalida.
- **"OMT Studio Fisioterapico" (Via Romagnosi 16)** compare nelle ricerche ma non ha legami con lo studio. La scheda su MioDottore non è gestita dal dottore.
- **Recensioni Google:** non vengono mostrate sul sito, per scelta. Le risposte le pubblica il dottore. Nelle risposte non si citano mai dettagli clinici.
- **Pubblicazione:** ogni push su `main` viene pubblicato da Netlify in circa un minuto.
- **Crediti Netlify:** il piano gratuito dà 300 crediti al mese, condivisi tra tutti i siti del dottore, e ogni pubblicazione ne costa 15 (circa 20 al mese in tutto). Finiti i crediti, le pubblicazioni si fermano fino al ciclo successivo. Quindi:
  - raggruppa le modifiche in **un solo push** su `main`;
  - i push che toccano solo `.claude/` non vengono pubblicati (regola `ignore` in `netlify.toml`).

## 3. Pagine delle prestazioni (da collegare negli articoli)

| Area | Pagina | Argomenti |
|---|---|---|
| Ortopedica | `mal-di-schiena.html` | lombalgia, ernia, sciatica |
| Ortopedica | `dolore-cervicale.html` | cervicalgia, collo, cefalea cervicale |
| Ortopedica | `dolore-spalla.html` | cuffia dei rotatori, spalla congelata, instabilità |
| Ortopedica | `dolore-gomito.html` | epicondilite, epitrocleite, rigidità |
| Ortopedica | `dolore-mano-polso.html` | rizoartrosi, De Quervain, dito a scatto, polso dopo frattura |
| Ortopedica | `dolore-anca.html` | coxartrosi, dolore laterale, inguine |
| Ortopedica | `dolore-ginocchio.html` | gonartrosi, rotula, menisco |
| Ortopedica | `dolore-piede-caviglia.html` | fascite plantare, Achille, avampiede |
| Ortopedica (pre/post intervento) | `legamento-crociato.html` | LCA, ritorno allo sport |
| Ortopedica (pre/post intervento) | `protesi-anca-ginocchio.html` | protesi di anca, ginocchio e spalla |
| Ortopedica (pre/post intervento) | `riabilitazione-fratture.html` | fratture, traumi, gesso, cadute |
| Sportiva | `lesioni-muscolari.html` | strappi, stiramenti, contusioni |
| Sportiva | `distorsione-caviglia-ginocchio.html` | distorsioni, instabilità |
| Sportiva | `tendinopatie-sportive.html` | gomito del tennista, ginocchio del runner, Achille, rotuleo |
| Sportiva | `tecarterapia.html` | Tecar (sempre come supporto all'esercizio) |
| Neurologica | `riabilitazione-ictus.html` | ictus, concetto Bobath |
| Neurologica | `parkinson.html` | cammino, freezing, cadute |
| Neurologica | `sclerosi-multipla.html` | equilibrio, fatica, spasticità |
| Pagine madre | `riabilitazioneortopedica.html`, `riabilitazionesportiva.html`, `riabilitazioneneurologica.html`, `prestazioni.html` | |
| Altre | `faq.html`, `prestazioni.html#domicilio`, `chisono.html`, `curriculum.html` | |

## 4. Regole per l'agente del blog e dei post Google

1. **Collega sempre l'articolo alla prestazione pertinente.**
   - Nel testo e nel paragrafo finale metti almeno un link alla pagina-problema più vicina della tabella sopra (es. un articolo sul ginocchio porta a `dolore-ginocchio.html`).
   - Preferisci la pagina specifica alla pagina madre: `tecarterapia.html` invece di `prestazioni.html`.
2. **Collega l'articolo anche al contrario.**
   - Nella pagina-problema aggiungi il link al nuovo articolo nella sezione dei link in fondo.
   - Attenzione: nelle pagine più recenti la sezione si chiama `<h2>Approfondimenti</h2>`, non `<h2>Approfondimenti dal blog</h2>`.
   - Se trovi una delle due intestazioni, aggiungi lì il `<li>`. **Non creare una seconda sezione.**
3. **Pagine da collegare in `argomenti.md`.** Già aggiornate il 21/12/2026 con le pagine specifiche (tabella qui sotto). Se in futuro nascono nuove pagine-problema, aggiorna allo stesso modo le righe interessate:

   | Riga | Pagina da usare |
   |---|---|
   | 3 – Artrosi del ginocchio | `dolore-ginocchio.html` |
   | 6 – TECAR | `tecarterapia.html` |
   | 9 – Ginocchio del runner | aggiungi `dolore-ginocchio.html` |
   | 11 – Protesi d'anca | aggiungi `dolore-anca.html` |
   | 13 – Gomito del tennista | aggiungi `dolore-gomito.html` |
   | 17 – Tendine d'Achille | aggiungi `dolore-piede-caviglia.html` |
   | 20 – Lussazione di spalla | `dolore-spalla.html` |
   | 21 – Postura al computer | ok così |

4. **Tono e regole sanitarie** (pubblicità sanitaria):
   - niente promesse di guarigione, niente "risolviamo", niente percentuali di successo;
   - niente toni da vendita;
   - nessun dato clinico di pazienti reali.
5. **Sonno e postura:** non dare consigli sulla "postura giusta per dormire". Secondo il dottore non esiste una posizione migliore di un'altra, e per questo l'ha fatta togliere dalla pagina cervicale.
6. **Tecarterapia:** presentala sempre come supporto all'esercizio, mai come cura a sé.
7. **Domicilio:** cita sempre e solo Salsomaggiore Terme e Fidenza.
8. **Firma e albo:** ogni contenuto sanitario va firmato come "Dott. Michele Gatti, fisioterapista OMT, iscritto all'Albo dei Fisioterapisti di Parma e Piacenza n. 66".
9. **Dopo ogni pubblicazione:**
   - aggiungi la pagina a `sitemap.xml` con `lastmod`;
   - ricorda al dottore di richiedere l'indicizzazione in Search Console (vedi sezione 5).
10. **Revisione:** niente va pubblicato senza la rilettura e l'approvazione del dottore. L'agente settimanale può fare il merge solo dopo l'ok scritto dal dottore nella sua chat, mai per un commento su GitHub.
11. **Post Google Business:**
    - massimo 1500 caratteri, nessun hashtag;
    - link completo all'articolo e pulsante "Scopri di più";
    - meglio se l'articolo punta anche alla pagina-problema;
    - circa 1 post al mese, o uno per ogni articolo.

12. **Immagini degli articoli:** generate con Google AI Studio (Gemini) da `scripts/genera_immagine.py`. La chiave si chiama `GEMINI_API_KEY` e **non va mai scritta in un file del sito né nel repository** (è pubblico): sta nelle variabili d'ambiente dell'app Claude per questo progetto e, per l'agente settimanale, nei segreti dell'ambiente cloud.

## 5. Google Search Console (per il dottore)

- La proprietà è di tipo **dominio**, verificata con un record TXT su Aruba.
- **Sitemap:** in "Aggiungi una nuova sitemap" va inserito l'indirizzo **completo** `https://www.studiomoveon.it/sitemap.xml` (solo `sitemap.xml` dà errore). Una volta inviata, Google la rilegge da solo periodicamente: non serve inserire le pagine a mano.
- **Per fare prima:** "Controlla URL" → incolla l'indirizzo della pagina nuova → "Richiedi indicizzazione". Il limite è circa 10 richieste al giorno.

## 6. Attività continuative

- **Recensioni:** chiederle ai pazienti soddisfatti e rispondere sempre, in breve e senza dettagli clinici.
- **Post mensili** su Google Business.
- **Coerenza di nome, indirizzo e telefono** su MioDottore, Pagine Gialle, Facebook/Instagram e sito dell'Ordine. È da controllare una volta.
- **Apple Business Connect:** in sospeso. Serve un nuovo Apple ID, perché quello vecchio dà errore.
