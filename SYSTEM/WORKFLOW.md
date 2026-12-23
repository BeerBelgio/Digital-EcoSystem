# Metodo operativo

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Operating method of the DES: the owner decides priorities, approvals and acceptances; Echo does analysis, design, development and verification where it is reproducible; Codex receives delimited assignments. They are not mandatory phases in series and are assigned by capability, environment, risk, cost and authorization.
>
> Cycle: intake → source and pin → perimeter and criteria → isolated candidate → relevant tests → review → owner decision → authorized integration → post-integration verification → diary. Each mandate states model, effort and motivation.
>
> Distinct states: for builds STAGING, CANDIDATE, PENDING, FINAL (separate version number); for activities TO_PREPARE, READY_FOR_CODEX, IN_CODEX, CODEX_DELIVERED_REVIEW, AWAITING_MATTE_TEST, FEEDBACK_READY, PAUSED, DONE/COMPLETED. DONE of an activity is not FINAL of the product; static PASS is not a native test; FAIL, BLOCKED, NOT_RUN and UNKNOWN do not become PASS by omission.
>
> Preservation before privacy: integrate legacy knowledge into current documents, without a second governance or redundant copies; preserve authoritative sources, proofs, oracles, checkpoints and rollback. A normative update is operational only after approval and authorized publication.
>
> In mandates and handoffs intended for an agent, the 'Recommended AI configuration' is stated (model, reasoning, why), with the minimum sufficient level. Prefer reversible setups and compatible environments, without silent installations or global changes.
>
> The rest of the document details: commands of the local Control Room (build_dashboard, --check, test), minimal pipeline of read-only documentary CI with a separate attribution gate, proportionality of verifications, rules of 'Understandable communication' (write for those who must understand or decide, in Italian toward Matte and in English toward the outside), and continuity of authoritative sources (consult main, act only within the perimeter, report delta, proofs, blocks, next action).
<!-- plain:end -->

## Responsabilità e assegnazione
Owner: priorità, approvazioni e collaudi reali. Echo: analisi, progettazione, sviluppo e verifica dove riproducibili, documentazione. Codex: incarichi delimitati, soprattutto workspace, applicazioni native e hardware. Non sono fasi obbligatorie in serie. Assegnare per capacità, ambiente, rischio, costo, autorizzazione. L'indisponibilità di un agente non blocca attività indipendenti.

## Ciclo
Intake → fonte e pin → perimetro e criteri → candidata isolata → test pertinenti → review → decisione owner → integrazione autorizzata → verifica post-integrazione → diario. Ogni mandato include modello, effort e motivazione; High per architettura e casi complessi, Medium per task delimitati, adeguare al caso reale. Nessun setup globale o dipendenza implicita. Preferire strumenti locali, riproducibili, reversibili e portabili; chiedere assenso per installazioni. Non alterare baseline sigillate.

## Stati distinti
Build: STAGING, CANDIDATE, PENDING, FINAL; numero MAJOR.MINOR.PATCH separato. Attività: TO_PREPARE, READY_FOR_CODEX, IN_CODEX, CODEX_DELIVERED_REVIEW, AWAITING_MATTE_TEST, FEEDBACK_READY, PAUSED, DONE/COMPLETED. DONE dell'attività non equivale a FINAL del prodotto. PASS statico non equivale a test nativo; FAIL, BLOCKED, NOT_RUN e UNKNOWN non diventano PASS per omissione. Riutilizzare prove pertinenti se input, versione, ambiente e gate non cambiano; altrimenti regressione mirata. Distinguere risultati diretti da rapporti owner/agent.

## Conservazione prima della privacy
Integrare il sapere legacy nei documenti attuali; non costruire una seconda governance o tenere copie ridondanti. Conservare solo ciò che è utile: fonti autorevoli, prove necessarie, oracle, checkpoint e rollback non sono duplicati da eliminare. Validare dipendenze, unicità, riferimenti, riproducibilità e ripristino prima di ritiri. Ritiro dal tree attivo distinto da cancellazione irreversibile. Le informazioni condivisibili, inclusi changelog commerciali, sono candidate pubbliche; strategie, dati personali e sorgenti commerciali restano nelle sedi private appropriate. Review per contenuti non classificati.

