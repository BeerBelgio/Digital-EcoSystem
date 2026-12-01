# Architettura di destinazione

Owner ed Echo classificano e aggiornano le fonti; Codex esegue mandati delimitati. DES pubblico nuovo, con storico pulito, è centro di governance, Foundation, documentazione e flussi condivisibili. DESp è l'estensione privata versionata dell'attuale repository: solo informazioni utili non pubblicabili, niente seconda governance, Control Room o Actions per default. Accesso degli agenti solo autorizzato. DataBrag e DiGEST sono software indipendenti, non sottocartelle o dipendenze obbligatorie.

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

Per il Garden, DataBrag acquisisce fatti da sorgenti autorizzate; DES li interpreta e qualifica le proprie attribuzioni, metriche e collaborazioni. Il percorso di consegna è DES e altre sorgenti → DataBrag → DiGEST, con conservazione della proiezione strutturata esatta e delle relative autorizzazioni. Chronicle 0.2 è il contratto minimizzato di osservazioni e correzioni, non la proiezione completa del Garden. La capacità generica di conservazione delle proiezioni resta uno studio; per il primo Shadow è ammesso proporre un pacchetto sigillato compatibile, con gate esplicito. DiGEST resta autonomo e autorevole per mapping, identità botaniche, memoria artistica, revisioni e lifecycle; nessuna logica botanica nel core DataBrag. C2b.2 FULL nuovo DES accettata come candidata; C2c Shadow PREP offline proposto con adapter privato esterno al core, riconciliazione delta, fail-closed e last-good. Le qualificazioni DES e l’autorizzazione alla consegna restano distinte dalla cattura e dalla persistenza artistica sperimentale. Nessuna nuova acquisizione, adozione, intake o pubblicazione implicita.
