# M4L Device Foundation

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Scope: native-first, custom when needed. Independent devices, with this Foundation as the single source and explicit motivated exceptions; no mandatory shared code. The states PROPOSTA / APPROVATA / SUPERATA are distinct from the verifications (LIVE, STATICAMENTE, NEL RIFERIMENTO, DA VERIFICARE, NON FUNZIONANTE, SUPERATO): a decision is not a PASS.
>
> Interface and patcher: documented live.* controls, no fake UI, minimal UI by default (G-010), Presentation without clipping. Mandatory online HELP (H-001) with a recognizable `?` button and checkpoints H1–H4 (presence, real click in Live, URL, device-specific content) evaluated on the AMXD actually delivered: static verification does not prove the click.
>
> Parameters and engine: stable Live identity (F-010), unique Long/Scripting Name, declared range and default, mapping, automation, Remote/Mod, persistence after save/reopen and multiple instances verified. Separate audio-rate, control-rate and UI; history and lifecycle per instance require specific gates.
>
> Portability and distribution: three mandatory gates before publication - Runtime, Portability (second machine, exact customer package, real User Library) and Redistribution (rights on the components actually included) - plus HELP H-001. Freeze is a mechanism, not a proof of portability or a permission. The preferred installation is zero-setup (single AMXD or clean folder), with only approved exceptions; a test on one machine does not prove universal support (Intel, Apple Silicon and Windows require distinct evidence).
>
> Implementative independence (owner decision 01/12): for the proprietary stock derivations incorporated, the main path is replacement with original BeerBelgio implementations, without subordinating it to a future Ableton authorization. Do not copy, translate or further adapt the stock components; derive the specifications from product contracts, observable behavior and documented APIs. Read-only audit, specification and GO for the isolated derivative, verifications and rollback: the implementations remain separate from the individual products.
>
> Progressive compliance G-011: apply the requirements throughout development, report shortcomings immediately and report only the open points; before the release the entire list of mandatory requirements is re-examined on the final artifact. The Dependency Registry collects reusable observations: entries F-001–F-009 remain PROPOSTA, not new standards.
<!-- plain:end -->

## Ambito e gerarchia
Native-first, custom when necessary. Device indipendenti; specifiche di prodotto e AGENTS locali rinviano a Foundation unica, deroghe esplicite e motivate. Sorgente e test attestano il comportamento; non assumere le astrazioni interne Ableton come API pubbliche. G-002/G-009: workspace e laboratorio separati, baseline e archivio utili; niente migrazioni/cancellazioni non autorizzate. Nessun codice condiviso obbligatorio.

## Decisioni e verifiche
PROPOSTA / APPROVATA / SUPERATA distinti da VERIFICATO IN LIVE, VERIFICATO STATICAMENTE, OSSERVATO NEL RIFERIMENTO, DA VERIFICARE, NON FUNZIONANTE NEL TEST, SUPERATO. Una decisione non è un PASS; una soluzione di un device non è automaticamente norma comune.

## Interfaccia e patcher
Controlli live.* documentati, Dynamic Colors, gerarchia e unità leggibili, Presentation senza clipping, pannelli espandibili controllati, indicatori reali, nessuna UI finta. Minimal UI by default (G-010). Patcher ordinato e leggibile anche fuori Presentation; sezioni, nomi, cablaggi, commenti e bpatcher coerenti. HELP online (H-001): pulsante e guida specifica versionata, fallback/errore esplicito; test H4 sulla pagina effettiva. B4~M4L documenta i device autonomi, non incorpora i sorgenti commerciali.

## Parametri e motore
Identità Live stabile (F-010), naming e unità, range e default dichiarati, mapping e recall verificati, nessun duplicato di ID o modifica silenziosa della semantica. Verificare automazioni, Remote/Mod, mapping/unmapping, persistence dopo salvataggio/riapertura e più istanze. Separare audio-rate, control-rate e UI; ridurre polling/scheduling non necessari, misurare overhead; niente score universale. History e lifecycle per istanza richiedono gate specifici. Import con capability preflight non distruttivo e rollback; fallback solo quando semanticamente valido.

