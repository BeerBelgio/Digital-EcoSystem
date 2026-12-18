# Osservazione, attribuzione e rappresentazione

DataBrag conserva fatti e provenienza; DES definisce policy e catalogo delle sorgenti; DiGEST interpreta artisticamente i dati. Le tre responsabilità restano separate. Nessun valore di qualità o ore di lavoro ricavato dal numero di interazioni.

## Otto aggregati già approvati (semantica attuale, non estesa)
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

## Continuità prospettica e ciclo hosted (candidata)

Il [contratto Operational Recovery](OPERATIONAL-RECOVERY.md) propone il ripristino degli otto aggregati e il confine una tantum della migrazione DESp. Diventa applicabile dopo l'accettazione owner. L'attivazione produttiva richiede un GO separato.


## MC02 Patrimony — candidata coordinata, non attiva

La tabella precedente rimane il contratto della produzione /0.1 fino al GO owner.
La proiezione versionata `databrag-patrimony-projection/1` conserva i byte della /0.1
e sostituisce esclusivamente tre posizioni di rappresentazione:

| Posizione precedente | Nuovo aggregato | Semantica |
|---|---|---|
| Builds | SOURCE FILES | File sorgenti distinti per SHA-256 del contenuto |
| Revisions | LOC | Righe di codice CLOC 2.12, deduplicate per contenuto |
| Test Sessions | DOCS | Documenti distinti per SHA-256 del contenuto |

Sono gauge FULL (baseline e delta nulli), anche decrescenti; non crediti,
non conteggi di attività, né ore. I precedenti 201/27/33 restano storici,
non si convertono. RELEASES, COMMITS, MERGES, PROJECTS, ACTIVITIES invariati,
come le autorizzazioni e il patrimonio probatorio MC01.

Il censimento della superficie GitHub è distinto dall'attribuzione storica:
nove repository main per ID immutabile, incluso DESp solo come inventario;
custody esclusa permanentemente. Nessuna fonte locale o dipendenza da Mac.
Il provider R3 ha qualificato la doppia acquisizione nel [run 50263355172](https://github.com/BeerBelgio/DataBrag/actions/runs/50263355172).
Risultato osservato non-live: 623 SOURCE FILES (740 grezzi), 97.109 LOC
(107.400 grezze), 361 DOCS (410 grezzi). Non è un baseline né un sigillo.
Nel futuro ABOUT-GARDEN.md dovranno comparire i totali grezzi e deduplicati
del medesimo vettore, senza dettagli riservati. Il report generato è escluso
dal censimento. Nessun dato di DESp per repository, percorso o commit pubblicato.

Cutover HOLD: qualificazione dual-reader e renderer, CAS, last-good, rebind
esplicito dei pin e GO owner. No merge autonomo. La /0.1 e i tre valori
congelati restano disponibili per rollback; nessun nuovo credito.
