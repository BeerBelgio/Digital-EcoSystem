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

**Edizione documentale e governance 0.4.0.** Aggiornamento della [prima release pubblica 0.3.0](https://github.com/BeerBelgio/Digital-EcoSystem/releases/tag/0.3.0), pubblicata il 01/12/2026; attivazione della policy di attribuzione subordinata alla verifica del merge owner; acquisizione e cutoff separati. Questa edizione descrive il nucleo pubblico del DES e i suoi standard. La Control Room deriva dai diari dei progetti, non da una nuova acquisizione produttiva. Il sistema precedente conserva le procedure e le evidenze storiche, con pubblicazione sospesa e checkpoint riconciliato; la migrazione delle responsabilità rimane da verificare; nessun cutover o workflow hosted è implicito nella pubblicazione documentale. Per le condizioni applicabili ai materiali di questo repository, vedere [LICENSE](LICENSE.md) e [NOTICE](NOTICE.md).


<!-- DES:DASHBOARD:START -->
## 01 / WORK QUEUE

**Ready for Codex: 0 · Echo review: 0 · Matte testing: 0 · In pausa: 1**

Tutte le attività aperte, ordinate per priorità, progetto e ID. UNVERIFIED indica una priorità non ancora assegnata; non viene ereditata dal progetto.
**DONE riguarda il perimetro chiuso; FINAL riguarda una build. I gate tecnici rimangono distinti.**

| Priorità | Stato | ID / scheda | Progetto | Prossimo responsabile | Effort | Prossima azione |
|---|---|---|---|---|---|---|
| HIGH | In pausa | [BRIDGE-003](PROJECTS/bridge/NEXT-STEPS.md) | [Bridge](PROJECTS/bridge/STATUS.md) | MATTE / ECHO | — | Diritti e decisione di distribuzione |
| MEDIUM | Da preparare | [BRIDGE-009](PROJECTS/bridge/NEXT-STEPS.md) | [Bridge](PROJECTS/bridge/STATUS.md) | MATTE / ECHO | UNVERIFIED | Preparare mandato FX history e moduli reali |
| MEDIUM | Da preparare | [INDEX-002](PROJECTS/index-html/NEXT-STEPS.md) | [INDEX HTML](PROJECTS/index-html/STATUS.md) | MATTE → CODEX | S | Valutare il mandato CF-001 |
| LOW | Da preparare | [WR-001](PROJECTS/window-recorder/NEXT-STEPS.md) | [Window Recorder](PROJECTS/window-recorder/STATUS.md) | MATTE | S | Definizione del prossimo mandato winREC |
| UNVERIFIED | Da preparare | [BENCH-001](PROJECTS/benchmark-performance-tools/NEXT-STEPS.md) | [Benchmark & Performance Tools](PROJECTS/benchmark-performance-tools/STATUS.md) | MATTE / ECHO | UNVERIFIED | progettazione P2-C2 A/B guidata dentro Observer |
| UNVERIFIED | Da preparare | [COT-003](PROJECTS/consequence-of-time/NEXT-STEPS.md) | [CONSEQUENCE OF TIME](PROJECTS/consequence-of-time/STATUS.md) | MATTE (eventuale risposta Ableton) / ECHO (tracciamento) | UNVERIFIED | Diritti stock Ableton/Max |
| UNVERIFIED | Da preparare | [DATABRAG-001](PROJECTS/databrag/NEXT-STEPS.md) | [DataBrag](PROJECTS/databrag/STATUS.md) | ECHO | UNVERIFIED | Valutare il pilot comparativo B06 INDEX |
| UNVERIFIED | Da preparare | [DIGEST-001](PROJECTS/digest/NEXT-STEPS.md) | [DiGEST](PROJECTS/digest/STATUS.md) | MATTE / ECHO | UNVERIFIED | Definire UX e perimetro del Playground creativo F0 |

## 02 / PROJECT STATUS

Sintesi leggibile senza troncature; apri la scheda del progetto per build, evidenze e limiti completi. La fase riguarda la build corrente, non necessariamente il prodotto pubblico.

| Progetto | Baseline / build in corso | Fase · Owner |
|---|---|---|
| [**Bridge**](PROJECTS/bridge/STATUS.md) | **FINAL:** Nessuna release FINAL<br>**In corso:** 1.3 Testing · CANDIDATE | CANDIDATE · MATTE / ECHO |
| [**Firme email**](PROJECTS/email-signatures/STATUS.md) | **FINAL:** Release 0.1.2<br>**In corso:** 0.1.2 FINAL | FINAL · MATTE |
| [**INDEX HTML**](PROJECTS/index-html/STATUS.md) | **FINAL:** Release 0.22.1<br>**In corso:** 0.22.1 FINAL + INDEX Benchmark 0.4.0 CANDIDATE | FINAL · MATTE |
| [**B4~M4L**](PROJECTS/b4-m4l/STATUS.md) | **FINAL:** Release 0.13.3<br>**In corso:** 0.13.3 FINAL | FINAL · MATTE |
| [**HUB / sonoDGTL**](PROJECTS/hub-sonodgtl/STATUS.md) | **FINAL:** Release 1.4.0<br>**In corso:** 1.4.0 FINAL | FINAL · MATTE |
| [**Window Recorder**](PROJECTS/window-recorder/STATUS.md) | **FINAL:** Da verificare<br>**In corso:** Ricerca Gate B REV2 LAB | UNVERIFIED · MATTE |
| [**Benchmark & Performance Tools**](PROJECTS/benchmark-performance-tools/STATUS.md) | **FINAL:** Nessuna release FINAL<br>**In corso:** 0.4.4 CANDIDATE | CANDIDATE · MATTE / ECHO |
| [**CONSEQUENCE OF TIME**](PROJECTS/consequence-of-time/STATUS.md) | **FINAL:** Nessuna release FINAL<br>**In corso:** 0.1.7 CANDIDATE | CANDIDATE · MATTE |
| [**DataBrag**](PROJECTS/databrag/STATUS.md) | **FINAL:** Nessuna release FINAL pubblicata<br>**In corso:** 0.8.0 CANDIDATE | CANDIDATE · ECHO |
| [**DiGEST**](PROJECTS/digest/STATUS.md) | **FINAL:** Nessuna release FINAL pubblicata<br>**In corso:** 0.13.0 STAGING / PARTIAL | STAGING · MATTE / ECHO |

## 03 / RECENT ACTIVITY

Ultimo evento documentato per progetto; eventi dello stesso giorno non sono ordinati cronologicamente tra loro.

- **2026-12-01 · [DataBrag](PROJECTS/databrag/CHANGELOG.md)** — Prima [pre-release sorgente 0.8.0](https://github.com/BeerBelgio/DataBrag/releases/tag/0.8.0) pubblicata, tag verificato su…
- **2026-12-01 · [DiGEST](PROJECTS/digest/CHANGELOG.md)** — Prima [pre-release sorgente 0.13.0](https://github.com/BeerBelgio/DiGEST/releases/tag/0.13.0) pubblicata, tag verificato su…
- **2026-12-01 · [INDEX HTML](PROJECTS/index-html/CHANGELOG.md)** — Audit delle PR #16–#19: catena dipendente, relay legacy assente dal main e dagli head aggiornati #17–#19; #16 conserva il ri…
- **2026-11-27 · [Bridge](PROJECTS/bridge/CHANGELOG.md)** — Ripresa dopo consolidamento INDEX; benchmark e rendering futuri distinti. Nessun aggiornamento device.
- **2026-11-24 · [Window Recorder](PROJECTS/window-recorder/CHANGELOG.md)** — G1-TIME-MARKERS-01 MARKERS_INCONCLUSIVE: WAV 4ch all-zero e RIFF incoerente; non prova timing. Prossimo gate cattura nota →…
- **2026-11-22 · [Benchmark & Performance Tools](PROJECTS/benchmark-performance-tools/CHANGELOG.md)** — P2-C2: direzione UX A/B guidata in Observer approvata, implementazione non autorizzata.
- **2026-11-20 · [B4~M4L](PROJECTS/b4-m4l/CHANGELOG.md)** — PR #8 allineamento documentale dopo navigazione Bridge/COT (#6/#7); HELP COT H4 accettato secondo owner, 0.1.7 device non pr…
- **2026-11-20 · [CONSEQUENCE OF TIME](PROJECTS/consequence-of-time/CHANGELOG.md)** — REV14 0.1.7: HELP H4 owner-reported PASS; COT-005 Intel 4/4 smoke riferito PASS. Nessuna distribuzione; COT-003 diritti stoc…

## 04 / DEVELOPMENT ACTIVITY

**10** progetti censiti · **8** attività aperte con ID · **10** schede con build_ref valorizzato · **4** progetti con una GitHub Release esplicita nei diari.

build_ref valorizzato è un indicatore documentale esistente, non un conteggio di build verificate. La definizione di artefatto identificato resta da approvare.

**Impronta fonti dashboard (SHA-256):** 906880699405. Derivata dai tre diari operativi di ogni progetto e dal generatore; indipendente da HEAD e dai commit automatici.

Cicli di feedback, tempo di sviluppo e token: **non misurati**. Nessun dato privato viene esportato su profili pubblici.

> Dashboard derivata da PROJECTS/*/{STATUS,NEXT-STEPS,CHANGELOG}.md. Ultima data delle osservazioni: **2026-12-01**. Una data di osservazione non è una verifica runtime.

<!-- DES:DASHBOARD:END -->

## Publication status
The repository has been public since 1 December 2026. DataBrag and DiGEST have independent source pre-releases; their build phases remain unchanged. The dashboard release counter uses the FINAL reference in each diary, not all published pre-releases. The historical repository remains private. Its recovery has been completed and verified; it is temporarily frozen, with automatic workflows disabled by the owner and Garden publishing paused. The [profile description](https://github.com/BeerBelgio/beerbelgio/blob/main/ABOUT-GARDEN.md) now explains the current artwork and the intended ecosystem.

This documentary edition is independent of the DataBrag/DiGEST production cutover. The historical system retains its unmigrated responsibilities and recovery capability until the owner explicitly approves the transition; its current public artwork remains unchanged. The read-only attribution verification is separate from adoption, collection and Garden publication; production credit remains disabled until its own acceptance gate. See [licensing scope](LICENSE.md) for the applicable rights and exclusions.
