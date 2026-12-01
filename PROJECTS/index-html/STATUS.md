---
project: "INDEX HTML"
phase: "FINAL"
work_state: "TO_PREPARE"
next_owner: "MATTE"
priority: "MEDIUM"
effort: "S"
observed_at: "2026-12-01"
build_ref: "0.22.1 FINAL + INDEX Benchmark 0.4.0 CANDIDATE"
next_action: "INDEX-002 — Valutare il mandato CF-001"
---

# INDEX HTML — Stato

**Baseline documentale:** 01/12/2026. **Build:** 0.22.1 FINAL; INDEX Benchmark 0.4.0 CANDIDATE. **Stato lavoro:** TO_PREPARE.

[Release 0.22.1](https://github.com/BeerBelgio/index-html/releases/tag/0.22.1). PR [#16](https://github.com/BeerBelgio/index-html/pull/16) OpenMosh, [#17](https://github.com/BeerBelgio/index-html/pull/17) integrazione, [#18](https://github.com/BeerBelgio/index-html/pull/18) QA, [#19](https://github.com/BeerBelgio/index-html/pull/19) benchmark ancora aperte alla verifica del 01/12. Il relay legacy è assente dal main e dagli head aggiornati #17–#19, ma presente nello head storico #16: verificare integrazione senza ripristino del relay prima della CI e del merge. 20 generatori e 38 FX nel catalogo candidato; cinque layer, API v2 provvisoria, toggle/choice. Nessuna nuova release.

QA-02.1: 1.402 acquisizioni storiche, 38/38 FX visibili almeno in una configurazione. Global Intel/M5 980/980 ciascuno; Serial 172/172 ciascuno; paired Intel 4/4. Dataset candidato: 2.308 record PASS, 58 revisioni, classificazione approvata (generatori 8 Light, 2 Moderate, 4 Heavy, 6 Intensive; FX 26/9/2/1). Risultati circoscritti a due ambienti e default FHD60; pipeline FPS non equivale a monitor FPS. [Dataset e metodologia](https://github.com/BeerBelgio/index-html/blob/7a4925af0fa053a01c99ac0dc6b96784a6558269/performance/COMPARISON.md).

Benchmark browser-local, export volontari, import maintainer; raccolta comunitaria automatizzata cancellata. UI #19 REVIEW / HOLD MERGE, collaudo visivo ancora da completare. Le componenti mature #16–#18 possono essere integrate separatamente dopo i rispettivi gate, senza attendere la UI del benchmark. CI e Pages HTTPS da verificare. Doppio FX nello stesso layer HOLD.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** GitHub Release 0.22.1.
