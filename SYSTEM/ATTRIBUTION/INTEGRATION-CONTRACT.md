# Contratto di integrazione — attribuzione Git (Intel / M5)

**Versione:** 1.0 · **Data:** 31/12/2026 · **Stato:** attivo dal 31/12/2026 per le otto repository; gate hosted required e verificato in lettura, qualificazione ordinaria `PENDING_NATURAL_QUALIFICATION` per le sei repository satellite e per la pubblicazione naturale Recovery Publisher.
**Indipendente dal modello:** si applica a qualunque agente o modello (OpenCode, Echo, Codex, altri) e a qualunque macchina (Intel, M5).

## 1. Fonte canonica e perimetro

- Fonte unica: [`authorized-identities.json`](authorized-identities.json) nel DES pubblico, verificata contro l'account GitHub owner `310602177` (`BeerBelgio`) e l'indirizzo operativo `310602177+BeerBelgio@users.noreply.github.com`.
- Repository governate: Digital-EcoSystem, DataBrag, DiGEST, index-html, beerbelgio.github.io, b4-m4l, email-signatures, beerbelgio.
- La fonte e il verificatore vengono sempre letti da una revisione fidata DES (pin SHA completo); il candidato non fornisce né modifica le proprie condizioni di accettazione.
- Le modifiche alla fonte canonica, alla policy, ai verificatori e ai workflow sono riservate all'owner e richiedono una finestra separata.

## 2. Prima di ogni commit (locale, preventivo)

Eseguire nello stesso ambiente e nella stessa shell del commit, dalla copia DES fidata:

```sh
python3 -B scripts/check-git-identity.py --repo <clone>
```

