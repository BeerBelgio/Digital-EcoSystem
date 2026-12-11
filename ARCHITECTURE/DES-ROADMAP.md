# Roadmap dell'ecosistema

| Percorso | Stato / prossima condizione |
|---|---|
| INDEX | 0.25.0 FINAL e Benchmark 0.4.0 FINAL; Background e Dual FX accettati in INDEX; ottimizzazione A/B, CF-001 separato |
| Bridge | 1.3 Testing / Project Resources M5 accettata; B0/B1 conclusi, Intel PENDING; BRIDGE-009 Mirror v1.0, BG e allocazione dinamica come direzioni host; diritti BRIDGE-003 separati |
| DataBrag | FC08 pre-release 0.9.0; MO01 CLOSED, MERGES LIVE 125 al checkpoint #20, cinque FROZEN e due FULL; MC01 GitHub-first in preparazione |
| [DiGEST](../PROJECTS/digest/STATUS.md) | FC08 pre-release 0.15.0; MO01 automatic LIVE accettato; consumer MC01 5/5 da code review, gate futuro; Evolution/Workbench/labor limae HOLD |
| DES storico | Recovery #119 chiuso, checkpoint congelato, Actions disabilitate; Garden storico preservato come rollback, sostituito dall'edizione FC08 |
| DES/DESp | Release DES 0.4.0; edizione documentale 0.5.0 proposta; MO01 automatic LIVE e ciclo ordinario #20 qualificati; Standing 03 MERGES/DES fino al 09/01/2027 16:47:24 UTC; AG-04 preservato |
| Licenze / pipeline | Studio 05, AG-01/02/03 CLOSED/PASS; Policy 1.0 attiva; [AG-04 continuità](../RESEARCH/CONTINUITY-CUTOFF.md) ACCEPTED_PRIVATE nel perimetro approvato; revisione Foundation 0.4.1 (efficace dopo merge owner), Attribution Policy 1.0 invariata |
| Research | Creative Chronicle solo dopo Bridge; integrazione INDEX/DiGEST dopo DiGEST pubblico e LIVE; R3 differito |

Ordine corrente: completare MC01 e ripristino Garden, preservando il servizio MERGES e la normale evoluzione INDEX/Bridge. MC01-P studio consegnato; verifica storica e contratto attributivo comune prima del GO applicativo. Semantic Flow/ATLAS HOLD fino a conclusione del ripristino Garden; labor limae separato. Non costituisce nuove attività censite, release o date obbligatorie. Ciascuna accettazione mantiene il proprio perimetro.

## Ricerca interna — Semantic Flow

[Semantic Flow](../RESEARCH/SEMANTIC-FLOW.md) è il futuro portale consultivo interno al DES pubblico, non un progetto censito separato. SF-A0 concluso; LAB 0.1–0.4.1 OWNER ACCEPTED nei rispettivi perimetri, SF-A3 chiuso sperimentale. SF-A4 / LAB 0.5 candidata: refresh controllato e replay verificati nativamente Intel sullo snapshot pubblico originale; nuovo pin reale, browser senza cache e difetto intermittente mobile simple-layout da verificare. A4 integrazione, revisione UI/UX, QA e pubblicazione richiedono i gate successivi. Decisione owner 11/12: Semantic Flow e ATLAS in HOLD fino alla conclusione del ripristino Garden. Nessun nuovo cantiere o modifica a Control Room, metriche o governance per questo filone.

## Consolidamento operativo — 11/12/2026

MO01 e ciclo ordinario #20 qualificati. Audit delle 20 notifiche GitHub Actions del 10/12: quattro CI DES su README non sincronizzato, cinque startup failure relay su pull_request_target, quattro run diagnostici FIX01, un relay #16 con private-key assente, una CI FIX01 con test contratto sorgente falliti, cinque run INDEX su candidate antecedenti alla FINAL o retry FIX01. I gate successivi hanno superato le anomalie bloccanti; intermittenza software INDEX e causa degli eventi grafici restano aperte. I cinque startup failure sono coerenti con policy relay push-only, ma la causa amministrativa puntuale non è verificata dal connettore. Esempio #20: [push SUCCESS](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/48618738442), [pull_request_target startup_failure](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/48618741537), pubblicazione LIVE SUCCESS. Preparare Control Room prima dell'apertura PR per ridurre i fallimenti prevedibili. Allineamento trigger relay da qualificare separatamente: non modificare AG03, policy amministrative, secret o configurazione LIVE in questo consolidamento. Non disabilitare globalmente notifiche né test.

## Studio 03 — checkpoint candidata 02

Consolidamento semantico mirato e Control Room locale; 03e in verifica. Contratto transizione sintetico in review privata. Restano audit semantico completo, privacy, licenze, 03f/03g e gate reali. Questo checkpoint storico precede la pubblicazione documentale, il recovery chiuso del 01/12 e la decisione di non integrare R10 cumulativa.

## Studio 05 — checkpoint candidato

