# Osservazione, attribuzione e rappresentazione

DataBrag conserva fatti e provenienza; DES definisce policy e catalogo delle sorgenti; DiGEST interpreta artisticamente i dati. Le tre responsabilità restano separate. Nessun valore di qualità o ore di lavoro ricavato dal numero di interazioni.

## Snapshot storico /0.1 e continuità MC01
| Etichetta | Chiave | Significato |
|---|---|---|
| Releases | github.releases | Release nelle sorgenti autorizzate |
| Commits | github.human_commits | Commit umani su main, bot esclusi, attribuzione secondo policy |
| Merges | des.merged_prs | PR integrate nel DES nel perimetro attualmente approvato |
| Builds | builds.total_visualized | Deploy Pages riusciti distinti e build locali verificate deduplicate |
| Revisions | collab.local_patch_revisions | Revisioni locali VERIFIED |
| Test Sessions | collab.test_sessions | Sessioni VERIFIED |
| Projects | des.projects | Progetti censiti, non semplici idee |
| Activities | des.activities | ID aperti dalla stessa fonte della Control Room, incluse pause |

Il nuovo DES pubblico dovrà contribuire con attività effettivamente nuove, verificabili ed eleggibili. DESp escluso dalla raccolta ordinaria futura, non dalla memoria storica già acquisita. Identità repository ID distinte, cutoff esplicito, deduplica eventi e proiezioni; bootstrap e copia di contenuti non duplicano la storia. L'estensione di MERGES e delle altre fonti richiede contratto e gate, non modifica tacita della whitelist. Contributi esterni possono produrre segnale di collaborazione senza credito personale; ambigui in review. PARTIAL/UNKNOWN non pubblicati come zero. Pubblicare solo output autorizzati, non ledger, raw o prove riservate.

## MC02 Patrimony — Garden 8/8 LIVE

Dal 18 dicembre 2026 il Garden usa cinque indicatori dello snapshot /0.1 e tre misure del patrimonio corrente. DataBrag conserva lo snapshot originale e il censimento nello stesso commit di storage. DiGEST controlla entrambe le impronte nella [ricevuta di rendering](https://github.com/BeerBelgio/DiGEST/blob/d6b609fe2d17a26ca597d4177115f00549d6a6fa/processed.json). La proiezione di qualifica `databrag-patrimony-projection/1` resta priva di autorità di pubblicazione.

| Posizione storica | Indicatore LIVE | Criterio |
|---|---|---|
| Builds | SOURCE FILES | File sorgenti distinti per SHA-256 del contenuto |
| Revisions | LOC | Righe di codice rilevate da CLOC 2.12 dopo la deduplica dei file |
| Test Sessions | DOCS | Documenti distinti per SHA-256 del contenuto |

Il censimento verifica due volte nove repository su main per ID immutabile. DESp partecipa solo come inventario aggregato, custody resta esclusa. Le ripetizioni interne a un file contano. Le tre misure FULL possono diminuire. Un’acquisizione incompleta conserva l’ultimo trio valido. I valori storici 201/27/33 restano nella /0.1 senza conversione o credito. Restano invariati RELEASES, COMMITS e MERGES in BASELINE_DELTA, PROJECTS e ACTIVITIES in FULL.

Al [checkpoint del 18 dicembre](https://github.com/BeerBelgio/DataBrag/tree/21e4b4d003658150279dd99998965a703c271681) il Garden mostra 26 release, 1.411 commit, 136 merge, 639 sorgenti, 98.556 LOC, 361 documenti, 10 progetti e 8 attività. Prima della deduplica si contano 756 sorgenti, 108.847 LOC e 410 documenti. Le cifre descrivono quella singola osservazione.

## Garden Editorial Alignment — proposta separata dal cutover

- [DataBrag #41](https://github.com/BeerBelgio/DataBrag/pull/41) aggiunge una sola esclusione alla classificazione esistente. Riguarda esattamente `ABOUT-GARDEN.md` alla radice del profilo con ID 1432354652. File omonimi altrove e varianti di maiuscole conservano la classificazione ordinaria. Una modifica del report può cambiare l’impronta delle sorgenti senza variare i conteggi. La coppia precedente di policy e provider resta leggibile nello storico.
- [DiGEST #33](https://github.com/BeerBelgio/DiGEST/pull/33) introduce `loc-k/1`. Da 1.000 LOC in su il pannello tronca alle centinaia e mostra un decimale in migliaia (98.556 → `98.5K`). Al primo passaggio rivaluta anche un censimento identico. Il confronto visivo successivo resta indipendente dal confronto dei valori esatti.
- [Profile #3](https://github.com/BeerBelgio/beerbelgio/pull/3) delimita la tabella con `<!-- garden:begin -->` e `<!-- garden:end -->`. Il publisher ricostruisce gli otto valori esatti e i tre totali lordi dallo snapshot e dal censimento verificati. Preserva ogni byte esterno, blocca delimitatori ambigui e promuove le sole differenze in un unico commit sul genitore atteso. Verifica entrambi i file. A parità di tabella e SVG non scrive. Il profilo rimane fuori dalle fonti di credito.

### Sequenza proposta per il rebind

1. Verificare nuovamente basi, head, prove e tabella del profilo sulla ricevuta corrente. Salvare stato, configurazione e coppia pubblica. Prima dei merge tecnici ottenere il GO owner, sospendere i relay DES e DiGEST interessati, attendere la fine dei run e verificare assenza di intenti pendenti. Nessuna release durante la finestra.
2. Integrare con merge owner Profile #3, DataBrag #41 e DiGEST #33. Controllare i due genitori e gli alberi risultanti. Conservare il profilo dopo #3 come punto di ripristino con entrambi i marcatori.
3. Preparare un unico piano sui veri SHA di merge. Confrontare prima della scrittura i due controlli MC01 e relativi digest, gli otto riferimenti al provider, i tre riferimenti di recovery e i due binding Patrimony. Incrementare solo le generazioni tecniche e preservare le autorità, il journal e le identità adottate. Il workflow Intake conserva la stessa impronta. Verificare ogni valore riletto e la coppia `active:<DataBrag>:<DiGEST>`.
4. Solo con GO produttivo, avviare un Intake owner e verificare censimento completo con la nuova policy, snapshot pubblico, ricevuta DiGEST, tabella e SVG sullo stesso profilo. Riconciliare eventuali delta reali separatamente. Una nuova osservazione del profilo può cambiare le prove, ma a conteggi uguali deve lasciare entrambi i file invariati. Ripristinare e rileggere i relay per ultimi. Integrare il diario DES con relay attivo e ricevuta AG-03 valida per consentire il ciclo ordinario.
5. Se una verifica fallisce, fermare la promozione e riconciliare gli head. Prima dell’adozione durevole ripristinare solo le configurazioni ancora corrispondenti al piano. Dopo l’adozione usare un successore compatibile con il nuovo checkpoint. Per il profilo gestito, il rollback owner crea un commit in avanti con SHA dei commit e digest di entrambi i file correnti e precedenti. Una modifica del testo esterno richiede riconciliazione. Nessun reset della storia o replay cieco.
