# Changelog — DataBrag

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> History from the Data Acquisition Lab of November to 01/12/2026.
>
> Latest events: B06-B accepted in the comparison of the four historical sources, with 0.8.0 CANDIDATE unchanged; C0 Shadow contract to be agreed with the DES, without repeating AG-04 nor promoting the data. The first source pre-release 0.8.0 was published, tag verified, with CANDIDATE phase unchanged and no cutover.
>
> Before: PR #13 with 237 regressions on four runtimes, B06 accepted 62/62 Linux and M5, B02 blocked for QUOTA_DRIFT.
<!-- plain:end -->

Cronologia consolidata del progetto; non costituisce una nuova release o un conteggio di eventi acquisiti.

## 2026-12-22
- **DATABRAG-002 OWNER ACCEPTED / DONE**, conferma esplicita di Matte il 22/12/2026.
- Intake originale [50399041197](https://github.com/BeerBelgio/DataBrag/actions/runs/50399041197) SUCCESS; COMMITS 1411 → 1415, MERGES 136 → 137. [PR #47](https://github.com/BeerBelgio/DataBrag/pull/47) integrata; pre-release 0.11.0 ancora in HOLD, fase CANDIDATE invariata. Nessun nuovo ciclo produttivo autorizzato.
- S3 correttivo [Intake 51015044375](https://github.com/BeerBelgio/DataBrag/actions/runs/51015044375) qualificato; COMMITS 12, milestone 13. Ultimo snapshot pubblicato al cutoff 10:17:28 UTC: COMMITS 1430, MERGES 139, RELEASES 26. [PR #44](https://github.com/BeerBelgio/DataBrag/pull/44) collector portabile, [#45](https://github.com/BeerBelgio/DataBrag/pull/45) ritiro shadow R3, [#46](https://github.com/BeerBelgio/DataBrag/pull/46) correzione compatibilità del checkpoint con [CI](https://github.com/BeerBelgio/DataBrag/actions/runs/51060816596) SUCCESS, merge owner verificato. Preflight owner 22/12 PASS: riferimenti ancora ancorati a PR43; ultimo Garden integro, rebind 12→13 / 13→14 e nuovo Intake HOLD. Pre-release sorgente 0.11.0 in preparazione, distinta dalla qualifica produttiva e dalla fase CANDIDATE.

## 2026-12-21
- Ciclo ordinario DES #32 verificato con prove originali; vedere il [riscontro](STATUS.md#verifica-21122026--ciclo-ordinario-des-32). Nessun nuovo dispatch o release.

## 2026-12-18
- Rebind alla generazione 11 e censimento editoriale verificati. Crediti MC01 invariati.
- MC02 Patrimony LIVE su nove repository. Conservata la continuità dei cinque indicatori MC01 e di catalogo.
- Vedere il [checkpoint corrente](STATUS.md).

## 2026-12-16
- R2 publisher multi-repository: CI 40/40, rebind zero 14/14, RELEASES 23 e tutti gli altri contatori preservati.
- MC01 RELEASES LIVE: 23, COMMITS 1405, MERGES 134. Recovery originale e rebind 14/14 verificati.
- Vedere il [checkpoint corrente](STATUS.md).

## 2026-12-14
- R2 LIVE ripristinato dopo recovery I3 / HTTP 503. COMMITS 1396, generation 2.
- COMMITS LIVE: migrazione iniziale accettata, primo incremento prospettico NOT_RUN.
- DataBrag #24 e #25 integrate. Continuità legacy FIX01 qualificata il 13/12, I7 e I8 accettati, installazione REV2 riuscita. [Run LIVE](https://github.com/BeerBelgio/DataBrag/actions/runs/49246754172) SUCCESS / `MIGRATED_ZERO`. True forward fallback chiuso. MERGES 131 e COMMITS 1373; tre identità INDEX #29 adottate e tre esclusioni DES #26 preservate. Primo incremento prospettico LIVE NOT_RUN.
- RELEASES M3 accettata funzionalmente nel perimetro sandbox. Cancellazione integrale hosted NOT_RUN, limite della prova. RELEASES produttivo non autorizzato. Epoch ed enrollment MC02 HOLD. Vedi [checkpoint e pin](STATUS.md#checkpoint-14122026--mc01-commits-live).

## 2026-12-13
- MC01 COMMITS: incremento autentico isolato 1370 → 1373, replay e fallback a dominio invariato accettati; LIVE invariato.
- MERGES 130 / BASELINE_DELTA, baseline 119, Standing 03 invariata; [Intake](https://github.com/BeerBelgio/DataBrag/actions/runs/49093899494) SUCCESS. COMMITS [acquisizione autentica](https://github.com/BeerBelgio/DataBrag/actions/runs/49110518795) e riproduzione isolata accettate; true forward fallback NOT_RUN.
- RELEASES M3: una pubblicazione sandbox, receipt nativa, risoluzione e due replay NOOP accettati; recovery dopo cancellazione integrale NOT_RUN. Nessun credito produttivo.
- MC02: preparazione comune e admission INDEX REV3 qualificate; disgiunzione storica, epoch, enrollment e cutover HOLD. Vedi [stato](STATUS.md).

## 2026-12-11
- MC01-A studio coordinato accettato; MC01-P consegnato, direzione GitHub-first e attribuzione OWNER/OWNER_DELEGATED per COMMITS/BUILDS da qualificare. Continuità baseline 1370 e trattamento di merge wrapper e commit infrastrutturali da verificare su originali storici. Native Evidence Receipt HOLD; corsie locali differibili, sessioni FAIL verificate subordinatamente alla continuità storica. Nessun GO implementativo o credito implicito.

## 2026-12-10
- MO01 CLOSED / DES ACCEPTED / OWNER ACCEPTED: [#19](https://github.com/BeerBelgio/Digital-EcoSystem/pull/19), Intake 48613024023, MERGES 124, baseline 119 +5, pubblicazione in 114 s; readback pubblico M5 PASS e accettazione artistica owner. [Replay 48614343267](https://github.com/BeerBelgio/DataBrag/actions/runs/48614343267) SUCCESS, snapshot identico e cinque crediti preservati.
- [#20](https://github.com/BeerBelgio/Digital-EcoSystem/pull/20) esercizio ordinario PASS, [Intake 48618772596](https://github.com/BeerBelgio/DataBrag/actions/runs/48618772596) SUCCESS; MERGES 125 / BASELINE_DELTA, sei crediti, review MERGES 12, COMMITS 48, BUILDS 215, RELEASES 17; altri sette valori invariati. Storage `8bd303e47e93f96f9b0ed4dab0becdfe48922345`, snapshot-output `fe408d3084abdaff80eeee4fb53c313692ae6fab`, Standing 03 invariata. Main applicativo invariato.
- MERGES automatico shadow qualificato; recupero #18 e Standing 03 accettati, MERGES 123, FC08 pubblico invariato.
- DES #17 relay automatico SUCCESS; #18 riconciliata tramite owner, [Intake 48594937996](https://github.com/BeerBelgio/DataBrag/actions/runs/48594937996). Standing 03 riconciliata con [run 48597163050](https://github.com/BeerBelgio/DataBrag/actions/runs/48597163050); quattro crediti, dodici review MERGES, altri aggregati invariati. Nuove osservazioni in review per BUILDS/COMMITS non costituiscono crediti. Primo ciclo LIVE NOT_RUN; GPR HOLD.

## 2026-12-08
- FC08: primo snapshot produttivo pubblicato e accettato; sei contatori FROZEN, due FULL.
- PR #14–#17 consolidate; writer sintetico, safety/audit e first-publication qualificati. Run 47537195814 attempt 1 SUCCESS, postcheck remoto esatto, cleanup secret confermato dall'owner. Private Rebinding A CLOSED. Cutoff 04/12/2026 preservato; nessun nuovo credito o acquisizione nel run produttivo. Counter Activation in studio; pre-release 0.9.0 proposta.

## 2026-12-02
- DELIVERY PREP OWNER ACCEPTED e trasferimento locale verificato; DataBrag preserva il candidato B2.
- G3a-Binding reale read-only accettato sul M5; G3b-APPLICATION accettato nel perimetro locale sintetico. Nessuna nuova acquisizione o promozione; B06-D HOLD.
- C0 1.0 autorizzato prospetticamente il 01/12; R5A e B1 chiusura tecnica e autorità accettate. B2 preserva AG-04, cutoff, coverage e review, senza promozione o nuova attribuzione. Ricognizione lineage conclusa: relazioni dichiarate e unknown conservati, arricchimento differito. Core/Chronicle invariati; trasferimento, intake e cutover separati.

## 2026-12-01
- C0/C1 e C2a PREP/BUILD accettati; C2b.1 INDEX FULL ACCEPTED come candidata tecnica, binding collaborazione e release verificati. C2b.2 nuovo DES FULL ACCEPTED nel perimetro candidato; replay/restore attestati, core 0.8.0 invariato. C2c Shadow PREP offline proposto, non autorizzato; confronto FULL/DELTA INDEX differito. Nessuna promozione o credito.
- B06-B confronto reale delle quattro sorgenti storiche accettato nello scope comparativo; DataBrag 0.8.0 CANDIDATE invariata. C0 contratto Shadow da concordare con DES, senza ripetere AG-04 o promuovere i dati.
- Prima [pre-release sorgente 0.8.0](https://github.com/BeerBelgio/DataBrag/releases/tag/0.8.0) pubblicata, tag verificato su `9799d02ec6276dd34dcdd7a44f1ef11f57ac3d2f`. Fase CANDIDATE invariata; nessun asset aggiuntivo, promozione FINAL o cutover.

## 2026-11-30
- [#13](https://github.com/BeerBelgio/DataBrag/pull/13) integrata: 0.8.0 CANDIDATE pubblica, 237 regressioni per quattro runtime nello staging accettato, compatibilità archivi preservata. B06 audit, confronto sintetico, scope, replay e preparazione live R1 accettati (62/62 Linux e M5). Pilot INDEX reale ancora NOT_RUN; Shadow e cutover HOLD.
- 0.7.1: cambio visibilità PUBLIC; B03 equivalenza reale osservata FULL/DELTA su DataBrag, B04 persistenza e B05 restore/consumer accettati nei rispettivi perimetri. PR #10–#12 consolidano le evidenze documentali; nessuna promozione della baseline candidata o migrazione. Repo tecnica unica; runtime privato fuori da Git.
- 0.7.1 CANDIDATE: PR #8 integra strategia D e compatibilità SQLite, 230/230 consolidamento nei runtime documentati; #9 licenza/notice e README. DB-PUB-001 readiness accettata nel perimetro, pubblicazione e B03 allora da verificare (checkpoint iniziale, superato dagli esiti sopra). Direzione nuova sorgente DES pubblico e DESp escluso dall’acquisizione ordinaria futura; nessun azzeramento dello storico.

## 2026-11-27
- B02 BLOCKED QUOTA_DRIFT dopo due risposte HTTP 200; nessuna baseline o comparazione FULL/DELTA. R1-DIAG e AUTH-ISOLATION chiusi nei propri scope.

## 2026-11-26
- B01 bloccato in preflight; DB-EVID-001 0.7.0 CANDIDATE con 199/199 regressioni offline. Mandato B: Native Gate e Chronicle 0.2 nel perimetro documentato.

## 2026-11-25
- 0.6.0 CANDIDATE, Private Archive, consumer e pilot delimitato; identità DataBrag e Chronicle 0.2.

## 2026-11-24
- Data Acquisition Lab P01–P04: studio offline, non equivalenza produttiva.
