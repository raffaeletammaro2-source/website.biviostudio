# -*- coding: utf-8 -*-
# Articoli dal 15/12/2026 in poi. Il più recente in alto.
ARTICLES_3 = [
{
"slug": "come-comparire-su-chatgpt",
"service": "sviluppo-siti-web",
"title": "Come comparire su ChatGPT con la tua azienda?",
"seo": "Come comparire su ChatGPT con la tua azienda: cosa fare",
"desc": "Per comparire su ChatGPT il sito deve essere leggibile da OAI-SearchBot, rispondere a domande precise ed essere citato altrove. Cosa conta e cosa ignorare.",
"date": "2027-01-04", "read": 6,
"summary": [
  "Per comparire nelle ricerche di ChatGPT il sito deve lasciar passare OAI-SearchBot, il programma di OpenAI che lo legge. Chi lo blocca non compare nelle risposte (OpenAI, dicembre 2026).",
  "OpenAI dice che ChatGPT valuta quanto una pagina risponde alla domanda, quanto è recente e cosa cerca chi chiede. Nessuna posizione è garantita.",
  "Il 79% delle pagine citate da ChatGPT non era nella prima pagina né di Google né di Bing per le stesse ricerche (High Salience, 200 risposte, ottobre 2026).",
  "Le menzioni del marchio su YouTube e sul web sono i segnali più legati alla visibilità nelle AI, con correlazioni tra 0,66 e 0,74 (Ahrefs, 75.000 marchi).",
  "Il file llms.txt e i testi spezzettati non servono per Google, che lo scrive nella sua guida aggiornata il 2 dicembre 2026.",
],
"body": """
<p>Per comparire su ChatGPT con la tua azienda servono tre cose: un sito che il programma di ricerca di OpenAI può leggere, pagine che rispondono in modo chiaro alle domande dei clienti e un nome citato anche fuori dal tuo sito. OpenAI lo dice in modo diretto: per essere tra i risultati bisogna lasciare entrare il suo crawler, e la posizione <a href="https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt" target="_blank" rel="noopener">non è garantita</a>. Qui trovi cosa controllare subito, cosa scrivere e cosa puoi lasciar perdere.</p>
<h2>Come ChatGPT sceglie le aziende da consigliare</h2>
<p>Quando qualcuno chiede "un'agenzia di viaggi a Caserta" o "il miglior gestionale per un ristorante", ChatGPT può rispondere in due modi. Può usare quello che ha imparato durante l'addestramento, oppure cercare sul web in quel momento. Secondo OpenAI, quando servono informazioni aggiornate, come prezzi, orari o aziende di una zona, può decidere da solo di cercare.</p>
<p>Nella ricerca trasforma la domanda in una o più frasi da cercare, legge i risultati e cita le pagine che gli sembrano più adatte. Secondo il centro assistenza di OpenAI, ChatGPT guarda quanto una pagina corrisponde alla domanda, quanto è recente l'informazione e cosa sta cercando di fare chi chiede. Anche la memoria delle conversazioni passate può cambiare la ricerca. Per questo due persone possono ricevere aziende diverse alla stessa domanda.</p>
<h2>Primo controllo: ChatGPT riesce a leggere il tuo sito?</h2>
<p>È il controllo più semplice e quello che si salta più spesso. OpenAI usa diversi programmi per visitare i siti, e ognuno si gestisce a parte nel file robots.txt.</p>
<div class="tab"><table>
<thead><tr><th scope="col">Programma</th><th scope="col">A cosa serve</th><th scope="col">Se lo blocchi</th></tr></thead>
<tbody>
<tr><td>OAI-SearchBot</td><td>Mostrare i siti nei risultati di ricerca di ChatGPT</td><td>Il sito non compare nelle risposte, al massimo come semplice link</td></tr>
<tr><td>GPTBot</td><td>Raccogliere testi per addestrare i modelli</td><td>I testi non vengono usati per l'addestramento, la ricerca resta possibile</td></tr>
<tr><td>ChatGPT-User</td><td>Aprire una pagina quando un utente lo chiede</td><td>OpenAI avverte che robots.txt potrebbe non valere per queste visite</td></tr>
</tbody></table></div>
<p class="fonte">Fonte: <a href="https://developers.openai.com/api/docs/bots" target="_blank" rel="noopener">OpenAI, Overview of OpenAI Crawlers</a>, consultata il 28 dicembre 2026.</p>
<p>Le due scelte sono indipendenti: puoi tenere fuori GPTBot e far entrare OAI-SearchBot. Dopo una modifica a robots.txt OpenAI indica circa 24 ore perché il cambio abbia effetto. Controlla anche il servizio che protegge il sito, come un firewall o una CDN: OpenAI chiede di accettare le visite dai suoi indirizzi IP pubblicati. Un blocco messo lì per fermare i bot cattivi può fermare anche lui.</p>
<h2>Essere primi su Google non basta</h2>
<p>Molti pensano che ChatGPT copi i primi risultati di Google o di Bing. I numeri dicono altro. High Salience ha fatto 100 domande a ChatGPT, due volte ciascuna, il 21 ottobre 2026. Nelle risposte controllate su entrambi i motori, il <a href="https://highsalience.com/research/where-chatgpt-gets-its-information/" target="_blank" rel="noopener">79% delle pagine citate</a> non era nella prima pagina né di Google né di Bing per le stesse ricerche.</p>
<p>Lo stesso studio ha notato che le ricerche fatte da ChatGPT erano lunghe in media 11 parole e mettevano insieme anno, marchi e termini di confronto. Una pagina che risponde a tutta la domanda in un posto solo ha più probabilità di essere scelta. Resta un limite: è un solo giorno, in inglese e negli Stati Uniti.</p>
<p>La SEO non diventa inutile. Una pagina veloce e ben indicizzata parte comunque avvantaggiata, come spieghiamo nella guida su <a href="velocita-sito-core-web-vitals-seo-vendite.html">velocità del sito e Core Web Vitals</a>. Ma conta anche cosa c'è scritto e chi parla di te.</p>
<h2>Cosa scrivere sulle pagine del sito</h2>
<p>Le AI pescano frasi che stanno in piedi da sole. Una pagina che dice "siamo leader del settore" non dà niente da citare. Una che dice cosa fai, dove, per chi e a quali condizioni, sì.</p>
<ul>
<li>Scrivi in chiaro servizi, zona, orari e contatti, uguali su sito, scheda Google e profili social.</li>
<li>Apri ogni pagina con la risposta alla domanda che la pagina affronta.</li>
<li>Usa le parole dei clienti: "quanto costa", "quanto tempo serve", "si può fare se".</li>
<li>Metti date e numeri veri, e aggiornali quando cambiano: OpenAI conta la recentezza tra i criteri.</li>
<li>Aggiungi una pagina di domande frequenti con le risposte che dai ogni giorno al telefono.</li>
</ul>
<h2>Le menzioni fuori dal tuo sito</h2>
<p>ChatGPT non si fida solo di quello che dici di te. Ahrefs ha studiato 75.000 marchi e le loro menzioni nelle risposte di ChatGPT, AI Mode e AI Overviews. Il segnale più legato alla visibilità erano le <a href="https://ahrefs.com/blog/ai-brand-visibility-correlations/" target="_blank" rel="noopener">menzioni su YouTube</a>, con una correlazione di circa 0,74. Seguivano le menzioni del marchio sul web, tra 0,66 e 0,71. Il numero di pagine del sito pesava poco: 0,19.</p>
<p>Correlazione non vuol dire causa, e lo studio lo dice. Il senso però è chiaro: un'azienda di cui si parla in video, recensioni, articoli locali e guide di settore ha più occasioni di essere nominata. Se fai video, i consigli per i <a href="reel-aziendali-struttura-video-che-trattiene.html">reel aziendali</a> valgono anche per YouTube.</p>
<h2>Cosa puoi ignorare</h2>
<p>Girano molte ricette per "piacere all'AI". Google, nella sua <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" target="_blank" rel="noopener">guida per le funzioni AI della ricerca</a> aggiornata il 2 dicembre 2026, ne smonta tre. Il file llms.txt e altri marcatori speciali non servono, perché la Ricerca Google non li usa. Spezzettare i testi in piccoli blocchi non è necessario. Riscrivere le pagine solo per l'AI nemmeno.</p>
<p>Quella guida vale per Google. Nelle pagine di OpenAI che abbiamo letto, comunque, l'unica richiesta tecnica per la ricerca è lasciar passare OAI-SearchBot. Prima di pagare per file o strumenti "per l'AI", chiedi quale documento ufficiale dice che servono.</p>
<h2>Come capire se ChatGPT ti manda clienti</h2>
<p>Secondo le domande frequenti di OpenAI per editori e sviluppatori (ottobre 2026), i link nelle risposte di ChatGPT portano il parametro utm_source=chatgpt.com. In Google Analytics 4 trovi quindi queste visite tra le sorgenti di traffico. Per sapere cosa fanno dopo, serve un <a href="tracciamento-conversioni-ga4-tag-manager-consent-mode.html">tracciamento delle conversioni</a> fatto bene.</p>
<p>Poi fai una prova a mano, una volta al mese. Scrivi cinque domande che farebbe un tuo cliente, sempre le stesse, e annota se compari e chi compare al posto tuo. Le risposte cambiano da una volta all'altra: guarda la tendenza, non il singolo giorno.</p>
<h2>Il nostro parere</h2>
<p>Comparire su ChatGPT oggi dipende più dalla chiarezza che dai trucchi. Partiremmo sempre dal controllo tecnico, che richiede pochi minuti e a volte risolve tutto. Poi lavoreremmo sulle pagine dei servizi, perché sono quelle che rispondono alle domande con cui un cliente sceglie. Per ultime le menzioni esterne: sono le più lente da costruire e le più difficili da copiare. Diffida di chi promette di metterti "primo su ChatGPT": OpenAI stessa scrive che nessuna posizione è garantita.</p>
<p>Se il tuo sito è da rifare o da sistemare, trovi come lavoriamo nella pagina su <a href="../servizi/sviluppo-siti-web.html">siti web e landing page</a>. Per i costi di partenza c'è la guida su <a href="quanto-costa-un-sito-web.html">quanto costa un sito web</a>.</p>
<p class="fonte">Come è nato questo articolo: le regole di OpenAI e Google vengono dalle loro pagine ufficiali, i dati dagli studi di High Salience (ottobre 2026) e Ahrefs (dicembre 2025, aggiornato ad agosto 2026), consultati il 28 dicembre 2026. Il testo è stato scritto con l'aiuto dell'intelligenza artificiale e riletto da bivio.studio.</p>
""",
"faq": [
  ("Si può pagare per comparire nelle risposte di ChatGPT?", "Le risposte con le fonti non si comprano: OpenAI scrive che la posizione nei risultati non è garantita a nessuno. Per entrare nella ricerca il sito deve lasciar passare OAI-SearchBot."),
  ("Se blocco GPTBot sparisco da ChatGPT?", "No. GPTBot serve all'addestramento dei modelli, OAI-SearchBot alla ricerca. OpenAI li tratta in modo indipendente: puoi bloccare il primo e lasciare entrare il secondo."),
  ("Serve il file llms.txt?", "Per Google no: la sua guida del 2 dicembre 2026 dice che la Ricerca non lo usa. OpenAI, nelle pagine sulla ricerca, chiede solo di non bloccare OAI-SearchBot."),
  ("Perché ChatGPT consiglia aziende diverse a persone diverse?", "Perché la ricerca dipende anche dalla conversazione e dalla memoria di chi chiede, come spiega OpenAI. Per questo conviene controllare la presenza nel tempo, con le stesse domande."),
],
},
{
"slug": "account-pubblicitario-meta-con-restrizioni",
"service": "meta-ads",
"title": "Account pubblicitario Meta con restrizioni: cosa fare?",
"seo": "Account pubblicitario Meta con restrizioni: cosa fare?",
"desc": "Account pubblicitario Meta bloccato? Dove chiedere il controllo, perché servono in genere 48 ore, cosa succede dopo 6 mesi e quali errori evitare.",
"date": "2026-12-18", "read": 6,
"summary": [
  "Il controllo si chiede dalla Home dell'assistenza per le aziende di Meta, e può farlo solo un amministratore dell'account.",
  "Meta risponde in genere in 48 ore, a volte di più. I controlli disponibili sono limitati.",
  "Se il blocco nasce da un pagamento non riuscito, di solito basta saldare l'importo dovuto.",
  "Dopo 6 mesi un account disabilitato per violazione e non ripristinato non si recupera più.",
  "Aprire nuovi account per ripetere le stesse violazioni può portare altre restrizioni.",
],
"body": """
<p>Se il tuo account pubblicitario Meta ha delle restrizioni, apri la Home dell'assistenza per le aziende, seleziona l'account e premi "Richiedi controllo": Meta risponde in genere entro 48 ore, come spiega il suo <a href="https://www.facebook.com/business/help/530209463124901" target="_blank" rel="noopener">Centro assistenza</a>. Prima, però, leggi il motivo del blocco. Un pagamento saltato e una violazione delle regole si risolvono in modi diversi.</p>
<h2>Cosa significa "account con restrizioni"</h2>
<p>Una restrizione è un limite che Meta mette alla tua possibilità di fare pubblicità. Può essere leggera, come un tetto alla spesa giornaliera, oppure totale. Nel caso peggiore l'account pubblicitario viene disabilitato insieme alle sue inserzioni.</p>
<p>Il blocco può colpire quattro cose: il portfolio business, l'account pubblicitario, la Pagina Facebook o il profilo personale di chi gestisce le campagne. Capire quale delle quattro è ferma ti evita di chiedere il controllo per quella sbagliata.</p>
<h2>Perché Meta blocca un account pubblicitario</h2>
<p>Ecco i motivi indicati da Meta nella pagina sulle <a href="https://www.facebook.com/business/help/975570072950669" target="_blank" rel="noopener">restrizioni pubblicitarie</a> e in quella sui pagamenti, con la prima mossa per ognuno.</p>
<div class="tab"><table>
<thead><tr><th scope="col">Motivo</th><th scope="col">Cosa vedi</th><th scope="col">Prima mossa</th></tr></thead>
<tbody>
<tr><td>Pagamento non riuscito</td><td>Inserzioni in pausa, saldo da pagare</td><td>Salda l'importo in Fatturazione e pagamenti</td></tr>
<tr><td>Violazione delle normative</td><td>Account disabilitato, inserzioni rifiutate</td><td>Leggi la regola, poi chiedi il controllo</td></tr>
<tr><td>Attività insolita</td><td>Spesa limitata, funzioni tolte</td><td>Segui i passaggi di verifica proposti</td></tr>
<tr><td>Sospetto accesso di estranei</td><td>Limiti temporanei, richiesta di protezione</td><td>Metti in sicurezza gli accessi</td></tr>
<tr><td>Autenticazione a due fattori mancante</td><td>Limiti alla pubblicità</td><td>Attivala per chi gestisce l'account</td></tr>
</tbody></table></div>
<p class="fonte">Fonte: Centro assistenza per le aziende di Meta, pagine consultate il 17 dicembre 2026. La colonna "Cosa vedi" è una sintesi: i messaggi possono cambiare da un account all'altro.</p>
<h2>Come richiedere il controllo, passo per passo</h2>
<ol>
<li>Da computer, entra nella <a href="https://www.facebook.com/business-support-home" target="_blank" rel="noopener">Home dell'assistenza per le aziende</a>.</li>
<li>Nel menu a sinistra apri "Panoramica stato account".</li>
<li>Seleziona l'account con restrizioni e leggi il motivo.</li>
<li>Vai alla sezione "Cosa puoi fare" e scegli "Richiedi controllo".</li>
<li>Completa i passaggi sullo schermo. Meta può chiederti di confermare l'identità o di proteggere l'account.</li>
</ol>
<p>Serve il ruolo di amministratore. Se le campagne le segue un fornitore e l'amministratore sei tu, tocca a te premere il pulsante.</p>
<p>Non avere fretta di inviare. Meta scrive che i controlli si possono chiedere un numero limitato di volte e che, a riesame concluso, la decisione è definitiva. Prima salva le schermate del messaggio, rileggi gli annunci rifiutati e controlla la pagina a cui portano.</p>
<h2>Quanto tempo ci vuole per riavere l'account</h2>
<p>In genere 48 ore, ma Meta avvisa che può volerci di più. Se la richiesta viene accolta, le inserzioni pubblicate prima del blocco restano ferme: vanno riattivate a mano in Gestione inserzioni. È un dettaglio facile da perdere, e si rischia di aspettare giorni davanti a campagne spente.</p>
<p>C'è poi una scadenza da segnare sul calendario. Se l'account è disabilitato per una violazione e per 6 mesi non può essere ripristinato, <a href="https://www.facebook.com/business/help/422289316306981" target="_blank" rel="noopener">secondo Meta</a> non si recupera più. In certi casi la chiusura definitiva può arrivare anche prima.</p>
<h2>Se il problema è un pagamento</h2>
<p>È il caso più semplice. Quando la carta non funziona, Meta mette in pausa le inserzioni e disabilita l'account <a href="https://www.facebook.com/business/help/268196136699959" target="_blank" rel="noopener">finché non saldi l'importo dovuto</a>. Vai in "Fatturazione e pagamenti", scegli l'account, apri "Metodi di pagamento" e premi "Paga ora".</p>
<p>Se le inserzioni restano ferme anche dopo il pagamento, guarda il limite di spesa giornaliero: potresti averlo raggiunto. Controlla anche scadenza, fondi e acquisti online abilitati sulla carta.</p>
<h2>Gli errori che peggiorano la situazione</h2>
<h3>Aprire un altro account e ripartire</h3>
<p>È la tentazione più comune. Meta cita proprio questo tra gli <a href="https://www.facebook.com/business/help/3858246497787265" target="_blank" rel="noopener">esempi di elusione</a>: creare nuovi account pubblicitari con l'intento di ripetere le violazioni dopo un blocco. La restrizione può allargarsi al portfolio, alla Pagina e al profilo personale.</p>
<h3>Comprare o affittare un account</h3>
<p>Gli <a href="https://transparency.meta.com/it-it/policies/ad-standards/" target="_blank" rel="noopener">Standard pubblicitari</a> vietano di vendere, noleggiare, acquistare o scambiare gli accessi alle risorse business. Chi ti offre un account "già pronto" ti sta vendendo un secondo problema.</p>
<h3>Affidarsi a chi promette lo sblocco garantito</h3>
<p>La decisione spetta a Meta. Nessuno può garantirla dall'esterno, e per "aiutarti" non serve mai la tua password.</p>
<h2>Se Meta conferma il blocco</h2>
<p>In Europa hai qualche strumento in più. Il <a href="https://eur-lex.europa.eu/legal-content/IT/TXT/HTML/?uri=CELEX:32022R2065" target="_blank" rel="noopener">regolamento sui servizi digitali</a> (articolo 20) obbliga le piattaforme ad accettare reclami gratuiti per almeno sei mesi, anche contro la sospensione di un account decisa per contenuti illegali o contrari alle condizioni. La risposta non può arrivare solo da un sistema automatico.</p>
<p>L'articolo 21 permette anche di rivolgersi a un organismo indipendente certificato. La <a href="https://digital-strategy.ec.europa.eu/it/policies/dsa-out-court-dispute-settlement" target="_blank" rel="noopener">Commissione europea</a> ne pubblica l'elenco: Appeals Centre Europe e User Rights, per esempio, trattano casi su Facebook e Instagram e lavorano anche in italiano. Per chi fa ricorso il servizio è di norma gratuito o a basso costo, ma la decisione non è vincolante.</p>
<p>Prima di procedere chiedi all'organismo se accetta il tuo caso, perché un account pubblicitario può avere regole diverse da un post rimosso. Se il danno economico è serio, parlane con un avvocato.</p>
<h2>Come ridurre il rischio di un nuovo blocco</h2>
<ul>
<li>Attiva l'autenticazione a due fattori per tutti quelli che hanno accesso.</li>
<li>Tieni almeno due amministratori di fiducia: se il profilo di uno si blocca, l'altro può intervenire.</li>
<li>Aggiungi un secondo metodo di pagamento valido.</li>
<li>Togli gli accessi a ex collaboratori e strumenti che non usi più.</li>
<li>Se un annuncio viene rifiutato, correggilo. Ripubblicarlo uguale accumula violazioni.</li>
<li>Controlla che la pagina di destinazione mantenga quello che l'annuncio promette.</li>
</ul>
<h2>Il nostro parere</h2>
<p>Un'azienda che riceve clienti da un solo canale è fragile. Un blocco di pochi giorni, sotto Natale o durante un lancio, può pesare più di una campagna sbagliata. Per questo portfolio, Pagina e account devono essere intestati all'azienda, mai al fornitore, e i contatti raccolti devono stare in un posto tuo, come un <a href="crm-per-piccole-imprese-come-sceglierlo.html">CRM</a>.</p>
<p>Vale meno per chi ha appena iniziato e spende poco: aprire tre canali insieme per paura di un blocco disperde tempo e budget. In quel caso bastano accessi in ordine e una lista contatti aggiornata.</p>
<h2>Da dove ripartire dopo lo sblocco</h2>
<p>Riattiva poche inserzioni alla volta, cominciando da quelle mai rifiutate. Verifica che il <a href="pixel-meta-api-conversioni-guida.html">Pixel e l'API Conversioni</a> registrino ancora i risultati, poi guarda i costi per qualche giorno. Se le campagne rendevano poco già prima, parti dagli <a href="campagne-meta-ads-non-funzionano-errori.html">8 errori più comuni nelle Meta Ads</a>. Come gestiamo noi account e campagne è spiegato nella pagina <a href="../servizi/meta-ads.html">Meta Ads</a>.</p>
<p class="fonte">Come è nato questo articolo: regole e tempi vengono dalle pagine ufficiali di Meta e dell'Unione europea, consultate il 17 dicembre 2026. Meta può cambiarle, quindi fa fede quello che leggi nel tuo account. Il testo è stato scritto con l'aiuto dell'intelligenza artificiale e riletto da bivio.studio.</p>
""",
"faq": [
  ("Perché non vedo il pulsante \"Richiedi controllo\"?", "Controlla prima di avere il ruolo di amministratore. Se ce l'hai, segui gli altri passaggi indicati in \"Cosa puoi fare\": a volte Meta chiede di confermare l'identità o proteggere l'account. I controlli disponibili sono comunque limitati."),
  ("Se il mio profilo personale è bloccato, i colleghi possono fare pubblicità?", "Secondo Meta gli altri membri del portfolio, dell'account o della Pagina potrebbero ancora riuscirci. Gli account in cui sei l'unica persona collegata possono invece essere disabilitati."),
  ("Le inserzioni ripartono da sole dopo lo sblocco?", "No, quelle pubblicate prima della restrizione vanno riattivate a mano in Gestione inserzioni."),
  ("Un'inserzione rifiutata blocca l'account?", "Un singolo rifiuto di solito si corregge modificando l'annuncio. Le restrizioni arrivano con violazioni ripetute o gravi."),
],
},
{
"slug": "quanto-costa-un-sito-web",
"service": "sviluppo-siti-web",
"title": "Quanto costa un sito web per un'azienda?",
"seo": "Quanto costa un sito web per un'azienda? | bivio.studio",
"desc": "Da 500 a 2.000 euro per un sito vetrina, da 1.500 in su per un e-commerce. Le spese annuali, cosa cambia con l'AI e i rischi per la sicurezza.",
"date": "2026-12-16", "read": 7,
"summary": [
  "Un sito vetrina costa in genere da 500 a 2.000 euro, un e-commerce da 1.500 a oltre 4.000 euro (Cronoshare, gennaio 2026).",
  "Un progetto aziendale complesso può andare da 6.000 a 20.000 euro o più (Cronoshare, gennaio 2026).",
  "Ogni anno si pagano dominio e hosting: su Aruba il piano WordPress base si rinnova a 49,99 euro più IVA, dominio incluso (dicembre 2026).",
  "Con l'AI si crea un sito in pochi minuti, ma a ottobre 2026 il 38% delle prove di codice scritto dall'AI conteneva una vulnerabilità (Veracode).",
  "Se il sito raccoglie dati sensibili o pagamenti, serve chi sa leggere e controllare il codice.",
],
"body": """
<p>Un sito web vetrina costa in genere tra 500 e 2.000 euro, mentre un e-commerce parte da circa 1.500 euro e può superare i 4.000, secondo le stime pubblicate da <a href="https://www.cronoshare.it/quanto-costa/sviluppare-pagine-web" target="_blank" rel="noopener">Cronoshare</a> a gennaio 2026. A spostare la cifra sono soprattutto il numero di pagine, le funzioni richieste e chi prepara testi e foto.</p>
<h2>Prezzi a confronto per tipo di sito</h2>
<p>In Italia manca un listino ufficiale. Queste fasce arrivano da due guide di settore e servono come ordine di grandezza.</p>
<div class="tab"><table>
<thead><tr><th scope="col">Tipo di sito</th><th scope="col">Costo indicativo</th><th scope="col">Adatto a</th></tr></thead>
<tbody>
<tr><td>Una sola pagina o landing page</td><td>600-800 euro</td><td>Una singola offerta o una campagna</td></tr>
<tr><td>Sito vetrina, poche pagine</td><td>500-2.000 euro</td><td>Professionisti e piccole attività</td></tr>
<tr><td>Blog o portale</td><td>800-3.000 euro</td><td>Chi pubblica contenuti con regolarità</td></tr>
<tr><td>E-commerce</td><td>1.500-4.000 euro e oltre</td><td>Chi vende prodotti online</td></tr>
<tr><td>Piattaforma su misura</td><td>Da 5.000 euro</td><td>Aree clienti, corsi, funzioni particolari</td></tr>
</tbody></table></div>
<p class="fonte">Fonti: Cronoshare, 8 gennaio 2026. Per la pagina singola, <a href="https://www.punto-informatico.it/quanto-costa-un-sito-web/" target="_blank" rel="noopener">Punto Informatico</a>, aggiornato il 30 dicembre 2025.</p>
<p>Le guide non sono sempre d'accordo. Per un e-commerce Punto Informatico indica da 3.500 a 15.000 euro, molto più di Cronoshare. Dieci prodotti con un solo corriere e mille articoli collegati al gestionale portano lo stesso nome, ma richiedono settimane di lavoro diverse.</p>
<h2>Perché un preventivo dice 800 euro e un altro 8.000</h2>
<p>Per il sito di un'azienda, un'altra <a href="https://www.cronoshare.it/quanto-costa/web-design-azienda" target="_blank" rel="noopener">guida di Cronoshare</a> indica da 800 a 2.000 euro per un progetto semplice e da 6.000 a 20.000 o più per uno complesso. Prima di pensare che qualcuno stia esagerando, controlla cosa c'è dentro.</p>
<p>Il prezzo sale con:</p>
<ul>
<li>le pagine con una struttura propria, più che il loro numero totale;</li>
<li>la grafica disegnata da zero al posto di un modello già pronto;</li>
<li>i testi e le fotografie, se li prepara chi fa il sito;</li>
<li>i collegamenti con CRM, prenotazioni, pagamenti o gestionale;</li>
<li>le lingue, perché ogni traduzione va scritta, caricata e aggiornata.</li>
</ul>
<h2>Quanto costa un sito web all'anno</h2>
<p>Un sito ha un costo iniziale e uno che torna ogni anno. Il minimo è composto da dominio, cioè l'indirizzo, e hosting, lo spazio che tiene il sito online.</p>
<p>Un esempio dal listino <a href="https://hosting.aruba.it/hosting/wordpress.aspx" target="_blank" rel="noopener">Aruba</a>, letto il 16 dicembre 2026: l'hosting base per WordPress si rinnova a 49,99 euro più IVA all'anno, quello gestito a 79 euro più IVA. In entrambi un dominio è compreso. Il primo anno costa meno, 11,90 e 14,90 euro, quindi guarda sempre il prezzo del rinnovo.</p>
<p>Poi c'è la manutenzione: aggiornamenti, copie di sicurezza, piccole modifiche. Puoi farla tu o affidarla a qualcuno. Se la affidi, chiedi quante ore comprende e in quanto tempo rispondono quando il sito smette di funzionare.</p>
<h2>Il conto su tre anni</h2>
<p>Prendiamo un sito da 2.000 euro con hosting gestito a 79 euro l'anno. In tre anni, calcolando sempre il prezzo di rinnovo, fanno 2.237 euro più IVA, cioè circa 62 euro al mese. Sono escluse manutenzione, nuove pagine e pubblicità. Questo conto aiuta a confrontare un sito pagato subito con una proposta in abbonamento.</p>
<h2>Conviene farlo da soli?</h2>
<p>Le piattaforme con modelli pronti costano da 100 a 500 euro all'anno, secondo la guida di <a href="https://www.shopify.com/it/blog/quanto-costa-un-sito-web" target="_blank" rel="noopener">Shopify</a>, che vende uno di questi servizi. Possono bastare se hai appena aperto, offri una cosa sola e hai qualche sera libera.</p>
<p>Il limite arriva quando il sito deve portare richieste. A quel punto contano la struttura, i testi, la <a href="velocita-sito-core-web-vitals-seo-vendite.html">velocità da smartphone</a> e la misurazione dei contatti. Chi vende online può partire dal confronto tra <a href="shopify-o-woocommerce-quale-scegliere.html">Shopify e WooCommerce</a>.</p>
<h2>Le voci che mancano spesso nel preventivo</h2>
<h3>Testi e fotografie</h3>
<p>Se il preventivo dice "contenuti forniti dal cliente", scriverai tutto tu. È anche uno dei motivi per cui un sito resta fermo per mesi: la grafica è pronta e la pagina "Chi siamo" è ancora vuota.</p>
<h3>Cookie e privacy</h3>
<p>Il <a href="https://www.garanteprivacy.it/faq/cookie" target="_blank" rel="noopener">Garante privacy</a> spiega che per i soli cookie tecnici il consenso non serve, ma l'informativa sì. Se il sito usa strumenti di profilazione, come quelli per la pubblicità, il consenso va chiesto prima. Fatti dire chi configura il banner e chi lo tiene aggiornato.</p>
<h3>Proprietà e accessi</h3>
<p>Dominio, hosting e pannello di gestione devono essere intestati a te o almeno accessibili. Se un giorno cambi fornitore, il sito deve poter venire via con te.</p>
<h2>Con l'AI un sito costa meno?</h2>
<p>Può costare molto meno. Oggi basta descrivere a uno strumento di intelligenza artificiale cosa fa la tua azienda e in pochi minuti hai una pagina pronta, con testi e immagini. Ci aspettiamo che i prezzi dei siti più semplici scendano parecchio.</p>
<p>C'è però un rovescio. Se pubblicare un sito diventa facile per te, lo diventa anche per tutti i tuoi concorrenti. Più siti simili ci sono, più è difficile farsi trovare e ricordare. La parte che si paga si sposta: meno ore per costruire le pagine, più competenza per farle funzionare.</p>
<h2>Il nostro parere: prima deve funzionare, poi essere bello</h2>
<p>Una bella grafica ormai la ottengono tutti. A fare la differenza è il lavoro che si vede meno. Un sito utile a un'azienda deve:</p>
<ul>
<li>convertire, cioè portare chi visita a chiamare, scrivere o comprare;</li>
<li><a href="tracciamento-conversioni-ga4-tag-manager-consent-mode.html">tracciare le azioni importanti</a>, nel rispetto del consenso, così sai da dove arrivano i clienti;</li>
<li>farsi leggere bene da Google e dagli assistenti AI come ChatGPT e Gemini (vedi <a href="come-comparire-su-chatgpt.html">come comparire su ChatGPT</a>);</li>
<li>proteggere i dati di chi lo usa.</li>
</ul>
<p>L'AI può aiutare in ognuno di questi punti. Serve però qualcuno che sappia cosa chiederle e, soprattutto, che si accorga quando sbaglia. Se ti basta lanciare una sola offerta, puoi partire da una <a href="landing-page-che-converte-struttura-ed-errori.html">landing page</a>.</p>
<h2>Dati e pagamenti: a chi non affidare il tuo sito</h2>
<p>Qui il consiglio è netto. Se il sito raccoglie dati sensibili o incassa pagamenti, non farlo creare da chi non ha mai programmato e non saprebbe leggere il codice che sta pubblicando. Magari spendi poche centinaia di euro, ma rischi una piattaforma con la porta aperta. E per entrare da una porta aperta non serve un hacker: basta un ragazzino curioso.</p>
<p>I numeri invitano alla prudenza. Nei test di <a href="https://www.veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62" target="_blank" rel="noopener">Veracode</a>, società che vende servizi di sicurezza, a ottobre 2026 il 38% delle prove di programmazione affidate all'AI conteneva una vulnerabilità. A febbraio 2026 <a href="https://www.theregister.com/2026/02/27/lovable_app_vulnerabilities" target="_blank" rel="noopener">The Register</a> ha raccontato il caso di un'app costruita con l'AI: secondo il ricercatore che l'ha analizzata, aveva 16 falle ed esponeva i dati di oltre 18.000 persone.</p>
<p>Il problema è che un sito vulnerabile sembra identico a uno sicuro. Il modulo si invia, il pagamento passa, nessuno nota niente. Se poi i dati escono, la responsabilità è anche tua: il <a href="https://www.garanteprivacy.it/data-breach" target="_blank" rel="noopener">Garante privacy</a> prevede che il titolare notifichi la violazione, ove possibile, entro 72 ore, salvo che il rischio per le persone sia improbabile.</p>
<p>Usare l'AI va benissimo, la usano anche i programmatori esperti. Chiedi solo chi controlla il codice, chi installa gli aggiornamenti e chi risponde se qualcosa va storto. Per i pagamenti, pretendi un servizio conosciuto, così i numeri delle carte non passano dal tuo sito.</p>
<h2>Cosa chiedere prima di firmare</h2>
<ol>
<li>Quante pagine sono comprese e quante revisioni?</li>
<li>Chi scrive i testi e chi trova le foto?</li>
<li>Quanto pago dal secondo anno in poi?</li>
<li>Potrò modificare il sito da solo?</li>
<li>Dominio e accessi saranno intestati a me?</li>
<li>Come saprò quante richieste arrivano dal sito?</li>
<li>Chi controlla la sicurezza, prima e dopo la pubblicazione?</li>
</ol>
<p>Porta le stesse sette domande a ogni fornitore e confronta le risposte, prima ancora dei prezzi. Come lavoriamo noi, dai testi al lancio, è spiegato nella pagina su <a href="../servizi/sviluppo-siti-web.html">siti web e landing page</a>.</p>
<p class="fonte">Come è nato questo articolo: i prezzi vengono dalle fonti indicate, consultate il 16 dicembre 2026, e non sono il listino di bivio.studio. Il testo è stato scritto con l'aiuto dell'intelligenza artificiale e riletto da bivio.studio.</p>
""",
"faq": [
  ("Quanto costa un web designer all'ora?", "Da 20 a 80 euro l'ora in Italia, secondo Cronoshare (gennaio 2026). Per un sito intero si concorda più spesso un prezzo fisso a progetto."),
  ("Si può avere un sito web gratis?", "Sì, molte piattaforme hanno una versione gratuita. Per pubblicare con un dominio tuo e usare le funzioni avanzate di solito serve un piano a pagamento."),
  ("Posso creare il sito della mia azienda con l'AI?", "Sì, per una pagina di presentazione può bastare. Se raccogli dati sensibili o pagamenti, fai controllare il codice a un programmatore prima di pubblicare."),
  ("Quanto tempo serve per fare un sito aziendale?", "Noi indichiamo in genere una o due settimane per una landing page e da quattro a otto settimane per un sito con più pagine. Molto dipende da quando sono pronti testi e foto."),
],
},
{
"slug": "quanto-costa-un-social-media-manager",
"service": "gestione-social-media",
"title": "Quanto costa un social media manager al mese?",
"seo": "Quanto costa un social media manager al mese? | bivio.studio",
"desc": "Da 300 a 1.500 euro al mese per un freelance, da 2.000 in su per un'agenzia. Cosa comprende il prezzo, le spese escluse e come confrontare i preventivi.",
"date": "2026-12-15", "read": 6,
"summary": [
  "Un freelance costa in genere da 300 a 1.500 euro al mese, un'agenzia da 2.000 euro in su (Cronoshare, gennaio 2026).",
  "Chi lavora a canale chiede spesso da 400 a 800 euro al mese per ogni profilo gestito (Money.it, maggio 2026).",
  "Uno stipendio medio è di circa 27.500 euro lordi l'anno, contributi dell'azienda esclusi (Money.it).",
  "Budget pubblicitario, riprese video e gestione dei messaggi sono le voci che più spesso restano fuori dal preventivo.",
],
"body": """
<p>Un social media manager freelance costa in genere tra 300 e 1.500 euro al mese, mentre un'agenzia parte da circa 2.000 euro, secondo le fasce pubblicate da <a href="https://www.cronoshare.it/quanto-costa/social-media-manager" target="_blank" rel="noopener">Cronoshare</a> a gennaio 2026. La differenza dipende soprattutto da chi produce foto e video, da quanti canali vengono seguiti e da chi risponde ai clienti.</p>
<h2>Prezzi a confronto: freelance, agenzia, dipendente</h2>
<p>In Italia non esiste un tariffario ufficiale. Le cifre qui sotto sono indicazioni di mercato e servono a capire se un preventivo è in linea.</p>
<div class="tab"><table>
<thead><tr><th scope="col">Soluzione</th><th scope="col">Costo indicativo</th><th scope="col">Adatta a</th></tr></thead>
<tbody>
<tr><td>Freelance, gestione mensile</td><td>300-1.500 euro al mese</td><td>Uno o due canali, contenuti semplici</td></tr>
<tr><td>Freelance, prezzo a canale</td><td>400-800 euro al mese per canale</td><td>Chi vuole partire da un solo profilo</td></tr>
<tr><td>Freelance, a ore</td><td>30-100 euro l'ora</td><td>Consulenze, revisioni, formazione</td></tr>
<tr><td>Agenzia</td><td>Da 2.000 euro al mese</td><td>Strategia, video e campagne insieme</td></tr>
<tr><td>Dipendente</td><td>Circa 27.500 euro lordi l'anno</td><td>Chi pubblica ogni giorno e ha lavoro per un ruolo fisso</td></tr>
</tbody></table></div>
<p class="fonte">Fonti: Cronoshare, 9 gennaio 2026, per la gestione mensile e l'agenzia. <a href="https://www.money.it/Quanto-guadagna-social-media-manager" target="_blank" rel="noopener">Money.it</a>, 21 maggio 2026, per canale, ore e stipendio.</p>
<h2>E bivio.studio, quanto costa?</h2>
<p>I 2.000 euro della tabella sono un dato di mercato, non il nostro listino. Però siamo sinceri: il nostro obiettivo è arrivarci. E anche superarli.</p>
<p>Di certo non con tre post a settimana e un "Buon lunedì" con la foto del caffè. A quella cifra, il buongiorno dovremmo venire a dartelo di persona. Con i cornetti.</p>
<p>Vogliamo arrivarci facendo crescere il lavoro insieme a te. Si parte da quello che ti serve oggi, spesso i social. Poi, quando i numeri lo giustificano, si aggiungono campagne, sito, e-commerce e gestione dei contatti. Il nostro compenso sale quando sale quello che ti facciamo guadagnare.</p>
<p>Sta già succedendo: rinnovo dopo rinnovo, i nostri clienti scelgono di investire di più con noi, e lo fanno volentieri. Ci piacerebbe dire che è per la simpatia. In realtà hanno guardato i conti.</p>
<p>Nessuna agenzia seria può garantirti un fatturato. Può però mostrarti ogni mese cosa ha prodotto il tuo investimento. Così, al momento del rinnovo, la domanda "quanto mi costa?" lascia il posto a una più interessante: "quanto mi è tornato indietro?".</p>
<h2>Perché due preventivi per lo stesso lavoro sono così diversi</h2>
<p>Di solito non descrivono lo stesso lavoro. Programmare dodici post con le foto che mandi tu richiede poche ore. Ideare dodici contenuti, girarli e montarli ne richiede molte di più.</p>
<p>Il prezzo sale con cinque cose:</p>
<ul>
<li>il numero di canali, se ognuno riceve contenuti adattati;</li>
<li>la produzione, cioè chi scatta, gira e monta;</li>
<li>la quantità di contenuti al mese e il loro formato;</li>
<li>le risposte a commenti e messaggi, con orari definiti;</li>
<li>la strategia e il report mensile.</li>
</ul>
<h2>Cosa dovrebbe essere compreso nel prezzo</h2>
<p>Un servizio completo ha almeno una strategia scritta, un <a href="piano-editoriale-social-come-costruirlo.html">piano editoriale mensile</a> da approvare, testi e grafiche, pubblicazione e un report che puoi leggere da solo. Chiedi che nel preventivo compaia il numero di contenuti per tipo: "12 contenuti" può voler dire 12 foto già pronte o 12 video girati da zero.</p>
<h2>Le spese che restano spesso fuori</h2>
<h3>Il budget delle inserzioni</h3>
<p>I soldi per le campagne vanno a Meta, Google o TikTok e si aggiungono al compenso di chi le gestisce. Dal 1° luglio 2026 Meta applica anche un supplemento del 3% sugli annunci mostrati in Italia, come riporta <a href="https://www.partitaiva.it/meta-aumenta-costo-pubblicita-strategie-2026/" target="_blank" rel="noopener">Partitaiva.it</a>: 500 euro di inserzioni ne costano 515.</p>
<h3>Le riprese</h3>
<p>Una giornata con fotografo o videomaker può essere una voce a parte. Fatti scrivere quante uscite sono previste e chi paga eventuali spostamenti.</p>
<h3>I messaggi dei clienti</h3>
<p>Rispondere a chi chiede un prezzo su Instagram porta vendite, ma occupa tempo ogni giorno. Se il preventivo non ne parla, dovrai farlo tu.</p>
<h2>Conviene assumere una persona?</h2>
<p>Uno stipendio di 27.500 euro lordi l'anno equivale a circa 2.290 euro al mese, a cui si sommano i contributi a carico dell'azienda e il TFR. Per la cifra esatta serve il consulente del lavoro. L'assunzione ha senso quando c'è lavoro per tutta la settimana. Resta un limite: è raro che una sola persona sia forte in strategia, video, grafica e campagne. Ne parliamo nella guida su <a href="team-marketing-interno-o-agenzia.html">team interno o agenzia</a>.</p>
<h2>Quanto mettere a budget nel primo anno</h2>
<p>Ragiona su mesi interi, perché i primi segnali arrivano in genere dopo due o tre mesi di lavoro costante. Due canali affidati a un freelance, con un prezzo di 400-800 euro per canale, costano da 9.600 a 19.200 euro in dodici mesi. Le inserzioni sono escluse.</p>
<h2>Il nostro parere</h2>
<p>Con un budget piccolo, meglio un canale curato che quattro profili aggiornati a caso. Spenderemmo prima in contenuti buoni e in risposte veloci, poi in nuovi canali. Vale per chi vende a un pubblico ben riconoscibile. Chi ha clienti molto diversi tra loro può avere bisogno di due canali fin dall'inizio.</p>
<h2>Come confrontare i preventivi</h2>
<ol>
<li>Scrivi per ogni offerta numero di contenuti, formati e canali.</li>
<li>Segna chi fa foto e video.</li>
<li>Separa il compenso dal budget delle inserzioni.</li>
<li>Controlla durata, preavviso e chi resta proprietario dei profili.</li>
<li>Dividi il prezzo per i contenuti davvero prodotti.</li>
</ol>
<p>Per capire chi hai davanti ci sono anche le <a href="scegliere-social-media-manager-domande.html">7 domande da fare a un social media manager</a>. Se vuoi vedere cosa comprende il nostro lavoro, trovi tutto nella pagina sulla <a href="../servizi/gestione-social-media.html">gestione social media</a>.</p>
<p class="fonte">Come è nato questo articolo: i prezzi vengono dalle fonti indicate, consultate il 15 dicembre 2026. Il testo è stato scritto con l'aiuto dell'intelligenza artificiale e riletto da bivio.studio.</p>
""",
"faq": [
  ("Quanto costa un social media manager all'ora?", "Da 30 a 100 euro l'ora secondo Money.it (maggio 2026), in base all'esperienza. Il prezzo a ore è adatto a consulenze e formazione, meno a una gestione continua."),
  ("Si può spendere 200 euro al mese?", "Cronoshare indica da 80 a 400 euro al mese per canale per una gestione di base. A queste cifre aspettati pochi post con materiale fornito da te, senza riprese né strategia."),
  ("Il budget per le inserzioni è compreso?", "Di solito no. Chiedi che compenso e budget pubblicitario siano due voci separate e che le inserzioni vengano pagate dal tuo account."),
],
},
]
