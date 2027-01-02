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

Il workflow esistente viene riutilizzato: `pull_request_target` da base fidata, solo Ready interne e attore owner, dispatch manuale di riserva. Il candidato viene letto come oggetti Git, mai eseguito. La ricevuta `AG03_PREMERGE_RECEIPT` contiene policy e digest del workflow oltre ai binding AG-02; `credit_authorized: false`. Primo PASS automatico reale e prova del merge owner verificati dal pilota Email Signatures PR #5 il 31/12/2026. Vedere [Policy 1.0](POLICY.md).

## Identità autorizzata cross-repository (revisione 0.4.6 attiva dal 31/12/2026)

La fonte canonica unica è [`authorized-identities.json`](authorized-identities.json): definisce l'account owner (`310602177` / `BeerBelgio`), l'indirizzo operativo approvato `310602177+BeerBelgio@users.noreply.github.com`, il commit pubblico di verifica (`d64135f38a4404ed8a35423b49b98e241d3f73c4`), il perimetro delle otto repository governate e i percorsi protetti di ciascuna. La fonte è dati pubblici, senza segreti, ed è protetta come contratto di attribuzione: ogni modifica richiede finestra owner separata. La verifica puntuale contro l'API GitHub si esegue con `python3 -B scripts/check-git-identity.py --verify-source`.

I concetti restano distinti: autore Git e committer Git sono header del commit; l'account GitHub associato è il soggetto risolto dall'email; l'autore della PR è l'account che apre la pull request; la firma è una prova separata (un commit `unsigned` con identità corretta non è un commit con identità errata, e una firma verificata non è richiesta da questo controllo); l'esecutore effettivo resta dichiarato nel manifest; le attribuzioni secondarie (`Co-authored-by`, `Co-author`, `Co-committer`, `Co-committed-by` e varianti con spazi) sono vietate nei commit interni. Sono ammessi solo gli stati di verifica firma `verified=true/reason=valid` oppure `verified=false/reason=unsigned/signature=null`; altri stati (`invalid`, `unknown_key`, `unverified_email`, unsigned con firma) sono rifiutati.

Estensione del [controllo identità](../../scripts/check-git-identity.py):

- `--repo <clone>`: identità effettiva author/committer nello stesso ambiente del commit, inclusi override d'ambiente.
- `--commit <SHA>`: header raw persistiti di un commit; con `--github-repo` esegue anche il readback delle associazioni REST `author.id`/`committer.id`.
- `--range <BASE>..<HEAD>`: verifica ogni commit introdotto, richiede catena lineare ancorata al base e fallisce sul primo commit non conforme; con `--github-repo` esegue il readback REST per ciascun commit.
- `--github-pr <repo> --pr-number N --base <SHA> --head <SHA>`: modalità hosted; verifica PR aperta interna e **Ready** (Draft/not-ready pubblica `PENDING` non qualificato senza errore, non produce PASS), autore PR owner, base `main` corrente, inventario file e commit completo, catena lineare, tutti gli header e le associazioni, trailer secondari, stati firma ammessi, e rifiuta modifiche ai percorsi protetti in qualsiasi commit. In DES consente solo l'aggiunta esatta del nuovo `SYSTEM/ATTRIBUTION/mandates/pr-N.json`; i mandati storici restano protetti. Non esegue codice del candidato. Con `--post-status` pubblica il contesto `attribution / authorized identity`: `PENDING` per Draft/not-ready, verifica integrale per Ready, `PASS` solo su esito verificato, `FAILURE` per violazione reale o evidenza non valida; eventi obsoleti o superati non sovrascrivono una qualificazione più recente.
- `--verify-source`: verifica la fonte canonica contro account GitHub e commit di riferimento.

### Lifecycle hosted ATTR e race condition (ATTR-010, 2/1/2027)

- Il workflow riutilizzabile e il caricatore locale `check-git-identity.py` distinguono `DRAFT/NOT_READY → PENDING` (non qualificato, nessuna notifica di errore), `READY → verifica integrale`, `PASS → qualificazione effettiva`, `FAILURE → violazione reale o evidenza invalida`. Non viene usato `skip` per simulare un successo del required status.
- Il passaggio Ready → Draft invalida la qualificazione precedente anche a head invariato pubblicando `PENDING` sullo stesso commit. Eventi concorrenti o fuori ordine sono scartati come `STALE` in base allo stato corrente della PR e all'ordinamento dei workflow run che possiedono il contesto di status; un run più vecchio non sovrascrive mai uno più recente.
- I caller usano `pull_request_target` con `opened`, `synchronize`, `reopened`, `ready_for_review` e `converted_to_draft`, concurrency per PR e un pin SHA completo della revisione DES fidata. Le verifiche di identità, account ID, manifest, firme, catena lineare, exact base/head, confini protetti, fonte canonica e pin immutabili restano invariate.
- `des-premerge.yml` / `des_premerge_gate.py` distinguono evidenze CI/AG03 ancora in elaborazione da evidenze mancanti, fallite o scadute: durante l'elaborazione mantengono il required status `PENDING` e non falliscono il job orchestratore; rivalutano automaticamente sugli eventi `workflow_run` di `Validate DES documentation` e `Validate DES attribution`, con polling limitato (massimo 660 s) per eventi ritardati. In aggiunta, uno sweep schedulato ogni 10 minuti (`schedule`) esegue una singola passata read-only senza polling, non ricorsiva, così le evidenze `PENDING` vengono rivalutate anche se manca un `workflow_run`. Dopo la finestra di grazia (120 s) per evidenze mancanti, oltre il timeout delle evidenze in corso (600 s), o su evidenza fallita/invalida, pubblicano `FAILURE` bloccante. Un candidato in `HOLD` non interrompe il recupero degli altri candidati `PENDING`; ricevute AG03 originali, run attempt 1, job, manifest, exact base/head e fresh guard restano verificati integralmente.

