# winREC / Window Recorder — Prossimi passi

## Azione immediata — WR-001 / Definizione del prossimo mandato winREC
- **Owner:** MATTE · **Stato:** TO_PREPARE · **Priorità:** LOW.

WR-001 — micro-gate catena count~/record~/buffer~/writewave con prova segnale noto e buffer prima dell’export; non ripetere marker senza qualificare recorder.

Non costituisce GO esecutivo. Verificare lo stato corrente e le autorizzazioni prima di agire.

### Gate cattura controllata

Trasporto STOP; segnale float noto nonzero, osservare ARM/sync e almeno due campioni diretti nel buffer prima del writewave; export unico solo dopo buffer positivo, confrontare RIFF/payload. Isolare cattura da writer; nessun nuovo marker o playback musicale, nessun tuning retroattivo. Gate e prova reale richiedono GO specifico.
