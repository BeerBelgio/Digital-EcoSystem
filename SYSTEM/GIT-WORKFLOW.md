# Git, versioning e rilascio

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-31
>
> Main is the authoritative source; work is done on isolated branches. A branch is deleted only after integration and positive verification, never if it contains unmerged work or a necessary rollback.
>
> Versioning MAJOR.MINOR.PATCH with the phase (STAGING/CANDIDATE/PENDING/FINAL) as separate metadata, not a suffix. A sealed artifact is never overwritten with the same name/version: a new bump is needed. The governance version changes for norms, not for ordinary diaries.
>
> PR in Draft before GO. Before merge, documentary CI SUCCESS and the trusted receipt on the current base/head are needed, distinct from CI. Declared roles: OWNER, OWNER_DELEGATED, canonical internal collaboration Codex/Echo/INTERNAL, single agent NONE_DECLARED; mixed or external cases in review. Owner merge; post-merge and release promotion are distinct. Private proofs do not go in public manifests.
>
> Pre-merge rule (governance revision 0.4.5 candidate): work from current main on one isolated linear branch with one responsible executor. Do not modify protected attribution, workflow or runtime files in an ordinary PR; coordinate them separately with DataBrag/DiGEST and the owner. Documentary CI and the trusted receipt must both be SUCCESS on the exact same base/head. Skipped, failed, cancelled, rerun or stale-base/head runs do not qualify; if main or the PR head changes, re-qualify before merge. Keep one PR at a time. The read-only local owner check runs immediately before merge against the current base/head; after PASS the owner merges at once with a merge commit and verifies the result. It supplements, and does not replace, GitHub CI and the attribution gate. A separate hosted check is prepared; it becomes mandatory only after positive and negative qualification and owner ruleset activation.
>
> Cross-repository attribution (governance revision 0.4.6 candidate): the canonical authorized identity source is one DES JSON file; local checks are advisory preventive controls, and the hosted identity gate verifies every commit of a PR from a pinned trusted DES revision, including account association, secondary attribution and protected paths. Missing, skipped or failed controls are never PASS. It becomes mandatory for each governed repository only after positive and negative qualification and owner activation of the required status check in its ruleset.
>
> Actions runtime: for the DES JS workflows, Node 24 is declared with updated Actions, without suppressing warnings; the rule applies only to the DES, not to the product repos. Continuity rules: the PR and the commit/tag preserve traceability even if the temporary branch is deleted; do not enable automatic deletion as a substitute for post-merge verification; forbid force-push and deletion of main, verifying the protections actually active separately.
<!-- plain:end -->

- Main è fonte autorevole; branch isolati per modifiche e review. Eliminazione solo dopo integrazione e verifica positiva, mai per lavoro non integrato o rollback necessario.
- MAJOR.MINOR.PATCH, fase separata; nuovo identificativo per modifica a un artefatto sigillato. Non rinominare retroattivamente versioni. PATCH correzione compatibile, MINOR funzionalità compatibile, MAJOR incompatibilità. Versione governance cambia per norme, non per diari ordinari.
- PR Draft prima del GO. Nel DES storico, manifest `mandates/pr-<NUMERO>.json` sulla revisione esatta secondo policy 2.3 vigente; nel nuovo DES, [Attribution Policy 1.0](ATTRIBUTION/POLICY.md) dalla verifica del merge di attivazione 0.4.0. Prima del merge verificare la ricevuta fidata sul base/head corrente, distinta dalla CI documentale; adozione produttiva AG-04 separata. Executor reale: OWNER / BeerBelgio oppure OWNER_DELEGATED; collaborazione interna canonica Codex, Echo e INTERNAL; singolo agente NONE_DECLARED. Casi misti/esterni o ambigui in review; non dichiarare INTERNAL per terzi. Validare attivazione, base, lineage, head e CI definitivo SUCCESS (non skipped). Merge owner; post-merge e promozione release distinti. Non pubblicare prove private in manifest pubblico: applicare lo schema minimo e conservare separatamente le evidenze.
- Preview web isolata realmente testabile prima di pubblicare. Release solo dopo verifica degli artefatti finali, compatibilità, diritti e accettazione. Runner Node 24 per la CI DES esistente; nessun cambio runtime/gate implicito.
- Per il DES nuovo: repository con storico pulito; bootstrap unico, niente import indiscriminato dello storico privato. Registro identità e cutoff prima di avviare raccolta o relay; preservare storia pregressa. Nessun cambio di visibilità o rinomina fino al GO.

## Regola pre-merge (revisione 0.4.5 candidata)

Regola per ogni PR DES ordinaria; integra il gate exact-head già richiesto e non modifica Attribution Policy 1.0, workflow o contratti produttivi. Efficace dopo accettazione owner e merge verificato della revisione.

