---
project: "Benchmark & Performance Tools"
phase: "CANDIDATE"
work_state: "TO_PREPARE"
next_owner: "MATTE / ECHO"
priority: "UNVERIFIED"
effort: "UNVERIFIED"
observed_at: "2026-11-22"
build_ref: "0.4.4 CANDIDATE"
next_action: "BENCH-001 — progettazione P2-C2 A/B guidata dentro Observer"
---

## Ripresa 22/12/2026
HOLD rimosso dall'owner. Design P2-C2 pronto (`DESIGN-P2-C2.md`). Decisioni owner confermate:
1. persistenza A/B: reset a Single a ogni avvio;
2. tolleranza finestra 60 s: ± 1 campione, motivata e registrata;
3. formato rapporto: JSON machine-readable + Markdown leggibile; PDF solo su richiesta.
Prossimo gate: mandato esecutivo con ambito e gate G0–G9. Nessuna implementazione autorizzata da questa nota.

# Bench4B — Stato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> **Event in brief:** The benchmark is at candidate 0.4.4 and is to be prepared: the next step is BENCH-001, the design of the A/B comparison inside Observer.
>
> What works: the core is in C++17 with a C interface and a SwiftUI shell; on two Macs of different architectures, 24/24 real exports were run.
>
> What is not proven: the A/B comparisons on CONSEQUENCE OF TIME are descriptive, they do not prove causality per device, and repeatability has not been proven.
>
> There is no public FINAL release.
<!-- plain:end -->

**Baseline documentale:** 22/11/2026 (checkpoint, non verifica live attuale). **Build:** 0.4.4 CANDIDATE. **Stato lavoro di riferimento:** TO_PREPARE.

Core C++17/C ABI e shell SwiftUI; collaudo circoscritto su due architetture Mac: 24/24 export reali. Confronti A/B COT descrittivi, non causalità per device; ripetibilità non provata.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** Nessuna release pubblica FINAL attestata.