## Portabilità e distribuzione (G-007/G-008/G-011)
Inventariare le dipendenze progressivamente, includere risorse realmente necessarie, bpatcher embedded quando verificato, mantenere packaging ordinato e installazione semplice. Freeze è un meccanismo, non prova del risultato. Tre gate distinti: Runtime, Portability, Redistribution. Verificare su ambiente dichiarato e installazione reale; stock Ableton/Max e risorse terze richiedono verifica di disponibilità e diritti per file. HELP e collaudo funzionale non autorizzano redistribuzione. Nessuna promozione FINAL senza gate richiesti e GO owner. Per vecchie build conformità progressiva, non riescrittura a tappeto.

## Indipendenza implementativa — decisione owner del 01/12/2026

Il percorso principale per le derivazioni stock proprietarie incorporate è la sostituzione con implementazioni originali BeerBelgio; non subordinare lo sviluppo a una futura autorizzazione di redistribuzione Ableton. Il silenzio del titolare non è né permesso né diniego. Nessuna nuova incorporazione di risorse stock di diritti incerti. Preservare Live/Max come host supportati, primitive standard e API pubbliche documentate nei termini applicabili. Componenti terzi compatibili ammessi con provenienza, diritti e obblighi verificati. Nessuna migrazione standalone/VST/AU implicita.

Ricavare specifiche da contratti di prodotto, comportamento osservabile e API documentate; non copiare, tradurre o adattare ulteriormente i componenti stock da sostituire, inclusi asset e UI. Documentare progetto, provenienza e test; non dichiarare clean-room formale senza prova. Audit read-only del payload effettivo, dipendenze transitive ed embedded; specifica e GO per derivata isolata; verifiche di originalità/provenienza, mapping, recall, automazioni, regressioni pertinenti e rollback. Conservare baseline e Set storici. Runtime, Portability, Redistribution e HELP H-001 restano obbligatori; nessuna distribuzione o riscrittura automatica. Applicazione progressiva ai soli componenti interessati durante i gate dei singoli prodotti.

## Scoperte condivise
[Dependency Registry](DEPENDENCY-REGISTRY.md) contiene le osservazioni riusabili; non copiare il codice stock. Segnalare nuove scoperte con prova, ambiente, limiti, stato e proposta di adozione. Storia 0.1.9 assorbita come metodo, non seconda norma. La decisione di indipendenza è approvata; le implementazioni e le verifiche di prodotto restano separate.

## Requisiti espliciti recuperati dal documento corrente

G-001 indipendenza dei device; G-003 separazione decisione/evidenza; G-004 fonte autorevole unica; G-005 proposta, valutazione, decisione, consolidamento; G-006 copertura dichiarata. Non riaprire decisioni chiuse senza nuova evidenza.

### HELP online obbligatoria — H-001

- **Interfaccia:** il pulsante `?` deve essere facilmente riconoscibile, raggiungibile nella Presentation e funzionante in Ableton Live. Preferire una posizione coerente fra device quando la UI lo permette, senza imporre layout identici.
- **Destinazione:** il pulsante deve aprire una guida **online pubblicamente accessibile** nel browser appropriato. Il link deve essere stabile o mantenere un reindirizzamento funzionante; non deve richiedere accesso a file del workspace, account privati o configurazioni manuali.
- **Contenuti minimi:** descrizione/quick start, controlli e comportamenti, operazioni di salvataggio o mapping quando rilevanti, requisiti/limitazioni, risoluzione dei problemi e contatto o canale di supporto. La guida deve identificare chiaramente il device e la versione o l'intervallo di versioni coperte.
- **Coerenza:** la HELP online deve rispecchiare **la build effettivamente distribuita**. Se il sito documenta più release, l'utente deve poter identificare le istruzioni corrette per la propria versione.
- **Verifica:** prima della release collaudare il pulsante in Live, l'apertura del browser, il collegamento online e l'accuratezza delle istruzioni principali. La perdita di connessione non deve compromettere il motore del device; non è obbligatorio creare una seconda guida offline.
- **Offline facoltativo:** una guida locale può essere presente solo quando serve al singolo progetto ed è mantenibile. **Non è un requisito Foundation** e non va duplicata automaticamente per ogni patch. Eventuale implementazione e asset restano specifici del device.
- **Esperienza comune, codice autonomo:** ogni progetto può implementare l'apertura della guida nel modo più semplice e compatibile con il proprio contesto; non introdurre librerie condivise o dipendenze fra device solo per il pulsante HELP.

