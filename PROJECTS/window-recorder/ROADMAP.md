# winREC / Window Recorder — Roadmap

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Goal: independent offline recorder (optional Bridge interface), manual START/END in bars, target 4K60 primary and 1080p30 secondary, without persistent PNG sequences. Audio/encoder and portability to be verified.
>
> Approved requirements D-01–D-14 (26/10): export the ideal performance written in Arrangement, not the preview; manual START/END sufficient for the MVP; repeatable initial state and canonical step distinct from FPS; cover all influential controls; first circumscribed export then progressive complexity; cut at the musical boundary with approved CFR rule.
>
> Distinguish the different time domains (musical position, sample, event instant, simulation step, frame grid). The next test remains controlled capture: the previous all-zero WAV does not authorize new marker tests. No offline rendering or encoder is qualified.
<!-- plain:end -->

Recorder offline indipendente, eventuale interfaccia Bridge opzionale, START/END manuali in battute, 4K60 target primario e 1080p30 secondario, niente sequenze PNG persistenti. Audio/encoder e portabilità da verificare.

Non equivale a funzionalità implementate o mandato.

## Requisiti approvati D-01–D-14 (26 ottobre 2026)

- **D-01/D-10:** esportare la performance ideale scritta in Arrangement, non una registrazione della preview o del desktop. Escludere jam, Session View e ingressi estemporanei; sorgenti non riproducibili dichiarate non supportate o congelate con metodo verificato. L'export è esclusivo/non interattivo come intento UX; blocco integrale di Live non dimostrato. La preview è informativa, jitter e frame persi non determinano l'output.
- **D-02/D-12/D-14:** START ed END manuali in posizioni musicali sono sufficienti e prioritari per l'MVP; END > START e valori congelati all'avvio. Niente dipendenza da loop, selezione Arrangement o autodetect. Automatismi futuri facoltativi non sovrascrivono valori manuali. Eventuale pre-roll dall'origine creativa per ricostruire history, senza emetterne i frame.
- **D-03/D-04:** stato iniziale ripetibile, indipendente dalla preview; replay sequenziale della memoria e passo canonico distinto dagli FPS del video. Frequenza, eventi intermedi, draw vs advance, seed, costi e compatibilità legacy restano da qualificare; non imporre il passo a un tool che avanza a ogni draw senza verificarne l'estetica.
- **D-05:** I1 ibrida (playback controllato, acquisizione degli ingressi necessari, replay nel medesimo motore Bridge) preferita nella ricerca, non ancora approvata come implementazione. DSP quando necessario, eventi/curve soltanto con equivalenza dimostrata. Nessun secondo renderer Bridge.
- **D-06/D-07:** coprire tutti i controlli influenti della performance scritta, inclusi mapping/modulazione, MIDI, LFO, envelope e sidechain deterministici. Timeline musicale comune precisa per tutte le classi, nessuna riduzione artistica di accuratezza; rappresentazioni compatte ammesse solo con equivalenza. Origine assoluta host, indice DSP, timestamp, smoothing e quantizzazione da misurare, non dichiarati sample-accurate. Lacune esplicite BLOCKED/NON SUPPORTATA.
- **D-08/D-09:** primo export circoscritto, poi complessità progressiva fino alla copertura completa; preservare PASS precedenti. winREC indipendente, Bridge autonomo con interfaccia opzionale; dipendenze/tecnologie da decidere dopo evidenze.
- **D-11/D-13:** taglio creativo rigoroso al confine musicale con mappa tempo/metro; nessuna coda FX fuori range. Per CFR, con durata D e FPS F, proposta N=ceil(D×F), durata N/F; differenza inferiore a un frame, hold dell'ultima immagine valida senza nuova simulazione. Regola di completamento approvata, encoder/arrotondamento da verificare. A 60 FPS margine inferiore a 16,667 ms. L'MVP video non include audio; eventuale mux futuro è distinto.

## Domini temporali e strategia di prova
Distinguere posizione musicale host, indice di campionamento, istante di efficacia degli eventi, passo simulativo e griglia dei frame esportati. Una lista di valori dei parametri non cattura da sola lo stato dei generatori o degli FX con memoria. Verificare ordine sul confine, history e origine comune. Progressione proposta: costanti/automazione semplice → più eventi e mapping → sorgenti dinamiche → history, variazioni di tempo e range → UHD60 e robustezza. Nessun livello implica automaticamente il successivo.

La prossima prova rimane quella di cattura controllata in [NEXT-STEPS](NEXT-STEPS.md): il precedente WAV all-zero non autorizza una nuova prova marker indiscriminata. Non confondere l'ancora temporale bloccata con i PASS circoscritti di ALS e acquisizione. Nessun rendering offline o encoder qualificato.

## UX e risultati preliminari da non perdere
Device View compatta con sorgente Bridge, range, preset video, Render/Abort, indicatore reale dei frame acquisiti, errori leggibili e avanzate espandibili. Non duplicare controlli creativi Bridge. Rilevare frequenza, audio buffer e vettori DSP attivi senza cambiarli; non inferire l'ancora assoluta dal DSP. FORMAT 16:9/1:1/9:16, QUALITY LOFI/HIFI e FPS 30/60 sono riferimenti UX storici, non mapping qualità/codec approvati; output video unico senza PNG persistenti nell'uso ordinario. Target UHD 3840×2160 60 FPS offline, non upscaling della preview; formati, encoder e portabilità da qualificare. Nome winREC di lavoro, branding finale da confermare.

Primi gate storici distinti: ripristino renderer attivo BLOCKED (Cassini); replay sessione dedicata PASS Chromium circoscritto; collegamento copia Bridge LAB/consumer e confronto a parametri fermi PASS circoscritto; NATIVE_PARAMETER_SOURCE PASS per rampa P03, TEMPORAL_ANCHOR/TIMELINE_CAPTURE BLOCKED e replay NOT_RUN. Gate A PASS_ALS_STATIC_P03 su un solo Set (9 controlli): oracolo curve salvate, non lettore universale; formato interno ALS, nessuna copertura implicita di MIDI, LFO e history. `live.param~` e `plugphasor~` co-campionati sono pista relativa, non origine assoluta; budget di un campione solo proposta. Ripristino del Set LAB e bootstrap sonda PASS nei rispettivi scope, non prova del clock. Nessun contatto esterno o nuova prova autorizzata.
