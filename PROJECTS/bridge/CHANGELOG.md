# Changelog — Bridge

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> History from the October baseline to 01/12/2026. 1.3 Testing is sealed: 5 UI, adjacent Support, functional Intel accepted, while User Library and independent hash are not proven.
>
> Latest events: implementative independence approved (stock audit in the future B0, BRIDGE-003 open, no change to 1.3 nor B1 authorization); INDEX 0.23.0 / Benchmark 0.4.0 FINAL handoff with read-only B0 survey and local verification of the derivative still to be completed.
>
> The consolidated technical details are not new events: BRIDGE-006/007/008 accepted in their respective perimeters, API v2 `fragment-webgl2` not supported by the host, redistribution rights UNKNOWN.
<!-- plain:end -->

Cronologia consolidata del progetto; non costituisce una nuova release o un conteggio di eventi acquisiti.

## 2026-12-11

- BRIDGE-010 Stateless Controls & Color OWNER ACCEPTED su M5 Testing; nuova baseline di sviluppo, Mirror v1.0 preservato per rollback immediato. Quattro digest ammessi (Mirror, Channel Split, Grain, Duotone v1.0), 34 altri FX API v2 respinti.
- Handoff Bridge: riapertura ZIP CRC PASS e 49/49 hash runtime; 46→49 file, tre script modificati e tre HTML originali aggiunti. AMXD byte-identico, 89 voci registro Live preservate (87 funzionali, FPS nascosto, Stored Only Blob). Review Echo precedente: 155/155 checksum completo, 47/47 review, 49/49 candidata, baseline/rollback 46/46, ricostruzione 49/49, 18 gruppi B1 e cinque gruppi risorse, 11 coppie PNG verificate. Queste verifiche non costituiscono nuove prove GPU o Live.
- Adapter condiviso single-pass stateless: Channel Split choice e Speed, Grain toggle/choice e clock, Duotone due colori con alfa 1; dial numerici con label opzione e snapping nel controller e Node. Blend interno Grain distinto dal blend host. Nuovo triangolo fullscreen per FX API v2, shader invariati; primo esperimento a due triangoli FAIL (182 pixel oltre soglia) superato. Parity Chromium riferita da Codex: 28/28 a 320x180 e 640x360 con INDEX 0.23.0, massimo un livello RGBA8, MAE massima canale 0,0421875, zero pixel oltre soglia 2; 11 coppie PNG riesaminate da Echo. Nessun benchmark generale.
- Live M5 riferito da Codex: LOAD/pending, CLEAR, rifiuto non distruttivo, automazione/MIDI discreti, DEFAULT, picker e recall colori, Mod/Remote con LFO predisposto e cold recall. Archivio creativo: quattro revisioni HTML, una per digest, 75.117 byte, nessun runtime o candidato rifiutato. Matrice originale 20 PASS / 1 FAIL superato / 1 INCONCLUSIVE / 4 NOT_RUN; esito originale del gesto manuale Codex preservato, non riclassificato. Smoke Matte separato 5/5 PASS incluso mapping manuale LFO, attestazione owner.
- Intel PENDING; UPDATE/UPDATE ALL nativi con byte differenti, rete di sistema disattivata e nuova prova a due istanze NOT_RUN. LOAD con RENDER in primo piano resta limitazione Testing. Caption OPACITY visibile con dial nascosti, difetto cosmetico differibile. Rischio statico statelessFailure condiviso a parità di risoluzione, nessuna regressione nativa dimostrata; isolamento errori da considerare nei prossimi gate, piena qualifica seriale differita. Wet, history, multipass, serial FX, Dual FX e BG non qualificati. BRIDGE-003 PAUSED. Prossimo gate BRIDGE-011 Feedback poi Melt. Nessuna nuova FINAL.

### Checkpoint precedente dello stesso giorno — BRIDGE-009