**Checkpoint H-001, nel processo generale G-011 (non checklist separata):**

- **Dalla prima baseline UI**, il pulsante `?` è un requisito della Presentation. Se assente, segnalare `NOT IMPLEMENTED` e verifica `FAIL`, anche nelle build interne. La destinazione definitiva può essere `PENDING` durante lo sviluppo: non rimandare per questo la presenza del controllo.
- **Su ogni testing candidate e consolidamento**, verificare il **file `.amxd` realmente consegnato**, identificando build e ambiente. Riportare distintamente: **H1** presenza/visibilità del `?` nella Presentation reale anche con pannelli chiusi; **H2** click reale in Live e apertura del browser; **H3** URL corretto, accessibile e anchor funzionante se previsto; **H4** HELP pubblica **specifica del device** e coerente con la release.
- Per **ciascun controllo H1–H4** usare `PASS / FAIL / BLOCKED` e l'evidenza disponibile: `PASS` soltanto con prova effettiva; `FAIL` se la condizione è assente o non funziona; `BLOCKED` quando il test non è stato possibile o le prove non bastano. La verifica statica del manifest, del codice o di uno screenshot storico **non prova** visibilità e click reali sull'AMXD consegnato. Se Codex non può testarli in Live, richiedere la breve verifica manuale necessaria all'utente senza inventare un `PASS`.
- **Destinazione temporanea:** durante lo sviluppo il proprietario può approvare un link pubblico provvisorio, registrato come `TEMPORARY`. Il link può superare il proprio controllo tecnico H3, ma non sostituisce H4: una HELP non specifica del device non ottiene `PASS` per contenuto. Per i device Foundation la destinazione finale prevista è la **HELP specifica su B4~M4L**, con URL/anchor verificati al momento della pubblicazione del sito. Nessuna dipendenza runtime dal sito o da altri device; guida offline sempre facoltativa.
- **Revisione incrociata:** ChatGPT, quando esamina una consegna Codex, verifica che i quattro esiti si riferiscano alla build consegnata e siano sostenuti da prove; in assenza di risultati, segnala test omessi o `BLOCKED`, non «HELP OK» dedotto dal manifest.
- **Release:** H-001 è completa solo con **H1–H4 tutti `PASS` sull'artefatto finale**; `PENDING`, `TEMPORARY`, `FAIL` o `BLOCKED` impediscono il giudizio `RELEASE READY` per il requisito. Durante lo sviluppo i punti già verificati sono gestiti senza ripetizioni secondo G-011; il riesame completo è obbligatorio prima della pubblicazione.

### Minimal UI by default — G-010

- Progettare la Presentation iniziale privilegiando **essenzialità, leggibilità e densità funzionale**, in coerenza con i device nativi di Live. Non aggiungere automaticamente etichette decorative, slogan, istruzioni permanenti, note di debug o descrizioni che ripetono ciò che la UI mostra già.
- **Mantenere le informazioni necessarie:** label che identificano realmente un controllo, valori e unità quando pertinenti, stati, avvisi e indicatori funzionali. L'essenzialità non deve rendere l'interfaccia ambigua o ridurre l'accessibilità.
- Usare descrizioni contestuali (per esempio Info View/annotation) **quando apportano un beneficio concreto**, previsto o approvato nella specifica del device; preferire la HELP online H-001 per le spiegazioni estese.
- Conservare i **commenti tecnici utili in editing mode**: pulizia della Presentation non significa rendere il patcher incomprensibile per chi lo mantiene.
- Non confondere le **label visibili** con i metadati del parametro: eliminare un testo superfluo dalla UI non autorizza a cancellare Long Name, Scripting Name, identificatori o informazioni necessarie ad automazione e persistenza.
- Questo principio si applica per impostazione predefinita alle nuove UI; eventuali modifiche ai device già esistenti restano scelte progettuali specifiche e richiedono autorizzazione separata.

### Conformità progressiva della governance — G-011

**Tutte le regole Foundation approvate e applicabili e i requisiti approvati del singolo device devono essere considerati durante l'intero sviluppo, non recuperati soltanto prima della release.** La consultazione della repository non equivale, da sola, ad applicazione verificata.

