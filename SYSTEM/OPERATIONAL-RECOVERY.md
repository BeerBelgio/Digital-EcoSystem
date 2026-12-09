# Operational Recovery — contratto candidato

## Autorità e perimetro

DES stabilisce catalogo, eleggibilità, attribuzione e adozione. DataBrag osserva, verifica, conserva e proietta. DiGEST riceve esclusivamente lo snapshot qualificato e aggiorna la rappresentazione quando cambia l'input artistico. La [Policy 1.0](ATTRIBUTION/POLICY.md) e le [definizioni degli otto aggregati](METRICS.md) restano valide. I quattro ID del perimetro FC08 sono DES 1478953693, INDEX 1383674086, B4~M4L 1427040556 e HUB 1366402920. I locator attesi e l'ancora di scope devono figurare nell'autorità di esercizio. DESp 1420481523 resta congelato. DataBrag, DiGEST e il profilo non diventano fonti di credito per effetto di questa integrazione.

## Confine di migrazione

I valori acquisiti una tantum dal seed FC08 restano RELEASES 19, COMMITS 1370, MERGES 119, BUILDS 201, REVISIONS 27 e TEST SESSIONS 33. PROJECTS e ACTIVITIES sono FULL per il catalogo corrente. Il seed è lo snapshot pubblicato al commit DataBrag 9f47a9f9501ab21c8c95ffa9a47f66f31158ca64. #8 è già rappresentata nella baseline. Conservare checkpoint e originali DESp e AG-04 nelle rispettive sedi.

Per ogni sorgente e tipo, il record di passaggio deve riportare ID stabile, ancora verificabile, inventario disponibile delle identità già rappresentate o ambito escluso, gap documentati e prova del nuovo perimetro disgiunto. Un timestamp non prova disgiunzione. Il nuovo dominio ammesso è definito con il grafo Git ancorato o con un inventario di frontiera e prove d'origine per il tipo. Incrementi di storia non dimostrabili restano esclusi o in review, senza inventarli per sottrazione. L'eccezione vale solo per la migrazione. Un'integrazione successiva richiede la prova di non sovrapposizione con la baseline e tutte le adozioni. Il contratto non dichiara già qualificati i confini reali.

| Tipo | Identità e prova |
|---|---|
| Commit | ID repo e SHA, raggiungibilità dal main ancorato, identità secondo policy, bootstrap e bot esclusi |
| Release | ID repo e ID release, pubblicazione stabile, crosswalk per tag storico |
| Merge | Solo DES, numero e ID PR legati a base/head/merge e prova exact-head precedente al merge owner verificato |
| Build | Pages SUCCESS e gruppo per repo/head; consegna locale distinta, VERIFIED e deduplicata rispetto al deploy |
| Revisione e sessione | Namespace progetto e identità stabile con prova pubblicabile, tipo, artefatto e ambiente ove pertinente |

## Fatto, decisione e proiezione

La notifica è un indirizzo per reperire il fatto. La decisione fa riferimento al digest del fatto, all'identità stabile, alla regola DES e alla prova verificata separatamente. La ricevuta del gate pre-merge non concede credito. MERGES conserva la semantica vigente. Casi cross-repo non coperti, provenienza incerta, eventi privi di prova o drift sono in review. Non usare dati personali, log privati o originali riservati nello storage pubblico. Verificare che un record locale pubblicabile rappresenti esattamente il risultato, senza esporre la prova sottostante riservata.

BASELINE_DELTA somma alla baseline solo gruppi distinti qualificati. Zero richiede copertura positiva del nuovo perimetro; BASELINE_ONLY conserva FROZEN quando il gate non è superato. UNKNOWN non vale zero. Replay identico è NOOP; prove in conflitto bloccano l'adozione automatica. PROJECTS e ACTIVITIES si ricavano dai diari usando [il parser canonico](../scripts/build_dashboard.py) sul commit DES qualificato, con ID univoci e senza accumulare i totali precedenti.

## Delega preventiva

Il GO standing deve legare policy, ID repository, installazioni App e workflow/revisioni autorizzate, ref consentiti, scope, limiti di raccolta, writer e percorso di arresto. Una transazione valida i propri pin e scrive con CAS e readback; esiti incerti vengono riconciliati prima di proseguire. Nessun uso del grant FC08 di seed. Separare acquisizione, pubblicazione snapshot e promozione SVG e rendere esplicita la modalità sospesa. I runner conservano lo stato operativo in DataBrag, separato da main e snapshot-output. Lo storage pubblico ammette solo l'inventario dichiarato di dati pubblicabili. Le credenziali appartengono a ruoli distinti, con protezioni della destinazione verificate. Rollback mediante nuova transazione autorizzata, preservando la storia e i last-good.

Questa candidata è per review. Confini reali, App, secret, release e automazione produttiva richiedono i rispettivi gate.

## Storage pubblico della configurazione BeerBelgio

La revisione normativa candidata 0.4.2 autorizza espressamente la conservazione dello stato operativo pubblicabile nel ref dedicato `refs/heads/storage` di BeerBelgio/DataBrag, dopo accettazione owner e GO di attivazione. Il branch applicativo e `snapshot-output` hanno funzioni distinte. Lo stato pubblico ammette identità native, impronte di fatti minimizzati, ancore e copertura verificabili, esiti o riferimenti pubblicabili delle decisioni, aggregati e ricevute di consegna. L'allowlist applicativa precede la scrittura del primo oggetto Git, perché anche la storia del ref è pubblica. Record indispensabili privi di una rappresentazione pubblicabile vanno in review.

Archivio privato originale, ledger DESp, prove riservate, log raw, contenuti personali non necessari, token e chiavi restano fuori dal ref e dagli artifact di CI. La deroga di migrazione non autorizza il trasferimento di originali. Il primo ciclo reale shadow richiede authority e pin approvati, storage inizializzato sul confine verificato, Apps configurate, prova delle restrizioni e pubblicazione verso il profilo disabilitata. Policy 1.0, registry e semantica degli aggregati restano invariati.

Il raccordo DES candidato trasmette solo ID repository, tipo e riferimento nativo. Il segnale dalla PR integrata non concede credito. Il workflow resta inattivo senza la variabile `RECOVERY_SOURCE_ENABLED=yes` e la configurazione App autorizzata. Il ramo del candidato non è una sorgente di notifiche.