- **Base e storia.** Ogni PR parte dalla `main` corrente, con un solo esecutore responsabile e storia lineare: nessun merge di `main` nel branch e una PR per volta. Se `main` avanza, la PR va riallineata e riqualificata, non integrata sulla base vecchia.
- **File protetti.** Una PR ordinaria non modifica `SYSTEM/ATTRIBUTION/POLICY.md`, `.github/workflows/attribution-probe.yml`, `.github/workflows/document-validation.yml`, `scripts/probe_attribution.py`, `scripts/check_attribution.py`, `SYSTEM/RECOVERY-SOURCES.json`, `.github/workflows/mc01-attribution-v1.yml`, `SYSTEM/ATTRIBUTION/MC01/v1/mc01_probe.py`, `SYSTEM/ATTRIBUTION/MC01/v1/MC01-POLICY.md`, `SYSTEM/ATTRIBUTION/MC01/commits-frontier.json` né altri contratti produttivi condivisi, e non modifica mandati storici. Ogni modifica a un file protetto richiede una richiesta separata, coordinata con DataBrag/DiGEST e autorizzata dall'owner.
- **Prova exact base/head.** Prima del merge devono risultare `SUCCESS` sulla stessa coppia esatta `base`/`head`: la CI documentale `Validate DES documentation` e la ricevuta fidata `AG03_PREMERGE_RECEIPT` prodotta dal probe di attribuzione sul manifest `SYSTEM/ATTRIBUTION/mandates/pr-<N>.json` della PR. Non valgono esiti `skipped`, `failure`, `cancelled`, run di un altro `head` o di una `base` diversa, né `run_attempt` diverso da 1. Se cambia `main` o il `head`, la PR torna da riqualificare con nuove prove e nuovo controllo.
- **Controllo locale owner.** Il controllo pre-merge è eseguito in locale, in sola lettura, dall'owner o dall'operatore autorizzato, subito prima del merge. Verifica PR aperta e non Draft, base `main` corrente, catena lineare dei commit, identità e associazione all'account owner, mandato esatto, pin dei file produttivi, assenza di modifiche ai file protetti, CI documentale e ricevuta originale; poi rilegge PR e `main` prima di dichiarare `PASS`. È uno strumento operativo locale, non un merge automatico: CI e gate di attribuzione GitHub restano necessari.
- **Merge e verifica.** Dopo `PASS` l'owner esegue subito il merge con merge commit; se PR, `head` o `main` cambiano, il controllo va ripetuto. Dopo il merge si verificano primo genitore, identità, prova originale, CI del merge ed effetti a valle (dashboard, diari, Garden e crediti quando pertinenti). Nessun push diretto su `main`, nessun bypass dei gate.

### Attuazione tecnica della regola 0.4.5

Il nuovo workflow `DES pre-merge gate` verifica le prove originali sulla revisione esatta dal checkout fidato di main. Non esegue codice della PR in questo workflow; non acquisisce dati, non modifica crediti e non effettua merge. Lo status `DES / pre-merge exact base-head` passa solo con prove valide e viene associato allo SHA della candidata.

È obbligatorio soltanto dopo collaudo hosted positivo e negativo e attivazione owner nel ruleset main, con modalità strict (base aggiornata) e solo merge commit. Una PR ordinaria non modifica `.github/`, `scripts/`, `tests/` o i contratti di attribuzione/recupero, salvo il nuovo mandato numerato. Per manutenzione di questi confini serve un mandato separato e una finestra owner, con backup del ruleset, verifica di impatto DataBrag/DiGEST e riqualifica prima di riattivare il blocco; nessun bypass permanente.

Se manca una prova, il merge resta fermo: attendere le verifiche originali o, se necessario, avviare dall'owner il solo probe di attribuzione sul base/head corrente. Un controllo verde su una base vecchia non vale. Il pre-merge locale e il readback post-merge restano necessari. Il controllo impedisce errori ordinari, non sostituisce la protezione delle credenziali owner.

## Attribuzione cross-repository (revisione 0.4.6 candidata)

Regola candidata per tutte le otto repository governate (`Digital-EcoSystem`, `DataBrag`, `DiGEST`, `index-html`, `beerbelgio.github.io`, `b4-m4l`, `email-signatures`, `beerbelgio`); efficace dopo accettazione owner e attivazione dei rispettivi ruleset.