- **Avvio e prima baseline:** Codex legge la versione remota corrente della Foundation e `DEVICE-SPEC.md`; identifica requisiti obbligatori pertinenti (UI/UX, parametri, mapping, HELP, dipendenze, ambienti, workflow e gli altri applicabili), indicando ciò che è già verificato, ciò che manca e ciò che è previsto per una fase successiva. L'inapplicabilità richiede una motivazione, non viene presunta.
- **Controllo continuo e tempestivo:** nel corso delle modifiche autorizzate Codex verifica l'impatto sulle regole pertinenti. Requisiti assenti, incompleti, provvisori, non verificati, in conflitto o che richiedono decisione/test manuale **vanno segnalati subito**, anche in fase iniziale; un requisito non ancora raggiungibile può restare pianificato, ma non può sparire dal quadro di lavoro.
- **Stato distinto dalla prova:** per l'avanzamento si possono usare `NOT IMPLEMENTED`, `IN PROGRESS`, `PENDING`, `TEMPORARY`, `VERIFIED`, `NOT APPLICABLE` (motivato). Per una verifica specifica riportare `PASS / FAIL / BLOCKED`, con build/ambiente/evidenza proporzionati al controllo. Una lettura statica può sostenere soltanto risultati statici; non vale come prova di interazione in Live. Segnalare `BLOCKED` quando una prova indispensabile non è eseguibile e richiedere il test minimo all'utente.
- **Report incrementale, non ripetitivo:** a ogni consegna e testing candidate riportare in modo breve **soltanto punti aperti, nuove mancanze, cambiamenti di stato e verifiche invalidate**, con prossima azione. I requisiti già risolti e verificati rimangono tracciati nel progetto e **non vengono ripresentati nei successivi scambi**. Riaprirli solo se una modifica pertinente può averli compromessi o emerge evidenza contraria. Non creare file Foundation duplicati o una checklist aggiuntiva obbligatoria: usare il report e la documentazione corrente del device.
- **Proposte tecniche non obbligatorie:** le voci Foundation ancora `PROPOSTA` o osservazioni tecniche pertinenti **vanno segnalate come opportunità da valutare**, non come mancanze obbligatorie. Proporre, quando opportuno, promozione a standard, mantenimento come riferimento non vincolante, non applicabilità, superamento/archiviazione oppure rinvio per ulteriori verifiche. Una volta valutate, non ripeterle a ogni consegna salvo nuovi elementi; solo l'utente può approvare cambiamenti alla governance.
- **Secondo controllo ChatGPT:** nella revisione delle consegne Codex, ChatGPT controlla la presenza e la sufficienza dei risultati sui **punti aperti e nuovi** e segnala verifiche omesse, ambigue o incongruenti. Se non può accedere all'artefatto o testare Live, non presume `PASS`; chiede l'evidenza necessaria. L'assenza di un punto dal report non dimostra conformità, salvo che risulti già chiuso e tracciato nel progetto.
- **Verifica finale completa:** prima di una release pubblica, riesaminare **tutti i requisiti obbligatori applicabili** sull'artefatto finale destinato alla distribuzione, inclusi quelli precedentemente verificati. Documentare eventuali deroghe esplicite, ambiente e prove. Nessun `RELEASE READY` se rimangono requisiti obbligatori `FAIL`, `BLOCKED`, non implementati o provvisori quando è richiesta la versione finale; restano distinti i tre gate G-007 e la HELP H-001.

**Workflow:**
1. **Design/decisione:** aggiornare DEVICE-SPEC, non anticipare l'implementazione come già fatta.
2. **Modifica tecnica:** Codex opera nel progetto del device autorizzato; prove, diagnostica ed evidenze rimangono nelle sue aree di sviluppo/laboratorio, separate dalla repository di governance. Nessun intervento negli altri progetti.
3. **Static checks:** sintassi e struttura Max/JS, connessioni, nomi oggetti e contratti dei parametri; aggiornare lo stato dei requisiti Foundation interessati.
4. **Runtime check:** caricare in Live/Max, osservare Console, sidechain, scope, mapping, persistenza e controlli UI/HELP pertinenti sull'AMXD reale; riportare i test non eseguibili.
5. **Decisione:** solo con esito funzionale positivo la versione diventa baseline nell'ambito verificato; altrimenti resta testing candidate. Il consolidamento non cancella le non conformità ancora aperte.
6. **Apprendimento:** segnalare i candidati Foundation rilevanti, separatamente dalle modifiche al device, e registrarli dopo approvazione.

