# Stato del sito Studio MoveOn

**Aggiornato al 02/01/2027.** Da leggere all'inizio di ogni nuova chat, insieme a `MANUALE-SITO.md`.

- Questo file dice **a che punto siamo**: cosa è fatto, cosa è stato deciso, cosa resta.
- `MANUALE-SITO.md` contiene **dati dello studio e regole**. Se i due file si contraddicono, vale il manuale.
- Il repository su GitHub è pubblico: qui non vanno password, chiavi, dati di pazienti o di altre persone.

---

## 1. Il sito in breve

- Sito statico (HTML + CSS), nato con Mobirise e poi modificato a mano. **Non va più ripubblicato da Mobirise:** sovrascriverebbe tutto il lavoro fatto dopo. Copia del vecchio progetto sul Desktop del dottore: `Backup Mobirise Studio MoveOn` (01/01/2027).
- Cartella: `sito-studiomoveon`, ramo `main`. Netlify pubblica ogni push su `main`, tranne quelli che toccano solo `.claude/`.
- 40 pagine, tutte in `sitemap.xml`.
- Lavori automatici:
  - blog: `.claude/skills/articolo-blog/` (argomenti e stato in `argomenti.md`);
  - caroselli Instagram: `.claude/skills/carosello-instagram/` (stile approvato in generale il 01/01/2027; istruzioni in `SKILL.md`; due caroselli pronti e non ancora pubblicati: artrosi del ginocchio e dolore cronico; giro settimanale nel cloud ogni venerdì alle 12:30, mezz'ora dopo il blog, dall'08/01/2027: il primo giro è da verificare, comprese le immagini Gemini).

## 2. Da verificare subito

**La pubblicazione era in pausa.** Al 01/01/2027 tutto è su GitHub in `main`, ma online c'era ancora la versione vecchia: i crediti Netlify erano finiti. Il periodo di fatturazione andava dal 2 dicembre al 1° gennaio, quindi i crediti erano attesi il 02/01/2027.

1. Controlla se risponde 200: `https://www.studiomoveon.it/artrosi-ginocchio-esercizio.html`
2. Se dà 404, il dottore guarda in Netlify **Usage & billing** (crediti tornati?) e poi **Deploys → Trigger deploy**. Non fare push a vuoto: ogni pubblicazione costa 15 crediti su 300 al mese, condivisi tra tutti i suoi siti.
3. Quando è online, il dottore chiede l'indicizzazione in Search Console per:
   - `spalla-dolorante-cuffia-rotatori.html`
   - `artrosi-ginocchio-esercizio.html`
   - `dolore-cronico-tessuto-guarito.html`
   - `prestazioni.html`, `meteo_e_dolore.html`, `articolo5.html`, `dolore_non_passa_effetto_nocebo.html`

**02/01/2027:** i tre articoli davano ancora 404. L'ultimo commit su `main` conteneva `[skip netlify]`, che dice a Netlify di non pubblicare: fatto un nuovo push senza quella scritta per far partire la pubblicazione.

Dopo la verifica, aggiorna questa sezione.

## 3. Cosa è stato fatto

**Dicembre 2026, prima fase** (dettagli nel manuale, sezione 2): titoli e descrizioni locali, canonical, dati strutturati, 22 pagine per problema, FAQ, sezione domicilio, sitemap, Search Console, agente settimanale del blog.

**31/12/2026 – 01/01/2027, revisione SEO e GEO:**
- un solo `<h1>` per pagina (tranne `privacy.html`, che non ne ha);
- `BlogPosting`, `BreadcrumbList`, firma con numero d'Albo e link interni nei 7 articoli vecchi. Non hanno `datePublished` perché la data vera non è nota: non inventarla;
- descrizioni troncate o uguali riscritte in `meteo_e_dolore` e `dolore_non_passa_effetto_nocebo`;
- nuova sezione `prestazioni.html#problemi` con link a tutte le pagine-problema, e più link tra pagine affini;
- immagini di `blog.html` e `curriculum.html` in WebP (la più pesante da 2,1 MB a 35 KB). Gli originali sono ancora in `assets/images/`;
- testi corretti e **approvati dal dottore il 31/12/2026** in sei articoli (`articolo1`, `3`, `4`, `5`, `meteo_e_dolore`, `dolore_non_passa_effetto_nocebo`): tolte promesse di guarigione e frasi troppo nette, fonti sostituite con altre verificate su PubMed (letti i riassunti, non gli studi completi).

**Articoli nuovi del blog:** mal di schiena acuto (21/12), spalla (22/12), artrosi del ginocchio (31/12), dolore cronico (01/01/2027).

**Fuori dal sito:**
- Google Business controllata il 01/01/2027: categorie, descrizione, servizi, sede e area servita a posto;
- scheda creata su Pagine Gialle.

## 4. Già verificato: non riproporre

- **Search Console:** le pagine "alternative con canonical" e "con reindirizzamento" sono normali.
- **Indirizzo:** Via delle Terme 6/A è giusto. "OMT Studio Fisioterapico" non c'entra con lo studio. La scheda MioDottore non è modificabile dal dottore.
- **Domicilio:** la sezione c'è già, per Salsomaggiore Terme e Fidenza.
- **Orari:** mai pubblicarli, per scelta.
- **Recensioni sul sito:** non mostrate, per scelta.
- **Tracciamento:** nessun Analytics né Pixel nel sito.
- **Titolo "La verità a Salsomaggiore Terme"** dell'articolo sul meteo: segnalato al dottore e lasciato com'è.

## 5. Cosa resta da fare

**Dottore, in ordine di utilità:**
1. Recensioni Google: chiederle a tutti allo stesso modo, senza omaggi in cambio, meglio poche ma regolari.
2. Link da siti locali veri: società sportive, palestre, terme, associazioni, elenco terapisti OMT se ne fa parte.
3. Bing Places (non risulta se esista già) e Apple Business Connect (bloccata dall'Apple ID).
4. Controllare nome, indirizzo e telefono su Facebook, Instagram e sito dell'Ordine: mai verificati.
5. Google Business: verificare che tra i servizi ci sia "Fisioterapia a domicilio"; la data di apertura è vuota (facoltativa). Una foto ogni tanto e un post al mese.
6. Privacy, da far vedere a un consulente: Google Fonts e mappa di Google caricati da Google; il banner cookie rimanda a un'informativa esterna diversa da `privacy.html`.

**Sul sito, solo se serve:**
- misurare la velocità delle pagine: mai fatto;
- provare come rispondono ChatGPT, Gemini e Perplexity a domande locali: mai fatto;
- descrizioni un po' lunghe in `index.html` e `dolore-piede-caviglia.html`: poco importante.

**Fine febbraio 2027:** guardare i dati di Search Console (ricerche, clic, posizione) e decidere i miglioramenti sui numeri. Prima di allora altri ritocchi o nuove pagine servono poco. Non promettere posizioni su Google.

## 6. Come lavorare con il dottore

- Rispondi in italiano, in modo semplice.
- I testi sanitari vanno riletti e approvati da lui prima di pubblicare. Le fonti si controllano una per una, mai a memoria.
- Distingui ciò che hai verificato da ciò che supponi.
- Nessun push senza il suo ok; raggruppa le modifiche in un solo push.
- Prima di modificare: `git fetch` e allinea `main`, perché l'agente del blog può averlo aggiornato.
- Alla fine di ogni lavoro importante aggiorna questo file e la sua data.
