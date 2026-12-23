# Cross-repo attribution

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Study on the attribution of events across different repositories, without automatic attribution and without extending the MERGES metric: registry by repository ID and keys repo+PR+event, common engine but specific evidence.
>
> Historical results: C2a 42/42 INDEX events identified (33 branch commits, 4 signed owner merges, 4 successful deploys, 1 release); C2b 17/17 expected cases with a reproduced time gap; C2c 22/22 on fixtures, with B2 (receipt on private issue) still to be examined; C2d 20/20 synthetic, real proof to be authorized. The Git signature alone does not prove temporal precedence.
>
> Types of proof required: A (commitment in the final commit), B1 (run/job anchored to an immutable commit, exact head and time before the merge), B2 (receipt on an authorized private issue, server time, binding repo/PR/head, nonce, lineage and owner merge). None is yet adopted for all repos; B2 is not an independent cryptographic attestation.
>
> Candidate gate of the new DES: separate declaration, pre-merge validation and post-merge adoption; the verifier comes from a trusted base and reads the candidate as data, without executing it. Policy 2.3 of the historical DES is not automatically active on the new ID: a new normative decision is needed. AG-01 local, AG-02 closed (Draft #6 without merge, one SUCCESS run and one expected FAILURE), AG-03a activated with #7, AG-03b/04 with #8: the production contract is not yet qualified.
<!-- plain:end -->

C0/C2a: 42/42 eventi INDEX identificati nel perimetro storico, nessuna attribuzione automatica. Registry per ID repository e chiavi repo+PR+event; engine comune, evidenza specifica; nessuna estensione automatica della metrica MERGES. C2b: 17/17 casi attesi, gap temporale riprodotto; firma Git non prova da sola precedenza temporale. C2c: 22/22 casi attesi su fixture; B2 (ricevuta su issue privata) direzione da approfondire, A commitment fallback e B1 run/job solo se riusabile. Exact head, lineage, identità attore, autorizzazione, tempo server, no replay; edit/delete, ambiguità e stesso secondo → review. C2d: 20/20 sintetici, prova reale da autorizzare. Non fabbricare mandati retroattivi.

PR esterna reale INDEX #16: preservare provenienza, commit e merge distinti; contributo esterno non è credito personale. Striature nel nucleo pertinente solo da prova verificata, senza promessa di identità complessiva del Garden in presenza di altre attività. Policy 2.3 corrente invariata; il motore generico DataBrag non decide l'attribuzione.

## Requisiti delle prove cross-repo

A: commitment nel commit finale, traccia pubblica permanente; B1: run/job ancorato a commit journal immutabile, exact head/job/attempt/tempo completamento anteriore a merge, retention e rerun verificati; B2: receipt su issue privata, scrittura esplicitamente autorizzata, issue ID fissato e attore autorizzato, tempo server trusted, created_at = updated_at strettamente prima del merge, binding repo ID/PR/exact head, policy, nonce/digest, lineage e merge owner. Nessuna di queste prove è ancora adottata per tutte le repo. B2 non è immutabile né attestazione crittografica indipendente; modifiche dopo adozione → drift/review, non riscrivere ledger. C2d live solo con GO delimitato, prove create/edit/delete, stesso secondo, wrong repo/head/actor, permessi, paginazione e verifica costo/assenza nuovi run. Deploy richiede parent eligible e Pages SUCCESS; tag osservato non prova release published. Conservare provenienza esterna senza gonfiare credito personale.

## Gate candidato del nuovo DES
Separare dichiarazione, validazione pre-merge e adozione post-merge. Una dichiarazione pubblica minimale contiene schema, ID repository e numero PR reali, ruolo/esecutori/collaborazione canonici e identificatore opaco non sensibile. Non contiene istruzioni, prove private o lo SHA del commit che la contiene (autoreferenzialità). Il controllo esterno vincola il digest dei byte della dichiarazione e l'esatto head, più base, versione del verificatore e policy approvata. Il verificatore proviene da base fidata, non dal codice modificabile dalla PR; leggere il candidato come dati, senza eseguirlo con privilegi. Un controllo documentale positivo non dimostra attribuzione.

Draft iniziale interna priva di numero/manifest: solo intake, mai SUCCESS definitivo; errori di dichiarazione non beneficiano dell'eccezione. Fork, collaborazioni esterne/miste, coautori non chiariti e identità incerte: review, nessun credito automatico. Dichiarazione completa: eseguire il gate sullo SHA esatto; head/base/policy/verificatore cambiati invalidano la ricevuta. Merge owner verificato a due genitori, secondo genitore uguale all'head convalidato; squash/rebase fuori dal percorso automatico. Evidenze ottenute da API/Git autorizzati e riconciliate con gli eventi DataBrag; il gate pre-merge non scrive credito. Replay identico no-op, conflitto o drift blocca append, storico e last-good intatti. Non inferire authorship fisica da una firma o una dichiarazione. Nessuna estensione automatica cross-repo, release o deploy.

La Policy 2.3 attiva nel DES storico non viene automaticamente attivata sul nuovo ID. Servono nuova decisione normativa/versione, pin del verificatore e prova di attivazione, senza riutilizzare il marker storico come se appartenesse alla nuova repo. Nessuna credenziale DESp in CI pubblica. Il contratto è proposta, non workflow operativo; nessuna modifica al ledger, alla whitelist o a DataBrag.

## Dettaglio delle evidenze storiche e vincolo di attivazione
C2a: 42 eventi nel perimetro INDEX (33 branch commits, 4 merge owner firmati, 4 deploy riusciti, 1 release); zero extra/missing e zero attribuzioni automatiche. C2b: 9 casi A, 7 B funzionali e un gap temporale riprodotto; Git/GPG locali, nessun gate live. C2c: 21 casi funzionali (1 valid, 20 rejection) e un controllo dell'ipotesi server trusted. La ricognizione read-only trovava nove commenti con timestamp uguale: non prova la semantica edit/delete o la precedenza stretta; assenza trigger issues/issue_comment nei 13 workflow era una previsione statica di nessuna nuova Action, non misura di consumo. B2 rimane alternativa studiata, non receipt produttiva. C3 storica separata, niente prove retroattive inventate. Il nuovo gate candidato non sostituisce queste conclusioni né richiede il cutover dei motori per la pubblicazione documentale.

## AG-01 — candidata locale

[Contratto e verificatore candidato](../SYSTEM/ATTRIBUTION/README.md): schema minimale, ID numerico, manifest numerato, diff Git e SHA-256, nessuna prova fidata o attivazione. AG-02 hosted, AG-03 normativa e AG-04 cutoff/adozione restano separati.

## AG-02 — collaudo reale chiuso

[Draft #6](https://github.com/BeerBelgio/Digital-EcoSystem/pull/6) chiusa senza merge. [Run positivo](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/46629560657) SUCCESS (11 s), [run negativo](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/46629658202) FAILURE attesa (10 s), entrambi owner / main / attempt 1; input reali e tre digest della receipt verificati indipendentemente. Nessun credito e nessuna prova di precedenza rispetto a merge. La durata è del run, non billing. AG-03 riusa il workflow; perimetro e limiti nella [Policy 1.0](../SYSTEM/ATTRIBUTION/POLICY.md).

## AG-03a — attivazione verificata

[#7](https://github.com/BeerBelgio/Digital-EcoSystem/pull/7) integrata con merge owner firmato a due genitori e tre CI documentali SUCCESS. Policy 1.0 attiva dal merge verificato; AG-03b ancora da dimostrare. Il [cutoff candidato AG-04a](CONTINUITY-CUTOFF.md) distingue identità, bootstrap, eventi condivisi e adozione separata.

## AG-03b e AG-04 — esiti

[#8](https://github.com/BeerBelgio/Digital-EcoSystem/pull/8), [gate automatico](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/46635417977) e CI documentale SUCCESS; identità, digest, firma e precedenza temporale verificati. AG-04 chiuso per la sola prima adozione privata. Nessuna attribuzione cross-repo automatica. Recuperare il segnale qualitativo delle collaborazioni esterne già previsto dal Garden storico: [INDEX #16](https://github.com/BeerBelgio/index-html/pull/16) è un contributo esterno integrato e raggiungibile dal main; l’integrazione personale va valutata separatamente. DES interpreta il fatto, DiGEST applica il segnale; non trasferire account o prove private nello SVG. Contratto produttivo e nuovi eventi ancora da qualificare.
