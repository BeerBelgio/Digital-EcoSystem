# winREC / Window Recorder — Prossimi passi

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> WR-001 closed (23/12): the known-signal controlled capture PASSED - buffer verified positive before a single export, RIFF and payload consistent. The marker chain is also qualified: residual jitter is sub-vector and non-accumulating, accepted by the owner. Enforce sample-rate concordance (buffer aligned with the MSP clock) before ARM.
>
> Next action: define the next technical mandate (owner MATTE).
<!-- plain:end -->

## Azione immediata — WR-001 / Definizione del prossimo mandato
- **Owner:** MATTE · **Stato:** TO_PREPARE · **Priorità:** LOW.

WR-001 cattura controllata a segnale noto: **PASS** il 23/12/2026 (buffer positivo prima dell’export, unico export, RIFF/payload coerenti; dettagli nel progetto winREC). Catena marker qualificata il 23/12 (`MARKERS_PARTIAL` accettato, jitter sub-vector non cumulativo). Prerequisito operativo dichiarato: SR concordante (`buffer~` allineato al clock MSP).

Prossimo passo: definire il prossimo mandato tecnico con l’owner. Non costituisce GO esecutivo.

### Gate cattura controllata (eseguito 23/12/2026: PASS)

Trasporto STOP; SR concordante; segnale float noto nonzero; buffer letto prima del `writewave`; unico export solo a buffer positivo; RIFF/payload confrontati. Nessun playback musicale, nessun tuning retroattivo.