## Aggiornamenti e attribuzione
Una decisione normativa diventa operativa solo dopo approvazione e pubblicazione autorizzata; fino alla migrazione la policy 2.3 resta attiva nel DES storico; non si estende automaticamente al nuovo repository. Nel percorso storico le PR delegate richiedono manifest effettivo, numero reale, exact head, verifica conclusiva e merge owner. Pending, skipped e contributor esterno/misto non equivalgono a credito personale. Nessuna attribuzione inventata. Le attività di ricerca non creano automaticamente task o progetti censiti.

## Dettagli operativi recuperati

## Configurazione AI obbligatoria nei mandati / handoff / prompt
Quando Echo o Codex preparano per Matte un **mandato, handoff o prompt da inoltrare a un agente** (anche solo esplorativo, di revisione, documentazione o debug), inserire **all'interno del testo copiabile** e preferibilmente all'inizio:

> **Configurazione AI consigliata** — **Modello:** [modello disponibile o famiglia/ruolo consigliato] · **Ragionamento:** [Low / Medium / High / Extra High] · **Perché:** [una frase su complessità, rischi, tempo/quote].

Usare la configurazione *minima ragionevolmente sufficiente* per il lavoro:
- **Low:** correzioni semplici, lettura o aggiornamento documentale circoscritto, compiti meccanici e ben specificati.
- **Medium:** sviluppo, test o revisione ordinari con ambito definito; preferenza di partenza quando non ci sono rischi speciali.
- **High:** debugging difficile, architettura, modifiche a più componenti, migrazioni, governance, privacy e operazioni che richiedono prove incrociate.
- **Extra High:** casi eccezionalmente complessi o critici per cui High non è adeguato; motivare esplicitamente costi/tempi attesi e perché serve.

Il modello va raccomandato in base a compito e capacità **realmente disponibili al momento dell'esecuzione**, non fissato a una sigla destinata a diventare obsoleta. Se l'app offre nomi/livelli diversi, indicare l'alternativa disponibile più vicina, senza fingere compatibilità o disponibilità verificate. Per un handoff da leggere in chat, indicare comunque la configurazione del **destinatario**; se non esiste alcun destinatario AI, annotare `Non applicabile — nessun agente da configurare`.

Questa indicazione è un **consiglio per la scelta manuale**, non un'impostazione automatica, non una quota/costo misurato né un permesso operativo aggiuntivo. Il campo `effort` dei diari della Work Queue indica **dimensione dell'attività**, e resta distinto dallo **sforzo di ragionamento del modello**. L'obiettivo è rendere la decisione esplicita in ogni incarico, senza aggiungere un registro, un template separato o una dipendenza software.

## Adattabilità, autosufficienza e setup reversibile

Il software deve riconoscere e utilizzare un ambiente compatibile, non richiedere che l'utente riorganizzi il proprio computer per adattarlo al software. Progettare avvio, dipendenze e risorse dichiarate, verificabili e riproducibili secondo i requisiti del prodotto e i gate della Foundation applicabile.

- Preferire l'ambiente locale isolato già valido quando previsto dal prodotto; in alternativa rilevare prerequisiti compatibili o consentire selezione esplicita e produrre diagnostica utile. Dichiarare versioni minime e risorse necessarie; non hardcodare percorsi personali, cache private di altri strumenti, interpreti specifici di un agente o risorse non distribuite.
- Nessuna installazione silenziosa, modifica globale di PATH, aggiornamento automatico, rimozione di ambienti esistenti o uso di credenziali non autorizzati. Installazioni o cambi di configurazione realmente necessari richiedono assenso esplicito; privilegiare isolamento, minimizzazione e rollback.
- Separare dipendenze di runtime da quelle di test, risorse e provenienza; includere o documentare il ripristino verificabile delle risorse consentite dalle licenze. Nessun trasferimento di font/asset o licenza implicita. Dove applicabile, mantenere isolate le funzionalità indipendenti e preservare l'ultimo output valido se un prerequisito manca.
- Verificare caso compatibile, assente/incompatibile, errori, clean checkout/setup e rollback nell'ambiente pertinente; non dichiarare autosufficienza o portabilità senza prove. Questo principio guida i nuovi lavori e le modifiche autorizzate, non impone interventi retroattivi, nuove dipendenze o modifiche automatiche ai prodotti. Restano vigenti zero-setup e gate M4L, requisiti specifici dei prodotti e le autorizzazioni owner.

