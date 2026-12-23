# AG-04a — Continuità storica e cutoff candidato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Contract proposal for historical continuity (AG-04a), not an activation. It distinguishes two boundaries, not a single date: the DESp history of recovery #119, frozen and not to be reopened, and the new public DES (repository ID 1478953693), whose normative boundary is the activation merge #7 of 01/12/2026 11:04:15 UTC, with verified signature and post-merge CI SUCCESS.
>
> The identities of the sources are to be reconciled per event (public DES, INDEX, B4~M4L, HUB, DataBrag, DiGEST), without rewriting original keys or hashes. The graph of merge #7 contains 14 commits: the two initial ones have the same bootstrap tree, so they are not two units of creative work. PR #1–#5 and #7 and release 0.3.0 are pre-activation facts to be kept in a separate review, without retroactive manifests.
>
> Proposed method: private comparison index by (event type, source identity, native ID), comparison by sets and not by dates, separation between acquired facts, eligibility and authorized projection. An event detected late may precede the checkpoint and must be kept with its time.
>
> Subsequent gates: AG-03b (first automatic receipt), AG-04b (comparison per event, mapping, overlap, late arrival, conflicts), AG-04c (importable baseline, idempotent adoption, last-good and rollback). The subsequent outcome records AG-04 accepted in private for the first adoption only: no new whitelist, adoption or publication.
<!-- plain:end -->

**Stato:** proposta di contratto e ricognizione read-only, non attivazione di acquisizione o adozione. Baseline osservata il 01/12/2026. La [Policy 1.0](../SYSTEM/ATTRIBUTION/POLICY.md) è attiva per la verifica delle PR; il credito produttivo resta sospeso. I confini qui proposti richiedono accettazione e prova di equivalenza prima del cutover.

## Due confini, non una data globale