- BRIDGE-009 Mirror v1.0 OWNER ACCEPTED su M5 Testing; nuova baseline di sviluppo, Project Resources preservata per rollback.
- Handoff Bridge: riapertura ZIP CRC PASS e 46/46 hash runtime corrispondenti; tre script modificati + HTML Mirror originale, 42 file invariati, AMXD byte-identico e 89 voci registro preservate. Diff forward/reverse verificati. Review Echo precedente: 119/119 completo, 30/30 review, forward/reverse 46/46 e 45/45, 18 gruppi B1 e cinque Project Resources, tre coppie PNG.
- Parity Chromium riferita da Codex: 14/14 confronti a 320x180 e 640x360 con INDEX 0.23.0, zero pixel differenti RGBA8 nelle condizioni provate. Matrice Codex 16 PASS / 1 INCONCLUSIVE / 3 NOT_RUN; smoke creativo Matte 5/5 PASS riferito. Le prove Echo, Chromium e Live hanno perimetri distinti; nessuna certificazione generale API v2/GPU.
- Live: primo salvataggio Set senza nome PROVISIONAL→ARCHIVED (Linking Nodes), dedup due istanze, cold recall Mirror da archivio copiato senza sorgente/pin locali con RENDER chiuso; automazione Amount, MIDI CC1, sostituzione, CLEAR, rifiuto shader invalido e isolamento RENDER. Timeout iniziale background INCONCLUSIVE; retry foreground PASS, stato attivo preservato. Limitazione Testing: LOAD con RENDER in primo piano.
- Solo Mirror ammesso; 37 altri FX API v2 respinti. Intel PENDING; UPDATE/UPDATE ALL nativi verso byte diversi e recall con rete di sistema disattivata NOT_RUN. Wet, history, multipass, serial FX, Dual FX e BG non qualificati. BRIDGE-003 PAUSED. Prossimo gate BRIDGE-010 Channel Split/Grain/Duotone v1.0. Nessuna nuova FINAL.

## 2026-12-10