**Acceptance documentale:** oltre ai test funzionali e ai gate di distribuzione, prima della release eseguire la **verifica completa G-011 sull'AMXD finale**, includendo i quattro checkpoint H-001: HELP online specifica, pubblicata, coerente e raggiungibile dal pulsante `?`. Una guida offline, se assente, non è un difetto.

### Tre gate obbligatori prima di ogni pubblicazione

| Gate | Criterio | Evidenza minima |
|---|---|---|
| **Runtime** | Il device carica e utilizza tutte le dipendenze necessarie alle funzioni dichiarate, senza riferimenti mancanti o errori critici. | Inventario dipendenze, ispezione del dispositivo finale, avvio e test funzionale in Live con Console/log. |
| **Portability** | L'artefatto finale funziona su **una seconda macchina** del profilo dichiarato, installato dalla cartella/AMXD destinata all'utente in una reale **Ableton User Library**, senza utilizzare file, link o configurazioni residue dello sviluppo, modifiche non dichiarate al Search Path o dipendenze non previste. | Prova sulla seconda macchina con **lo stesso pacchetto esatto che verrà distribuito**, percorso User Library, ambiente Live/Max, prerequisiti approvati, scenari e risultati. |
| **Redistribution** | È verificato il diritto a distribuire i componenti realmente inclusi, secondo licenze, permessi e obblighi applicabili; gli elementi incerti sono esclusi o sostituiti. | Inventario di origine/licenza/permesso per componenti propri, terzi, Ableton, externals, binari, font e asset; prova o riferimento consultabile e obblighi di attribuzione inclusi dove richiesti. |

**Decisione di pubblicazione:** i tre gate devono risultare `PASS` per la configurazione e l'ambito dichiarati. Se uno è `FAIL` o `UNKNOWN`, la pubblicazione resta bloccata **per la distribuzione che richiede quel componente o quella funzione**, salvo eliminazione della dipendenza/problema e nuova verifica. Test di sviluppo e release candidate possono proseguire con limitazioni esplicitate. Non attribuire `PASS` automaticamente perché è stata superata una verifica differente. **In aggiunta** ai tre gate, verificare la HELP online obbligatoria (H-001); è un requisito di documentazione, non un sostituto né una quarta categoria di licenza/dipendenza.

La prova su una seconda macchina **non prova il supporto universale**: macOS Intel, Apple Silicon e Windows richiedono evidenze distinte per essere dichiarati supportati. I prerequisiti standard del prodotto (ad esempio versioni richieste di Live/Max) possono esistere ma devono essere dichiarati; un device non è tenuto a funzionare senza Live.

L'obiettivo preferenziale è distribuire **un singolo `.amxd` realmente autonomo oppure una cartella pronta da copiare nella User Library di Ableton, senza preparazioni tecniche**. La modalità scelta va verificata; non è sufficiente dichiararla. Per device che dipendono da runtime esterni, processi, Node for Max, browser, encoder, librerie native o file caricati dinamicamente, verificare esplicitamente quali elementi sono effettivamente incorporati, quali dipendono dall'ambiente e quali richiederebbero una distribuzione diversa. Se il solo `.amxd` non soddisfa i tre gate, non dichiararlo autosufficiente.

### Installazione semplice e pacchetto utente — chiarimento G-007/G-008

