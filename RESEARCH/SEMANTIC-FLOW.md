# Semantic Flow

*An interactive portal into the Digital EcoSystem.*

**Checkpoint: 02/12/2026 — ricerca e sviluppo interni al DES pubblico.** SF-A0 concluso, direzione approvata; LAB 0.1–0.3 OWNER ACCEPTED nei rispettivi perimetri. SF-A3 / LAB 0.4: ADAPTER_CANDIDATE_PENDING_NATIVE_PUBLIC_INDEX_AND_OWNER_TEST. Integrazione e pubblicazione HOLD. Questo documento registra la ricerca, non costituisce GO esecutivo o certificazione runtime.

## Identità e confini

Portale interattivo per navigare, comprendere ed esplorare il DES attraverso relazioni tra progetti, idee, ricerche, tecnologie e sviluppi. Non è un sito tradizionale, un file manager, una seconda dashboard o un prodotto autonomo. Risiede nel DES pubblico, senza nuova repository, censimento come progetto indipendente, accesso a DESp o duplicazione delle fonti autorevoli. Prima implementazione consultiva; nessun backend, tracking, token, gamification, audio, notifiche, invocazione dei motori DataBrag/DiGEST o writer. Il lavoro sperimentale resta fuori dal tree pubblico fino al GO di integrazione.

## Direzione di navigazione accettata

- La homepage è già Semantic Space. Entry point a bolle: Explore, Projects, Research/Ideas, Architecture, Foundation, Control Room nel LAB. Altri ingressi da valutare; il precedente vincolo 4+1 è superato. Accesso diretto sempre possibile.
- Navigazione associativa principale, gerarchia di orientamento complementare; semantic zoom e progressive disclosure. Entità di navigazione, informative e ibride; documenti terminali consultabili nella Content View dinamica. Un contesto alla volta, anticipazioni limitrofe parziali.
- Geografia relazionale variabile: le coordinate non sono identità o proprietà permanenti del nodo; il layout dipende dalla visita. Relazioni e identità stabili. Path-aware preferita e default; distribuzione semplice più ampia come seconda scelta; random vincolato conservato. Ritorno ripristina la visita a parità di viewport e impostazioni.
- Ariadne's Thread: filo persistente, interattivo e reversibile delle ultime visite; una voce per ID, mantenendo l'occorrenza più recente e l'ordine delle ultime visite. Storia effettiva back/forward separata; il filo sintetizzato non implica archi tra tutte le coppie consecutive. Clear history conserva focus/layout e azzera storia interna, non la cronologia nativa del browser.
- Accesso diretto a cascata: ingressi Home, scelte successive contestuali, reset discendenti, conferma Apri. Presentazione dei selettori ancora da rifinire. Nodi condivisi persistenti durante transizioni; entrata/uscita e archi sincronizzati, ghost uscenti sfumano nella posizione precedente. Bolle ferme a riposo; sfondo indipendente, opzionale e disattivabile.
- HTML/CSS/JavaScript nativi e SVG; nessuna dipendenza runtime esterna adottata. D3.js modulare soltanto se utile e autorizzato in seguito. Layout, palette, timing e forme non congelati.

## Fonti e architettura

DES pubblico (fonti autorevoli) → Semantic Index (derivato, deterministico, ricostruibile) → Semantic Flow (frontend statico). Il portale non diventa fonte autorevole. Identità e relazioni separate dalla geografia e dalla storia della sessione.

| Fonte | Semantica da preservare |
|---|---|
| STATUS | Stato documentale, phase, work_state, owner, priorità, build e baseline; non verifica runtime |
| NEXT-STEPS | Attività dichiarate con ID; non contare proposte, prosa o storico |
| CHANGELOG | Eventi datati; precisione della fonte, nessun orario inferito |
| ROADMAP | Requisiti e intenzioni, non funzioni implementate |
| Research, Foundation, Architecture, System | Conoscenza, norme, studi e riferimenti qualificati |
| README Control Room | Vista derivata, non fonte primaria |