- Project Resources accettata su M5 Testing come baseline di sviluppo.
- Il progetto Ableton archivia le revisioni HTML per SHA-256 nella cartella Bridge/Revisions. I Set senza nome usano un deposito provvisorio persistente. Il runtime Bridge si installa separatamente.
- Ripristinati DOWNLOAD, UPDATE e UPDATE ALL. Il download dal catalogo reale è stato provato in Live. L’aggiornamento verso byte diversi e UPDATE ALL concorrente sono stati verificati a livello componente.
- La review documenta 81/81 checksum del pacchetto completo, 21/21 della consegna di review e 45/45 file runtime. Ricostruzione e rollback dai diff verificati. Su Linux sono passati 18 gruppi di test dei componenti e cinque gruppi Project Resources. L’AMXD coincide con B1 e conserva 87 controlli Live funzionali, un gauge nascosto e uno Stored Only Blob.
- Il trasferimento M5 ha coperto il ricollegamento manuale e il cold recall di Cellular Field su L2. Il primo salvataggio nativo di un Set senza nome passa al pilot Mirror. BG globale approvato in roadmap.
- Raccordo [INDEX 0.25.0 FINAL](../index-html/STATUS.md): Background e Dual FX accettati in INDEX, censimento 38 manifest e direzione owner di allocazione dinamica condivisa anziché due banche rigide da sei. Nessuna nuova implementazione o qualifica Bridge, nessuna anticipazione Mirror o modifica BRIDGE-003.
- HELP pubblica allineata con [B4~M4L #9](https://github.com/BeerBelgio/b4-m4l/pull/9), Pages SUCCESS e H4 documentale OWNER ACCEPTED. Vedi [diario B4~M4L](../b4-m4l/CHANGELOG.md); nessun nuovo collaudo nativo o rilascio Bridge.

## 2026-12-08

- **B0 accettato.** Riconciliata la derivata FX/CLEAR C del 20 novembre. I 38 FX INDEX censiti rispettano i limiti host di 12 parametri e quattro colori per layer. FX API v2 è ancora da qualificare. Nell’inventario esaminato non è stata confermata alcuna derivazione stock Ableton incorporata e non è emersa una sostituzione sul percorso critico.
- **B1 accettato su M5 Testing.** Il preflight verifica il candidato prima di attivarlo. Con RENDER spento attende l’apertura volontaria. La revisione confermata è identificata per SHA-256. I 18 gruppi di test dei componenti e le prove Chromium/M5 coprono, nei rispettivi perimetri, pending e rifiuto, CLEAR/EMPTY, automazioni, MIDI, Remote/Mod e isolamento fra istanze. L’AMXD coincide con la derivata C. La limitazione di B1 ai LOAD locali è stata superata con Project Resources.

## 2026-12-01
- Indipendenza implementativa approvata; audit stock integrato nel futuro B0, BRIDGE-003 resta aperta. Nessuna modifica della candidata 1.3 o autorizzazione B1.
- Handoff INDEX 0.23.0 / Benchmark 0.4.0 FINAL; B0 ricognizione documentale read-only, verifica locale della derivata da completare. Nessuna modifica device o certificazione FX Bridge.

## 2026-11-27
- Ripresa dopo consolidamento INDEX; benchmark e rendering futuri distinti. Nessun aggiornamento device.

## 2026-11-25
- Metadati type/options preservati nei test parser; API v2 fragment-webgl2 non supportata dall’host, adattatore esplicito necessario.

## 2026-11-20
- BRIDGE-008 A+B+C accettato: Channel Relay, CLEAR, Remote/Mod e mapping nel perimetro nativo dichiarato. Nessuna nuova prova Intel/GPU.

## 2026-11-19
- BRIDGE-006 prova manuale WebGL2; BRIDGE-001 accettato funzionalmente su Intel, User Library e hash indipendente non attestati.

## 2026-11-13
- Consolidamento documentale contratto FX, dipendenze e candidata 1.3; diritti di redistribuzione ancora UNKNOWN.

## 2026-10-24
- C0 FX sintetici: multipass/history/float framebuffer verificati nell’harness; non equivalenza runtime generale. Precedenti diagnosi gl.finish non certificano la causa.

## 2026-10-23
- Checkpoint progettuale FX, audit contratto; HELP H4 chiusa nel perimetro.

## 2026-10-22
- BRIDGE-004 packaging/QA e BRIDGE-005 analisi OpenMosh conclusi nei rispettivi perimetri.

### Dettagli tecnici consolidati (non nuovi eventi datati)

- 1.3 embedded: 5 UI, Support adiacente; Intel funzionale accettato, User Library e hash indipendente non dimostrati. Gate G-007 e redistribuzione restano separati. HELP H4 accettato.
- BRIDGE-006: PASS_NATIVE_UNMODIFIED, prova manuale nel perimetro dichiarato, non nuova certificazione GPU. BRIDGE-007 C0: single/multipass, history e float framebuffer nel solo harness sintetico, trasporto simulato. Non assumere causalità di gl.finish da indagini precedenti.
- BRIDGE-008: Channel Relay, CLEAR/EMPTY, riattribuzione del relay, LFO esterno → Rack Macro → P01 Intensity, Remote↔Mod accettati nel perimetro nativo dichiarato. Il salto visivo lancetta/barra del dial è riferito preesistente; nove messaggi “Can't obtain live set at this time” con causa UNKNOWN. Nessuna regressione recall dimostrata da questi soli messaggi.
- BRIDGE-FX-MANIFEST-01: type/options accettati e preservati in parser FX API 1 simulati, controlli numerici invariati; API v2 fragment-webgl2 non supportata. C0 senza parser non dimostra compatibilità manifest. Preflight capability non distruttivo e adapter v2 sono mandati distinti; preservare tool valido, instanceId, stato, parametri, recall, automazioni e history su rifiuto. Fallback numerico solo con semantica dichiarata.
- Ripresa funzionale e rendering dopo consolidamento INDEX. History reale e lifecycle da qualificare; nessun porting automatico né estensione di diritti MIT OpenMosh alle dipendenze Bridge.

- Raccordo documentale del 30/11/2026: recezione prevista del catalogo OpenMosh, API v2, multipass/history e due layer FX seriali dopo consolidamento INDEX. QA-03.1 INDEX 172/172 riportati nel checkpoint successivo; non sono test del device. Doppio FX nello stesso layer è distinto e non qualificato. Non è una consegna runtime.
