<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/brand/des-wordmark-dark.svg">
    <img alt="DES — Digital EcoSystem" src="./assets/brand/des-wordmark-light.svg" width="360">
  </picture>
</h1>

The operating memory of the BeerBelgio digital ecosystem.

Not a place to duplicate everything I do, but a place to preserve everything I cannot afford to forget.

Il DES coordina la conoscenza, gli standard e l'evoluzione dei progetti indipendenti. Non ospita necessariamente il loro codice. La Control Room descrive lo stato; il Garden interpreta la crescita.

## Orientamento

- [Foundation](FOUNDATION/README.md): standard creativi e tecnici.
- [Governance](AGENTS.md): autorità, metodo e limiti.
- [Rights & Licensing](SYSTEM/RIGHTS.md): metodo comune, registro delle licenze di tutti i prodotti e perimetri di distribuzione.
- [Projects](PROJECTS/README.md): stato e prossime decisioni.
- [Architecture](ARCHITECTURE/DES-PUBLIC-ARCHITECTURE.md): responsabilità e confini.
- [Research](RESEARCH/README.md): conoscenza acquisita, studi aperti.
- [Changelog](CHANGELOG.md): evoluzione del sistema.

**Edizione documentale 0.5.0 · governance 0.4.1 vigente, revisione 0.4.2 candidata.** [Release DES 0.4.0](https://github.com/BeerBelgio/Digital-EcoSystem/releases/tag/0.4.0) pubblicata il 01/12/2026; Attribution Policy 1.0 attiva e primo gate ordinario verificato. Continuità storica e prima adozione circoscritta accettate in privato; nessun trasferimento delle evidenze. La Control Room deriva dai diari dei progetti, non da una nuova acquisizione produttiva. DESp resta congelato e le Actions storiche disabilitate. Dal 08/12/2026 [Spatophillium è LIVE](https://github.com/BeerBelgio/BeerBelgio/commit/a5fdf5efb481cafb630a893384ae0e2f883727a7): primo ciclo produttivo assistito DES / DataBrag / DiGEST; dal 10/12 MO01 automatico LIVE per MERGES. Al [checkpoint R2 del 14/12](PROJECTS/databrag/STATUS.md#checkpoint-14122026--r2-live-restored), MERGES 133 e COMMITS 1396 sono in BASELINE_DELTA. COMMITS generation 2, quattro aggregati FROZEN e due FULL. Il Garden aggiornato è stato accettato e il relay DES ripristinato. RELEASES 19 FROZEN. La release documentale 0.5.0 è proposta, non pubblicata. La [M4L Foundation](FOUNDATION/M4L/M4L-FOUNDATION.md) recepisce la direzione di indipendenza implementativa approvata; nessuna modifica dei device o dei diritti implicita. Per le condizioni applicabili vedere [LICENSE](LICENSE.md) e [NOTICE](NOTICE.md).


<!-- DES:DASHBOARD:START -->
## 01 / WORK QUEUE

**Ready for Codex: 1 · Echo review: 0 · Matte testing: 0 · In pausa: 2**

Tutte le attività aperte, ordinate per priorità, progetto e ID. UNVERIFIED indica una priorità non ancora assegnata; non viene ereditata dal progetto.
**DONE riguarda il perimetro chiuso; FINAL riguarda una build. I gate tecnici rimangono distinti.**

| Priorità | Stato | ID / scheda | Progetto | Prossimo responsabile | Effort | Prossima azione |
|---|---|---|---|---|---|---|
| HIGH | In pausa | [BRIDGE-003](PROJECTS/bridge/NEXT-STEPS.md) | [Bridge](PROJECTS/bridge/STATUS.md) | MATTE / ECHO | — | Diritti e decisione di distribuzione |
| MEDIUM | Pronto per Codex | [BRIDGE-011](PROJECTS/bridge/NEXT-STEPS.md) | [Bridge](PROJECTS/bridge/STATUS.md) | CODEX | UNVERIFIED | Qualificare history per istanza con Feedback e Melt |
| MEDIUM | Da preparare | [INDEX-002](PROJECTS/index-html/NEXT-STEPS.md) | [INDEX HTML](PROJECTS/index-html/STATUS.md) | MATTE → CODEX | S | Valutare il mandato CF-001 |
| LOW | Da preparare | [WR-001](PROJECTS/window-recorder/NEXT-STEPS.md) | [Window Recorder](PROJECTS/window-recorder/STATUS.md) | MATTE | S | Definizione del prossimo mandato winREC |
| UNVERIFIED | Da preparare | [BENCH-001](PROJECTS/benchmark-performance-tools/NEXT-STEPS.md) | [Benchmark & Performance Tools](PROJECTS/benchmark-performance-tools/STATUS.md) | MATTE / ECHO | UNVERIFIED | progettazione P2-C2 A/B guidata dentro Observer |
| UNVERIFIED | Da preparare | [COT-003](PROJECTS/consequence-of-time/NEXT-STEPS.md) | [CONSEQUENCE OF TIME](PROJECTS/consequence-of-time/STATUS.md) | MATTE / ECHO | UNVERIFIED | Preparare R0 audit stock e percorso originale |
| UNVERIFIED | Da preparare | [DATABRAG-002](PROJECTS/databrag/NEXT-STEPS.md) | [DataBrag](PROJECTS/databrag/STATUS.md) | ECHO | UNVERIFIED | Preservare R2 LIVE e i gate residui |
| UNVERIFIED | In pausa | [DIGEST-002](PROJECTS/digest/NEXT-STEPS.md) | [DiGEST](PROJECTS/digest/STATUS.md) | MATTE / ECHO | UNVERIFIED | Preservare il consumer R2 qualificato |

## 02 / PROJECT STATUS

Sintesi leggibile senza troncature; apri la scheda del progetto per build, evidenze e limiti completi. La fase riguarda la build corrente, non necessariamente il prodotto pubblico.

| Progetto | Baseline / build in corso | Fase · Owner |
|---|---|---|
| [**Bridge**](PROJECTS/bridge/STATUS.md) | **FINAL:** Nessuna release FINAL<br>**In corso:** 1.3 Testing · Stateless Controls & Color (M5) | CANDIDATE · CODEX |
| [**Firme email**](PROJECTS/email-signatures/STATUS.md) | **FINAL:** Release 0.1.2<br>**In corso:** 0.1.2 FINAL | FINAL · MATTE |
| [**INDEX HTML**](PROJECTS/index-html/STATUS.md) | **FINAL:** Release 0.25.0<br>**In corso:** 0.26.0 CANDIDATE + INDEX Benchmark 0.4.2 · checkpoint accettato | CANDIDATE · MATTE |
| [**B4~M4L**](PROJECTS/b4-m4l/STATUS.md) | **FINAL:** Release 0.13.3<br>**In corso:** 0.13.3 FINAL | FINAL · MATTE |
| [**HUB / sonoDGTL**](PROJECTS/hub-sonodgtl/STATUS.md) | **FINAL:** Release 1.4.0<br>**In corso:** 1.4.0 FINAL | FINAL · MATTE |
| [**Window Recorder**](PROJECTS/window-recorder/STATUS.md) | **FINAL:** Da verificare<br>**In corso:** Ricerca Gate B REV2 LAB | UNVERIFIED · MATTE |
| [**Benchmark & Performance Tools**](PROJECTS/benchmark-performance-tools/STATUS.md) | **FINAL:** Nessuna release FINAL<br>**In corso:** 0.4.4 CANDIDATE | CANDIDATE · MATTE / ECHO |
| [**CONSEQUENCE OF TIME**](PROJECTS/consequence-of-time/STATUS.md) | **FINAL:** Nessuna release FINAL<br>**In corso:** 0.1.7 CANDIDATE | CANDIDATE · MATTE / ECHO |
| [**DataBrag**](PROJECTS/databrag/STATUS.md) | **FINAL:** Nessuna release FINAL pubblicata<br>**In corso:** FC08 · pre-release 0.9.0 / MC01 R2 LIVE | CANDIDATE · ECHO |
| [**DiGEST**](PROJECTS/digest/STATUS.md) | **FINAL:** Nessuna release FINAL pubblicata<br>**In corso:** FC08 · pre-release 0.15.0 / MC01 R2 LIVE | STAGING · MATTE / ECHO |

## 03 / RECENT ACTIVITY

Ultimo evento documentato per progetto; eventi dello stesso giorno non sono ordinati cronologicamente tra loro.

- **2026-12-14 · [DataBrag](PROJECTS/databrag/CHANGELOG.md)** — R2 LIVE ripristinato dopo recovery I3 / HTTP 503. COMMITS 1396, generation 2.
- **2026-12-14 · [DiGEST](PROJECTS/digest/CHANGELOG.md)** — Consumer R2 e Garden I3 accettati da DES e Matte.
- **2026-12-14 · [INDEX HTML](PROJECTS/index-html/CHANGELOG.md)** — Checkpoint 0.26.0 / Benchmark 0.4.2 accettato. 11 generatori ottimizzati, 4.046 osservazioni PASS e 58 revisioni classificat…
- **2026-12-11 · [Bridge](PROJECTS/bridge/CHANGELOG.md)** — BRIDGE-010 Stateless Controls & Color OWNER ACCEPTED su M5 Testing; nuova baseline di sviluppo, Mirror v1.0 preservato per r…
- **2026-12-10 · [B4~M4L](PROJECTS/b4-m4l/CHANGELOG.md)** — PR #9 integrata: HELP Bridge allineata ai checkpoint M5 di dicembre; Pages SUCCESS e H4 documentale accettato.
- **2026-12-01 · [CONSEQUENCE OF TIME](PROJECTS/consequence-of-time/CHANGELOG.md)** — Indipendenza implementativa approvata: mapper originale come percorso principale, COT-003 rimane aperta e R0 audit da prepar…
- **2026-11-24 · [Window Recorder](PROJECTS/window-recorder/CHANGELOG.md)** — G1-TIME-MARKERS-01 MARKERS_INCONCLUSIVE: WAV 4ch all-zero e RIFF incoerente; non prova timing. Prossimo gate cattura nota →…
- **2026-11-22 · [Benchmark & Performance Tools](PROJECTS/benchmark-performance-tools/CHANGELOG.md)** — P2-C2: direzione UX A/B guidata in Observer approvata, implementazione non autorizzata.

## 04 / DEVELOPMENT ACTIVITY

**10** progetti censiti · **8** attività aperte con ID · **10** schede con build_ref valorizzato · **4** progetti con una GitHub Release esplicita nei diari.

build_ref valorizzato è un indicatore documentale esistente, non un conteggio di build verificate. La definizione di artefatto identificato resta da approvare.

**Impronta fonti dashboard (SHA-256):** 55992167494d. Derivata dai tre diari operativi di ogni progetto e dal generatore; indipendente da HEAD e dai commit automatici.

Cicli di feedback, tempo di sviluppo e token: **non misurati**. Nessun dato privato viene esportato su profili pubblici.

> Dashboard derivata da PROJECTS/*/{STATUS,NEXT-STEPS,CHANGELOG}.md. Ultima data delle osservazioni: **2026-12-14**. Una data di osservazione non è una verifica runtime.

<!-- DES:DASHBOARD:END -->

## Publication status
The repository has been public since 1 December 2026. DataBrag and DiGEST have independent source pre-releases; their build phases remain unchanged. The dashboard release counter uses the FINAL reference in each diary, not all published pre-releases. The historical repository remains private. Its recovery has been completed and verified; it is temporarily frozen, with automatic workflows disabled by the owner and Garden publishing paused. The [profile description](https://github.com/BeerBelgio/beerbelgio/blob/main/ABOUT-GARDEN.md) now explains the current artwork and the intended ecosystem.

This documentary edition is independent of the DataBrag/DiGEST production cutover. The historical system retains its unmigrated responsibilities and recovery capability. The read-only attribution verification is separate from adoption, collection and Garden publication. At the 14 December R2 checkpoint, MERGES 133 and COMMITS 1396 are LIVE in BASELINE_DELTA. The first R2 owner dispatch stopped before acquisition on HTTP 503. A separately authorized cycle qualified COMMITS generation 2, rendered the Garden and passed technical and artistic review before the DES relay was restored. Standing 03 covers DES MERGES independently of COMMITS enrollment. Four counters remain frozen and two are FULL. RELEASES M3 is functionally accepted in sandbox, with full hosted cancellation NOT_RUN as a test limitation. Productive RELEASES is unauthorized. MC02 epoch and enrollment remain on HOLD. No extension of authority or interruption of the qualified service. See the [DataBrag](PROJECTS/databrag/STATUS.md) and [DiGEST](PROJECTS/digest/STATUS.md) diaries. See [licensing scope](LICENSE.md) for the applicable rights and exclusions.
