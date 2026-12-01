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

Il nuovo DES dovrà contribuire nuovi eventi eleggibili; DESp resta fuori dalla raccolta ordinaria futura. Preservare fatti e attribuzioni pregressi, distinguere ID sorgenti, cutoff e deduplica bootstrap. Nessuna modifica retroattiva. Il trasferimento dei dati richiede contratto di minimizzazione, freshness, privacy, last-good, replay e rollback; nessun runner pubblico con accesso generalizzato a repository private. Il renderer corrente resta operativo fino al cutover accettato. Mantenere gli otto aggregati approvati. Nessuna assunzione di equivalenza tra file identici e comportamento completo.

## Pubblicazione documentale separata dal cutover
Il nuovo DES può essere pubblicato come sistema documentale dopo il proprio GO, senza attendere la sostituzione del Garden o il trasferimento dei motori. Prima dell'attivazione delle nuove acquisizioni definire ID/cutoff e perimetro di attribuzione; nessuna nuova attività sintetica. Il vecchio DES resta operativo per le funzioni non migrate, senza cambio di visibilità. La repository storica è stata rinominata e mantiene la propria identità; il nuovo Digital EcoSystem usa il nome pubblico storico con un ID distinto. Verificare ID e riferimenti operativi prima di riprendere automazioni: un URL riutilizzato non è una prova d’identità. I checkpoint DataBrag e DiGEST sono intake indipendenti; la verifica di visibilità e il cutover rimangono separati.
