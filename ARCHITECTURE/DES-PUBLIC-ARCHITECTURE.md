# Architettura di destinazione

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Roles: owner and Echo classify and update the sources, Codex executes delimited mandates. The new public DES is the center of governance, Foundation, documentation and shareable flows; DESp is the versioned private extension (only what is not publishable, without a second governance, Control Room or Actions by default, with agent access only if authorized). DataBrag and DiGEST are independent software, not subfolders or mandatory dependencies.
>
> Semantic Flow is an internal research line: authoritative documentary sources → derived and reconstructible semantic index → consultative frontend. Identity, relations and provenance are independent of graphical geography; no second governance, new repository or mandatory dependency on the engines, and no access to DESp. Lock and index are in staging outside the tree to avoid self-reference; integration and deployment are authorized separately.
>
> The flow is Owner and Echo → classification/review → public DES and DESp → DataBrag → authorized projection → DiGEST → Garden LIVE. The new DES will contribute with new eligible events; DESp remains outside future ordinary collection, preserving past facts, with distinct source ID, cutoff and bootstrap deduplication and no retroactive change.
>
> Documentary publication is separate from cutover: the new DES is public since 01/12/2026 with the documentary release 0.3.0, without replacing the Garden or transferring the engines. The historical recovery is completed and verified; DESp is frozen with Actions disabled and the historical renderer remains preserved until an accepted cutover.
<!-- plain:end -->

Owner ed Echo classificano e aggiornano le fonti; Codex esegue mandati delimitati. DES pubblico nuovo, con storico pulito, è centro di governance, Foundation, documentazione e flussi condivisibili. DESp è l'estensione privata versionata dell'attuale repository: solo informazioni utili non pubblicabili, niente seconda governance, Control Room o Actions per default. Accesso degli agenti solo autorizzato. DataBrag e DiGEST sono software indipendenti, non sottocartelle o dipendenze obbligatorie.

[Semantic Flow](../RESEARCH/SEMANTIC-FLOW.md) è una linea di ricerca interna al DES pubblico: fonti documentali autorevoli → Semantic Index derivato e ricostruibile → frontend consultivo. Identità, relazioni e provenienza indipendenti dalla geografia grafica. Nessuna seconda governance, nuova repository o dipendenza obbligatoria dai motori; nessun accesso DESp. SF-A3 accettato nel perimetro sperimentale; SF-A4 refresh controllato verificato sul pin pubblico originale, nuovo snapshot e browser senza cache da qualificare. Lock e indice derivati previsti insieme in staging esterno al tree sorgente per evitare autoriferimento; nessun refresh implicito. Integrazione applicativa e deployment da autorizzare separatamente.

```mermaid
flowchart TD
  O[Owner ed Echo] --> C[Classificazione e review]
  C --> D[DES pubblico]
  C --> P[DESp privato]
  S[Sorgenti autorizzate] --> B[DataBrag]
  D --> B
  B --> X[Proiezione autorizzata]
  X --> G[DiGEST]
  G --> V[Garden LIVE]
```

Il nuovo DES dovrà contribuire nuovi eventi eleggibili; DESp resta fuori dalla raccolta ordinaria futura. Preservare fatti e attribuzioni pregressi, distinguere ID sorgenti, cutoff e deduplica bootstrap. Nessuna modifica retroattiva. Il trasferimento dei dati richiede contratto di minimizzazione, freshness, privacy, last-good, replay e rollback; nessun runner pubblico con accesso generalizzato a repository private. Il renderer storico e le sue procedure di recovery restano preservati; il primo cutover assistito è stato accettato l'08/12/2026, con last-good storico recuperabile. Mantenere gli otto aggregati approvati. Nessuna assunzione di equivalenza tra file identici e comportamento completo.

## Stato produttivo — 16/12/2026

