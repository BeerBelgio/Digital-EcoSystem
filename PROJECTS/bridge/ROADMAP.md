# Bridge — Roadmap

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Functional contract of Bridge: standalone host with five layers of interleavable generators/FX, a single WebGL2 compositor, one frame authority; multi-pass and history per instance. It is an approved address, not a property already proven in 1.3.
>
> It defines the required behaviors for PLAY/STOP, seek/loop, cold recall, RESET HISTORY, CLEAR/EMPTY, shader/GPU errors and resize; Max/Live keeps control, automation, MIDI, Remote/Mod and state.
>
> The technical gates are distinct: package/ABI, frame ownership and lifecycle, mapping/UI, performance, runtime/portability/rights/HELP before distribution.
>
> BRIDGE-009 takes in the INDEX evolutions (38 OpenMosh FX, adapter v2, history) after consolidation; two FX in serial layers is different from two FX in the same layer, which remains HOLD.
<!-- plain:end -->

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

Dopo il consolidamento INDEX, il percorso avviato con BRIDGE-009 recepisce progressivamente il contratto dei 38 FX OpenMosh della candidata (MIT e notice upstream per le parti pertinenti), cataloghi distinti generatori/FX, adapter `fragment-webgl2` API v2, composizione GPU WebGL2, pass graph e history per istanza. Preservare i generatori esistenti, i controlli toggle/choice dichiarati, i binding Max/Live, la struttura dei moduli e la provenienza. Il benchmark globale INDEX 0.3.0 riportato sull’Intel comprende 980/980 acquisizioni; è una fonte metodologica, non un risultato runtime Bridge. QA-03.1 seriale: qualificazione INDEX su Intel e M5 completata, non qualificazione Bridge.

Distinguere due FX in **due layer seriali** (A→B nel composito, ordine reversibile, history indipendenti, reset selettivo, wet/dry, errori isolati, memoria e pacing) da **due FX nello stesso layer** (accettato in INDEX 0.25.0; in Bridge nuovo contratto di catena interna, controlli, recall, mapping e lifecycle da progettare; HOLD host). Il secondo non è una conseguenza automatica del primo e non è dichiarato implementato. Entrambe le evoluzioni richiedono prove reali del prodotto; nessuna modifica alla 1.3, nessuna promozione dei risultati INDEX a risultati Bridge. I moduli speciali o non consegnati restano fuori dal primo porting finché non qualificati. Licenze e portabilità conservano gate indipendenti.

Raccordo INDEX QA-03.1 (30/11/2026): 172/172 Serial Matrix riportati nel laboratorio INDEX, non test Bridge. Nel futuro gate serial FX preservare l’ordine dei due layer FX, l’identità e la history per istanza, l’isolamento degli errori e il budget/frame pacing; confrontare dry, singolo e seriale a risoluzione effettiva. Riutilizzare la metodologia INDEX e Bench4B senza assumere equivalenza fra browser standalone e host Max/Live. Doppio FX nello stesso layer richiede contratto distinto. Integrazione dei 38 FX solo dopo consolidamento INDEX e audit MIT/notice; nessun import automatico.

## Dopo BRIDGE-010 — BRIDGE-011 History e gate successivi

Mirror v1.0 ha concluso BRIDGE-009; BRIDGE-010 Stateless Controls & Color è OWNER ACCEPTED su M5 Testing. Quattro FX API v2 ammessi nel perimetro single-pass stateless: Mirror, Channel Split (choice), Grain (toggle/choice e tempo) e Duotone (due colori) v1.0; altri 34 respinti. Mapping discreto/colore qualificato nel perimetro BRIDGE-010. BRIDGE-011 History: sottogate A Feedback v1.0, poi B Melt v1.0 solo dopo A PASS, con pin esatti, parity temporale INDEX 0.23.0 e history per istanza secondo il contratto lifecycle sopra. Considerare isolamento errori; nessuna qualifica implicita di Wet, clock transport, UI reset o serial FX. Seguono Blur multipass, FX seriali fra layer e poi Dual FX host. Wet e i nuovi lifecycle restano da qualificare. I 38 FX entrano progressivamente in base alle capacità verificate. Il benchmark Bridge misurerà il comportamento dell’host. Intel rimane PENDING. La combinazione di due FX nello stesso layer rimane in HOLD per Bridge, pur essendo accettata in INDEX 0.25.0. Censimento dei 38 manifest completato; direzione owner: allocazione dinamica condivisa dei controlli entro il budget host, non due banche rigide da sei. Il [consolidamento INDEX](https://github.com/BeerBelgio/index-html/blob/81cf40aa1195c562eef03cb6e01339b526c81cdc/docs/releases/0.25.0.md) riporta 673/703 coppie distinte non ordinate compatibili con l'ipotesi di 12 slot numerici, esclusi i budget separati colore e Wet. Non è un'ammissione prestazionale o una qualifica di mapping e recall host. Casi fuori budget richiedono una decisione esplicita; nessuna riduzione silenziosa dei controlli. Mirror resta il riferimento del primo pilot concluso e rollback immediato della derivata BRIDGE-010; BRIDGE-011 è il prossimo gate.

### Background globale approvato, da implementare

Il fondale opaco è opzionale e precede i cinque layer. La versione INDEX 0.25.0 è accettata nel proprio perimetro; il fondale Bridge resta da implementare con il contratto host sottostante (persistenza distinta dallo stato di sessione INDEX). Il toggle e il colore trovano posto in una sezione espandibile del pannello COLOR di L1. Lo stato è globale, persistente e inizialmente a controllo manuale. I parametri e i quattro colori disponibili a ciascun layer restano interamente dedicati al layer. Con BG attivo, un FX in L1 riceve il fondale come composito inferiore. CLEAR o HIDE di L1 agiscono sul layer e conservano il fondale. BG OFF ripristina il composito senza fondale aggiunto.

## Riferimenti INDEX e diritti

Il confronto INDEX 0.23.0 comprende 980/980 acquisizioni Global e 172/172 Serial per ciascuno degli ambienti Intel e M5. Questi dati e le classi di costo di Feedback, Melt e Blur sono riferimenti per il futuro benchmark Bridge. Per i risultati del censimento e dell’audit B0 vedere il [changelog](CHANGELOG.md).

Preservare la provenienza MIT e le notice OpenMosh. L’eventuale riuso del compositor INDEX PolyForm NC richiede una decisione distinta. BRIDGE-003 raccoglie la decisione sui diritti complessivi e sulla distribuzione.