- **Esperienza preferenziale zero-setup:** per il cliente l'installazione consiste nel copiare il singolo `.amxd` oppure una cartella completa, pulita e ordinata nella **Ableton User Library**, secondo brevi istruzioni. Non richiedere script, Terminale, Python/Node, symlink, modifiche manuali del Search Path, estrazioni di device factory o altre preparazioni tecniche. Eventuali prerequisiti standard Live/Max dichiarati non vengono esclusi.
- **Eccezioni controllate:** una procedura tecnica aggiuntiva, quando indispensabile, deve essere **esplicitamente proposta, motivata e approvata** nella `DEVICE-SPEC.md`, con installazione documentata e testata sul pacchetto utente. Un'eccezione non va descritta come installazione zero-setup e non elimina i gate G-007.
- **Dipendenze native effettive:** trattare come normalmente disponibili soltanto oggetti e risorse effettivamente accessibili nell'installazione standard e nei Search Path del profilo Live/Max dichiarato. Risorse contenute dentro altri `.amxd` o progetti factory non diventano automaticamente globali. Una ricerca in librerie installate può chiarire la provenienza ma non sostituisce il test del caricamento nel device e sul target.
- **Inclusione autorizzata:** includere nel pacchetto soltanto materiali propri e dipendenze terze di cui sono verificati diritti, obblighi e compatibilità. Freeze è uno strumento tecnico, **non** una garanzia di portabilità o un permesso di incorporare/redistribuire. I **symlink assoluti verso file di sviluppo non sono un meccanismo di distribuzione**: possono servire a sperimentazioni interne consentite, mai a provare la portabilità del pacchetto.
- **Prodotto distinto dallo sviluppo:** il pacchetto utente contiene il device, i file indispensabili al suo utilizzo e le istruzioni/attribuzioni/licenze dovute. Report, fixture, snapshot, temporanei, script di diagnostica e l'intera repository di sviluppo rimangono fuori, salvo componenti effettivamente necessari e distribuibili.
- **Prova indipendente:** prima della pubblicazione installare **l'esatto pacchetto cliente** da un reale percorso della User Library su **almeno una seconda macchina indipendente** del profilo dichiarato. Non riutilizzare cartelle private preparate, symlink, moduli estratti o residui di sviluppo. La prova deve identificare pacchetto/build, sistema Live/Max, percorso di installazione, eventuali prerequisiti approvati e risultati.
- **Esito distinto:** riportare la **semplicità di installazione** separatamente da Runtime, Portability, Redistribution e HELP H-001, senza istituire un quarto gate G-007: `PASS` per installazione ordinaria realmente verificata; `FAIL` se servono interventi non previsti; `UNKNOWN` se mancano pacchetto o test indipendente. Un'eventuale `APPROVED EXCEPTION` è un'annotazione distinta, con procedura e prove, **non un PASS zero-setup**. Non dichiarare `RELEASE READY` con installazione `FAIL`/`UNKNOWN` o eccezione non approvata; restano obbligatori i tre gate e H-001.
- **Nessuna riscrittura automatica:** se una dipendenza indispensabile impedisce la distribuzione semplice, Codex segnala causa, rischi e alternative, ma **non sostituisce componenti consolidati o modifica l'architettura** del device senza autorizzazione specifica.

Queste attività seguono il controllo progressivo G-011: segnalare i problemi appena emergono, senza ripetere a ogni consegna i requisiti già verificati; confermare la conformità complessiva sull'artefatto finale prima della pubblicazione.

### Identità univoca e persistenza dei parametri — F-010

- Per i parametri esposti ad automazione, mapping o persistenza, assegnare **Long Name espliciti, significativi e univoci nel device**; anche gli **Scripting Name**, quando utilizzati, devono essere univoci. Distinguere questi identificatori dalle Short Name/label visibili.
- Verificare l'unicità **nell'intero device**, inclusi sottopatcher e astrazioni ripetute. Non affidare l'identità stabile a suffissi generati automaticamente senza controllarne gli effetti; per device complessi è consigliato un registro dei parametri e dei metadati persistenti, senza imporre un inventario sproporzionato alle patch semplici.
- Verificare identità, visibilità e configurazione di salvataggio/recall, valori iniziali e relazione UI → motore → mapping. Prima di rinominare identificatori già usati, valutare gli effetti su automazioni, preset, mapping e Live Set esistenti; migrazioni potenzialmente incompatibili richiedono una scelta esplicita del progetto.
- Dove sono previsti mapping/Remote, collaudare **salvataggio, chiusura e riapertura del Live Set** con destinazioni reali, verificando modalità, associazioni e funzionamento ripetutamente. Annotare ambiente, numero di prove e limiti; test riusciti su una macchina non dimostrano una causa universale né copertura su altri sistemi.

