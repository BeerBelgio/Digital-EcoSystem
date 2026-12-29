---
project: "DiGEST"
phase: "STAGING"
work_state: "DONE"
next_owner: "MATTE"
priority: "UNVERIFIED"
effort: "UNVERIFIED"
observed_at: "2026-12-29"
build_ref: "0.17.0 · Garden verificato al 29/12"
next_action: "Nessuna attività aperta nel perimetro documentato."
---

# DiGEST — Stato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-29
>
> The Garden has recovered. On 29 December DiGEST published new input from DataBrag; the current profile shows the corresponding counts. Source 0.17.0 is on main. The last published source release is 0.16.0. The owner accepted DIGEST-002 on 22 December.
<!-- plain:end -->

## Verifica del 29/12/2026 — Garden ripristinato

Il [ciclo DiGEST 52490238927](https://github.com/BeerBelgio/DiGEST/actions/runs/52490238927) è SUCCESS. La [ricevuta](https://github.com/BeerBelgio/DiGEST/blob/017bbf3e7d620174e3ff8e17b491d6e7677a1cef/processed.json) corrisponde allo snapshot DataBrag del 29/12 09:18:08 UTC (SHA-256 verificato). Il [profilo pubblico](https://github.com/BeerBelgio/beerbelgio/tree/91a6c33bfe977a12de4ad65c0635f4540f0ec8aa) presenta COMMITS 1471, MERGES 148, RELEASES 27, PROJECTS 10, ACTIVITIES 4; censimento SOURCE FILES 662, LOC 102210, DOCS 378, coerente con il rapporto. DIGEST-002 resta DONE; nessuna promozione o release implicita.

## Verifica del 24/12/2026 — storico

Il [ciclo del 22/12](https://github.com/BeerBelgio/DiGEST/actions/runs/51144134333) ha pubblicato il Garden. Il [blocco a monte](../databrag/STATUS.md) impedisce di considerare aggiornati i dati sul profilo. DIGEST-002 resta conclusa. Verificare insieme snapshot, ricevuta, SVG e rapporto alla ripresa.

Il [riallineamento del 22 dicembre](https://github.com/BeerBelgio/DiGEST/actions/runs/51095344611) è riuscito. L’ultimo aggiornamento verificato della giornata è quello delle 19:02:21 UTC.

## Storico del 22/12/2026 prima del riallineamento — Shiny Cleanup e preparazione 0.17.0

[PR #34](https://github.com/BeerBelgio/DiGEST/pull/34) leggibilità del Garden; [#35](https://github.com/BeerBelgio/DiGEST/pull/35) footer diagnostico rimosso dal pannello attivo, report a tre righe. [Run 51032459650](https://github.com/BeerBelgio/DiGEST/actions/runs/51032459650) render/publish SUCCESS; SVG e ricevuta coerenti al cutoff 10:17:28 UTC. Riferimenti produttivi da riallineare con DataBrag; nuovo ciclo HOLD. [PR #36](https://github.com/BeerBelgio/DiGEST/pull/36) integrata: sorgente 0.17.0 su main, pre-release non ancora pubblicata; applicazione locale 0.14.0 e core 0.13.0 invariati, fase STAGING/PARTIAL.

## Verifica 21/12/2026 — ciclo ordinario DES #32

Il [run DiGEST 50399602227](https://github.com/BeerBelgio/DiGEST/actions/runs/50399602227) segue l’Intake del merge DES #32. Il Markdown del [profilo 77a04db1](https://github.com/BeerBelgio/beerbelgio/commit/77a04db1c8a584b86b7d52ad6d950537c8f7e2b7) è stato riprodotto offline byte per byte dal genitore con la ricevuta originale; identità del blob SVG verificata. Nessun nuovo rendering produttivo. Presa d’atto esplicita di Matte il 22/12/2026: **DIGEST-002 OWNER ACCEPTED / DONE**. Prove originali preservate; fase prodotto invariata (STAGING).

## Checkpoint 18/12/2026 — MC02 Patrimony LIVE

[DiGEST #32](https://github.com/BeerBelgio/DiGEST/pull/32) integrata. [Run 50356349477](https://github.com/BeerBelgio/DiGEST/actions/runs/50356349477) completato con successo nei job render e publish. La [ricevuta](https://github.com/BeerBelgio/DiGEST/blob/d6b609fe2d17a26ca597d4177115f00549d6a6fa/processed.json) e il [profilo](https://github.com/BeerBelgio/beerbelgio/blob/5bdd7f658ddca6ad15cd353e9abfc9f4296fbb09/assets/development-garden.svg) condividono il blob SVG `7d9bed37389c8a1050de57a945a4f91534cdc639`.

[DiGEST #33](https://github.com/BeerBelgio/DiGEST/pull/33) integrata dopo [12 prove isolate](https://github.com/BeerBelgio/DiGEST/actions/runs/50360739701), inclusi il refresh a censimento invariato, la modifica della sola tabella e il rollback in Git temporaneo. [Profile #3](https://github.com/BeerBelgio/beerbelgio/pull/3) ha predisposto la sezione gestita. Il [run 50369895927](https://github.com/BeerBelgio/DiGEST/actions/runs/50369895927) ha prodotto `RENDERED` e `GARDEN_PUBLISHED`. Il nuovo SVG pubblico coincide con quello della [ricevuta DiGEST](https://github.com/BeerBelgio/DiGEST/blob/0abe75131799b85d0a2095bfafd1c13c201d8f1c/processed.json). [Conteggi e regole](../../SYSTEM/METRICS.md#garden-editorial-alignment--live).

## Checkpoint 16/12/2026 — rebind publisher zero

[Consumer R2](https://github.com/BeerBelgio/DiGEST/tree/6db6d5b10ee985675ea56e06d2051dbf94044b75) invariato. [Run DiGEST](https://github.com/BeerBelgio/DiGEST/actions/runs/49869313798) SUCCESS, render REPLAY e publish SVG_NOOP, rollback SKIPPED. Il [nuovo checkpoint DataBrag](../databrag/STATUS.md#checkpoint-16122026--publisher-r2-multi-repository) cambia i control, non lo snapshot pubblico o il cutoff. Receipt processed/represented e SVG precedente restano quindi validi: Garden CURRENT per equivalenza esatta dello snapshot, non per una nuova generazione grafica. Il primo checker owner ha restituito HOLD richiedendo erroneamente un nuovo riferimento storage nella receipt; la chiusura read-only ha confermato il replay esatto, e il solo relay DES è stato ripristinato. Nessun nuovo rendering o credito. Pre-release 0.16.0 pianificata, non pubblicata; supporto MC02 e readiness 8/8 da verificare dopo le milestone sorgente, senza riaprire Evolution, Workbench o labor limae.

## Checkpoint 16/12/2026 — MC01 RELEASES LIVE

**Consumer R2 e Garden CURRENT, readback tecnico PASS.** [Main consumer](https://github.com/BeerBelgio/DiGEST/tree/6db6d5b10ee985675ea56e06d2051dbf94044b75) invariato; il [checkpoint recovery-shadow](https://github.com/BeerBelgio/DiGEST/tree/0d333dbe2179416a6bcb133bc6edc1dc0f6a4c06) rappresenta il [nuovo checkpoint DataBrag](../databrag/STATUS.md#checkpoint-16122026--mc01-releases-live). Receipt processed/represented vincolata allo stesso snapshot, cutoff 17:08:47 UTC. SVG SHA-256 `257ba5e341df15807ef136ba57f6d1fa14420140c20e016d89cc2ddd144f5e1e`; stesso blob Git del [profilo pubblico](https://github.com/BeerBelgio/BeerBelgio/commit/5fae9569c6480b8e7933f6f91de3f9ebf06c231b). RELEASES 23, COMMITS 1405 e MERGES 134 LIVE, tre BASELINE_ONLY/FROZEN e due FULL. Relay ripristinato dopo readback owner. Renderer invariato; nessun nuovo test artistico generale o promozione FINAL implicita. Il marker PUBLISHED_SYNTHETIC rimane debito terminologico. Evolution, Workbench e labor limae HOLD; pre-release 0.15.0 preservata.

## Checkpoint 14/12/2026 — R2 LIVE RESTORED

[DiGEST #29](https://github.com/BeerBelgio/DiGEST/pull/29) integrata sul [main R2](https://github.com/BeerBelgio/DiGEST/tree/6db6d5b10ee985675ea56e06d2051dbf94044b75). [Consumer I3](https://github.com/BeerBelgio/DiGEST/actions/runs/49347233836) avviato automaticamente da DataBrag, render e publish SUCCESS, rollback SKIPPED. Il readback ha verificato l’identità dell’SVG tra [recovery-shadow](https://github.com/BeerBelgio/DiGEST/tree/f79b196509935b6309b11e741240e42d77672f9a) e [profilo pubblico](https://github.com/BeerBelgio/BeerBelgio/commit/11365e3b23cc72642517e28356cbf67eae444185). SHA-256 SVG `a3688f844556b73f2c64638807715e58d23d319b424095c22a75c65f1fc30d29`. DES ha accettato il readback tecnico e Matte la resa visiva. Il marker storico `PUBLISHED_SYNTHETIC` resta debito terminologico. Lo snapshot è reale e ha `synthetic=false`. [Checkpoint provider](../databrag/STATUS.md#checkpoint-14122026--r2-live-restored). Evolution e Workbench HOLD.

## Checkpoint 14/12/2026 — MC01 COMMITS LIVE

**Consumer integrato qualificato e migrazione iniziale accettata.** [DiGEST #27](https://github.com/BeerBelgio/DiGEST/pull/27) integrata nel [main qualificato](https://github.com/BeerBelgio/DiGEST/tree/290f71220ee17563dd8a86f969b12d2243f3f7bb). [Run produttivo](https://github.com/BeerBelgio/DiGEST/actions/runs/49246988627) SUCCESS / `RENDERED` sullo [snapshot DataBrag accettato](../databrag/STATUS.md#checkpoint-14122026--mc01-commits-live). Pubblicazione end-to-end in 139 s, readback Git e accettazione visiva owner PASS. [Recovery-shadow](https://github.com/BeerBelgio/DiGEST/tree/0c89334cc141de7b1965e401edc19dc63c17d8f1) e [profilo pubblico](https://github.com/BeerBelgio/BeerBelgio/commit/f88364499f19156c3d62e7eb42fda0f3f1a71275) al checkpoint. SHA-256 SVG `4b748a8cf3cdcbfba985060dd99899c6c3135f6178b1acdf4c25d00b47c8191f`.

**Limiti.** Primo incremento prospettico COMMITS LIVE NOT_RUN. `PUBLISHED_SYNTHETIC` è un’etichetta storica del publisher. Lo snapshot di questo ciclo è reale, con `synthetic=false`. Debito terminologico registrato senza modifica applicativa. Evolution e Workbench HOLD.

## Checkpoint storico 13/12/2026 — prima della migrazione COMMITS LIVE

**Stato al 13/12/2026.** [Render/publish ordinario DES #25](https://github.com/BeerBelgio/DiGEST/actions/runs/49093970210) SUCCESS, MERGES 130; [profilo](https://github.com/BeerBelgio/BeerBelgio/commit/6e5f7b6a05cb9be50cabc49e56eff83f31672186) e recovery-shadow al checkpoint, main applicativo invariato. Nessuna attivazione dei cinque aggregati congelati.

**MC01-C SYNTHETIC CONSUMER QUALIFICATION / DES ACCEPTED.** [Run 48769721490](https://github.com/BeerBelgio/DiGEST/actions/runs/48769721490) SUCCESS attempt 1; MC-C01–MC-C07 7/7 PASS, sei rendering, attivazione parziale/simultanea, geometria, determinismo, replay/ARTISTIC_NOOP, limiti e last-good. Renderer sufficiente nel perimetro qualificato. Preservare harness e prove; attesa provider integrato, nessun cambio pin, nuova implementazione renderer o cutover impliciti.

## Checkpoint del 11/12/2026 — superato dal checkpoint corrente

**Stato al 11/12/2026. MO01 CLOSED / DES ACCEPTED / OWNER ACCEPTED.** [Primo ciclo automatico LIVE](https://github.com/BeerBelgio/DiGEST/actions/runs/48613190236) SUCCESS su DES #19, MERGES 124, pubblicazione in 114 s; readback indipendente M5 PASS e accettazione artistica owner. [Replay LIVE](https://github.com/BeerBelgio/DiGEST/actions/runs/48614536912) SUCCESS, REPLAY / SVG_NOOP. [Ciclo ordinario #20](https://github.com/BeerBelgio/DiGEST/actions/runs/48618954938) SUCCESS, MERGES 125, pubblicazione in 119 s; SVG pubblico e shadow identici via Git readback, processed/represented corrispondenti. [Recovery-shadow](https://github.com/BeerBelgio/DiGEST/tree/205af324120c6de0c032aeacc6cd4ffb42258399) e [profilo](https://github.com/BeerBelgio/BeerBelgio/commit/76793d5ca6ae1628438327332223b53769087859) al checkpoint #20, SVG SHA-256 `1e6b62adf6e04cb7514205e55fb52931d132fd630ecac5a7b2c142be12acd743`. Main applicativo `f55273913da028ba6ca73cf6c4097ddd21c66b1c` invariato. Standing 03 e protezione profilo preservate. Rollback reale NOT_RUN.

MC01-A Consumer Readiness accettata come code review: 5/5 aggregati compatibili, rimozione F anche a delta zero, nessuna modifica renderer indispensabile rilevata. Sette gate MC-C01–MC-C07 proposti, NOT_RUN; attendere candidato DataBrag e fixture condivise. Preservare geometria, contratto snapshot, inventario coperture, baseline, cutoff, checkpoint e compatibilità del pin provider. Evolution, Workbench e labor limae HOLD; nessuna nuova pubblicazione sperimentale.

## Checkpoint Recovery del 10/12/2026 — prima di MO01

Shadow #17 e recupero #18 ([run 48595148600](https://github.com/BeerBelgio/DiGEST/actions/runs/48595148600)) qualificati, MERGES 123. Standing 03 riconciliata ([run 48597347481](https://github.com/BeerBelgio/DiGEST/actions/runs/48597347481)); MO01-C1 environment e Publisher App predisposti secondo audit owner/Echo. FC08 pubblico invariato a quel checkpoint; superato da MO01.

## Checkpoint Recovery del 09/12/2026

**Stato al 09/12/2026.** Il [run shadow di Standing 01](https://github.com/BeerBelgio/DiGEST/actions/runs/48357354028) ha elaborato e rappresentato MERGES 120 dopo l’acquisizione avviata dall’owner. Il [ref shadow](https://github.com/BeerBelgio/DiGEST/tree/0bba336a2401e0e95e7836b2b49632aa1baebb43) e il Garden pubblico FC08 sono conservati su ref separati. Il prossimo controllo riguarda processed, represented e SVG per il pilot automatico in shadow. Recovery fermo. LIVE ed Evolution restano in HOLD.

## Checkpoint FC08 del 08/12/2026

**Verifica FC08:** FC08 FIRST PROFILE PUBLICATION / DES FINAL LIVE ACCEPTED. [Main qualificato](https://github.com/BeerBelgio/DiGEST/tree/e4b87ebeb44c4325e2e84f1c7597ab92b36abe0a), PR #18–#20 integrate; consumer produttivo 18/18 hosted, due esecuzioni native effettive riferite nel dossier accettato. Validatore DataBrag al pin originale, ingresso produttivo indipendente dal binding privato, A Stateless / Centric / Portable, 10 nuclei; equivalenza REVIEW/SNAPSHOT limitata a footer e metadati. [Garden pubblico](https://github.com/BeerBelgio/BeerBelgio/commit/a5fdf5efb481cafb630a893384ae0e2f883727a7), SVG e ABOUT promossi con postcheck Git; visualizzazione e resa accettate dall'owner. Ultimo Garden storico preservato come rollback. Nessuna schedulazione, crescita oltre n12, B/C o nuova attribuzione. Prima edizione pubblica non equivale a FINAL del motore; [pre-release 0.15.0 pubblicata](https://github.com/BeerBelgio/DiGEST/releases/tag/0.15.0). Secondo ciclo dopo Counter Activation; labor limae separato.

## Checkpoint storico precedente a FC08

**Baseline documentale:** 03/12/2026. **Build:** 0.14.0 STAGING / PARTIAL, repository pubblica; non FINAL o Garden LIVE. **Stato lavoro:** TO_PREPARE.

[Main 0.14.0](https://github.com/BeerBelgio/DiGEST/tree/2ee5f283e3e9cbcd334fbff138ca952fe2698871), [PR #15](https://github.com/BeerBelgio/DiGEST/pull/15) integrata. F0–F4 accettate nel perimetro applicativo locale: Playground, Library e LIVE di opere confermate, API D/E e core 0.13.0 preservati. Ultima [pre-release sorgente 0.13.0](https://github.com/BeerBelgio/DiGEST/releases/tag/0.13.0); 0.14.0 main non ancora rilasciata. Motore indipendente, DataBrag opzionale. Signal Bars stateless; Studio37 stateful con renderer originale immutabile.

D/E chiuse nello scope sintetico; oracle XML/raster generale ancora non certificato. LIVE locale non equivale a Garden pubblico. Sviluppo privato verso 0.15.0: G1/G2a OWNER ACCEPTED su Intel e M5 (56/56 offline e 26/26 browser); G2c contratto studiato; interoperabilità reale qualificata in seguito per il candidato G3a-Binding esatto, non in generale. R0–R4c accettati nei rispettivi perimetri: replay storico SVG n9 byte-identico riferito, variegature PID 6 simulate, direzione Spathiphyllum U + L4 + L3 Centric. R4c prototipo sintetico; R4b1 OWNER ACCEPTED, persistenza fixture-backed 27/27 offline e Intel OK dichiarato dall’owner (trascrizione non allegata). R4b2 OFFLINE TECHNICAL PASS 64/64 e riavvio in processi indipendenti PASS; sei checkpoint R4c byte-identici, 32 ancore persistenti e altre 31 geometrie immutate nella crescita sintetica di un nucleo. Receipt/approval durevoli, CAS e restore isolato nel formato sperimentale, non archivio storico completo. Il blocco iniziale Intel era di dipendenza, non funzionale; superato nel percorso portabile accettato. R4b2-P e portabilità qualificati nei rispettivi perimetri; R5 lifecycle e R6 export OWNER ACCEPTED (R5 native 72/72 e accettazione manuale; R6 Intel 27/27). G3a LAB OWNER ACCEPTED (40/40 offline, fixture-only); G3b-PREP OWNER ACCEPTED (52/52 offline, 53/53 Intel, font originali qualificati). Espansione sintetica n9→n10, memoria/ancore precedenti preservate e mixed export qualificato nel laboratorio; non migrazione reale. Consegna minima B2 OWNER ACCEPTED e trasferimento locale verificato sul M5. Source readiness e autorità transfer risolte nelle tranche successive, senza riscrivere gli HOLD storici. G3a-Binding OWNER ACCEPTED per il candidato reale read-only a pin fissi; piano deterministico, non validatore generale di future proiezioni. G3b-APPLICATION OWNER ACCEPTED per il seam locale e le prove sintetiche C1–C8: journal, conferma esatta, CAS, riconciliazione dopo fault I/O simulati, backup/restore e selezione da current. History, candidates e represented distinti; represented ancora storico. G3b-Migration PREPARATION, ACTIVATION e FIX01 OWNER ACCEPTED; migrazione R1b pending-only accettata. Confirmation PREPARATION e IMPLEMENTATION sintetica, launcher e P0 nativo accettati nei rispettivi perimetri. Il primo tentativo reale si è fermato; riconciliazione read-only ha confermato il pending integro. Corrigendum documentale e Authority Rebinding accettati con nuova qualificazione sintetica M5 e P0 nativo. Il successivo GO distinto ha completato Confirmation REAL, OWNER ACCEPTED: current revisione 1, snapshot storico preservato, candidati separati, nessuna applicazione numerica o nuovo credito. Entrambe le autorità consumate. G3c PREPARATION ONLY autorizzata: revisione counter-only, Real Shadow e accettazione visiva da definire in gate distinti. Esecuzione reale, G4 e G5 HOLD. Core, memoria storica n9 e last-good preservati; nessuna crescita, nuovo credito o applicazione numerica. HTTP/browser, font, renderer ed export reale NOT_RUN per G3b-APPLICATION. UI/UX dopo LIVE. Sviluppo privato 0.15.0 non pubblicato. WildFlowers Legacy separato.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Ricerca generativa](../../RESEARCH/GENERATIVE-SYSTEMS.md)

**Ultima FINAL/baseline:** Nessuna release FINAL pubblicata.