- **Fonte canonica unica.** `SYSTEM/ATTRIBUTION/authorized-identities.json` definisce account owner, email operativa approvata, commit pubblico di verifica, elenco repository e percorsi protetti. Policy, verificatore e fonte si leggono dalla revisione DES fidata (pin SHA completo), mai dal candidato.
- **Controlli locali preventivi.** `scripts/check-git-identity.py` supporta identità effettiva (`--repo`), commit (`--commit`), intervallo lineare (`--range BASE..HEAD`), readback REST (`--github-repo`), modalità PR (`--github-pr`) e verifica della fonte (`--verify-source`). I controlli locali sono advisory e aggirabili: non sostituiscono il gate hosted.
- **Gate hosted obbligatorio dopo attivazione.** Il workflow riutilizzabile DES `attribution-identity.yml`, richiamato da un caller `.github/workflows/attribution-identity.yml` in ciascuna repository con `pull_request_target` dalla base e pin SHA completo DES, verifica tutti i commit della PR, catena lineare, autore/committer Git e associazione account GitHub, trailer secondari vietati e assenza di modifiche ai percorsi protetti. Le PR Draft non producono PASS: il gate richiede PR interna Ready. In ogni repository è protetto `.github/`; in DES sono protetti anche `scripts/`, `tests/` e `SYSTEM/ATTRIBUTION/` più i contratti espliciti, con la sola eccezione dell'aggiunta esatta del nuovo `mandates/pr-N.json` (i mandati storici restano protetti). Pubblica il contesto `attribution / authorized identity`. Controllo assente, saltato o in errore non è PASS; cambio di `main` o `head` richiede nuova verifica.
- **Attivazione e rollback.** Ogni repository ha piano di attivazione e backup del ruleset; il required status check viene aggiunto dall'owner solo dopo qualificazione positiva e negativa hosted sulla revisione fidata. Per DES il gate `DES / pre-merge exact base-head` resta obbligatorio e condivide la fonte canonica. Per `email-signatures` e `beerbelgio` il ruleset iniziale va creato/esteso secondo il piano. Nessuna attivazione è implicita.
- **Firma e attribuzione secondaria.** La firma del commit resta distinta dall'identità autorizzata: un commit `unsigned` con identità corretta è ammesso; stati di firma diversi da `valid` o `unsigned` sono rifiutati; `Co-authored-by` e equivalenti sono rifiutati nei commit interni. L'esecutore effettivo resta dichiarato nel manifest. Vedi [Attribution README](ATTRIBUTION/README.md) e [contratto di integrazione](ATTRIBUTION/INTEGRATION-CONTRACT.md).

## Dettagli recuperati

## Numerazione
- Per nuove consegne: `MAJOR.MINOR.PATCH` e nomi file deterministici del tipo `PROJECT_1.2.3.zip` o `PROJECT_1.2.3.amxd`.
- Incremento PATCH per correzione compatibile, MINOR per nuove funzionalità compatibili, MAJOR per incompatibilità. Le specifiche di progetto prevalgono se una deroga è approvata.
- La fase (`STAGING/CANDIDATE/PENDING/FINAL`) è **metadato**, non suffisso di versione. Non introdurre di default DEV/RC/TEST nel nome del file.
- Identificare in modo distinto due revisioni successive: **mai** sovrascrivere un artefatto già sigillato mantenendo stesso nome/versione; se occorre correggerlo, creare nuovo bump.
- Non rinominare versioni storiche, script e riferimenti esistenti: migrazioni esplicite soltanto se necessarie e approvate.
- Codex non promuove FINAL, cambia numeri assegnati o pubblica senza richiesta approvata.
- La versione unica Digital EcoSystem si aggiorna quando cambia la governance normativa; i diari dei prodotti si aggiornano senza bump del sistema.

## Runtime GitHub Actions: Node.js 24 — regola operativa DES (0.1.6)
- Nei workflow **GitHub Actions di Digital-EcoSystem**, le esecuzioni JavaScript/Node devono dichiarare `node-version: '24'` con `actions/setup-node@v7` (o successiva versione compatibile, verificata).
- **Distinguere il runtime degli script da quello delle Actions:** `node-version: '24'` non corregge un avviso relativo al runtime di `actions/checkout`, `actions/setup-node` o `actions/setup-python`; usare versioni delle Actions che impieghino **Node.js 24**. Baseline DES al 24/10/2026: `actions/checkout@v7`, `actions/setup-node@v7`, `actions/setup-python@v7` dove applicabile.
- Dove l'Action Node non usa cache npm, indicare `package-manager-cache: false` per evitare caching implicito e comportamenti imprevisti nei workflow con permessi di scrittura.
- Per ogni nuovo workflow o aggiornamento di dipendenza JS: verificare runner minimo, compatibilità della major, privilegi minimi e almeno **un PASS reale** per il workflow interessato; non sopprimere genericamente i warning, non forzare versioni tramite variabili di ambiente al posto dell'upgrade.
- Questa regola riguarda **solo DES**: non riscrivere in automatico le Actions delle repository dei prodotti, del profilo o delle integrazioni. Le pipeline DES mantengono gating, isolamento PRIVATE e protezioni contro i loop.

Il requisito Node 24 è ereditato per gli eventuali job JS DES; il nuovo generatore documentale è Python standard library. Nessun workflow o nuova dipendenza GitHub attivati dalla prima edizione documentale.

## Regole di continuità recuperate
La PR e il commit/tag di release preservano la tracciabilità anche quando il branch temporaneo viene eliminato. La cancellazione automatica al merge non dimostra l'avvenuta verifica post-merge; non abilitarla come sostituto della verifica. Vietare organizzativamente force-push e cancellazione di main; verificare separatamente le protezioni effettivamente abilitate prima di attribuire loro efficacia tecnica. Un commit diretto owner richiede prova distinta; i bot autorizzati non sono commit umani. Per il nuovo DES, vedi la [policy di attribuzione](ATTRIBUTION/POLICY.md) e le [evidenze di ricerca](../RESEARCH/CROSS-REPO-ATTRIBUTION.md).
