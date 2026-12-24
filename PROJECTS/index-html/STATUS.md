---
project: "INDEX HTML"
phase: "FINAL"
work_state: "DONE"
next_owner: "MATTE"
priority: "MEDIUM"
effort: "S"
observed_at: "2026-12-24"
build_ref: "0.27.0 FINAL / Benchmark 0.4.2 (58 tool)"
next_action: "Nessuna attività aperta nel perimetro documentato."
---

# INDEX HTML — Stato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-24
>
> INDEX 0.27.0 FINAL has 20 generators and 42 FX. Benchmark 0.4.2 covers 58 historical revisions. INDEX-002 is closed. Cellular Field v1.6 fixes the Intel issue in the standalone file. Public catalogue integration needs its own check.
<!-- plain:end -->

## INDEX-002 chiusa · 23/12/2026

Su Intel UHD Graphics 630 con Chrome e ANGLE Metal, la precisione di `hash21` provocava discontinuità in Cellular Field v1.4 e v1.5. Su M5 la v1.5 era regolare. La [PR #36](https://github.com/BeerBelgio/index-html/pull/36) ha aggiunto `Cellular_Field-v1.6.html` con hash stabile, vignetta corretta (`1.0 - smoothstep(0.20, 1.25, x)`) e valore iniziale di Membrane pari a 5.

## Distribuzione · 24/12/2026

Il catalogo pubblico su main selezionava ancora la v1.5 alla verifica del 24/12. Controllare anteprima, Playground e download dopo l’integrazione. Il Benchmark 0.4.2 conserva i dati della v1.5. La diagnosi Intel rimane chiusa.

## Checkpoint 16/12/2026 — 0.27.0 FINAL

[Release 0.27.0 — Advanced FX Engine](https://github.com/BeerBelgio/index-html/releases/tag/0.27.0) pubblicata il 16/12/2026, tag e main `9fb05db74e4308515f12ff3fe457a9d3240436cf` identici. [Release 0.26.0](https://github.com/BeerBelgio/index-html/releases/tag/0.26.0) pubblicata il 15/12; il nuovo ciclo introduce Ink Fade, Motion Mask, Datamosh e Tracking (massimo 48 target), 20 GEN e 42 FX, editorial v13 (62 tool e 424 controlli). [Note AFE](https://github.com/BeerBelgio/index-html/blob/9fb05db74e4308515f12ff3fe457a9d3240436cf/docs/releases/0.27.0.md) conservano l'intestazione candidata precedente alla promozione. Standalone RC2 12/12 Intel e M5; AFE-MQ-01 408 controlli funzionali PASS, 482/524 confronti pixel PASS e 42 REVIEW (21 duplicati); regressione finale 82/82 exact. Motion Mask I2 con riserva M5 accettata, non parità universale; limite texture 128 MiB, context loss non integralmente qualificato. Generator v1.0, BG e Dual FX preservati. Benchmark 0.4.2 resta a 58 tool e 4.046 osservazioni; i test AFE non sono misure Benchmark. MC02 NO_CREDIT, porting Bridge separato.

La release 0.27.0 è la prima milestone R2 adottata nel [checkpoint DataBrag](../databrag/STATUS.md#checkpoint-16122026--mc01-releases-live), con receipt originale e incremento RELEASES +1; 0.26.0 resta alternativa NO_CREDIT. Nessuna altra release INDEX necessaria per questo checkpoint.

## Checkpoint 14/12/2026 — 0.26.0 e Benchmark 0.4.2

Checkpoint accettato sul [main INDEX](https://github.com/BeerBelgio/index-html/tree/577ceccdf31dc99c8ea8d0d1d546263b117c49d2). [PR #30](https://github.com/BeerBelgio/index-html/pull/30) integra undici generatori ottimizzati accettati dall’owner, dieci WebGL1 e uno Canvas2D. Contratto generatori v1.0, compositor, Dual FX e 38 FX preservati. La qualifica M5 comprende 50/50 blocchi e la conferma Sticky Plants 8/8 a 60 fps, zero slot mancati in quel supplemento. L’intermittenza di cadence nelle successive misure Global resta oggetto di indagine. I risultati valgono nel perimetro qualificato. [Note e identità delle revisioni](https://github.com/BeerBelgio/index-html/blob/577ceccdf31dc99c8ea8d0d1d546263b117c49d2/docs/releases/0.26.0.md).

[PR #32](https://github.com/BeerBelgio/index-html/pull/32) consolida Benchmark 0.4.2 e il [dataset](https://github.com/BeerBelgio/index-html/blob/577ceccdf31dc99c8ea8d0d1d546263b117c49d2/performance/README.md) con **4.046 osservazioni PASS** su sette run e **58 revisioni correnti classificate**. Dei Global LIVE da 8 s, Intel 978/980 con due caricamenti falliti esclusi tramite import parziale esplicito, M5 980/980. Perimetro Legacy / NO_CREDIT, senza nuova epoch o enrollment MC02. L’integrazione su main e la disponibilità Pages sono distinte dalla release formale. Ultima release FINAL 0.25.0. Pubblicazione 0.26.0 separata.

**Checkpoint 13/12/2026 — MC02 producer.** [PR #29](https://github.com/BeerBelgio/index-html/pull/29) integrata dall'owner, AG-04 accettato; merge `d4a4159863f3e9b2c230a2d0245cac5a2c772e4e`, [Pages](https://github.com/BeerBelgio/index-html/actions/runs/49108744399) SUCCESS. Runner locale A/B opzionale e additivo, distinto dal benchmark pubblicato; admission REV3 e cross-check sintetico con DataBrag accettati per esiti conclusivi alternativi PASS/FAIL, replay senza duplicati. Preflight filesystem/toolchain Intel e M5 accettato, non prova una nuova sessione WebGL2. Nessuna nuova sessione autentica, epoch o credito MC02. OPT-014 e sviluppo creativo ordinario NO_CREDIT; nessuna attesa dell'epoch per il lavoro INDEX. Al checkpoint del 13/12 i riferimenti di rilascio erano 0.25.0 FINAL e Benchmark 0.4.0 FINAL.

## Storico del 10/12/2026

**Baseline documentale:** 10/12/2026. **Build:** 0.25.0 FINAL; INDEX Benchmark 0.4.0 FINAL. **Stato lavoro:** TO_PREPARE.

[Precedente release 0.23.0](https://github.com/BeerBelgio/index-html/releases/tag/0.23.0), tag verificato sul [main](https://github.com/BeerBelgio/index-html/tree/84a4f98e7d17ece7f05633d69984bac21523f828), [#16](https://github.com/BeerBelgio/index-html/pull/16) OpenMosh, [#17](https://github.com/BeerBelgio/index-html/pull/17) integrazione, [#18](https://github.com/BeerBelgio/index-html/pull/18) QA, [#19](https://github.com/BeerBelgio/index-html/pull/19) benchmark e [#20](https://github.com/BeerBelgio/index-html/pull/20) release integrate. Relay legacy assente dal tree finale. 20 generatori originali e 38 FX OpenMosh MIT con provenienza esterna preservata; cinque layer, API FX v2 provvisoria, toggle/choice. Contratto generatori v1.0 invariato.

[Release 0.25.0 — Editorial Completion, Background & Dual FX](https://github.com/BeerBelgio/index-html/releases/tag/0.25.0) FINAL / OWNER ACCEPTED; main/tag `81cf40aa1195c562eef03cb6e01339b526c81cdc`, tree `fe1ba809bbb1be11250c006ac6c0c324a49edb45`, head qualificato `a9b41df8c36b0f0a52b66015fdcf7c7e67453dc7`. PR #21–#25 integrate, [CI finale 48612237934](https://github.com/BeerBelgio/index-html/actions/runs/48612237934) e [Pages 48612400962](https://github.com/BeerBelgio/index-html/actions/runs/48612400962) SUCCESS. Solo main e nessuna PR aperta al checkpoint. Candidata 0.24.0 superata senza release intermedia. Le [note di consolidamento](https://github.com/BeerBelgio/index-html/blob/81cf40aa1195c562eef03cb6e01339b526c81cdc/docs/releases/0.25.0.md) conservano l'intestazione candidate anteriore alla promozione; il tag e la release ufficiale attestano la FINAL.

Editorial Completion, INDEX-BG-001 e INDEX-DUAL-FX-001/FIX01 conclusi: overlay editoriale inglese per 58 tool e 393 controlli, background opzionale sotto i cinque layer (OFF iniziale, stato di sessione), due FX WebGL2 seriali per layer con parametri, Wet e history indipendenti, sostituzione non distruttiva, rimozione e reset selettivi, UI A/B a tutta larghezza. Nove prove BG Intel e tre verifiche FIX01 LIVE accettate secondo owner; M5 BG manuale NOT_RUN, hardware Dual FX non specificato. Nessuna nuova acquisizione prestazionale nativa. Benchmark Gate 102/102, Editorial 28/28, Dual FX 21/21, Experimental A/B e inizializzazione HTTPS PASS documentati. Intermittenza B1 software cadence-accounting: FAIL iniziale, PASS al retry senza modifica, causa non accertata. Creatività dei 20 generatori e 38 FX invariata; contratto generatori v1.0 preservato, FX API v2 provvisoria.

QA-02.1: 1.402 acquisizioni storiche, 38/38 FX visibili almeno in una configurazione. Global Intel/M5 980/980 ciascuno; Serial 172/172 ciascuno; paired Intel 4/4. Dataset accettato: 2.308 record PASS, 58 revisioni, classificazione approvata (generatori 8 Light, 2 Moderate, 4 Heavy, 6 Intensive; FX 26/9/2/1). Risultati circoscritti a due ambienti e default FHD60; pipeline FPS non equivale a monitor FPS. [Dataset e metodologia](https://github.com/BeerBelgio/index-html/blob/7a4925af0fa053a01c99ac0dc6b96784a6558269/performance/COMPARISON.md).

Benchmark 0.4.0 FINAL, browser-local, export volontari, import maintainer; raccolta comunitaria automatizzata cancellata. UI accettata, gate integrazione 92/92 documentato; nessuna nuova matrice o prova A/B implicita. Compatibilità Bridge/FX e parità GPU/browser estesa non certificate. Dual FX nello stesso layer è accettato in INDEX 0.25.0, non in Bridge. Al 10/12 la causa di CF-001 era ancora da identificare. La diagnosi del 23/12 è riportata sopra. Il ciclo release INDEX è concluso; ottimizzazione e nuovi strumenti sono direzioni successive.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** GitHub Release 0.27.0.