- Parametri esistenti: evitare rinomina degli identificatori interni che potrebbe rompere automazioni o Live Set salvati.
- Un controllo con range dichiarato deve raggiungere realmente tutti i suoi valori, senza scatti indesiderati o incoerenza UI→motore.
- Distinguere mapping, modulazione relativa e controllo remoto esclusivo; scegliere consapevolmente `live.modulate~` o `live.remote~` per ogni caso.
- Per mapping multipli controllare: associazione, disconnessione, persistenza, recupero dopo riapertura, più destinazioni simultanee, comportamento a zero e scale min/max.
- Dipendenze interne Ableton (`Abl.*`) devono essere localizzate, caricate e collaudate nel contesto richiesto. Non sono automaticamente garantite dal semplice fatto di comparire in un device Ableton.
- Non distribuire copie di astrazioni proprietarie Ableton come componenti incorporati senza aver verificato autorizzazione e necessità. Per le nuove derivate applicare la decisione di indipendenza implementativa e i gate di distribuzione sopra definiti.

## 6. Motore, frequenza e prestazioni

- Distinguere chiaramente **frequenza di analisi audio**, **aggiornamento della modulazione**, **aggiornamento del display**: non sono la stessa cosa.
- Priorità a modulazione stabile e corretta; ridurre la frequenza degli scope o sospendere il rendering quando il pannello è chiuso, senza fermare il segnale di controllo.
- Evitare salti e click non richiesti durante transizioni, freeze, reverse, reset o variazioni BPM.
- Testare silenzi e microinterruzioni, ingresso senza segnale, contatto lungo, stop/start Live, variazione tempo e salvataggio/riapertura.
- Su Mac Intel misurare il costo prima di alzare frequenze di refresh senza necessità.

## Tracciabilità e packaging — integrazione G-008 / G-007

Regole recuperate dalla Foundation corrente, da adottare solo con la futura governance. Identificare la dipendenza effettivamente utilizzata appena emerge: origine, autore, versione/configurazione, funzione, necessità, alternative, condizioni e prova. Registrare UNKNOWN quando mancano dati. Distinguere uso, modifica, incorporazione, redistribuzione gratuita e commerciale; ricontrollare condizioni al cambio di versione e destinazione. Non integrare se l'uso stesso non è giustificato. Un Freeze riuscito non dimostra diritti. Inventario e prove della build restano nel progetto; il Registry Foundation conserva soltanto conoscenza riutilizzabile. Aggiornamento del Registry su autorizzazione, non clearance automatica. Distinguere file installato, risorsa embedded, copia estratta e risoluzione effettiva nel Search Path; ricerca read-only non dimostra caricamento o portabilità.

Preferire bpatcher embedded quando adatto (embed=1), non requisito universale. Conservare sorgente modulare editabile e corrispondenza col contenuto incluso. Controllare child, lookup esterni, Object ID, in/outlet, Long Name, Presentation, pattr/Blob, routing e automazioni. Embedding non è Freeze: non include automaticamente JS, HTML, shader, asset o processi esterni. Pacchetto utente preferito: una cartella Device con AMXD e Support facoltativo per sole dipendenze runtime. Escludere report, fixture, log, copie test e sorgenti ridondanti; prove e checksum nel workspace. Nessun path assoluto personale, symlink, search path globale o installer non approvato. A topologia modificata: confronto moduli/registri, path relativi, estrazione dell'archivio esatto in User Library indipendente, avvio a freddo, Console, save/cold recall, seconda posizione neutra. Warning di lookup prima di READY non è PASS; studiare alternativa documentata. Runtime, Portability e Redistribution restano gate distinti. Bridge 1.3: cinque bpatcher embedded senza warning nel test M5 circoscritto; variante esterna in Support aveva cinque warning prima di READY. Non prova universale né collaudo Intel di quella derivata.

### Registro delle osservazioni riutilizzabili (non nuovi standard)

