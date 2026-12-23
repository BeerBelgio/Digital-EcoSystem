# Changelog — Window Recorder

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> History of the research gates from October to 23/12/2026.
>
> Latest event (23/12): G1-TIME-MARKERS reconstructed; MARKERS_PARTIAL with sub-vector, non-accumulating jitter, accepted by the owner. No rate drift measured. WR-001 known-signal controlled capture PASSED (buffer verified before a single export).
>
> Before: Gate A static ALS PASS, Gate B complete acquisition but relative method FAIL at phase edges and absolute BLOCKED, read-audit with READ_RESPONSE_PARTIAL. A failure does not cancel the synthetic I/O or ALS proofs already concluded in their scopes.
<!-- plain:end -->

Cronologia consolidata del progetto; non costituisce una nuova release o un conteggio di eventi acquisiti.

## 2026-12-23
- G1-TIME-MARKERS ricostruito dal metodo congelato e dal device sorgente recuperato (31 oggetti/21 cavi). Nuova prova: `MARKERS_PARTIAL` accettato dall'owner (A). Jitter sub-vector ~0,7 ms non cumulativo; span 28 quarti −1 campione, nessuna deriva. Prerequisito: `buffer~` allineato al clock MSP.
- WR-001 cattura controllata a segnale noto: PASS. CHECK.wav 5 s 4ch 44100; canali 1-3 noti costanti, pilota contiguo; buffer pre-export positivo, unico export, RIFF/payload coerenti.

## 2026-11-24
- G1-TIME-MARKERS-01 MARKERS_INCONCLUSIVE: WAV 4ch all-zero e RIFF incoerente; non prova timing. Prossimo gate cattura nota → buffer → WAV in STOP.

## 2026-11-20
- Stop prima di apertura ALS; nessun gate marker completato.

## 2026-11-19
- G1-READ-AUDIT-01: READ_RESPONSE_PARTIAL, correzione RX statica; G1-BOOT-01 bootstrap nativo circoscritto; nessuna nuova prova timing.

## 2026-11-18
- G1-DIAG e temporal anchor bloccati, dispatch e scheduler runtime non attestati.

## 2026-10-26
- Gate B REV2 acquisizione completa; metodo relativo FAIL ai bordi fase, assoluto BLOCKED. Decisioni D-10–D-14: performance ideale, taglio battute, range combinato, fine al prossimo frame, START/END manuali prioritari.

## 2026-10-25
- Gate buffer e co-sample: diagnostica, crash e preflight, non prova del rendering finale.

## 2026-10-24
- Gate A ALS statico PASS; DSP bloccato in import Set; ricerca timeline e sincronizzazione.

## 2026-10-23
- Gate automazione Live: review circoscritta, non certificazione encoder.

### Dettagli di verifica consolidati (non nuovi eventi)

- G1-TIME-MARKERS-01: playback unico oltre terzo marker; WAV 1.984.500 frame, quattro canali Float32 a 44,1 kHz, tutti i 7.938.000 campioni zero. RIFF extent eccedente 24 byte; lettura non distruttiva conferma zero. Non è misura del timing, né FAIL del timepoint. count~ pilota senza comando di avvio identificato staticamente; non spiega da solo lo zero integrale. Prossimo gate cattura nota a STOP, buffer prima di writewave, unico export condizionato; no nuovo playback marker prima di prova.
- G1-READ-AUDIT-01: cinque t a a producevano simbolo costante a; correzione grafo staticamente dimostrata. Nella derivata salvata nativamente READ_INPUT 1, TX 3, PREEMPT raw 1 in DIRECT/RX/display; OD/SIAI UNKNOWN, nessun PULSE/playback/DSP nella prova di ripresa. checkpreempt coerente con Overdrive per quella istanza, non prova precisione. La precedente prova manuale PULSE/READ avvenne dentro Live; non scambiarla per test soltanto in Editor.
- Conservare differenza fra STOP UI, TEST_BLOCKED, READ_RESPONSE_PARTIAL, FAIL_RELATIVE_COSAMPLE e BLOCKED_ABSOLUTE_ANCHOR. G1 BLOCKED_PREFLIGHT; nessuna promozione encoder o rendering offline. Il fallimento di un test non annulla le prove di I/O sintetico o ALS statico già concluse nei loro scope.
- Obiettivo storico: performance ideale e non screenshot della preview, taglio temporale alle battute richieste, range combinato e fine al prossimo frame, priorità START/END manuali; 4K60 target di rendering offline distinto dalle risoluzioni del catalogo INDEX.
