# bivio.studio — sito web

Sito statico multipagina di **bivio.studio**, Growth Marketing Agency per PMI ed e-commerce che opera in tutta Italia. Il sito è a conversione diretta: lo scopo è far prenotare una **consulenza gratuita** tramite il modulo.

Pubblicato su **Netlify**, collegato a questo repository GitHub (`main`): ogni push viene pubblicato.

## Regola principale: si modifica `sorgenti/`, poi si rigenera

Le pagine HTML nella cartella principale (`index.html`, `servizi/`, `blog/`, `all-upside-challenge.html`, `sitemap.xml`, `llms.txt`, `assets/`) sono **generate**. Non modificarle a mano: verrebbero sovrascritte.

1. Modifica i file in `sorgenti/`.
2. Rigenera dalla cartella principale del repository: `python3 sorgenti/build.py`
3. Controlla il risultato e fai commit sia di `sorgenti/` sia dei file generati.

| File in `sorgenti/` | Contenuto |
|---|---|
| `build.py` | Generatore: menu, footer, `<head>` (iubenda, GTM, dati strutturati), pagine servizio, blog, landing, sitemap, llms.txt. Contiene `BASE` (dominio) e `GTM_ID`. |
| `source_home.html` | Sezioni della home e modulo di consulenza (estratte per marcatori `<!-- SEZIONE -->`). |
| `services.py` | Le 10 pagine servizio: testi, problemi, deliverable, FAQ, servizi collegati, articoli. |
| `articles1.py`, `articles2.py` | I 20 articoli del blog (2 per servizio). |
| `all-upside-challenge.html` | Landing della challenge; `build.py` vi aggiunge SEO, iubenda, GTM, Netlify Forms e tracciamento. |
| `extra.css`, `bivio.js` | Stili condivisi e script (menu, animazioni, modulo a step, eventi `dataLayer`). |
| `iubenda.html` | Snippet del banner cookie, inserito subito dopo `<head>` in ogni pagina. |

## Brand

- Palette: Grafite `#14161B`, Arancio Bivio `#FF5B1F`, Viola Digitale `#7C5CFF`, Ambra `#FFC53D`, Carta `#F5F1EA`.
- Font: Sora (titoli), Manrope (testi), da Google Fonts.
- Metodo in 3 fasi: **Struttura** (viola) → **Community** (arancio) → **Performance** (ambra), più **Affiancamento** (grafite). Ogni servizio appartiene a una fase.
- Claim: "Prima il sistema, poi la crescita."
- Testi in italiano, diretti, senza statistiche inventate.

## Vincoli sui contenuti

- **Nessun riferimento alla sede** (Marano, Napoli, Campania, indirizzo): comunicare solo che l'agenzia opera in tutta Italia.
- Contatti: tel. 081 185 22008, info@biviostudio.it. P.IVA 11061321219.
- Privacy e cookie policy: iubenda (link nel footer e nel consenso dei moduli).

## Moduli (Netlify Forms)

- `consulenza`: home, pagine servizio, blog. 4 step.
- `all-upside-challenge`: landing della challenge.
- Invio AJAX a `/` (form-urlencoded) con `form-name`, honeypot `bot-field`, campi nascosti `pagina`, `inviato_il`, `event_id`, `fbp`, `fbc`, `consenso_ads`.
- Un campo nuovo funziona solo se esiste nell'HTML statico del modulo (Netlify rileva i campi al deploy).
- In anteprima locale (`file:`) o su claude.ai il modulo mostra solo il riepilogo e non invia.

## Tracciamento

- **GTM web** `GTM-MSNJJSQV`, **GA4** `G-4RSX95QTTX`, **Meta Pixel** `3016146428727785`.
- **GTM server** `GTM-W3ZQG9NT` ospitato su **Stape**, dominio `https://track.biviostudio.it`. Il Tag Google in GTM web ha `server_container_url` = `https://track.biviostudio.it`.
- Ordine nel `<head>`: iubenda → `page_event_id` nel `dataLayer` → snippet GTM.
- Eventi inviati dal sito al `dataLayer`:
  - `cta_click` (`cta_text`, `cta_location`, `cta_destination`, `page_type`)
  - `contact_click` (`contact_method`)
  - `form_start`, `form_step` (`form_name`, `form_step`, `form_step_name`)
  - `generate_lead` (`form_name`, `event_id`, `page_type`, `service`, `settore`, `obiettivo`, `budget`, `spesa_ads`, `user_data`)
- `event_id` (lead) e `page_event_id` (pagina) servono a Meta per deduplicare pixel e API Conversioni.
- I tag GA4 e Meta si configurano in GTM, non nel codice del sito.

## Convenzioni

- Commit in italiano, descrittivi.
- Dopo modifiche al modulo o agli script, verificare la sintassi JS (`node -e "new Function(require('fs').readFileSync('assets/bivio.js','utf8'))"`) e provare un invio in locale.
- Mantenere layout responsive (testato a 390 px) e senza scroll orizzontale.
