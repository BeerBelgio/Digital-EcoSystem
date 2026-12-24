---
project: "Window Recorder"
phase: "UNVERIFIED"
work_state: "TO_PREPARE"
next_owner: "MATTE"
priority: "LOW"
effort: "S"
observed_at: "2026-12-23"
build_ref: "Ricerca Gate B REV2 LAB; nessun dispositivo autonomo"
next_action: "WR-001 — Definizione del prossimo mandato winREC (cattura controllata PASS)"
---

## Ripresa 23/12/2026
G1-TIME-MARKERS ricostruito dal metodo congelato e dal device sorgente recuperato (31 oggetti/21 cavi).
Nuova prova: `MARKERS_PARTIAL`, accettato dall'owner (A). Il jitter residuo è sub-vector (~0,7 ms),
non cumulativo: su 28 quarti lo scarto è −1 campione, nessuna deriva di rate. Prerequisito operativo:
`buffer~` allineato al clock MSP prima dell'ARM. Evidenze e manifest nel progetto winREC.
WR-001 cattura controllata a segnale noto: PASS (buffer positivo prima dell'export, unico export, RIFF/payload coerenti).

# winREC / Window Recorder — Stato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-24
>
> The known-signal recording passed on 23 December. The owner accepted partial marker timing with bounded jitter. WR-001 remains open only to define the next assignment. No standalone device has been released.
<!-- plain:end -->

**Baseline documentale:** 23/12/2026 (checkpoint, non verifica live attuale). **Build:** UNVERIFIED · ricerca. **Stato lavoro di riferimento:** TO_PREPARE.

Nessun device autonomo rilasciato. Gate A PASS_ALS_STATIC_P03; Gate B acquisizione scoped PASS, metodo relativo FAIL e ancora assoluta BLOCKED. G1-TIME-MARKERS ricostruito il 23/12: MARKERS_PARTIAL accettato (jitter sub-vector non cumulativo); nessuna deriva misurata. WR-001 cattura controllata a segnale noto PASS.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** NON VERIFICATA.