- Deve risultare `PASS` con autore e committer uguali all'identità owner canonica.
- Se l'ambiente non configura `user.name`/`user.email`, il controllo deve dare `HOLD`: non fare commit con il fallback locale o con identità generiche.
- Non usare override (`git -c user.email=...`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`, `--author`) per aggirare il controllo. L'identità corretta si imposta nella configurazione locale del clone, non in quella globale.
- Un commit `unsigned` con identità corretta è ammesso: la firma è distinta dall'identità autorizzata. Sono ammessi solo `verified=true/reason=valid` o `verified=false/reason=unsigned/signature=null`; gli altri stati sono rifiutati.

## 3. Prima del push (locale, preventivo)

Per ogni commit nuovo, dalla copia DES fidata:

```sh
python3 -B scripts/check-git-identity.py --repo <clone> --range <BASE>..<HEAD>
# dopo il push, sul commit pubblicato:
python3 -B scripts/check-git-identity.py --repo <clone> --commit <SIGLA_COMPLETA> --github-repo BeerBelgio/<repo>
```

- `--range` verifica tutti i commit introdotti e richiede storia lineare ancorata al base; un commit non conforme in posizione intermedia blocca l'intero intervallo.
- `--commit --github-repo` verifica header raw e associazione GitHub `author.id`/`committer.id`.
- I controlli locali sono advisory: possono essere aggirati (`--no-verify`, variabili d'ambiente, configurazione mancante). Non sono la barriera di sicurezza.

## 4. Gate hosted e merge

- Il gate hosted riutilizzabile DES esegue, su ogni PR interna **Ready**, la verifica di tutti i commit, delle associazioni account, dei trailer secondari, degli stati firma ammessi e dei percorsi protetti (`.github/` in ogni repository; in DES anche `scripts/`, `tests/`, `SYSTEM/ATTRIBUTION/`, con eccezione del solo nuovo `mandates/pr-N.json`), e pubblica il contesto `attribution / authorized identity`. Le PR Draft/not-ready pubblicano `PENDING` non qualificato senza errore e non producono mai `PASS`; `PASS` richiede verifica integrale, `FAILURE` indica violazione reale o evidenza invalida. Un ritorno a Draft invalida la qualificazione anche a head invariato; eventi concorrenti o fuori ordine non sovrascrivono qualificazioni più recenti (nessuno `skip` che simuli un successo).
- Controllo assente, saltato, in errore o non eseguibile non è `PASS`. `main` o `head` cambiati invalidano la verifica e richiedono nuovo run. I caller restano su `pull_request_target` e pin SHA completo DES; la migrazione dei pin verso una nuova revisione DES qualificata è cumulativa e subordinata al merge della stessa. Per DES il gate `des-premerge` tratta le evidenze CI/AG03 in corso come `PENDING` senza fallire il job, rivaluta a completamento dei workflow pertinenti con polling limitato (massimo 660 s) e, in fallback, con uno sweep schedulato ogni 10 minuti in singola passata non ricorsiva; pubblica `FAILURE` bloccante su timeout (600 s evidenze in corso, 120 s grazia evidenze mancanti), evidenza fallita o invalida. Un candidato in `HOLD` non interrompe il recupero degli altri `PENDING`; ricevute originali, run attempt 1, job, manifest, exact base/head e fresh guard restano invariati.
- Con il required status check attivo in tutte le otto repository, il merge è possibile solo con il contesto `SUCCESS` sull'esatta coppia base/head; per DES restano obbligatori anche `DES / pre-merge exact base-head` e `validate`.
- Solo l'owner esegue merge, attivazione ruleset, chiusura delle PR superseded e modifiche alle identità autorizzate.

## 5. Attribuzioni secondarie ed esecutore

- Nei commit interni non sono ammessi trailer di co-autoria (`Co-authored-by`, `Co-author`, `Co-committer`, `Co-committed-by` e varianti con spazi).
- L'esecutore effettivo del lavoro (agente, modello, macchina) si dichiara nel manifest di attribuzione o nel handoff, non alterando autore/committer Git.
- Gli agenti autorizzati operano con l'identità Git owner canonica; il modello e la macchina non modificano l'identità.

## 6. Incidenti e superseded

- Un commit con associazione account non autorizzata non entra in `main`; non si corregge riscrivendo la storia di `main` né con force-push su `main`.
- Si prepara una nuova branch/PR Draft pulita dal `main` corrente, preservando il contenuto legittimo, con riferimento alla PR originale; la chiusura della PR originale come superseded è una decisione owner successiva alla verifica della sostitutiva.
- La PR DataBrag #52 resta HOLD e non va chiusa dagli agenti.

## 7. Evidenza minima da riportare

Per ogni operazione: repository, branch, base e head completi, esito dei controlli locali (`--repo`, `--range`, `--commit --github-repo`), esito hosted (run/job o `NOT_RUN`/`BLOCKED`), eventuali eccezioni e rollback. Le protezioni sono attive e verificate in lettura; ogni nuova installazione o modifica richiede comunque verifica owner prima di essere dichiarata attiva.

## 8. Stato attivazione, rollback e qualificazione

- **Installazione e conformità:** verificate per tutte le otto repository; policy Actions e ruleset corrispondono ai payload approvati, le protezioni preesistenti sono preservate e non risultano deroghe temporanee, duplicati o configurazioni orfane.
- **Rollback e ripresa:** owner-only, circoscritto alla repository, con checkpoint per repository. Le risorse `reuse_external` non vengono mai ripristinate o eliminate; il ripristino/eliminazione del ruleset posseduto e la cancellazione della policy posseduta richiedono ID, stato e hash verificati. Se un ruleset esterno o preservato mantiene attivo il required check, la policy posseduta necessaria viene preservata e l'esito è parziale distinto. Un fallimento del ripristino ruleset preserva la policy necessaria e dichiara rollback fallito; prima di ogni mutazione si ripete il fresh guard e un drift produce HOLD senza sovrascrittura. Le risorse `beerbelgio` includono il ruleset additivo con bypass del solo Integration `6154439` e `Recovery profile protection` `29214033`.
- **Qualificazione:** DES ed Email Signatures preservano le qualificazioni già accettate. Le sei repository satellite e la pubblicazione naturale Recovery Publisher su `beerbelgio` restano `PENDING_NATURAL_QUALIFICATION`: richiedono una prima operazione reale successiva all'attivazione, senza eventi artificiali. I caller legacy `mc01-attribution.yml` di `b4-m4l`, `index-html` e `beerbelgio.github.io` sono stati ritirati con le PR #18 (merge `9efb95396e38616dc786fe6f27b268d85d047836`), #41 (`72bf3c91306634baf790ddd7cfabe6ab6eaf08a5`) e #8 (`46f1f114764faa7030c405bc98caca92cbacea54`) perché non arruolati e privi di consumer; il gate `attribution / authorized identity` resta attivo e invariato su tutte le otto repository. Le policy Actions orfane `29957`, `30575` e `30573` sono state rimosse con backup e readback HTTP 404; documentazione storica `.des/MC01-NOTICE.md`, manifest, frontier, `mc01-controlled-receipt.yml`, `recovery-notification.yml` e il componente MC01 centrale in DES sono preservati. Le qualificazioni naturali ancora pendenti restano `PENDING_NATURAL_QUALIFICATION`. La finalizzazione post-merge B4 ha richiesto la correzione del riconoscimento evento Pages `dynamic` rispetto ai workflow DES `push`, con ripresa `--resume-post-merge` idempotente e read-only su GitHub.