- Storico: checkpoint DESp del recovery #119, riconciliato e congelato per decisione owner. Il pin privato del commit, le identità logiche storiche e i riferimenti dei blob delle evidenze sono conservati separatamente. Non riaprire, riscrivere, riclassificare o acquisire ordinariamente DESp. Il checkpoint contiene eventi di più sorgenti; la data di acquisizione non è il cutoff degli eventi.
- Nuovo DES: repository ID `1478953693`, merge di attivazione [#7](https://github.com/BeerBelgio/Digital-EcoSystem/pull/7), `96829eb679768ca219ec3be127faf20d59a4d153`, 01/12/2026 11:04:15 UTC. Base `af283f91e5cc79d65a5a9d6be72deaf636bc1309`, head `97c6d886b96131a426c14ae053a643d93af0c84e`, policy blob `0133bde15f7d3d14e897dbc66e87f52ec220da80`. Identità owner, due genitori, firma verificata e CI post-merge [SUCCESS](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/46632851031). Questo è il confine normativo, non un'autorizzazione all'acquisizione o al credito.

## Identità delle sorgenti e sovrapposizioni

| Sorgente | ID GitHub | Trattamento candidato |
|---|---:|---|
| DES pubblico | 1478953693 | Nuovi eventi dopo il confine, previa verifica e approvazione |
| INDEX HTML | 1383674086 | Sorgente storica condivisa; riconciliare per identità evento |
| B4~M4L | 1427040556 | Sorgente storica condivisa; riconciliare per identità evento |
| HUB | 1366402920 | Sorgente storica condivisa; riconciliare per identità evento |
| DataBrag | 1471968926 | Identità osservata, nessuna aggiunta alla whitelist |
| DiGEST | 1472046653 | Identità osservata, nessuna aggiunta alla whitelist |

Il DESp ha un ID diverso da quello del nuovo DES. Lo slug logico storico `github:Digital-EcoSystem` resta quello delle prove già acquisite: non risolverlo attraverso il nuovo URL pubblico. Mappare l'identità storica al suo ID numerico solo nella riconciliazione autorizzata, senza riscrivere chiavi o hash originali. Verificare ID e locator sulle API; ambiguità, redirect non approvato o identità mancante bloccano l'adozione. L'elenco non è una nuova whitelist produttiva.

## Bootstrap e prima attività effettiva

Il grafo raggiungibile dal merge #7 contiene 14 commit (due di inizializzazione, sei commit candidati e sei merge). I due commit iniziali `77c0e07b341fe97ceb3aa99b49e2a679386b6c3c` e `3bda2bb8189afa16f28c29019185644047a32e73` hanno lo stesso tree documentale di bootstrap: non sono due nuove unità di lavoro creativo. Conservare il fatto Git senza duplicare lo storico trasferito. Le PR #1–#5 e #7, e la release [0.3.0](https://github.com/BeerBelgio/Digital-EcoSystem/releases/tag/0.3.0) (ID release 464418522), sono fatti pre-attivazione o di attivazione: conservare in review separata per eventuale decisione esplicita, senza manifest retroattivi e senza promuovere o scartare in blocco lavoro realmente nuovo.

La [Draft #6](https://github.com/BeerBelgio/Digital-EcoSystem/pull/6), head `2c6c70b1e64c984c4f4042e2ac7515189d78bd91`, chiusa senza merge, e la sua storia di fixture sono prove sintetiche, non credito. I run AG-02 sono evidenze di test, non build, release o merge produttivi. La PR di questo contratto è la prima candidata ordinaria sotto Policy 1.0; la sua eleggibilità resta da verificare dopo merge, non è dichiarata da questo documento.

## Riconciliazione proposta

1. Conservare originale privato, ledger append-only, copertura, timestamp, classificazioni, review e lineage. Il checkpoint non è un aggregato da sommare a ogni nuovo FULL.
2. Costruire un indice di confronto privato: tipo evento + identità stabile della sorgente + ID nativo. Commit: SHA; PR: numero nella repository ID; release/deploy: ID nativo verificato, con prove di pubblicazione/successo. Per eventi locali mantenere namespace, ID e impronta delle prove originali. Il mapping fra rappresentazioni DataBrag e legacy deve essere dimostrato per ciascun tipo; niente equivalenza presunta per conteggio o nome.
3. Confrontare gli insiemi, non soltanto le date: record identico già coperto = no-op; evento nuovo verificato = candidato; stesso identificativo con dati incompatibili = review/BLOCKED. Un evento rilevato tardi può precedere il checkpoint: conservarlo con il suo tempo e verificare copertura e policy, senza attribuzione automatica per semplice data. Non unire fonti o contatori eterogenei.
4. Separare fatti acquisiti, eleggibilità secondo DES e proiezione autorizzata. La prova pre-merge valida deve essere successiva all'attivazione e conclusa strettamente prima del merge owner firmato; verificare i genitori, i digest e l'evidenza server secondo Policy 1.0. Evidenza assente o ambigua => review; niente ricostruzioni retroattive.
5. PROJECTS e ACTIVITIES sono stati strutturali del diario corrente, non incrementi da sommare al passato. Mantenere semantica degli [otto aggregati](../SYSTEM/METRICS.md); MERGES non si estende alle altre repository. Un input incompleto non è zero. Verificare parità della proiezione storica, successione degli stati e rollback prima della pubblicazione.

## Gate successivi

- AG-03b: prima ricevuta automatica reale, CI documentale e merge owner; conservare evidenze prima della retention.
- AG-04b: confronto privato per evento, mapping dei tipi realmente supportati da DataBrag, prova di sovrapposizione FULL/DELTA, fixture con rinomina/slug riutilizzato, bootstrap, late arrival, replay, conflitto e prova mancante. Verificare separatamente archivio, copertura, review e proiezione; nessun writer fino al GO dedicato.
- AG-04c: accettazione del registro sorgenti e della baseline importabile, adozione idempotente, verifica last-good e rollback. Shadow e pubblicazione DiGEST restano gate distinti. Non trasferire dati grezzi, ledger o evidenze private su main pubblico.

Questo documento non autorizza nuove acquisizioni, cambi di whitelist, scritture nel ledger o DataBrag, né una nuova release. La baseline storica rimane immutata.

## Esito successivo — AG-04 accettato in privato

AG-03b completato con #8, gate automatico verificato e merge owner firmato successivo alla prova. AG-04b/c/d hanno verificato mapping e riconciliazione offline, no-op dei commit condivisi, review delle equivalenze prive di prova, separazione tecnica/Owner-only e rollback. L’owner ha autorizzato soltanto la decisione relativa al merge #8 in un checkpoint privato separato; evidenze, decisione, ledger e proiezione restano privati. Il checkpoint storico non è stato riscritto. Non riaprire AG-04 per il confronto B06-C0: riusarne il risultato nel contratto dell’adapter. Nessuna ulteriore adozione, ingresso DiGEST, pubblicazione o whitelist autorizzati. Le condizioni dei paragrafi precedenti descrivono il contratto candidato storico.
