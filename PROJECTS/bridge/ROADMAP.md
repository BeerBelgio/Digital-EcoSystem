# Bridge — Roadmap

Funzioni e rendering dopo INDEX; benchmark comparabile, portabilità, diritti, eventuale standalone/VST3/AU. winREC indipendente, Creative Chronicle solo dopo aggiornamenti Bridge.

Non equivale a funzionalità implementate o mandato.

## Contratto funzionale corrente — indirizzo approvato, non runtime validato

Bridge resta host autonomo con cinque layer generatori/FX liberamente intercalabili. Un FX riceve il composito inferiore; un solo compositore WebGL2 e un'autorità di frame sono la direzione, non una proprietà già dimostrata nella 1.3. Multi-pass e history sono per istanza; non incorporare l'editor, timeline o encoder OpenMosh. Priorità creative Feedback, Fast Mosh, Melt, senza escludere un primo caso tecnico semplice. Niente randomizzazione automatica di scelta/ordine/parametri degli FX; la casualità interna dell'algoritmo resta ammessa.

| Evento | Comportamento richiesto |
|---|---|
| PLAY visibile, Wet=0 | Output dry, history e fase continuano |
| Hidden oppure STOP | History/fase sospese e conservate; ripresa senza delta dell'inattività; non fermare tutto il rendering |
| Seek o loop | Nessun reset per la sola discontinuità |
| Cold recall, cambio/rimozione FX o Set | Dispose e nuova history dal primo input valido |
| RESET HISTORY | Solo istanza scelta, controllo visibile nella scheda layer, separato da DEFAULT |
| CLEAR / EMPTY | Pass-through, libera istanza e history, persiste al recall; nessun tool ricaricato automaticamente |
| Errore shader, pacchetto o GPU | Pass-through del solo FX, diagnostica e pulizia risorse; altri layer attivi |
| Resize | Ricampionamento se corretto, altrimenti reseed/reset controllato |

Max/Live mantiene controllo, automazione, MIDI, Remote/Mod e stato. Banca stabile fino a 12 controlli creativi per layer, visibilità adattiva, identità/Long Name e semantica numerica, toggle o enum dichiarati. Le prove parser non qualificano recall e mapping FX reali. Tempo in secondi, BPM, beat, transport, seek e delta qualificato sono ingressi del futuro adapter, non clock già attestato. Silenzio audio non equivale a STOP. FPS e risoluzione sono scelte dell'utente; nessuna degradazione automatica non approvata. Distinguere submission, GPU time e frame presentati.

Catalogo online INDEX, installazione locale e uso offline; CHECK non cambia il runtime; download/update manuali, non allo startup o recall. Preferenza progettuale manifest dichiarativo + GLSL ES 3.00 + risorse locali, ABI non congelata. Contratto generatori INDEX_TOOL v1.0 preservato; adapter v2 con preflight non distruttivo e rollback. Supporto in Bridge/Playground/Sketch non automaticamente equivalente. Moduli incompatibili devono lasciare intatti tool valido, instanceId, parametri, mapping, recall e history.

## Gate tecnici distinti
1. Compatibilità e pacchetto/ABI: identificazione, versioni, capacità GPU, risorse, gestione errori e rollback.
2. Frame ownership e lifecycle: clock reale, composizione, history per istanza, stop/seek/loop/resize, reset/clear e cold recall.
3. Mapping e UI: automazione, Remote/Mod, identità stabile e recall con moduli reali; limiti espliciti.
4. Performance: stessa metodologia su architetture compatibili, target/effettivo, pacing, memoria, cleanup Chromium, confronto con INDEX; laboratorio sintetico C0 non è benchmark del prodotto.
5. Runtime, portabilità, diritti e HELP separati prima della distribuzione. Nessuna riscrittura o nuovo test autorizzati da questa roadmap. Il percorso winREC resta distinto; indipendenza implementativa approvata, audit integrato in B0.