[MC01 R2 LIVE](../PROJECTS/databrag/STATUS.md#checkpoint-16122026--mc01-releases-live): tre aggregati BASELINE_DELTA, tre BASELINE_ONLY e due FULL. DataBrag è il writer dei due ref dedicati, DiGEST consumer e publisher del Garden; DES conserva policy, catalogo e autorità. Receipt originale e journal durevole, writer condizionale e readback qualificati. Il [rebind publisher multi-repository](../PROJECTS/databrag/STATUS.md#checkpoint-16122026--publisher-r2-multi-repository) conserva gli stessi byte pubblici: il consumer tratta il replay come NOOP, senza rigenerazione. Le otto sorgenti RELEASES sono configurate, ma grant App, armamento e prova autentica restano distinti per sorgente. Il Garden è CURRENT al cutoff documentato, non realtime. Standing 03 e controlli MC01 indipendenti. Nessuna nuova authority, schema, sorgente o attivazione MC02 implicita.

## Stato produttivo storico — 08/12/2026

FC08 FIRST LIVE DES ACCEPTED: [DataBrag](https://github.com/BeerBelgio/DataBrag/tree/bd360b2517733285ff5518eb5f81b7a6034ef74f) acquisisce e qualifica i dati secondo scope e autorità DES, pubblica il contratto `databrag-snapshot/0.1` al ref `refs/heads/snapshot-output`, path `snapshots/current.json`; [primo snapshot immutabile](https://github.com/BeerBelgio/DataBrag/blob/9f47a9f9501ab21c8c95ffa9a47f66f31158ca64/snapshots/current.json) a cutoff 04/12/2026. [DiGEST](https://github.com/BeerBelgio/DiGEST/tree/e4b87ebeb44c4325e2e84f1c7597ab92b36abe0a) lo legge in sola lettura, riusa il validatore DataBrag qualificato e genera Spatophillium Centric A Stateless. Il profilo produttivo è indipendente dal binding privato della review offline. [Prima promozione pubblica](https://github.com/BeerBelgio/BeerBelgio/commit/a5fdf5efb481cafb630a893384ae0e2f883727a7): solo SVG e ABOUT, README invariato, owner GO e postcheck esatto; visualizzazione confermata. DES stabilisce policy, catalogo e autorità; non è un relay o un orchestratore runtime.

Sei aggregati BASELINE_ONLY/FROZEN, due FULL/QUALIFIED_SCOPE; il Garden non è un dashboard realtime. Aggiornamento incrementale e automazione ricorrente non ancora qualificati. Last-good storico e primo last-good produttivo distinti; CAS per singolo ref, nessuna atomicità cross-repository, STOP e riconciliazione se divergenza; rollback soltanto con forward commit autorizzato. DESp resta congelato e fuori raccolta ordinaria. B/C, oltre n12, nuova acquisizione e modifiche normative non implicite.

## Pubblicazione documentale separata dal cutover — checkpoint storico
Il nuovo DES è pubblico dal 01/12/2026 con la release documentale 0.3.0, senza sostituire il Garden o trasferire i motori. Prima dell'attivazione delle nuove acquisizioni definire ID/cutoff e perimetro di attribuzione; nessuna nuova attività sintetica. Il DESp conserva le funzioni non migrate e le evidenze storiche; dopo la riconciliazione verificata del 01/12/2026 è temporaneamente congelato, con Actions disabilitate per decisione owner e pubblicazione Garden in pausa. La repository resta privata. La repository storica è stata rinominata e mantiene la propria identità; il nuovo Digital EcoSystem usa il nome pubblico storico con un ID distinto. Il riallineamento dei riferimenti operativi storici è stato integrato e verificato; i clone storici esaminati sul M5 puntano alla repository privata. Verificare ID e riferimenti operativi prima di riprendere automazioni: un URL riutilizzato non è una prova d’identità. I checkpoint DataBrag e DiGEST sono intake indipendenti; la verifica di visibilità e il cutover rimangono separati.

## Checkpoint di transizione — 01/12/2026

Recovery storico completato: continuità del ledger, recepimento runtime e Shadow privato verificati, senza pubblicazione. La pausa mantiene l’immagine pubblica precedente, non sostituisce il renderer con DiGEST e non costituisce trasferimento o adozione di una nuova policy. Evidenze e dati di recovery restano privati. Il [profilo BeerBelgio](https://github.com/BeerBelgio/beerbelgio/pull/1) descrive ora il Garden storico e l’architettura obiettivo; la prossima release del profilo è differita al cutover accettato. Per le condizioni residue, vedere la [roadmap](DES-ROADMAP.md).

## Contratti di convergenza — percorso storico precedente a FC08

Per il Garden, DataBrag acquisisce fatti da sorgenti autorizzate; DES li interpreta e qualifica le proprie attribuzioni, metriche e collaborazioni. Il percorso di consegna è DES e altre sorgenti → DataBrag → DiGEST, con conservazione della proiezione strutturata esatta e delle relative autorizzazioni. Chronicle 0.2 è il contratto minimizzato di osservazioni e correzioni, non la proiezione completa del Garden. La capacità generica di conservazione delle proiezioni resta uno studio; per il primo Shadow il pacchetto minimo sigillato è stato accettato e trasferito localmente con gate esplicito. DiGEST resta autonomo e autorevole per mapping, identità botaniche, memoria artistica, revisioni e lifecycle; nessuna logica botanica nel core DataBrag. C2b.2 FULL nuovo DES accettata come candidata; C0 1.0 autorizzato prospetticamente e C2c.2a/B1 e C2c.2b/B2 accettati nei rispettivi perimetri. Owner Shadow offline a delta zero tramite adapter privato esterno al core, fail-closed e last-good; nessuna promozione. DELIVERY PREP e trasferimento locale verificato hanno qualificato la consegna esatta; G3a-Binding read-only a pin fissi e G3b-APPLICATION nel seam locale sintetico sono OWNER ACCEPTED. Il binding non è un validatore semantico generale. La memoria storica, i contatori candidati e quelli rappresentati restano distinti. G3b migrazione e Confirmation REAL sono OWNER ACCEPTED nel perimetro privato della revisione storica confermata; G3c PREPARATION ONLY autorizzata: revisione counter-only, Real Shadow e accettazione visiva da definire in gate distinti. Esecuzione reale, G4 e G5 HOLD. Le qualificazioni DES e l’autorizzazione alla consegna restano distinte dalla cattura e dalla persistenza artistica sperimentale. Nessuna nuova acquisizione, adozione, intake o pubblicazione implicita.

## Attribution Integrity — stato attivo (1/1/2027)

La fonte canonica unica delle identità autorizzate è [`SYSTEM/ATTRIBUTION/authorized-identities.json`](../SYSTEM/ATTRIBUTION/authorized-identities.json): owner `310602177` (`BeerBelgio`), email operativa approvata, commit pubblico di verifica, otto repository governate e percorsi protetti. Policy, verificatore e fonte sono letti dalla revisione DES fidata; il candidato non fornisce le proprie condizioni di accettazione.

Dal 31/12/2026 il gate hosted `attribution / authorized identity` è required nelle otto repository (`Digital-EcoSystem`, `DataBrag`, `DiGEST`, `index-html`, `beerbelgio.github.io`, `b4-m4l`, `email-signatures`, `beerbelgio`): controlla tutti i commit della PR interna Ready, catena lineare, autore/committer Git, associazione account GitHub, assenza di trailer secondari e rispetto dei percorsi protetti. Controllo assente, saltato o in errore non è PASS; il cambio di `base` o `head` richiede nuova verifica. In DES restano obbligatori anche `validate` e `DES / pre-merge exact base-head`.

Installazione e conformità live sono verificate in tutte le otto repository. Le qualificazioni già accettate per DES ed Email Signatures sono preservate; le sei repository satellite e la pubblicazione naturale del Recovery Publisher su `beerbelgio` restano `PENDING_NATURAL_QUALIFICATION`, da chiudere con operazioni reali successive all'attivazione. Il ruleset additivo di `beerbelgio` mantiene il solo required check con bypass dell'Integration `6154439` per la pubblicazione automatica e preserva `Recovery profile protection`. Non sono attive deroghe temporanee, bypass umani o finestre straordinarie; il rollback owner è circoscritto alla repository, preserva le risorse esterne/preservate e non elimina una policy necessaria a un required check ancora attivo.

## Requisiti evolutivi di governance — 02/12/2026

Attribuzione, provenienza e causalità sono distinte. La ricognizione strutturale della lineage storica è conclusa: preservare le relazioni dichiarate e gli unknown, senza arricchimento obbligatorio per LIVE. Per future decisioni, qualificare un campo `parents` esplicito: `null` per unknown, `[]` per assenza accertata, lista di event_key per relazioni causali qualificate. Validare riferimenti, duplicati, cicli, conflitti, scope e prova causale, fail-closed; non dedurre causalità da parent Git, prossimità temporale o autore. Eventuali arricchimenti storici saranno associati, sigillati, reversibili e approvati, senza secondo ledger. Requisito da qualificare, non nuova norma attiva o modifica della Policy 1.0.

Vincolo privacy approvato: nessuna stampa di record privati, payload, righe ledger o credenziali anche in stdout/stderr, output intermedi, eccezioni, tool log e diagnostiche. Usare stati, conteggi tecnici e riferimenti sanitizzati; materiali privati restano locali. Non pubblicare ricevute, digest privati, locatori o contatori personali.
