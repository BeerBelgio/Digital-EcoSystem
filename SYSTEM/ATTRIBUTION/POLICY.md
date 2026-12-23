# DES Attribution Policy 1.0

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> This is the DES Attribution Policy 1.0 (governance version 0.4.0), valid only for the new public DES, repository ID 1478953693. It takes effect after owner acceptance and verification of the activation merge with two parents and a verified GitHub signature. The PR that introduces it is bootstrap.
>
> Ordinary procedure: Draft with a numbered manifest, Ready, documentary CI and receipt of the trusted workflow `attribution-probe.yml` both SUCCESS on the same base/head. Draft, fork, mixed contributions or ambiguous identities do not produce an adoptable PASS; a skipped job is not PASS. The verification is procedural: it is not a required check nor branch protection.
>
> The merge must be by the owner, authenticated and signed, with two parents (base and head verified). Squash, rebase, unclear co-authors and ambiguous cases go to review: the merge is an acceptance, not proof of the material author.
>
> AG-03 introduces the procedure and the pre-merge receipt, not a writer. AG-04 is a separate gate (trusted proof after activation and before merge, verifier identity, digest, lineage, preservation of evidence): a hash does not prove authenticity alone. The eight aggregates, the DESp history and the MERGES perimeter do not change.
<!-- plain:end -->

**Versione governance 0.4.0. Perimetro:** esclusivamente il nuovo DES pubblico, repository ID 1478953693. Questa candidata entra in vigore solo dopo esplicita accettazione owner e verifica del merge di attivazione a due genitori sul main autorevole, con attore di merge owner verificato da API e firma GitHub verificata. Identificare PR, base, head, merge e blob della policy tramite Git e metadata GitHub; la PR che introduce la policy è bootstrap, non soggetta retroattivamente alla stessa. Nessuna riscrittura dello storico, nessun credito automatico fino ad AG-04.

## Procedura ordinaria

1. Aprire Draft, aggiungere un solo manifest numerato secondo lo [schema](README.md#dichiarazione), preservare i manifest storici. OWNER / BeerBelgio; OWNER_DELEGATED / Echo o Codex; INTERNAL solo per esecuzione congiunta Codex ed Echo, in ordine canonico. Review indipendente non è esecuzione congiunta.
2. Portare Ready. La CI documentale resta distinta. Il workflow `attribution-probe.yml` verifica automaticamente da main fidato sulle PR interne Ready aperte, riaperte o aggiornate da owner. Draft, fork, contributi misti/esterni o identità ambigue non producono PASS adottabile; review esplicita senza credito automatico. Un job skipped non è PASS. Il dispatch manuale owner su main è fallback per una Ready interna; nessun rerun accettato come prova (nuovo dispatch motivato, non retry cieco).
3. Prima del merge verificare CI documentale SUCCESS e la ricevuta `AG03_PREMERGE_RECEIPT` del job fidato SUCCESS, con numero PR, repository ID, base/head attuali, policy e digest esatti; controllare run/attempt, workflow e tempo server. Conservare il riferimento run/job e le evidenze prima della scadenza dei log. La verifica è procedurale: non costituisce required status check o branch protection. Se main o head cambiano, prova invalida; aggiornare la candidata sulla base corrente e verificare di nuovo. Se il workflow o la policy cambiano nella candidata, la verifica resta quella della base; variazioni normative e al verificatore richiedono review esplicita.
4. Merge owner autenticato e firmato (firma GitHub verificata), a due genitori: primo genitore base verificata, secondo genitore head verificato. Squash/rebase, merge non verificabili, coautori non chiariti e altri casi ambigui vanno in review; niente credito inferito. Il merge è accettazione, non prova dell'autore materiale. Non attribuire credito per solo PASS o per semplice merge.

## Attivazione, conservazione e adozione

AG-03 introduce la procedura e la ricevuta pre-merge, non un writer. Dopo l'attivazione, la prima PR reale deve dimostrare il controllo automatico e l'accettazione. AG-04 è un gate separato: verificare merge owner da API/Git e firma, prova fidata avviata dopo l’attivazione autorizzata e conclusa strettamente prima del merge (stesso secondo o tempo incerto => review), identità e immutabilità della revisione del verificatore, policy, run/attempt/job, digest e lineage; preservare evidenza originale e anchor di provenienza in archivio autorizzato prima della retention. Un hash non dimostra autenticità da solo. Assenza o drift di evidenza => review/BLOCKED, mai ricostruzione retroattiva. Replay identico no-op, conflitto blocca append. Il cutoff, le regole di acquisizione DataBrag e la proiezione restano da accettare; nessun credito produttivo è autorizzato dalla receipt. Gli otto aggregati, lo storico DESp, il perimetro MERGES e le repository dei prodotti non cambiano.

Per sospendere: revoca esplicita owner, sospensione del workflow di attribuzione (non della CI documentale), preservazione di prove e ledger. Ripristino o sostituzione della policy solo con review e nuovo gate, senza cancellare diritti già acquisiti o attribuzioni storiche.
