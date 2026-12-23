---
project: "DataBrag"
phase: "CANDIDATE"
work_state: "DONE"
next_owner: "MATTE"
priority: "UNVERIFIED"
effort: "UNVERIFIED"
observed_at: "2026-12-22"
build_ref: "MC02 Patrimony · Garden 8/8 LIVE"
next_action: "Nessuna attività aperta nel perimetro documentato."
---

# DataBrag — Stato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> **Event in brief:** Next action DATABRAG-001: agree on the Shadow B06-C0 contract and the incremental update.
>
> 0.8.0 is candidate and public as a source pre-release, not FINAL. Main and tag are verified.
>
> What works: 237 regressions for each of four runtimes in the accepted staging, 237/237 on Linux in the final consolidation; reader compatibility 0.6.0–0.8.0 and writer 0.8.0.
>
> What has been accepted: the real evidence B03–B05 (FULL/DELTA equivalence, persistence/restore, independent consumer) and B06/B06-B in the comparative perimeter.
>
> What is missing: independent anonymous verification of the distribution; Shadow B06-C0 contract. New acquisition, real import and cutover are in HOLD.
<!-- plain:end -->

## Checkpoint 22/12/2026 — Shiny Cleanup e preparazione 0.11.0

S3 correttivo [Intake 51015044375](https://github.com/BeerBelgio/DataBrag/actions/runs/51015044375) qualificato; COMMITS 12, milestone 13. Ultimo snapshot pubblicato al cutoff 10:17:28 UTC: COMMITS 1430, MERGES 139, RELEASES 26. [PR #44](https://github.com/BeerBelgio/DataBrag/pull/44) collector portabile, [#45](https://github.com/BeerBelgio/DataBrag/pull/45) ritiro shadow R3, [#46](https://github.com/BeerBelgio/DataBrag/pull/46) correzione compatibilità del checkpoint con [CI](https://github.com/BeerBelgio/DataBrag/actions/runs/51060816596) SUCCESS, merge owner verificato. Preflight owner 22/12 PASS: riferimenti ancora ancorati a PR43; ultimo Garden integro, rebind 12→13 / 13→14 e nuovo Intake HOLD. [PR #47](https://github.com/BeerBelgio/DataBrag/pull/47) integrata: sorgente 0.11.0 su main; pre-release non ancora pubblicata, distinta dalla qualifica produttiva e dalla fase CANDIDATE.

## Verifica 21/12/2026 — ciclo ordinario DES #32

Il ciclo ordinario del [merge DES #32](https://github.com/BeerBelgio/Digital-EcoSystem/pull/32) è verificato: [notifica](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/50399017214), [Intake](https://github.com/BeerBelgio/DataBrag/actions/runs/50399041197). Il log registra il salvataggio del patrimonio; il checkpoint contiene identità native dei tre commit della PR e del merge. COMMITS 1411 → 1415, MERGES 136 → 137. Le prove sono del ciclo originale, non di un nuovo dispatch. Presa d’atto esplicita di Matte il 22/12/2026: **DATABRAG-002 OWNER ACCEPTED / DONE**. Prove originali preservate; fase prodotto invariata (CANDIDATE).

## Checkpoint 18/12/2026 — MC02 Patrimony LIVE

[DataBrag #40](https://github.com/BeerBelgio/DataBrag/pull/40) integrata. [Intake 50355649578](https://github.com/BeerBelgio/DataBrag/actions/runs/50355649578) completato con successo nei job patrimony e intake. Il lettore isolato alimenta lo stesso ciclo hosted senza dipendenze locali. Il ripristino dei relay è confermato dall’owner. [Criteri e valori al checkpoint](../../SYSTEM/METRICS.md).

[DataBrag #41](https://github.com/BeerBelgio/DataBrag/pull/41) integrata dopo la [qualifica isolata](https://github.com/BeerBelgio/DataBrag/actions/runs/50358941835) con 35 prove Patrimony e 74 regressioni superate. Il [run 50369233236](https://github.com/BeerBelgio/DataBrag/actions/runs/50369233236) ha salvato il nuovo censimento con esito `QUALIFIED MILESTONES_QUALIFIED PATRIMONY_STORED`. La verifica sul run originale ha confermato la generazione 11 senza ripetere il dispatch. [Conteggi e regole](../../SYSTEM/METRICS.md#garden-editorial-alignment--live).

## Checkpoint 16/12/2026 — publisher R2 multi-repository

**PUBLISHER REBIND ZERO / GARDEN CURRENT / RELAY RESTORED.** [DataBrag #36](https://github.com/BeerBelgio/DataBrag/pull/36) integrata sul [main qualificato](https://github.com/BeerBelgio/DataBrag/tree/e19e46a6ebd59f3b9f871ab04177dde4290a6668). [CI isolata](https://github.com/BeerBelgio/DataBrag/actions/runs/49865254106) 40/40 PASS: estensione della facade GET delle bozze alle otto sorgenti registrate, token App temporaneo limitato alla sorgente armata, separazione dal Source Reader e da Intake, test negativi cross-repository, nessuna nuova pubblicazione con precedente intent non risolto o non adottato. Il token App sottostante conserva Contents write; non è un token GitHub read-only. Rebind tecnico 14/14 attestato da owner e [Intake](https://github.com/BeerBelgio/DataBrag/actions/runs/49868750710) SUCCESS / QUALIFIED MILESTONES_QUALIFIED; COMMITS generation 6 e RELEASES generation 4 durevoli, solo INDEX ancora armato. [Storage](https://github.com/BeerBelgio/DataBrag/tree/d499e6186c6b77bec432eed6b0ce484a296d128e); snapshot, journal, adozioni, riserve, crediti e otto aggregati invariati rispetto al cutoff 17:08:47 UTC qui sotto. [Replay DiGEST](../digest/STATUS.md#checkpoint-16122026--rebind-publisher-zero) e relay ripristinato dopo verifica owner; nessun ulteriore Intake. Nessuna estensione del grant App, nuova bozza, tag, release o credito da questo consolidamento. Per DES, DataBrag e DiGEST restano da verificare grant effettivo, armamento singolo, accesso alla bozza autentica e ciclo nativo. Pre-release sorgente 0.10.0 pianificata, non pubblicata. MC02 prossimo cantiere; epoch, enrollment e adozione produttiva ancora soggetti a gate dedicati.

## Checkpoint 16/12/2026 — MC01 RELEASES LIVE

**PRODUCTIVE RECOVERY ACCEPTED.** [Main qualificato](https://github.com/BeerBelgio/DataBrag/tree/abdf475c189eb881bc4b5ed845c16d14e66d1846), [#34](https://github.com/BeerBelgio/DataBrag/pull/34) diagnostica e [#35](https://github.com/BeerBelgio/DataBrag/pull/35) fix entrypoint: l'esecuzione come script costruiva una classe Port distinta da quella importata dal journal. La correzione mantiene il controllo di tipo esatto e rende esplicito il recovery pendente. [Recovery hosted isolato](https://github.com/BeerBelgio/DataBrag/actions/runs/49851882988) PASS/NO_CREDIT; [CI fix](https://github.com/BeerBelgio/DataBrag/actions/runs/49852983501) 21/21 PASS; rebind 14/14 e relay restore attestati dal readback owner. [Intake produttivo](https://github.com/BeerBelgio/DataBrag/actions/runs/49855176422) SUCCESS / QUALIFIED MILESTONES_QUALIFIED. Receipt originale INDEX 0.27.0, release ID 483934243, [run originale](https://github.com/BeerBelgio/index-html/actions/runs/49824577133) attempt 1; PUBLISHED, adottata una volta, nessun conflitto. INDEX 0.26.0 resta alternativa NO_CREDIT. Nessuna ripubblicazione.

**Contatori al cutoff 16/12/2026 17:08:47 UTC:** MERGES 134 (119 +15), COMMITS 1405 (1370 +35), RELEASES 23 (22 +1 al seal R2); BUILDS 201, REVISIONS 27, TEST SESSIONS 33 BASELINE_ONLY/FROZEN; PROJECTS 10 e ACTIVITIES 8 FULL. [Storage](https://github.com/BeerBelgio/DataBrag/tree/e2b56a419136098584543241fe5c9ae020599a91), [snapshot-output](https://github.com/BeerBelgio/DataBrag/blob/89df3d2987c6fd0a4cabcbf1731f94e408b0d07d/snapshots/current.json), SHA-256 snapshot `660ca2efbe809cea15f108070f075406d736af6f85e0ea21942389840f02a993`. Snapshot identico tra i due ref; [Garden CURRENT](../digest/STATUS.md#checkpoint-16122026--mc01-releases-live). Standing 03 e autorità COMMITS/RELEASES indipendenti; scadenza 09/01/2027 16:47:24 UTC. Al checkpoint di recovery qui descritto: R2 milestone generation 3, solo INDEX armato; superato dal rebind generation 4 riportato sopra. Nuove sorgenti richiedono gate distinti. MC02 epoch/enrollment e GPR HOLD; nessun credito retroattivo. Release sorgente 0.9.0 resta pre-release.

## Checkpoint 14/12/2026 — R2 LIVE RESTORED

[DataBrag #28](https://github.com/BeerBelgio/DataBrag/pull/28) integrata sul [main R2](https://github.com/BeerBelgio/DataBrag/tree/8e66cbf01d06360bf3a287e42e761098d02e65cd). Il [primo dispatch owner I3](https://github.com/BeerBelgio/DataBrag/actions/runs/49335472620) è fallito per HTTP 503 al controllo d’identità della repository, prima dell’acquisizione. Checkpoint invariato e journal preservato. Dopo preflight fresco e GO separato, [un nuovo dispatch owner](https://github.com/BeerBelgio/DataBrag/actions/runs/49346599338) ha concluso SUCCESS / QUALIFIED e avviato DiGEST. Readback tecnico DES e verifica artistica owner accettati. Ripristinato soltanto il relay DES.

**Contatori al checkpoint.** MERGES 133 (119 +14), COMMITS 1396 (1370 +26), incremento effettivo del recovery +12. RELEASES 19, BUILDS 201, REVISIONS 27 e TEST SESSIONS 33 FROZEN. PROJECTS 10 e ACTIVITIES 8 FULL. Il rebind tecnico COMMITS generation 2 è durabile. Standing 03 e autorità COMMITS indipendenti e invariate, con scadenza 09/01/2027 16:47:24 UTC. [Storage](https://github.com/BeerBelgio/DataBrag/tree/dc4120ad90dc407c720c5d147388077c83e8d178) e [snapshot pubblico](https://github.com/BeerBelgio/DataBrag/blob/d364c49ced0ff67a3b9cc96104e70de65f8712a3/snapshots/current.json). [Readback DiGEST e Garden](../digest/STATUS.md#checkpoint-14122026--r2-live-restored). RELEASES produttivo, zero seal ed epoch/enrollment MC02 restano HOLD.

## Checkpoint 14/12/2026 — MC01 COMMITS LIVE

**Migrazione iniziale accettata tecnicamente e artisticamente dall’owner.** [DataBrag #24](https://github.com/BeerBelgio/DataBrag/pull/24) e [#25](https://github.com/BeerBelgio/DataBrag/pull/25) integrate nel [main qualificato](https://github.com/BeerBelgio/DataBrag/tree/3c2548f4999162a580fd83fd5d20e6c29e67380d). Continuità legacy dopo FIX01 qualificata il 13/12, I7 e I8 accettati e installazione REV2 riuscita. [Run produttivo](https://github.com/BeerBelgio/DataBrag/actions/runs/49246754172) SUCCESS / `MIGRATED_ZERO`. True forward fallback e consumer integrato chiusi. Primo incremento prospettico COMMITS LIVE: NOT_RUN.

**Contatori al checkpoint.** MERGES 131 (119 +12) e COMMITS 1373 (1370 +3) in BASELINE_DELTA. RELEASES 19, BUILDS 201, REVISIONS 27 e TEST SESSIONS 33 FROZEN. PROJECTS 10 e ACTIVITIES 8 FULL. Adottate tre identità COMMITS di INDEX #29, preservate tre esclusioni DES #26. Standing 03 resta limitata a MERGES/DES. Enrollment COMMITS generation 1, OWNER_PR, quattro sorgenti, scadenza 09/01/2027 16:47:24 UTC. Le due autorità sono indipendenti.

**Readback.** [Storage](https://github.com/BeerBelgio/DataBrag/tree/797883492b5343029822d7a8fa13e3c88e82ad29) e [snapshot pubblico](https://github.com/BeerBelgio/DataBrag/blob/70da65a3e74be522d8d9f698cf4d834e96d47ba2/snapshots/current.json). SHA-256 snapshot `3539c80e78e50e77d2eef0ead9cc5f7bba37d499c932d759cbeccfaa284577f7`. Consumo e pubblicazione documentati nel [checkpoint DiGEST](../digest/STATUS.md#checkpoint-14122026--mc01-commits-live).

**RELEASES M3** qualificazione funzionale accettata in sandbox. Cancellazione integrale hosted NOT_RUN, limite della prova. RELEASES produttivo non autorizzato. MC02 mantiene epoch ed enrollment in HOLD. GPR HOLD.

## Checkpoint storico 13/12/2026 — prima della migrazione COMMITS LIVE

MERGES LIVE 130 (119 +11), Standing 03 limitata a DES fino al 09/01/2027 16:47:24 UTC. [Intake #25](https://github.com/BeerBelgio/DataBrag/actions/runs/49093899494) SUCCESS; [snapshot pubblico](https://github.com/BeerBelgio/DataBrag/blob/62b485f3cf94c0fa3e98e286a2ff103a565e27bd/snapshots/current.json). COMMITS 1370, RELEASES 19, BUILDS 201, REVISIONS 27, TEST SESSIONS 33 restano BASELINE_ONLY/FROZEN; PROJECTS 10 e ACTIVITIES 8 FULL.

**COMMITS — AUTHENTIC SPLIT SHADOW INCREMENT / DES TECHNICAL ACCEPTED.** Baseline storica e frontiere prospettiche qualificate nello scope isolato. Shadow Zero 1370; [INDEX #29](https://github.com/BeerBelgio/index-html/pull/29) ha fornito due commit introdotti e il wrapper owner, +3 distinti. [Acquisizione hosted](https://github.com/BeerBelgio/DataBrag/actions/runs/49110518795) SUCCESS attempt 1; restore, incremento, replay e disabled fallback same-domain accettati. True forward fallback NOT_RUN: il prossimo avanzamento ordinario MERGES deve preservare i tre crediti shadow. Nessuna iscrizione produttiva o cutover.

**RELEASES — AUTHENTIC PUBLICATION & REPLAY / DES TECHNICAL ACCEPTED, NO_CREDIT.** In sandbox isolata, publisher corretto e integrato; pubblicazione unica, tag/asset preservati, receipt nativa indipendente, intent/attempt/resolution durevoli. Pubblicazione (run storico `49120036577`), receipt (run storico `49120134990`), replay 1 (run storico `49121045522`) e replay 2 (run storico `49121071200`) SUCCESS. Custody dismessa il 18/12/2026 dopo backup e prova di ripristino owner (`CUSTODY-RETIREMENT-20261218T091732Z`); gli ID rimangono riferimenti storici, non URL attivi. Esclusione PILOT_NO_CREDIT invariata. Journal risolto PUBLISHED, entrambi i replay NOOP, snapshot invariato. Cancellazione integrale prima della riconciliazione NOT_RUN: il workflow originario ha completato la riconciliazione. Entrambe le flag disarmate secondo owner; nessuna ripubblicazione. Recovery hosted da interruzione integrale e enrollment produttivo restano HOLD.

**MC02 — BUILDS / REVISIONS / TEST SESSIONS.** Contratto comune e preparazione isolata accettati; INDEX admission REV3, cross-check sintetico PASS/FAIL alternativo e preflight nativo filesystem/toolchain accettati. Disgiunzione storica e epoch autentica non ancora dimostrate; nessun credito retroattivo. OPT-014 segue il percorso creativo ordinario NO_CREDIT. Native Evidence Receipt generalizzato e GPR HOLD. Originali, grant, seal e prove private conservati fuori dal DES pubblico.

## Checkpoint del 11/12/2026 — superato dal checkpoint corrente

**Stato al 11/12/2026. MO01 CLOSED / DES ACCEPTED / OWNER ACCEPTED.** Standing 03 attiva per MERGES / DES dal 10/12/2026 16:47:24 UTC al 09/01/2027 16:47:24 UTC; relay automatico e Intake LIVE. Primo ciclo automatico [DES #19](https://github.com/BeerBelgio/Digital-EcoSystem/pull/19), [Intake 48613024023](https://github.com/BeerBelgio/DataBrag/actions/runs/48613024023) SUCCESS, MERGES 124, readback pubblico indipendente M5 PASS e accettazione artistica owner. [Replay 48614343267](https://github.com/BeerBelgio/DataBrag/actions/runs/48614343267) SUCCESS, snapshot e crediti invariati. [DES #20](https://github.com/BeerBelgio/Digital-EcoSystem/pull/20) esercizio ordinario, [Intake 48618772596](https://github.com/BeerBelgio/DataBrag/actions/runs/48618772596) SUCCESS, MERGES 125 / BASELINE_DELTA, baseline 119, sei crediti distinti e dodici review MERGES. [Storage](https://github.com/BeerBelgio/DataBrag/tree/8bd303e47e93f96f9b0ed4dab0becdfe48922345) e [snapshot pubblico](https://github.com/BeerBelgio/DataBrag/blob/fe408d3084abdaff80eeee4fb53c313692ae6fab/snapshots/current.json) corrispondenti; SHA-256 `b40cba8e95173bd91f29d982fd42b52e325058208f05d9272fc4216a02715c5c`. Main applicativo `ee89597e7dda21b25ca00eb6d56e7cf0c05151d7` invariato. Valori riferiti al checkpoint #20, non pin immutabili dell'esercizio futuro. PROJECTS 10 e ACTIVITIES 8 FULL; RELEASES 19, COMMITS 1370, BUILDS 201, REVISIONS 27, TEST SESSIONS 33 FROZEN.

MC01-A studio accettato; MC-D01 approvata. MC01-P consegnato: direzione owner GitHub-first, attribuzione personale/delegata distinta, provenienza comune COMMITS/BUILDS da qualificare. Compatibilità quantitativa e semantica dei 1370 commit storici ancora da verificare sugli originali; nessun credito delegato anticipato. Native Evidence Receipt HOLD, corsie locali differibili; sessioni FAIL verificate ammissibili come direzione owner subordinata alla verifica storica. Nessun GO implementativo o nuova authority. GPR HOLD.

## Checkpoint Recovery del 10/12/2026 — prima di MO01

Relay #17 qualificato in shadow, recupero owner #18 SUCCESS ([run 48594937996](https://github.com/BeerBelgio/DataBrag/actions/runs/48594937996)); Standing 03 riconciliata ([run 48597163050](https://github.com/BeerBelgio/DataBrag/actions/runs/48597163050)), storage `6a87cef3ddf344597eb5fa234e56a934f79d201a`, MERGES 123, FC08 pubblico ancora 119 a quel checkpoint. Superato da MO01.

## Checkpoint Recovery del 09/12/2026

**Stato al 09/12/2026.** Il Recovery shadow ha rappresentato un solo incremento MERGES (119 → 120) per la [PR DES #15](https://github.com/BeerBelgio/Digital-EcoSystem/pull/15). Il ciclo è stato avviato dall’owner e il [replay](https://github.com/BeerBelgio/DataBrag/actions/runs/48357986278) ha preservato credito e checkpoint. La [sonda Intake](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/48373679456) ha qualificato trasporto e revoca in un ambiente isolato. Restano da qualificare il relay su un evento reale e il primo incremento automatico in shadow. Recovery fermo, relay disabilitato, FC08 pubblico invariato.

## Checkpoint FC08 del 08/12/2026

**Verifica FC08:** FC08 FIRST PRODUCTION SNAPSHOT DES ACCEPTED. [Main qualificato](https://github.com/BeerBelgio/DataBrag/tree/bd360b2517733285ff5518eb5f81b7a6034ef74f), PR #14–#17 integrate. Prima acquisizione informativa accettata con limiti storici NOT_RECORDED preservati; writer sintetico e safety/audit qualificati, adattatore first-publication 100/100 hosted. [Run 47537195814](https://github.com/BeerBelgio/DataBrag/actions/runs/47537195814) SUCCESS attempt 1 (plan, publish, postcheck); [snapshot pubblico immutabile](https://github.com/BeerBelgio/DataBrag/blob/9f47a9f9501ab21c8c95ffa9a47f66f31158ca64/snapshots/current.json) esatto, cutoff 04/12/2026, 6 BASELINE_ONLY/FROZEN e 2 FULL/QUALIFIED_SCOPE. Cleanup dei due secret temporanei confermato dall'owner; private rebinding A chiuso, launcher non attivato. Nessuna nuova acquisizione, credito o automazione implicita. Studio Counter Activation avviato dall'owner; aggiornamenti incrementali e automazione da qualificare. [Pre-release 0.9.0 pubblicata](https://github.com/BeerBelgio/DataBrag/releases/tag/0.9.0) per consolidare FC08. Fase CANDIDATE invariata.

## Checkpoint storico precedente a FC08

**Baseline documentale:** 02/12/2026. **Build:** 0.8.0 CANDIDATE, repository pubblica; non FINAL. **Stato lavoro:** TO_PREPARE.

[Main 0.8.0](https://github.com/BeerBelgio/DataBrag/tree/9799d02ec6276dd34dcdd7a44f1ef11f57ac3d2f), [PR #13](https://github.com/BeerBelgio/DataBrag/pull/13) integrata. Visibilità e main verificati il 01/12. [Pre-release sorgente 0.8.0](https://github.com/BeerBelgio/DataBrag/releases/tag/0.8.0) pubblicata il 01/12/2026; tag verificato sul commit del main indicato sopra, nessun asset aggiuntivo. Fase CANDIDATE invariata. Motore source-available; dati reali, credenziali, journal e archivi privati fuori da Git. Nessun secondo repository tecnico. Verifica anonima indipendente della distribuzione ancora da completare.

237 regressioni per ciascuno di quattro runtime Linux/Intel/M5 nello staging accettato; 237/237 Linux sul consolidamento finale. Compatibilità reader 0.6.0–0.8.0, writer 0.8.0; Archive e Chronicle/Consumer 0.2 invariati. Evidenze B03–B05 accettate nei rispettivi perimetri sulla 0.7.1. B06-A/B chiuse, C0 completato, C1 ACCEPTED_PRIVATE, C2a PREP/BUILD accettati: tre baseline native candidate distinte. C2b.1 INDEX FULL ACCEPTED, T1 preserva T0 e include prima acquisizione PR; binding #16 e release 0.23.0 verificati secondo il dossier accettato. FULL/DELTA reale differito per decisione owner; nessun credito o promozione. C2b.2 nuovo DES FULL ACCEPTED nel perimetro candidato: secondo tentativo accettato, core invariato, replay offline e restore attestati. Pin e cutoff storici preservati; la successiva evoluzione del main è un delta distinto. Coverage repository/commit/release/PR osservata, run e branch NOT_ACQUIRED, identità tag non verificata; acquisizione non atomica. HUB/B4~M4L mantengono coverage precedente; DESp congelato. C2c.1 preparazione tecnica accettata; C0 1.0 autorizzato prospetticamente per lo Shadow privato a delta zero. R3/R4/R5A e B1 hanno chiuso la qualificazione tecnica e di autorità; B2 Owner Shadow OWNER ACCEPTED nel perimetro del candidato offline, senza promozione. Riconciliazione deterministica su quattro baseline indipendenti, replay NOOP e conservazione di AG-04; nessuna nuova attribuzione. Ricognizione strutturale della lineage storica conclusa, relazioni dichiarate e unknown preservati; arricchimento storico differito. DELIVERY PREP A–E OWNER ACCEPTED per la proiezione esatta: minimizzazione, privacy, mapping, coverage, provenienza e autorità qualificati secondo i dossier accettati. Trasferimento locale autorizzato e verificato sul M5; prove referenziate risolte senza duplicare gli archivi. G3a-Binding reale read-only e G3b-APPLICATION accettati nei rispettivi perimetri DiGEST. Preservare la consegna qualificata; nessun ulteriore sviluppo DataBrag necessario per questo candidato salvo drift o incompatibilità consumer concreta. B06-D HOLD. Nessuna nuova acquisizione, intake produttivo, promozione o cutover. Evidenze native custodite in privato.

[Prossimi passi](NEXT-STEPS.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** Nessuna release FINAL pubblicata.
