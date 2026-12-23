# Bench4B — Prossimi passi

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Next action BENCH-001: design the guided A/B comparison inside Observer (P2-C2). The UX direction is approved, but mandate and implementation are not authorized.
>
> Consolidated specification: the process is chosen once, A is recorded for 60 s, it is changed by hand, B is recorded for 60 s, the conditions are confirmed; per-core CPU, median/MAD RAM and coverage are compared, VALID sessions only. Offline, no automatic control of Live, with a single Save that does not overwrite the raw data.
>
> Preserve Single, P2-C1 and the 0.4.4 rollback. No causality per device; P3–P5 out of scope.
<!-- plain:end -->

## Azione immediata — BENCH-001 / progettazione P2-C2 A/B guidata dentro Observer
- **Owner:** MATTE / ECHO · **Stato:** TO_PREPARE · **Priorità:** UNVERIFIED.

BENCH-001 — P2-C2: direzione UX Single | A/B Compare approvata; mandato e implementazione non autorizzati. Preservare Single, P2-C1 e rollback.

Non costituisce GO esecutivo. Verificare lo stato corrente e le autorizzazioni prima di agire.

### Specifica P2-C2 consolidata

Observer Single | A/B Compare; selezione processo una volta, Record A 60 s, modifica manuale, Record B 60 s, conferma condizioni; confronto CPU per-core/RAM mediana/MAD/copertura, solo sessioni VALID; import A/B secondario, unico Save senza overwrite dei raw, rapporto distinto. Offline, nessun controllo automatico Live; conservare Single, identità processo e schema, rollback 0.4.4. Nessuna causalità per device; P3–P5 fuori perimetro.