La candidata dello Studio 05 è ripresa in `.github/workflows/document-validation.yml`: un job `validate`, runner Ubuntu standard, Python 3.11 e libreria standard, checkout e setup Python con pin integrali. Trigger PR (opened, synchronize, reopened, ready_for_review), push main e dispatch manuale; niente filtri path, segreti privati, cache, artifact, scritture o acquisizioni. La CI verifica la Control Room senza rigenerarla; annulla solo le run obsolete della stessa PR. Accettazione conclusa: PR #3, CI Draft e Ready e post-merge SUCCESS sul tree integrato. Il validatore strutturale ammette già il solo percorso previsto. Il check documentale non è un gate fidato di attribuzione; nessuna branch protection dichiarata attiva o modificata. La Control Room e i contatori correnti non cambiano. Ritiro di workflow storici, nuove acquisizioni, scritture private, pubblicazione del Garden e migrazione del ledger restano HOLD fino ai rispettivi gate. Il percorso di indipendenza implementativa è approvato; l’esecuzione M4L resta differita al ciclo autorizzato.

## Prima edizione documentale e transizione

L’edizione 0.3.0 separa la pubblicazione della conoscenza dal trasferimento delle funzioni produttive. Alla prima edizione, Control Room e validazione documentale erano disponibili localmente, senza CI hosted. La CI minima è operativa e verificata; Attribution Gate reale, acquisizione DataBrag e cutover DiGEST non attivati. La transizione preserva il vecchio sistema fino ad accettazione e rollback verificati. Le prove documentali non attestano i permessi di redistribuzione dei prodotti o la portabilità dei rispettivi runtime.

## Checkpoint operativo — 01/12/2026

Ordine di lavoro DES: CI documentale minima, gate di attribuzione del nuovo repository e definizione del cutoff, quindi transizione dei motori dopo i rispettivi gate. Nessun nuovo orchestratore o acquisizione privata da CI pubblica. Il sistema storico resta congelato e recuperabile; riattivazione soltanto per una necessità verificata. Non riaprire R10 o R1a per default. Il Garden pubblico resta invariato; release del profilo differita al cutover.

Ricognizione trasversale: nove repository esaminate, 951 file versionati e 76 gruppi di blob identici fra repository alla fotografia dell’audit. Non equivale a verifica semantica completa, runtime o permessi. Preservare asset/font autonomi, fixture di test necessarie e renderer storici fino a migrazione verificata; nessuna deduplica indiscriminata o nuova dipendenza centrale. Le osservazioni operative sono nei NEXT-STEPS dei progetti pertinenti. B4~M4L e HUB restano sulle baseline FINAL; manutenzioni differite non sono nuove attività censite. Pilot Copilot separato e non bloccante (vedere [Quality & Distribution](../RESEARCH/QUALITY-AND-DISTRIBUTION.md)).

## Convergenza verso il Garden — checkpoint storico pre-FC08

Primo obiettivo LIVE assistito: DataBrag acquisizione autorizzata, DES adapter e proiezione privata, consegna sigillata interoperabile via DataBrag/contratto concordato, DiGEST Inspector e Shadow reale con continuità botanica. INDEX #16 verificata e acquisita, non ancora adottata; replay n9 e segnale collaborativo simulato accettati. R4c U + L4 + L3 Centric e laboratori R0–R6/G3a/G3b-PREP accettati nei rispettivi perimetri sintetici. B1 autorità e B2 Owner Shadow candidato offline a delta zero OWNER ACCEPTED. Lineage storica ricognita, arricchimento differito; requisito futuro di validazione causale e privacy degli output intermedi in architettura. DELIVERY PREP OWNER ACCEPTED e trasferimento locale verificato; G3a-Binding read-only a pin fissi OWNER ACCEPTED; G3b-APPLICATION OWNER ACCEPTED nel seam locale e prove sintetiche. G3b-Migration PREPARATION, ACTIVATION e FIX01 OWNER ACCEPTED; migrazione R1b pending-only accettata. Confirmation PREPARATION e IMPLEMENTATION sintetica, launcher e P0 nativo accettati nei rispettivi perimetri. Il primo tentativo reale si è fermato; riconciliazione read-only ha confermato il pending integro. Corrigendum documentale e Authority Rebinding accettati con nuova qualificazione sintetica M5 e P0 nativo. Il successivo GO distinto ha completato Confirmation REAL, OWNER ACCEPTED: current revisione 1, snapshot storico preservato, candidati separati, nessuna applicazione numerica o nuovo credito. Entrambe le autorità consumate. G3c PREPARATION ONLY autorizzata: revisione counter-only, Real Shadow e accettazione visiva da definire in gate distinti. Esecuzione reale, G4 e G5 HOLD. HTTP/browser ed export reale non qualificati nell’ultimo incremento. Preservare mapping e memoria, distinguere progetti censiti e nuclei. Dopo Shadow, accettazione visiva, last-good, rollback e pubblicazione manuale autorizzata; automazione solo dopo gate distinto. Nessun nuovo orchestratore, writer pubblico o riattivazione DESp.

## Prossimo ciclo M4L

Direzione owner del 01/12/2026: indipendenza dalle derivazioni stock incorporate, non dal runtime Live/Max. COT-003 prepara R0, BRIDGE-009 integra l’audit in B0, BRIDGE-003 resta aperta; Bench4B e winREC recepiscono la regola nei gate pertinenti, senza riscrittura generale. Ripresa dopo i cantieri attuali, senza subordinare il percorso originale a una risposta Ableton. Nessuna modifica device o distribuzione implicita.
