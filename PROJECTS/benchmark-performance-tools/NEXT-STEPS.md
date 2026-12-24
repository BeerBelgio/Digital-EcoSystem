# Bench4B — Prossimi passi

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-24
>
> Bench4B 0.4.4 remains a candidate. The guided A/B design was prepared on 22 December. The next step is to define the implementation scope and tests. Implementation still needs approval.
<!-- plain:end -->

## Azione immediata — BENCH-001 / Preparare il mandato esecutivo P2-C2 per il confronto A/B
- **Owner:** MATTE / ECHO · **Stato:** TO_PREPARE · **Priorità:** UNVERIFIED.

BENCH-001 — P2-C2: design pronto. Definire perimetro e prove G0–G9 prima di richiedere il via libera all’implementazione. Preservare Single, P2-C1 e rollback.

Non costituisce GO esecutivo. Verificare lo stato corrente e le autorizzazioni prima di agire.

### Specifica P2-C2 consolidata

Observer Single | A/B Compare; selezione processo una volta, Record A 60 s, modifica manuale, Record B 60 s, conferma condizioni; confronto CPU per-core/RAM mediana/MAD/copertura, solo sessioni VALID; import A/B secondario, unico Save senza overwrite dei raw, rapporto distinto. Offline, nessun controllo automatico Live; conservare Single, identità processo e schema, rollback 0.4.4. Nessuna causalità per device; P3–P5 fuori perimetro.
