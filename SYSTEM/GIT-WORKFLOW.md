# Git, versioning e rilascio

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Main is the authoritative source; work is done on isolated branches. A branch is deleted only after integration and positive verification, never if it contains unmerged work or a necessary rollback.
>
> Versioning MAJOR.MINOR.PATCH with the phase (STAGING/CANDIDATE/PENDING/FINAL) as separate metadata, not a suffix. A sealed artifact is never overwritten with the same name/version: a new bump is needed. The governance version changes for norms, not for ordinary diaries.
>
> PR in Draft before GO. Before merge, documentary CI SUCCESS and the trusted receipt on the current base/head are needed, distinct from CI. Declared roles: OWNER, OWNER_DELEGATED, canonical internal collaboration Codex/Echo/INTERNAL, single agent NONE_DECLARED; mixed or external cases in review. Owner merge; post-merge and release promotion are distinct. Private proofs do not go in public manifests.
>
> Actions runtime: for the DES JS workflows, Node 24 is declared with updated Actions, without suppressing warnings; the rule applies only to the DES, not to the product repos. Continuity rules: the PR and the commit/tag preserve traceability even if the temporary branch is deleted; do not enable automatic deletion as a substitute for post-merge verification; forbid force-push and deletion of main, verifying the protections actually active separately.
<!-- plain:end -->

- Main è fonte autorevole; branch isolati per modifiche e review. Eliminazione solo dopo integrazione e verifica positiva, mai per lavoro non integrato o rollback necessario.
- MAJOR.MINOR.PATCH, fase separata; nuovo identificativo per modifica a un artefatto sigillato. Non rinominare retroattivamente versioni. PATCH correzione compatibile, MINOR funzionalità compatibile, MAJOR incompatibilità. Versione governance cambia per norme, non per diari ordinari.
- PR Draft prima del GO. Nel DES storico, manifest `mandates/pr-<NUMERO>.json` sulla revisione esatta secondo policy 2.3 vigente; nel nuovo DES, [Attribution Policy 1.0](ATTRIBUTION/POLICY.md) dalla verifica del merge di attivazione 0.4.0. Prima del merge verificare la ricevuta fidata sul base/head corrente, distinta dalla CI documentale; adozione produttiva AG-04 separata. Executor reale: OWNER / BeerBelgio oppure OWNER_DELEGATED; collaborazione interna canonica Codex, Echo e INTERNAL; singolo agente NONE_DECLARED. Casi misti/esterni o ambigui in review; non dichiarare INTERNAL per terzi. Validare attivazione, base, lineage, head e CI definitivo SUCCESS (non skipped). Merge owner; post-merge e promozione release distinti. Non pubblicare prove private in manifest pubblico: applicare lo schema minimo e conservare separatamente le evidenze.
- Preview web isolata realmente testabile prima di pubblicare. Release solo dopo verifica degli artefatti finali, compatibilità, diritti e accettazione. Runner Node 24 per la CI DES esistente; nessun cambio runtime/gate implicito.
- Per il DES nuovo: repository con storico pulito; bootstrap unico, niente import indiscriminato dello storico privato. Registro identità e cutoff prima di avviare raccolta o relay; preservare storia pregressa. Nessun cambio di visibilità o rinomina fino al GO.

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
