# winREC / Window Recorder — Prossimi passi

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-24
>
> The known-signal recording passed on 23 December. The owner accepted partial marker timing with bounded jitter. WR-001 remains open only to define the next assignment. No standalone device has been released.
<!-- plain:end -->

## Azione immediata — WR-001 / Definizione del prossimo mandato
- **Owner:** MATTE · **Stato:** TO_PREPARE · **Priorità:** LOW.

WR-001 cattura controllata a segnale noto: **PASS** il 23/12/2026 (buffer positivo prima dell’export, unico export, RIFF/payload coerenti; dettagli nel progetto winREC). Catena marker qualificata il 23/12 (`MARKERS_PARTIAL` accettato, jitter sub-vector non cumulativo). Prerequisito operativo dichiarato: SR concordante (`buffer~` allineato al clock MSP).

Prossimo passo: definire il prossimo mandato tecnico con l’owner. Non costituisce GO esecutivo.

### Gate cattura controllata (eseguito 23/12/2026: PASS)

Trasporto STOP; SR concordante; segnale float noto nonzero; buffer letto prima del `writewave`; unico export solo a buffer positivo; RIFF/payload confrontati. Nessun playback musicale, nessun tuning retroattivo.
