# winREC / Window Recorder — Prossimi passi

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Next action WR-001: define the next winREC mandate (owner MATTE, TO_PREPARE, LOW).
>
> Proposed micro-gate: count → record → buffer → writewave chain, with a known signal and the buffer verified before export. Do not repeat the marker tests without first qualifying the recorder.
>
> Controlled capture gate: STOP transport, known non-zero float signal, observe ARM/sync and at least two direct samples in the buffer before writewave; single export only after a positive buffer, comparing RIFF and payload. A specific GO is required.
<!-- plain:end -->

## Azione immediata — WR-001 / Definizione del prossimo mandato winREC
- **Owner:** MATTE · **Stato:** TO_PREPARE · **Priorità:** LOW.

WR-001 — micro-gate catena count~/record~/buffer~/writewave con prova segnale noto e buffer prima dell’export; non ripetere marker senza qualificare recorder.

Non costituisce GO esecutivo. Verificare lo stato corrente e le autorizzazioni prima di agire.

### Gate cattura controllata

Trasporto STOP; segnale float noto nonzero, osservare ARM/sync e almeno due campioni diretti nel buffer prima del writewave; export unico solo dopo buffer positivo, confrontare RIFF/payload. Isolare cattura da writer; nessun nuovo marker o playback musicale, nessun tuning retroattivo. Gate e prova reale richiedono GO specifico.
