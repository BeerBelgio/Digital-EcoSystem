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
