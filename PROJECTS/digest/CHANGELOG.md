# Changelog — DiGEST

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> History of the application versions from 0.6.0 to 0.14.0 (01/12/2026), with PR #7–#15.
>
> Latest events: PR #15 merged, 0.14.0 local application with F0–F4 accepted; Inspector G in offline development, native/browser verification and real DES entry separate. Source pre-release 0.13.0 published with verified tag; STAGING/PARTIAL phase unchanged. Artistic direction: recover WildFlowers as a separate experimental renderer, without changing the published baseline.
>
> No FINAL or LIVE release and no integration of real data.
<!-- plain:end -->

Cronologia consolidata; non costituisce nuove release o eventi attribuiti.

## 2026-12-22
- **DIGEST-002 OWNER ACCEPTED / DONE**, conferma esplicita di Matte il 22/12/2026.
- Run originale [50399602227](https://github.com/BeerBelgio/DiGEST/actions/runs/50399602227) SUCCESS e [commit profilo 77a04db1](https://github.com/BeerBelgio/BeerBelgio/commit/77a04db1c8a584b86b7d52ad6d950537c8f7e2b7) verificati. [PR #36](https://github.com/BeerBelgio/DiGEST/pull/36) integrata; pre-release 0.17.0 ancora in HOLD, fase STAGING invariata. Nessun nuovo ciclo produttivo autorizzato.
- [PR #34](https://github.com/BeerBelgio/DiGEST/pull/34) leggibilità del Garden; [#35](https://github.com/BeerBelgio/DiGEST/pull/35) footer diagnostico rimosso dal pannello attivo, report a tre righe. [Run 51032459650](https://github.com/BeerBelgio/DiGEST/actions/runs/51032459650) render/publish SUCCESS; SVG e ricevuta coerenti al cutoff 10:17:28 UTC. Riferimenti produttivi da riallineare con DataBrag; nuovo ciclo HOLD. Pre-release sorgente 0.17.0 in preparazione; applicazione locale 0.14.0 e core 0.13.0 invariati, fase STAGING/PARTIAL.

## 2026-12-21
- Ciclo ordinario DES #32 verificato con prove originali; vedere il [riscontro](STATUS.md#verifica-21122026--ciclo-ordinario-des-32). Nessun nuovo dispatch o release.

## 2026-12-18
- DiGEST ha pubblicato SVG e tabella nello stesso commit. Formato LOC compatto attivo.
- Garden 8/8 LIVE. Verificata la corrispondenza tra SVG di DiGEST e profilo pubblico.
- Vedere il [checkpoint corrente](STATUS.md).

## 2026-12-16
- Rebind publisher a delta zero: REPLAY / SVG_NOOP; Garden CURRENT, snapshot e SVG invariati.
- Garden CURRENT su RELEASES 23, COMMITS 1405, MERGES 134; snapshot e SVG pubblico verificati.
- Vedere il [checkpoint corrente](STATUS.md).

## 2026-12-14
- Consumer R2 e Garden I3 accettati da DES e Matte.
- COMMITS LIVE: consumer integrato e pubblicazione iniziale accettati dall’owner.
- DiGEST #27 integrata. Consumer MC01 integrato e [primo rendering post-migrazione COMMITS LIVE](https://github.com/BeerBelgio/DiGEST/actions/runs/49246988627) SUCCESS / `RENDERED`. Pubblicazione end-to-end in 139 s, readback Git e accettazione tecnica e artistica owner PASS. Primo incremento prospettico LIVE NOT_RUN.
- `PUBLISHED_SYNTHETIC` resta un’etichetta storica del publisher. Snapshot LIVE con `synthetic=false`. Vedi [checkpoint, shadow e SVG](STATUS.md#checkpoint-14122026--mc01-commits-live).

## 2026-12-13
- MC01-C: matrice sintetica MC-C01–MC-C07 7/7 PASS; renderer sufficiente, provider integrato e cutover separati.
- [Run sintetico 48769721490](https://github.com/BeerBelgio/DiGEST/actions/runs/48769721490) SUCCESS; sei rendering e replay ARTISTIC_NOOP. [Ciclo ordinario #25](https://github.com/BeerBelgio/DiGEST/actions/runs/49093970210) SUCCESS, MERGES 130. Main renderer invariato; provider integrato e promozione LIVE HOLD.

## 2026-12-11
- MC01-A Consumer Readiness accettata: 5/5 supportati da code review, renderer invariato; matrice MC-C01–MC-C07 da qualificare con candidato DataBrag, NOT_RUN. Evolution, Workbench e labor limae HOLD.

## 2026-12-10
- MO01 CLOSED / DES ACCEPTED / OWNER ACCEPTED: [run 48613190236](https://github.com/BeerBelgio/DiGEST/actions/runs/48613190236) SUCCESS, MERGES 124, profilo aggiornato in 114 s; readback M5 PASS, accettazione artistica owner. [Replay 48614536912](https://github.com/BeerBelgio/DiGEST/actions/runs/48614536912) SUCCESS, REPLAY / SVG_NOOP.
- [Ciclo ordinario #20](https://github.com/BeerBelgio/DiGEST/actions/runs/48618954938) SUCCESS, MERGES 125, pubblicazione in 119 s, processed/represented coerenti; shadow `205af324120c6de0c032aeacc6cd4ffb42258399`, profilo `76793d5ca6ae1628438327332223b53769087859`, SVG identico via Git readback. Main invariato, rollback reale NOT_RUN.
- Shadow automatico qualificato, MERGES 123 rappresentato; Standing 03 riconciliata e publisher predisposto.
- [Rendering #18](https://github.com/BeerBelgio/DiGEST/actions/runs/48595148600) e [riconciliazione Standing 03](https://github.com/BeerBelgio/DiGEST/actions/runs/48597347481) SUCCESS. Rotazione senza modifica SVG. MO01-C1 configurazione amministrativa accettata; FC08 pubblico invariato, promozione automatica e rollback reale NOT_RUN. Evolution / Workbench HOLD.

## 2026-12-08
- FC08: Spatophillium LIVE sul profilo BeerBelgio; primo ciclo produttivo e accettazione owner conclusi.
- PR #18–#20 consolidate; Centric, Real Consumer e Production Consumer qualificati nei rispettivi perimetri. Due esecuzioni native HTTPS e prova di equivalenza attestate; Cairo M5 FAIL storico preservato, sips accettato. Pubblicazione SVG e ABOUT con readback, rollback e visualizzazione owner confermata. A Stateless, dieci nuclei; nessuna automazione o credito. Pre-release 0.15.0 proposta; labor limae dopo LIVE.

## 2026-12-03
- G3b Confirmation REAL OWNER ACCEPTED; G3c PREPARATION ONLY autorizzata.
- G3b-Migration PREPARATION, ACTIVATION e FIX01 OWNER ACCEPTED; migrazione R1b pending-only accettata. Confirmation PREPARATION e IMPLEMENTATION sintetica, launcher e P0 nativo accettati nei rispettivi perimetri. Il primo tentativo reale si è fermato; riconciliazione read-only ha confermato il pending integro. Corrigendum documentale e Authority Rebinding accettati con nuova qualificazione sintetica M5 e P0 nativo. Il successivo GO distinto ha completato Confirmation REAL, OWNER ACCEPTED: current revisione 1, snapshot storico preservato, candidati separati, nessuna applicazione numerica o nuovo credito. Entrambe le autorità consumate. G3c PREPARATION ONLY autorizzata: revisione counter-only, Real Shadow e accettazione visiva da definire in gate distinti. Esecuzione reale, G4 e G5 HOLD. Nessuna nuova acquisizione, crescita o pubblicazione.

## 2026-12-02
- G3a-Binding e G3b-APPLICATION OWNER ACCEPTED; preparazione G3b-Migration autorizzata.
- Binding reale read-only deterministico sul M5, a pin fissi; non validatore generale. G3b-APPLICATION: seam locale e gruppi sintetici C1–C8 accettati (9 metodi unittest attestati), journal/CAS, backup/restore, recupero da fault I/O simulati e selezione da current. Ammissione/migrazione reale, HTTP/browser, renderer/font ed export reale non qualificati in questa tranche; contatori rappresentati storici, candidati separati. G3c/G4/G5 HOLD.
- R5 e R6 accettati nei perimetri lifecycle ed export; G3a LAB 40/40 offline, G3b-PREP 52/52 offline e 53/53 Intel, font qualificati. Espansione e mixed export sintetici, memoria precedente preservata. Nessuna migrazione reale, nuova release o cutover; UI/UX dopo LIVE.

## 2026-12-01
- G1/G2a e R0–R4c OWNER ACCEPTED nei rispettivi scope privati; replay storico n9 e variegature simulate qualificati. R4b1 OWNER ACCEPTED (27/27 offline, Intel OK riferito). R4b2 64/64 offline e restart PASS, Intel BLOCKED_DEPENDENCY non funzionale; M5 preflight PENDING, trasferimento autorizzato. CairoSVG/Cairo sperimentali; portabilità e R5 ancora aperti. Nessuna release 0.15.0, intake reale o cutover.
- [#15](https://github.com/BeerBelgio/DiGEST/pull/15) integrata: 0.14.0 applicativa locale, F0–F4 accettate. G Inspector in sviluppo offline; verifica nativa/browser e ingresso DES reale separati.
- Prima [pre-release sorgente 0.13.0](https://github.com/BeerBelgio/DiGEST/releases/tag/0.13.0) pubblicata, tag verificato su `fc0e45235d8266ff6e15d93ce3da4d5e43c68db1`. Fase STAGING / PARTIAL invariata; nessun asset aggiuntivo, promozione FINAL o cutover.
- Direzione artistica owner: recuperare WildFlowers come renderer sperimentale separato; nessun cambiamento della baseline pubblicata.

## 2026-11-30
- [#14](https://github.com/BeerBelgio/DiGEST/pull/14) integrata: 0.13.0 PUBLIC/STAGING/PARTIAL, Mapping Lifecycle E2c, fork storico su singolo archivio, retention consultiva e recovery; D/E chiuse nello scope sintetico. 317 regressioni distinte attestate su due invocazioni; D4 finale Intel PASS. F Playground creativo NOT_STARTED.
- [#13](https://github.com/BeerBelgio/DiGEST/pull/13): 0.12.0, Fixed Mapping & Provenance, preset dichiarativo fisso per opera e binding atomico.
- [#12](https://github.com/BeerBelgio/DiGEST/pull/12): 0.11.0, Artistic Evolution, continuità Studio37 e fork storico.
- [#11](https://github.com/BeerBelgio/DiGEST/pull/11): 0.10.0, Intake, Provenance & Continuity.
- [#10](https://github.com/BeerBelgio/DiGEST/pull/10): 0.9.0, Lifecycle Acceptance.
- [#9](https://github.com/BeerBelgio/DiGEST/pull/9): 0.8.0, Backup Lifecycle & Retention.
- [#8](https://github.com/BeerBelgio/DiGEST/pull/8): 0.7.0, Genesis Origin.
- [#7](https://github.com/BeerBelgio/DiGEST/pull/7): 0.6.0, Public Readiness, diritti software/output/font distinti. Pubblicazione della repository distinta dalla release e dal cutover.

Al checkpoint del 30/11: nessuna release FINAL o Garden LIVE; nessun intake produttivo o integrazione applicativa completa dei dati reali. Superato dai checkpoint successivi per il solo perimetro qualificato. DiGEST censito come progetto autonomo con decisione owner del 30/11; l’attività F0 è una nuova scheda di lavoro, non un evento di crescita o credito storico.