| ID | Osservazione | Stato storico / limite |
|---|---|---|
| F-001 | live.dial/menu/text/scope~ | PROPOSTA; osservati, collaudare singole configurazioni |
| F-002 | Dynamic Colors | PROPOSTA; temi e contrasto da verificare |
| F-003 | Abl.MapUi/MultiMap/Map | PROPOSTA; FAIL COT 0.1.4, vedere Registry per B06 |
| F-004 | Pannello SC Envelope Follower | PROPOSTA; osservato, routing/apertura/save da verificare |
| F-005 | thispatcher + setwidth | PROPOSTA; comando non riconosciuto nel test COT 0.1.4 |
| F-006 | inlet~ nei bpatcher A/B | PROPOSTA; No such object nel test COT 0.1.4 |
| F-007 | Separazione mod engine/scope | PROPOSTA; confronto CPU e funzionalità da verificare |
| F-008 | live.banks / Push | PROPOSTA; non necessario ai device attuali |
| F-009 | Freeze e portabilità Abl.* | PROPOSTA; non verificato al checkpoint iniziale; successivi B06 circoscritti nel Registry, diritti UNKNOWN |

F-010 rimane buona pratica approvata con le verifiche delimitate già riportate. Le prove storiche non sono incarichi attivi né nuovi PASS.

## Continuità dei workspace e nuove regole (G-002/G-004/G-009)

La governance è univoca sul main autorevole; le specifiche del device sono autorevoli sul comportamento tecnico. Copie di lavoro e AGENTS locali rimandano alla fonte corrente senza duplicarla; se non accessibile, segnalare il blocco. Distinguere workspace trasferibile con sorgenti, baseline, build attive, dipendenze e materiali ordinari da laboratorio/archivio per prove e storico utile. La posizione effettiva e i dettagli personali restano nelle istruzioni private. Conservare identità di macchina, ambiente e build delle evidenze. Prima di deduplicazioni verificare hash, utilizzi, dipendenze, riferimenti, riproducibilità e rollback; la duplicazione logica non misura automaticamente lo spazio fisico recuperabile. Migrazioni, rinomine, cancellazioni e aggiornamenti degli AGENTS locali richiedono mandato specifico. Nessuna nuova dipendenza fra device o automazione implicita.

Quando emerge una scoperta generalizzabile, Echo/Codex la segnalano come «Candidato Foundation»: proposta, origine/evidenze, stato verificato, impatto, deroghe e decisione richiesta. La proposta non è una regola; l'owner approva, rinvia o respinge. Solo dopo approvazione si prepara il consolidamento, si verifica il diff e si pubblica la revisione autorizzata. Aggiornamenti nei device soltanto se pertinenti e autorizzati separatamente. Nessun monitoraggio automatico implicito, nessuna promozione da un singolo test.

## Criteri di interfaccia e patcher da preservare
Nessun indicatore o pulsante fittizio: ogni stato deve rappresentare una variabile reale e il mapping va provato. Dynamic Colors ove utile, colori funzionali distinguibili in temi chiari/scuri, unità esplicite, pannelli espandibili senza occultare stati critici, verifica apertura/richiusura, clipping e resize nella Presentation effettiva. In editing separare Audio Input/Analysis, Time/Modulation Engine, Mapping, Display, UI State e Live API ove presenti; nomi espliciti, scale 0–1/percentuali/dB/ms/beat/bipolari, costanti nominate, flusso e reset leggibili. Una sola sorgente da modificare: se .amxd e .maxpat coesistono verificare sincronizzazione e non sovrascrivere modifiche Presentation dell'utente. Distinguere sorgente corrente, baseline funzionante e candidata, non promuovere una cartella test.

Ogni controllo live.*: nome, varname/ID, range, tipo, unità, precisione, default, persistenza, esposizione all'automazione ed effetto reale. I report identificano OS/architettura, versioni Live e Max bundled/esterno, build, data, scenario, risultato ed evidenza del difetto; compatibilità Intel/Apple Silicon/Windows distinta, non dedotta da un altro ambiente.

Consultare il Dependency Registry prima di introdurre una dipendenza; riverificare condizioni alla fonte per la configurazione concreta. Prototipo interno con redistribuzione incerta soltanto se l'uso è consentito dalle condizioni applicabili; altrimenti fermare l'integrazione interessata. Distingue search path dichiarato, risorsa embedded stock e copia estratta; trovare un file non attesta caricamento o titolo di copia. Conservare il dettaglio nell'inventario device, aggiornare il registry comune solo dopo autorizzazione. L'indipendenza implementativa è la direzione approvata; non costituisce un mandato di riscrittura.