Il workflow riutilizzabile [`attribution-identity.yml`](../../.github/workflows/attribution-identity.yml) riceve un pin SHA completo della revisione fidata DES, esegue il verificatore dal checkout fidato e pubblica lo stato sul commit della PR. Ogni repository governato richiama il workflow con un piccolo caller soggetto a `pull_request_target` dalla base; nelle repository prodotto il file è `.github/workflows/attribution-identity.yml`, in DES il caller locale è `.github/workflows/attribution-identity-caller.yml` (il file omonimo in DES è il workflow riusabile). La branch verificata non può modificare workflow, policy, verificatore o fonte canonica: in ogni repository è protetto `.github/` (oltre a `scripts/`, `tests/`, `SYSTEM/ATTRIBUTION/` in DES), i percorsi protetti sono rifiutati in qualsiasi commit e il workflow trusted viene sempre eseguito dalla base, mai dal candidato. I controlli locali restano preventivi e aggirabili (`--no-verify`, variabili d'ambiente, configurazione mancante); pertanto sono advisory e la barriera obbligatoria è il required status check hosted. Controllo assente, saltato, in errore o non eseguibile non è PASS; `main` o `head` cambiati richiedono nuova verifica.

### Stato attivazione, rollback e qualificazione (1/1/2027)

Installazione e conformità live sono verificate in tutte le otto repository. Policy Actions esatte: `Digital-EcoSystem` conserva le policy preesistenti `28161` e `28554`; `email-signatures` `44900`; `DataBrag` `44940`; `DiGEST` `44941`; `index-html` `44942`; `beerbelgio.github.io` `44943`; `b4-m4l` `44944`; `beerbelgio` `44945`. Ruleset e required check `attribution / authorized identity` strict (integration `15368`) attivi: DES `29419200` con `DES / pre-merge exact base-head`, `validate` e attribuzione; Email `30989363`; DataBrag `28820123`; DiGEST `29577536`; index-html `29372151`; beerbelgio.github.io `29372130`; b4-m4l `29295045`; beerbelgio `30994212`. Per `beerbelgio` il ruleset additivo contiene solo il required check con bypass del solo Integration `6154439` e preserva `Recovery profile protection` `29214033`.

Non sono attive deroghe temporanee, bypass umani o finestre straordinarie. Il rollback è owner, circoscritto alla repository, verificato su ID/stato/hash e basato su checkpoint: non ripristina né elimina risorse esterne o preservate (`reuse_external`); se un ruleset preservato mantiene attivo il required check, la policy posseduta necessaria resta preservata e l'esito è distinto come parziale. Prima di ogni mutazione viene ripetuto il fresh guard; un drift produce HOLD senza sovrascrittura. Le qualificazioni già accettate per DES ed Email Signatures sono preservate; le sei repository satellite e la pubblicazione naturale Recovery Publisher su `beerbelgio` sono `PENDING_NATURAL_QUALIFICATION` fino a operazioni reali successive all'attivazione.

I caller legacy `mc01-attribution.yml` di `b4-m4l`, `index-html` e `beerbelgio.github.io` sono stati ritirati con le PR #18, #41 e #8 perché non arruolati, privi di consumer e superati dal gate `attribution / authorized identity`; le policy Actions orfane `29957`, `30575` e `30573` sono state rimosse con backup e readback HTTP 404. Sono preservati i workflow MC01 ancora necessari: componente centrale in DES (reusable/probe/policy), `mc01-controlled-receipt.yml` e `recovery-notification.yml`, oltre a notice, manifest e frontier storici. La recovery post-merge B4 ha verificato merge/main/parent/identità/firma/hash/file eliminati 404/ruleset/CI e ha introdotto la ripresa idempotente `--resume-post-merge`; il riconoscimento CI distingue Pages `dynamic` e workflow DES `push`. Evidenze produttive: `check-intermediate.json` `PASS_VERIFIED`, Pages CI 3/3 PASS, marker `ATTR_SATELLITES_FINALIZATION_PASS`; nel perimetro verificato rientrano i tre ritiri satellite, il ripristino esatto dei ruleset e la bonifica policy, mentre DES #66 resta Draft fino al merge owner e le qualificazioni naturali restano `PENDING_NATURAL_QUALIFICATION` senza promozione artificiale.

Il gate DES esistente `DES / pre-merge exact base-head` resta obbligatorio e legge la stessa fonte canonica per owner, email, login, repository e trailer vietati; i due gate sono complementari. Contratto operativo per gli agenti: [`INTEGRATION-CONTRACT.md`](INTEGRATION-CONTRACT.md).

**Incidente 31/12/2026 — DataBrag PR #52.** La Draft PR #52 contiene un memorandum documentale legittimo, ma il commit `db954fca7d63d4b20b45a58b02bdaa382f9bfbdb` ha autore e committer `BeerBelgio <82985995+BeerBelgio@users.noreply.github.com>`, associati da GitHub all'account `ashvinivlog` (ID `82985995`) e non all'owner `BeerBelgio` (ID `310602177`). Il contenuto resta valido; l'identità errata non deve entrare nella storia di `main`. La sostitutiva Draft [DataBrag #53](https://github.com/BeerBelgio/DataBrag/pull/53) parte da `main` corrente, preserva il memorandum verbatim (SHA-256 `1e3c773353ddd97d633f635f68a8d3dac5389bc82bb515f34b7787b4d7987f28`) e ha autore/committer associati all'owner. La PR #52 resta aperta e HOLD finché l'owner non verifica la sostitutiva e autorizza la chiusura come superseded; nessuna riscrittura della storia, nessun credito a `ashvinivlog`, nessun force-push.