Riusare le primitive del parser della dashboard, già condivise con read_activity.py. Distinguere Entity (ID stabile e namespace), Relation (direzione, tipo, provenienza, qualificatori) e ContentRef (riferimento pubblico a fonte/revisione, vista); modello concettuale, non schema congelato. Relazioni documentate, derivate deterministicamente, storiche e proposte restano distinte; un link non è automaticamente una dipendenza, attraversabilità bidirezionale non implica simmetria semantica. Niente inferenze AI pubblicate automaticamente o relazioni inventate per densità estetica. Identità, date, stati, provenienza e unknown non alterati per esigenze grafiche. Indice con schema versionato, revisione e fingerprint propri delle fonti effettivamente usate; fingerprint Control Room invariato. Snapshot incompleto/non valido respinto; eventuale last-good riconoscibile e segnalato come stale, senza fallback sintetico spacciato per reale. Testo originale raggiungibile, contenuto inerte nel candidato; eventuale Markdown attivo da qualificare con escaping, sanitizzazione e controllo URL. Nessuna rigenerazione hosted o a ogni visita implicita.

## Checkpoint SF-A0–A3

SF-A0: studio in sola lettura sul [main documentale 0.4.2](https://github.com/BeerBelgio/Digital-EcoSystem/tree/592e1607ee8b986e1dedcedacf3d039459927c1c), repository ID 1478953693, governance 0.4.1 e Attribution Policy 1.0; inventario tree completo e fonti rappresentative, non audit semantico integrale. Fattibilità architetturale favorevole, GO owner alla sperimentazione. Non prova runtime. Le evidenze originali restano conservate separatamente.

| Gate | Stato ed evidenze riferite |
|---|---|
| SF-A1 / LAB 0.1 | OWNER ACCEPTED, fixture 29 nodi; Chromium inline 30/30 e HTTP separato 4/4 |
| SF-A2 / LAB 0.2 | OWNER ACCEPTED funzionale locale; 49/49 Chromium inline, HTTP 4/4; owner conferma sei prove mirate e selettori da rifinire |
| SF-A2 / LAB 0.3 | OWNER ACCEPTED funzionale sperimentale; 56/56 Chromium inline, HTTP 4/4; continuità nodi, entrata/uscita e archi migliorati, sensazione spaziale e fluidità da rifinire |
| SF-A3 / LAB 0.4 | ADAPTER_CANDIDATE_PENDING_NATIVE_PUBLIC_INDEX_AND_OWNER_TEST; 13/13 test su repository/parser-contract sintetici, 56/56 regressioni su fixture 0.3, 8/8 UI su fixture sintetica di forma pubblica; estrazione pubblica reale e navigazione reale NOT_RUN nell'ambiente di preparazione, test Intel pendente |

Conteggi non additivi tra versioni; i controlli inline non equivalgono a HTTP end-to-end nativo. Accettazioni owner circoscritte alla funzionalità sperimentale riferita; non attestano Safari/Firefox/M5, prestazioni, accessibilità o accettazione estetica. Conservare ogni LAB originale per rollback, senza riscrivere i report candidati.

## SF-A3 — contratto sperimentale e prerequisito nativo

LAB 0.4 resta candidato autonomo fuori dal DES. Adapter con Git e Python standard library: fetch del commit pubblico esatto in repository temporanea senza checkout, oppure clone pubblico esplicitamente selezionato al pin; controllo origin/tree/blob parser; lettura dei soli blob pubblici selezionati. Riutilizza status_data, tasks_data e history_data del parser originale, senza main()/generate() o scritture sul DES. Doppia generazione deterministica, digest per fonte/indice e output atomico. graph.json volutamente assente dalla consegna, senza fallback a fixture. Il blocco di acquisizione diretta Git nell'ambiente di preparazione non è una prova di incompatibilità dell'adapter.

Copertura proposta al pin: 10 progetti, 8 attività aperte con ID attesi dalla Control Room, quattro documenti per progetto; entità da Research/Foundation/Architecture/System esclusi gli indici README; link Markdown interni espliciti fuori fence e tre collegamenti testuali circoscritti con anchor verificata (Bridge–INDEX, Bridge–Bench4B, winREC–Bridge). Evidenze multiple conservate per relazione e direzione originaria esposta. history_data è un riassunto, non timeline integrale. Non estrazione completa di idee, versioni, decisioni, tecnologie o milestone. Conteggi 10/8 attesi, non ancora osservati nell'estrazione nativa. UI 0.4 aggiunge provenienza del commit, testo originale inerte e link pinned, motivazione dei collegamenti e spazio per contesti densi. Explore seleziona provvisoriamente fino a sei progetti con riferimenti trasversali, non un ranking. Prima di A4: esecuzione Intel sul pin con parser originale, verifica conteggi/ID, provenienza, relazioni, replay, navigazione nativa e accettazione owner. Un aggiornamento della baseline richiede review dei nuovi tree, parser, fonti, ID e anchor, non modifica silenziosa del pin.

## Backlog UI/UX

Non riaprire scelte funzionali accettate senza evidenza. Rifinire in un ciclo complessivo, dopo review con dati reali: selettori invasivi, fluidità e sensazione di attraversamento, entrata/uscita e archi uscenti, persistenza visuale, densità, etichette, pannelli, identità grafica, responsive desktop/mobile, tastiera, focus, contrasto, reduced motion e accessibilità. Nessun nuovo ciclo esclusivamente sintetico necessario per ora. Non congelare palette/layout/timing prima della review. Applicare la [Web Foundation](../FOUNDATION/WEB/WEB-FOUNDATION.md); WCAG 2.2 come riferimento, non certificazione.

## SF-A4 — predisposizione per futura integrazione (non GO)

- Definire perimetro esatto della directory frontend (semantic-flow/ candidato, non deciso) e inventario dei file HTML/CSS/JS/JSON, eventuale estrattore, asset, test e licenze. Il validatore attuale respinge directory frontend e relative estensioni: estensione mirata dell'allowlist, non permesso globale per tipi di file. Preservare file/directory non autorizzati, symlink, traversal, controlli token/credenziali, asset, manifest, separazione pubblico/privato. Aggiungere prove positive per il perimetro previsto e negative per file inattesi, percorsi/link, symlink e contenuti vietati.
- Verificare equivalenza del parser originale e del conteggio attività, determinismo, input incompleto, duplicati, drift, link errati e storico; conservare regressioni dashboard, read_activity, validatore e attribuzione. Nessun refactor non necessario. Preview isolata, rollback al precedente tree e LAB accettato, senza modifica di dati autorevoli.
- Decisione owner 02/12: software originale Semantic Flow (frontend e nuovo adapter nel perimetro da formalizzare) destinato a [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/); documentazione originale DES CC BY-NC-SA 4.0, infrastruttura nominativa MIT invariata. Il parser riutilizzato conserva MIT e relativi avvisi. Nessun grant automatico su altri file, brand o dipendenze; notices upstream e diritti per componente da verificare. Raccordo con [LICENSE](../LICENSE.md), [NOTICE](../NOTICE.md) e [Rights & Licensing](../SYSTEM/RIGHTS.md). Formalizzare perimetro e termini prima di distribuire software; nessuna licenza retroattiva.
- Deployment da decidere separatamente: Pages root o /docs di un branch, artifact selettivo o branch di distribuzione. La directory arbitraria semantic-flow/ non è una sorgente standard Pages selezionabile direttamente. Valutare superficie pubblicata, costo Actions, sicurezza, provenance e rollback; non pubblicare l'intero checkout per comodità. Nessuna scelta di hosting, configurazione Pages, workflow, dipendenza o modifica al validatore in questo checkpoint.
- Attribution isolation: [Policy 1.0](../SYSTEM/ATTRIBUTION/POLICY.md), gate exact-head e [metriche](../SYSTEM/METRICS.md) invariati. Consultazione, nodi, relazioni e indice derivato non generano attività sintetiche. Sviluppo effettivo, test, revisioni, merge, build e deploy futuri classificati secondo la policy vigente, nessuna eccezione implicita. Nessun accesso DESp, intake o adozione produttiva, credito automatico, modifica Garden o contatori.

## Roadmap e STOP

SF-A0 studio concluso; A1 LAB 0.1 e A2 LAB 0.2–0.3 accettati nei limiti sopra; A3 LAB 0.4 candidato, attende test nativo e owner. A4 integrazione solo con GO distinto dopo A3; A5 Content & Discovery e copertura progressiva, revisione UI/UX complessiva; A6 QA su build esatta (Intel/M5, Chromium/Safari/Firefox, desktop/touch, accessibilità, sicurezza e prestazioni); A7 review pubblica, scelta deployment, licenze e attribuzione, GO owner e rollback. Studio parallelo alla convergenza Garden, senza dipendenza dal cutover. Nessun nuovo progetto, ID operativo, release, implementazione o pubblicazione impliciti.