## Evoluzioni non immediate
Il primo ecosistema supportato è INDEX, non una dipendenza identitaria permanente. Un solo Bridge M4L per il live, nessuna separazione LIVE/STUDIO. Solo dopo stabilizzazione, studiare standalone completo e controparti VST3/AU: nucleo riutilizzabile e adapter host, non tre implementazioni parallele né promessa multipiattaforma. Sketch e arcDrawer sono esplorazioni successive, non attività già autorizzate. Nessuna partnership o accesso al codice commerciale deducibile dalla collaborazione OpenMosh. Le analisi storiche 0.9.24/0.9.26 non qualificano automaticamente versioni upstream successive.

## Recezione delle evoluzioni INDEX

Dopo il consolidamento INDEX, BRIDGE-009 acquisisce il contratto dei 38 FX OpenMosh della candidata (MIT e notice upstream per le parti pertinenti), cataloghi distinti generatori/FX, adapter `fragment-webgl2` API v2, composizione GPU WebGL2, pass graph e history per istanza. Preservare i generatori esistenti, i controlli toggle/choice dichiarati, i binding Max/Live, la struttura dei moduli e la provenienza. Il benchmark globale INDEX 0.3.0 riportato sull’Intel comprende 980/980 acquisizioni; è una fonte metodologica, non un risultato runtime Bridge. QA-03.1 seriale: qualificazione INDEX su Intel e M5 completata, non qualificazione Bridge.

Distinguere due FX in **due layer seriali** (A→B nel composito, ordine reversibile, history indipendenti, reset selettivo, wet/dry, errori isolati, memoria e pacing) da **due FX nello stesso layer** (nuovo contratto di catena interna, controlli, recall, mapping e lifecycle da progettare; HOLD). Il secondo non è una conseguenza automatica del primo e non è dichiarato implementato. Entrambe le evoluzioni richiedono prove reali del prodotto; nessuna modifica alla 1.3, nessuna promozione dei risultati INDEX a risultati Bridge. I moduli speciali o non consegnati restano fuori dal primo porting finché non qualificati. Licenze e portabilità conservano gate indipendenti.

Raccordo INDEX QA-03.1 (30/11/2026): 172/172 Serial Matrix riportati nel laboratorio INDEX, non test Bridge. In BRIDGE-009 preservare l’ordine dei due layer FX, l’identità e la history per istanza, l’isolamento degli errori e il budget/frame pacing; confrontare dry, singolo e seriale a risoluzione effettiva. Riutilizzare la metodologia INDEX e Bench4B senza assumere equivalenza fra browser standalone e host Max/Live. Doppio FX nello stesso layer richiede contratto distinto. Integrazione dei 38 FX solo dopo consolidamento INDEX e audit MIT/notice; nessun import automatico.

Confronto INDEX successivo: Global 980/980 e Serial 172/172 per ciascuno dei due ambienti Intel/M5. Il candidato #19 resta in review UI; mantenere BRIDGE-009 subordinato al consolidamento INDEX e ai gate host autonomi.

## Checkpoint INDEX 0.23.0

Handoff dei contratti FX, inventario e classi accettate disponibile. B0 riconciliazione documentale chiusa, prova sul clone locale ancora richiesta; B1 separato. Feedback (history, Light), Melt (Moderate), Blur (tre pass, Heavy) sono casi candidati, non benchmark Bridge. Preservare provenienza MIT OpenMosh; diritti host e redistribuzione distinti.

## Indipendenza implementativa — B0

Integrare nel B0 read-only l’inventario delle risorse stock effettive, anche embedded/transitive, e proporre il percorso originale delle sole componenti interessate. Non ereditare il grafo COT. Preservare 1.3 Testing e i contratti di layer, preflight, parametri, mapping, CLEAR/EMPTY, recall e history. OpenMosh MIT con notices non è una derivazione stock Ableton; il riuso del compositor INDEX PolyForm NC richiede decisione distinta. B1 e ogni implementazione richiedono GO dopo B0; nessuna nuova matrice benchmark INDEX.