- Chiusura attività sperimentali: verificare ritiro delle risorse temporanee non più necessarie (workflow dedicati, permessi, branch, asset), senza rimuovere fonti, prove o rollback necessari.
- Una consegna identifica revisione, manifest, hash, risultati effettivi, limiti, istruzioni e rollback; non dichiarare collaudato ciò che è solo consegnato. Effort della Work Queue non equivale allo sforzo di ragionamento AI.

## Control Room locale

Dopo aggiornamento dei diari: `python3 scripts/build_dashboard.py`; prima di consegnare: `python3 scripts/build_dashboard.py --check` e `python3 -B -m unittest discover -s tests -v`. `python3 scripts/read_activity.py` legge le stesse sorgenti senza scrivere. Niente secondo schema, niente aggiornamento manuale del blocco generato. Per la futura CI documentale: un solo job read-only, senza path filter sul check richiesto; niente auto-commit o orchestratore. Il workflow non è attivo nella prima edizione documentale. Il gate di attribuzione rimane separato e non ancora operativo.

## Pipeline minima — progetto non ancora operativo

- Prima del commit, rigenerare la Control Room soltanto se gli input sono cambiati; includere il README risultante nella stessa revisione. Verificare sempre `scripts/validate_docs.py`, `scripts/build_dashboard.py --check`, `scripts/read_activity.py` e le regressioni documentali, senza scritture sul tree. Un drift è un FAIL, non una richiesta di correzione automatica da parte di CI.
- PR: un job di validazione read-only su merge ref, senza secret o accesso privato; rieseguire sul nuovo head, e verificare nuovamente main dopo merge. I check obbligatori non usano path filter che possano lasciarli pending. Annullare solo le validazioni PR superate da una revisione più recente; non applicare questa regola agli eventi acquisiti o alla crescita del Garden.
- Attribuzione: gate distinto, con verificatore fidato e prova sullo specifico head approvato. Non fidarsi di verifiche modificate nella stessa PR. Il PASS documentale non è autorizzazione al merge, all'attribuzione o alla pubblicazione.
- DataBrag acquisisce, conserva e verifica i fatti; il DES mantiene policy e autorizzazioni; DiGEST evolve lo stato e genera gli output. Nessuna nuova raccolta o relay pubblico di dati privati senza accettazione del contratto. DESp senza CI automatica per default. Nessun ritiro delle pipeline storiche prima del cutover verificato, con recovery e rollback separati.
- Misurare runner/job, secondi assegnati, API GET tentati, byte, scritture, timeout e lavoro umano per coorti confrontabili; tenere distinti billing, quote e tempo effettivo. Non dedurre risparmio netto dalle sole misure locali. Non riusare gate con TTL, cache o fingerprint non autorizzati.

## Proporzionalità delle verifiche

Prima del lavoro definire perimetro, rischio, evidenza attesa e condizione di stop. Riutilizzare fonti già acquisite e prove pertinenti se gli input, il verificatore, la versione e l'ambiente rilevante sono invariati; registrare il riferimento, non rieseguire per ottenere una nuova attestazione. Non riaprire decisioni approvate senza un cambiamento rilevante. Le prove obbligatorie su exact head, release, privacy e gate nativi restano obbligatorie.

- Correzione editoriale circoscritta: controllare delta, riferimenti, eventuale output documentale interessato; niente benchmark o build dei prodotti non coinvolti.
- Contratto, parser o governance: regressioni pertinenti e casi negativi; allargare la suite solo in presenza di dipendenze o rischio dimostrabile.
- Dati persistenti, diritti, pubblicazione o cutover: precondizioni, integrità, accettazione, recovery e rollback; non ridurre i gate per risparmiare tempo.
- Prima di un lavoro oneroso, identificare costo, alternative e criterio d'interruzione. Usare il livello AI minimo sufficiente; evitare polling, acquisizioni, render e installazioni ridondanti. In caso di timeout o blocco, conservare evidenze e indagare la causa prima di ripetere; niente retry ciechi.
- Un solo aggiornamento cumulativo per ciclo coerente, una fonte autorevole per dato. Sottoporre all'owner soltanto decisioni sostanziali, non inventari da approvare riga per riga. Non trasformare il principio in nuovi workflow o gate per ogni modifica.

