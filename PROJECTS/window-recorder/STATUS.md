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
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> **Event in brief:** WR-001 closed: controlled capture PASS. Next action: define the next technical mandate.
>
> There is no released standalone device: winREC is in research, with build UNVERIFIED.
>
> What has been verified: Gate A PASS_ALS_STATIC_P03; Gate B circumscribed acquisition PASS; controlled known-signal capture PASS (23/12).
>
> What is missing or failed: the relative method is FAIL and the absolute anchor is BLOCKED. G1-TIME-MARKERS was reconstructed on 23/12: MARKERS_PARTIAL with sub-vector, non-accumulating jitter, accepted by the owner; no rate drift was measured.
<!-- plain:end -->

**Baseline documentale:** 23/12/2026 (checkpoint, non verifica live attuale). **Build:** UNVERIFIED · ricerca. **Stato lavoro di riferimento:** TO_PREPARE.

Nessun device autonomo rilasciato. Gate A PASS_ALS_STATIC_P03; Gate B acquisizione scoped PASS, metodo relativo FAIL e ancora assoluta BLOCKED. G1-TIME-MARKERS ricostruito il 23/12: MARKERS_PARTIAL accettato (jitter sub-vector non cumulativo); nessuna deriva misurata. WR-001 cattura controllata a segnale noto PASS.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** NON VERIFICATA.
