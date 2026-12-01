# DES Attribution Gate — AG-01 CANDIDATE

Proposta sperimentale, non normativa. Nessuna attribuzione, receipt fidata, obbligo di manifest o acquisizione viene attivata da AG-01. Policy 2.3 storica invariata; nuova attivazione separata prevista per 0.4.0, previa approvazione owner. Vedi [Research](../../RESEARCH/CROSS-REPO-ATTRIBUTION.md).

## Dichiarazione

Un unico nuovo file `SYSTEM/ATTRIBUTION/mandates/pr-N.json`, N numero PR positivo senza zeri iniziali. JSON UTF-8, massimo 4096 byte, campi esatti, chiavi uniche. Esempio esclusivamente illustrativo:

```json
{
  "schema": "DES_ATTRIBUTION_V1",
  "repository_id": 1478953693,
  "pull_request": 4,
  "mandate_ref": "DES-AG-001",
  "executor_role": "OWNER_DELEGATED",
  "executors": ["Echo"],
  "collaboration": "NONE_DECLARED",
  "acceptance": "OWNER_AUTHENTICATED_MERGE",
  "scope": "EXACT_PR_HEAD"
}
```

Il riferimento opaco usa 1–64 caratteri ASCII maiuscoli, numeri, trattino o underscore (inizio alfanumerico). Nessun testo libero, prova privata, credenziale, prompt o SHA autoreferenziale. I ruoli canonici sono OWNER / BeerBelgio / NONE_DECLARED, OWNER_DELEGATED / Echo oppure Codex / NONE_DECLARED, OWNER_DELEGATED / [Codex, Echo] / INTERNAL. Review non è collaborazione esecutiva. Dichiarazioni non canoniche respinte; contributi esterni/misti o incerti richiedono review separata, non credito automatico.

## Verificatore locale

`scripts/check_attribution.py` legge Git senza eseguire il candidato. Usare un clone affidabile e il verificatore da una revisione controllata; gli SHA base/head devono essere completi, base antenato di head. Parametri repository ID, head repository ID, actor ID, numero PR e flag initial-draft sono **forniti dal chiamante, non autenticati**. Verifica una sola aggiunta nel percorso dei manifest, blob regolare non eseguibile, nessuna modifica a quelli storici nel diff base/head. Coautori dichiarati, fork e attore incerto vanno in REVIEW. INTAKE vale solo per apertura Draft interna iniziale priva di manifest; l'evento reale dovrà essere verificato da AG-02. Non usare il flag per sanare dichiarazioni errate.

```sh
python3 -B scripts/check_attribution.py --repo . \
  --base BASE_SHA --head HEAD_SHA --number PR_NUMBER \
  --repository-id 1478953693 --head-repository-id 1478953693 --actor-id OWNER_ID
```

Output JSON locale: PASS (exit 0), FAIL (1), INTAKE (2), REVIEW (3). Include coppia base/head, SHA-256 dei byte del manifest quando valido, digest del verificatore, schema e identità dichiarate. Sempre `metadata_authenticated: false`, `credit_authorized: false`. Una nuova verifica su head cambiato può passare, ma non riutilizza la prova precedente. La CI documentale esegue soltanto le regressioni sintetiche, non il gate sui contributi. Nessun manifest retroattivo per le PR già integrate o per questa fase.

## Gate successivi (NOT_RUN)

AG-02 deve autenticare metadata e momento server, usare verificatore da base fidata e vincolare repo ID/PR/base/head/digest/policy/versione; head, base, policy o verificatore cambiati invalidano la prova. AG-03 richiede decisione normativa, prova di attivazione e merge owner a due genitori (head verificato come secondo genitore); squash/rebase fuori dal percorso automatico. AG-04 riconcilia fatti DataBrag e proiezione DES con cutoff esplicito, lineage, deduplica, replay identico no-op e conflitti bloccati, senza riscrivere il ledger. Nessuna estensione cross-repo, release o deploy implicita. Il controllo locale non dimostra authorship fisica, attore autenticato, tempo pre-merge, assenza di coautori non dichiarati, né accettazione owner.

Diritti: i due nuovi file Python candidati non estendono automaticamente il perimetro MIT nominativo del [LICENSE](../../LICENSE.md); l'eventuale grant richiede decisione owner separata.