## Comunicazione comprensibile

Scrivere per chi deve capire o decidere, non soltanto per chi conosce già il progetto. Nelle comunicazioni operative e nelle parti descrittive dei diari, partire da cosa è stato fatto, cosa funziona, cosa manca e quale azione serve. Usare frasi brevi, verbi concreti e nomi dei progetti. Se un identificativo tecnico è necessario, riportarlo dopo il significato o nella fonte collegata. Non aggiungere un glossario obbligatorio né un secondo diario.

Indicare separatamente la fase della versione, lo stato dell'attività, l'esito delle verifiche e le decisioni di autorizzazione. Un test superato non equivale a una versione definitiva, un'accettazione non equivale a una pubblicazione, un dato non disponibile non equivale a zero. Specificare il perimetro delle prove e se sono state eseguite direttamente o riferite. Una prova non eseguita resta tale.

Per le attività in corso, mantenere due livelli complementari: una prossima azione comprensibile (cosa fare e perché) e i dettagli tecnici necessari (condizioni, limiti, verifiche e riferimenti). Indicare chi deve agire e se serve una decisione di Matte. I dettagli devono essere consultabili insieme alla descrizione, non persi in una riscrittura o duplicati in un secondo diario. Mantenere ID, metadati, riferimenti, condizioni, risultati e limiti nei documenti autorevoli. I termini letti dal software, i contratti, gli artefatti sigillati, i nomi delle versioni e le prove storiche non vanno rinominati per ragioni editoriali. Le viste possono mostrare etichette leggibili senza modificare i valori di origine; un valore sconosciuto va segnalato, non interpretato per analogia.

Le comunicazioni operative tra Matte e gli agenti sono in italiano; le comunicazioni rivolte all’esterno, inclusi i README, sono in inglese. Nei prodotti e nelle viste usare la lingua prevista dall'interfaccia. Per ATLAS prevedere una lingua coerente e valutare una scelta italiano/inglese alla ripresa dello sviluppo, senza traduzioni automatiche delle fonti. I dettagli tecnici restano accessibili dalla fonte. Non duplicare la medesima spiegazione in più repository.

Raccogliere in un solo mandato le operazioni coerenti e in un solo dossier autorizzato le evidenze riutilizzabili. Le approvazioni possono essere aggregate soltanto per operazioni indipendenti e reversibili con perimetro e gate espliciti; merge, permessi, ritiri e cutover restano decisioni owner. Nessuna estensione del mandato, deroga alla CI o al gate exact-head.

## Continuità e fonti autorevoli

READ: consultare main corrente e schede/specifiche pertinenti. DO: soltanto perimetro autorizzato; attività in attesa restano tracciate. REPORT: delta breve, build, prove, blocchi, prossima azione e impatti cross-project. UPDATE: integrare confrontando revisione remota corrente; Codex locale prepara o interviene solo su mandato. La funzione MAINTENENCE non è una seconda governance. Distinguere diario e sorgenti; DEVICE-SPEC o specifica equivalente resta autorevole sul comportamento tecnico. Non sovrascrivere handoff più recenti; mantenere precedente FINAL distinta, riferire gli impatti dal progetto di origine senza propagazioni automatiche.

## Rigore di contesto

Prima di agire, caricare le fonti autorevoli pertinenti (AGENTS, STATUS, NEXT-STEPS, governance in SYSTEM, skill disponibili) invece di ricostruire regole da chat precedenti. Se un termine, un acronimo o una regola non è definito in una fonte autorevole, non colmarlo per ipotesi: segnalarlo e chiedere. Distinguere sempre ciò che è stato letto da ciò che è stato interpretato.

Per lavori lunghi, procedere in step verificabili con output mirati: elenchi ricorsivi completi e risposte prolisse esauriscono i limiti del contesto interrompendo il lavoro. Filtrare le ricerche, consegnare risultati parziali utili e conservare lo stato in documenti riprendibili. Un limite raggiunto va dichiarato, non mascherato da lavoro concluso.
