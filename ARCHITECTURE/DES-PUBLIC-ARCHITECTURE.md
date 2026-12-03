# Architettura di destinazione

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

Il nuovo DES dovrà contribuire nuovi eventi eleggibili; DESp resta fuori dalla raccolta ordinaria futura. Preservare fatti e attribuzioni pregressi, distinguere ID sorgenti, cutoff e deduplica bootstrap. Nessuna modifica retroattiva. Il trasferimento dei dati richiede contratto di minimizzazione, freshness, privacy, last-good, replay e rollback; nessun runner pubblico con accesso generalizzato a repository private. Il renderer storico e le sue procedure di recovery restano preservati fino al cutover accettato; la pubblicazione è sospesa e l’ultimo SVG pubblico verificato è mantenuto. Mantenere gli otto aggregati approvati. Nessuna assunzione di equivalenza tra file identici e comportamento completo.

## Pubblicazione documentale separata dal cutover
Il nuovo DES è pubblico dal 01/12/2026 con la release documentale 0.3.0, senza sostituire il Garden o trasferire i motori. Prima dell'attivazione delle nuove acquisizioni definire ID/cutoff e perimetro di attribuzione; nessuna nuova attività sintetica. Il DESp conserva le funzioni non migrate e le evidenze storiche; dopo la riconciliazione verificata del 01/12/2026 è temporaneamente congelato, con Actions disabilitate per decisione owner e pubblicazione Garden in pausa. La repository resta privata. La repository storica è stata rinominata e mantiene la propria identità; il nuovo Digital EcoSystem usa il nome pubblico storico con un ID distinto. Il riallineamento dei riferimenti operativi storici è stato integrato e verificato; i clone storici esaminati sul M5 puntano alla repository privata. Verificare ID e riferimenti operativi prima di riprendere automazioni: un URL riutilizzato non è una prova d’identità. I checkpoint DataBrag e DiGEST sono intake indipendenti; la verifica di visibilità e il cutover rimangono separati.

## Checkpoint di transizione — 01/12/2026

Recovery storico completato: continuità del ledger, recepimento runtime e Shadow privato verificati, senza pubblicazione. La pausa mantiene l’immagine pubblica precedente, non sostituisce il renderer con DiGEST e non costituisce trasferimento o adozione di una nuova policy. Evidenze e dati di recovery restano privati. Il [profilo BeerBelgio](https://github.com/BeerBelgio/beerbelgio/pull/1) descrive ora il Garden storico e l’architettura obiettivo; la prossima release del profilo è differita al cutover accettato. Per le condizioni residue, vedere la [roadmap](DES-ROADMAP.md).

## Contratti di convergenza

Per il Garden, DataBrag acquisisce fatti da sorgenti autorizzate; DES li interpreta e qualifica le proprie attribuzioni, metriche e collaborazioni. Il percorso di consegna è DES e altre sorgenti → DataBrag → DiGEST, con conservazione della proiezione strutturata esatta e delle relative autorizzazioni. Chronicle 0.2 è il contratto minimizzato di osservazioni e correzioni, non la proiezione completa del Garden. La capacità generica di conservazione delle proiezioni resta uno studio; per il primo Shadow il pacchetto minimo sigillato è stato accettato e trasferito localmente con gate esplicito. DiGEST resta autonomo e autorevole per mapping, identità botaniche, memoria artistica, revisioni e lifecycle; nessuna logica botanica nel core DataBrag. C2b.2 FULL nuovo DES accettata come candidata; C0 1.0 autorizzato prospetticamente e C2c.2a/B1 e C2c.2b/B2 accettati nei rispettivi perimetri. Owner Shadow offline a delta zero tramite adapter privato esterno al core, fail-closed e last-good; nessuna promozione. DELIVERY PREP e trasferimento locale verificato hanno qualificato la consegna esatta; G3a-Binding read-only a pin fissi e G3b-APPLICATION nel seam locale sintetico sono OWNER ACCEPTED. Il binding non è un validatore semantico generale. La memoria storica, i contatori candidati e quelli rappresentati restano distinti. G3b migrazione e Confirmation REAL sono OWNER ACCEPTED nel perimetro privato della revisione storica confermata; G3c PREPARATION ONLY autorizzata: revisione counter-only, Real Shadow e accettazione visiva da definire in gate distinti. Esecuzione reale, G4 e G5 HOLD. Le qualificazioni DES e l’autorizzazione alla consegna restano distinte dalla cattura e dalla persistenza artistica sperimentale. Nessuna nuova acquisizione, adozione, intake o pubblicazione implicita.

## Requisiti evolutivi di governance — 02/12/2026

Attribuzione, provenienza e causalità sono distinte. La ricognizione strutturale della lineage storica è conclusa: preservare le relazioni dichiarate e gli unknown, senza arricchimento obbligatorio per LIVE. Per future decisioni, qualificare un campo `parents` esplicito: `null` per unknown, `[]` per assenza accertata, lista di event_key per relazioni causali qualificate. Validare riferimenti, duplicati, cicli, conflitti, scope e prova causale, fail-closed; non dedurre causalità da parent Git, prossimità temporale o autore. Eventuali arricchimenti storici saranno associati, sigillati, reversibili e approvati, senza secondo ledger. Requisito da qualificare, non nuova norma attiva o modifica della Policy 1.0.

Vincolo privacy approvato: nessuna stampa di record privati, payload, righe ledger o credenziali anche in stdout/stderr, output intermedi, eccezioni, tool log e diagnostiche. Usare stati, conteggi tecnici e riferimenti sanitizzati; materiali privati restano locali. Non pubblicare ricevute, digest privati, locatori o contatori personali.
