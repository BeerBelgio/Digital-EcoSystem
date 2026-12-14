# DES Attribution Gate — schema e verifiche

Schema e verificatore locale AG-01, con contratto normativo nella [Policy 1.0](POLICY.md) subordinata al merge di attivazione verificato. Policy 2.3 storica invariata; adozione produttiva e cutoff AG-04 separati. Vedi [Research](../../RESEARCH/CROSS-REPO-ATTRIBUTION.md).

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

## Controllo operativo dell’identità Git

Il [controllo locale](../../scripts/check-git-identity.py) si usa per i soli commit interni che devono collegarsi al profilo owner, anche quando il lavoro è delegato. Si esegue dalla copia DES fidata con `--repo` puntato al clone di lavoro. Indirizzo operativo approvato `310602177+BeerBelgio@users.noreply.github.com`, verificato sul [commit pubblico di riferimento](https://github.com/BeerBelgio/Digital-EcoSystem/commit/d64135f38a4404ed8a35423b49b98e241d3f73c4) contro entrambi gli ID REST `310602177`. Un eventuale cambio d’identità richiede una nuova verifica owner. Il manifest continua a riportare l’esecutore reale, per esempio Codex o Echo.

1. **Pre-commit.** Eseguire `python3 -B scripts/check-git-identity.py --repo <clone>` nello stesso ambiente del commit. Il controllo legge author e committer effettivi con `git var`, compresi gli override di ambiente.
2. **Pre-push.** Per ogni nuovo commit, ripetere con `--commit <SHA-completo>` e verificare gli header Git raw già persistiti, compresi eventuali override `--author`. Un esito HOLD richiede una verifica dell’identità prima della pubblicazione.
3. **Pre-merge.** Sul base/head esatto riletto, ripetere per tutti i commit introdotti aggiungendo `--github-repo BeerBelgio/<repo>`. Il readback conferma lo SHA e gli ID account REST di author e committer. Ricontrollare dopo cambi di head. Il perimetro copre Digital-EcoSystem, DataBrag, DiGEST, index-html, beerbelgio.github.io, b4-m4l, email-signatures e beerbelgio. La CI e il gate di attribuzione vigente restano in vigore.

Questa verifica attesta gli header e l’associazione GitHub. Firma, esecuzione materiale, lineage, accettazione owner e credito dipendono dalle rispettive prove e dai gate già previsti. I contributi autentici esterni o misti seguono la review prevista. Lo storico rimane invariato. Nessun hook, workflow o richiesta di credenziali aggiuntivi.

**Incidente storico (14/12/2026).** Il [commit DataBrag `380add9`](https://github.com/BeerBelgio/DataBrag/commit/380add9175bc0eb5e3729d92decb31fd536d2e64) è stato associato impropriamente all’account GitHub ID `58981` per effetto dei metadati author/committer. L’associazione non attesta una collaborazione effettiva. Si preserva lo storico e si adotta il controllo preventivo sopra descritto; l’attribuzione storica non è stata rimossa.

## Requisiti di attivazione e adozione

AG-02 ha provato metadata e verifica fidata nel perimetro sperimentale; AG-03 vincola anche policy e workflow al base esatto; head, base, policy o verificatore cambiati invalidano la prova. AG-03 richiede decisione normativa, prova di attivazione e merge owner a due genitori (head verificato come secondo genitore); squash/rebase fuori dal percorso automatico. AG-04 riconcilia fatti DataBrag e proiezione DES con cutoff esplicito, lineage, deduplica, replay identico no-op e conflitti bloccati, senza riscrivere il ledger. Nessuna estensione cross-repo, release o deploy implicita. Il controllo locale non dimostra authorship fisica, attore autenticato, tempo pre-merge, assenza di coautori non dichiarati, né accettazione owner.

Diritti: perimetro nominativo nel [LICENSE](../../LICENSE.md); nessun grant implicito per workflow, manifest o prodotti.

## AG-02 — storico del probe hosted

AG-01 integrata e CI documentale PASS. Il workflow sperimentale originale, preservato nella revisione della PR #5, era esclusivamente manuale su main; usa checkout dell'esatto SHA fidato, pin integrali e token GitHub temporaneo read-only. Input: numero di Draft interna e head completo. Rifiuta contesto, ID, attore, tentativi successivi al primo, fork, checkout e revisioni incoerenti. Legge PR e main via REST prima e dopo il controllo, acquisisce solo oggetti Git del ref PR e confronta FETCH_HEAD; non checkout né esegue file del candidato. La ricevuta nel log lega run/attempt, repo/PR, base/head, schema e digest. Non contiene credito né diventa un required check.

Collaudo reale eseguito il 01/12/2026 sulla [Draft #6](https://github.com/BeerBelgio/Digital-EcoSystem/pull/6), chiusa senza merge: Draft di prova non destinata al merge, dichiarazione numerata sintetica, dispatch owner da main con head esatto; controllo positivo e almeno un controllo negativo con head errato, quindi chiusura senza merge. Verificare dai run/job REST identità, SHA del workflow, attempt, conclusione e timestamp server; nessuna prova temporale pre-merge definitivamente adottata in questo pilot. I log sono soggetti a retention; evidenza mancante o drift non equivale a PASS. AG-03 riusa il workflow per la verifica ordinaria; AG-04 verificherà precedenza stretta rispetto a merge owner, replay e adozione. I diritti applicabili sono quelli esplicitamente elencati in LICENSE.

## AG-03 — verifica ordinaria

Il workflow esistente viene riutilizzato: `pull_request_target` da base fidata, solo Ready interne e attore owner, dispatch manuale di riserva. Il candidato viene letto come oggetti Git, mai eseguito. La ricevuta `AG03_PREMERGE_RECEIPT` contiene policy e digest del workflow oltre ai binding AG-02; `credit_authorized: false`. Primo PASS automatico reale e prova del merge restano da verificare dopo attivazione. Vedere [Policy 1.0](POLICY.md).
