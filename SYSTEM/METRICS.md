# Osservazione, attribuzione e rappresentazione

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Three separate responsibilities: DataBrag keeps facts and provenance, the DES defines policy and the catalog of sources, DiGEST interprets the data artistically. No quality value or hours of work is derived from the number of interactions.
>
> The eight approved aggregates are Releases, Commits (human on main, bots excluded), Merges (PR merged in the DES), Builds, Revisions, Test Sessions, Projects and Activities. The semantics is the current one and is not extended silently.
>
> The new public DES must contribute with new, verifiable and eligible activities; DESp is excluded from future ordinary collection, not from historical memory. Distinct repository IDs, explicit cutoff, event deduplication and projections are needed. Extending MERGES or other sources requires a contract and a gate.
>
> External contributions can produce a collaboration signal without personal credit; ambiguous cases go to review. PARTIAL and UNKNOWN are not published as zero. Only authorized outputs are published, not ledger, raw or confidential proofs.
<!-- plain:end -->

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

Dal 18 dicembre 2026 il Garden usa cinque indicatori dello snapshot /0.1 e tre misure del patrimonio corrente. DataBrag conserva lo snapshot originale e il censimento nello stesso commit di storage. DiGEST controlla entrambe le impronte nella [ricevuta di rendering](https://github.com/BeerBelgio/DiGEST/blob/0abe75131799b85d0a2095bfafd1c13c201d8f1c/processed.json). La proiezione di qualifica `databrag-patrimony-projection/1` resta priva di autorità di pubblicazione.

| Posizione storica | Indicatore LIVE | Criterio |
|---|---|---|
| Builds | SOURCE FILES | File sorgenti distinti per SHA-256 del contenuto |
| Revisions | LOC | Righe di codice rilevate da CLOC 2.12 dopo la deduplica dei file |
| Test Sessions | DOCS | Documenti distinti per SHA-256 del contenuto |

Il censimento verifica due volte nove repository su main per ID immutabile. DESp partecipa solo come inventario aggregato, custody resta esclusa. Le ripetizioni interne a un file contano. Le tre misure FULL possono diminuire. Un’acquisizione incompleta conserva l’ultimo trio valido. I valori storici 201/27/33 restano nella /0.1 senza conversione o credito. Restano invariati RELEASES, COMMITS e MERGES in BASELINE_DELTA, PROJECTS e ACTIVITIES in FULL.

## Garden Editorial Alignment — LIVE

Il [censimento del 18 dicembre 2026 alle 19:15:31 UTC](https://github.com/BeerBelgio/DataBrag/tree/77c018f16d97f2739e41c771cc6baf080d963b72) ha alimentato il [pannello](https://github.com/BeerBelgio/beerbelgio/blob/595fa0cfc5c69ce00ede24b01a2092cffdd5bb14/assets/development-garden.svg) e la [tabella pubblica](https://github.com/BeerBelgio/beerbelgio/blob/595fa0cfc5c69ce00ede24b01a2092cffdd5bb14/ABOUT-GARDEN.md). I conteggi descrivono quella singola osservazione.

| Misura | Pannello | Valore esatto | Prima della deduplica |
|---|---:|---:|---:|
| SOURCE FILES | 641 | 641 | 758 |
| LOC | 98.8K | 98.805 | 109.096 |
| DOCS | 360 | 360 | 409 |

Lo [snapshot pubblico](https://github.com/BeerBelgio/DataBrag/blob/bc0c9016eacf51845d42264900f0951c09417633/snapshots/current.json) è rimasto invariato durante il rebind. Riporta 26 release, 1.411 commit, 136 merge, 10 progetti e 8 attività.

- [DataBrag #41](https://github.com/BeerBelgio/DataBrag/pull/41) aggiunge una sola esclusione alla classificazione esistente. Riguarda esattamente `ABOUT-GARDEN.md` alla radice del profilo con ID 1432354652. File omonimi altrove e varianti di maiuscole conservano la classificazione ordinaria. Una modifica del report può cambiare l’impronta delle sorgenti senza variare i conteggi. La coppia precedente di policy e provider resta leggibile nello storico.
- [DiGEST #33](https://github.com/BeerBelgio/DiGEST/pull/33) introduce `loc-k/1`. Da 1.000 LOC in su il pannello tronca alle centinaia e mostra un decimale in migliaia (98.805 → `98.8K`). Al primo passaggio rivaluta anche un censimento identico. Il confronto visivo successivo resta indipendente dal confronto dei valori esatti.
- [Profile #3](https://github.com/BeerBelgio/beerbelgio/pull/3) delimita la tabella con `<!-- garden:begin -->` e `<!-- garden:end -->`. Il publisher ricostruisce gli otto valori esatti e i tre totali lordi dallo snapshot e dal censimento verificati. Preserva ogni byte esterno, blocca delimitatori ambigui e promuove le sole differenze in un unico commit sul genitore atteso. Verifica entrambi i file. A parità di tabella e SVG non scrive. Il profilo rimane fuori dalle fonti di credito.

### Attivazione e ripristino

Il [ciclo DataBrag](https://github.com/BeerBelgio/DataBrag/actions/runs/50369233236) ha salvato il censimento dopo il riallineamento dei 17 valori di configurazione. COMMITS e milestone sono passati alla generazione tecnica 11 senza variazioni di credito. [DiGEST](https://github.com/BeerBelgio/DiGEST/actions/runs/50369895927) ha pubblicato entrambi i file nello [stesso commit](https://github.com/BeerBelgio/beerbelgio/commit/595fa0cfc5c69ce00ede24b01a2092cffdd5bb14). L’owner ha confermato il ripristino dei due relay dopo la verifica della pubblicazione.

Un’interruzione nella lettura dei log richiede di riconciliare il run originale prima di procedere. Per il rollback del profilo gestito, verificare gli SHA dei commit e le impronte di entrambi i file correnti e precedenti. Il ripristino autorizzato crea un nuovo commit e preserva il testo esterno alla tabella. Se quel testo è cambiato, riconciliare le modifiche prima di procedere. Il rollback della coppia è stato provato in Git isolato.
