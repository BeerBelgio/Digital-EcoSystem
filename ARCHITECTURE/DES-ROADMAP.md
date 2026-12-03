# Roadmap dell'ecosistema

| Percorso | Stato / prossima condizione |
|---|---|
| INDEX | 0.23.0 FINAL e Benchmark 0.4.0 FINAL, #16–#20 integrate; handoff Bridge; CF-001 separato |
| Bridge | 1.3 Testing sigillata; B0 ricognizione documentale, audit stock integrato e verifica locale prima di B1; FX v2, multipass/history e diritti separati |
| DataBrag | 0.8.0 CANDIDATE PUBLIC; B06-C1/C2a accettati, C2b.1 INDEX FULL ACCEPTED; C2b.2 nuovo DES FULL ACCEPTED candidato; C0 1.0, B1 e B2 OWNER ACCEPTED; lineage storica CLOSED; DELIVERY PREP OWNER ACCEPTED, transfer VERIFIED; preservare candidato, B06-D HOLD |
| [DiGEST](../PROJECTS/digest/STATUS.md) | 0.14.0 main, pre-release 0.13.0; G1/G2a e R0–R4c accettati privatamente, R4b1 OWNER ACCEPTED; R0–R6, G3a LAB e G3b-PREP OWNER ACCEPTED; G3a-Binding e G3b-APPLICATION OWNER ACCEPTED (read-only a pin fissi / seam sintetico); G3b CLOSED / OWNER ACCEPTED (current rev1); G3c PREPARATION ONLY, esecuzione reale HOLD |
| DES storico | Recovery #119 chiuso, pubblicazione paused, checkpoint congelato; Actions disabilitate per decisione owner; R10 cumulativa superata, R1a differita |
| DES/DESp | Release DES 0.4.0; consolidamento documentale 0.4.3; AG-04 prima adozione privata accettata; cutover produttivo HOLD |
| Licenze / pipeline | Studio 05, AG-01/02/03 CLOSED/PASS; Policy 1.0 attiva; [AG-04 continuità](../RESEARCH/CONTINUITY-CUTOFF.md) ACCEPTED_PRIVATE nel perimetro approvato; revisione Foundation 0.4.1 (efficace dopo merge owner), Attribution Policy 1.0 invariata |
| Research | Creative Chronicle solo dopo Bridge; integrazione INDEX/DiGEST dopo DiGEST pubblico e LIVE; R3 differito |

Non costituisce nuove attività censite, release o date obbligatorie. Ciascuna accettazione mantiene il proprio perimetro.

## Ricerca interna — Semantic Flow

[Semantic Flow](../RESEARCH/SEMANTIC-FLOW.md) è il futuro portale consultivo interno al DES pubblico, non un progetto censito separato. SF-A0 concluso; LAB 0.1–0.4.1 OWNER ACCEPTED nei rispettivi perimetri, SF-A3 chiuso sperimentale. SF-A4 / LAB 0.5 candidata: refresh controllato e replay verificati nativamente Intel sullo snapshot pubblico originale; nuovo pin reale, browser senza cache e difetto intermittente mobile simple-layout da verificare. A4 integrazione, revisione UI/UX, QA e pubblicazione richiedono i gate successivi. Percorso parallelo alla convergenza Garden, senza modifiche a Control Room, metriche o governance.

## Studio 03 — checkpoint candidata 02

Consolidamento semantico mirato e Control Room locale; 03e in verifica. Contratto transizione sintetico in review privata. Restano audit semantico completo, privacy, licenze, 03f/03g e gate reali. Questo checkpoint storico precede la pubblicazione documentale, il recovery chiuso del 01/12 e la decisione di non integrare R10 cumulativa.

## Studio 05 — checkpoint candidato

La candidata dello Studio 05 è ripresa in `.github/workflows/document-validation.yml`: un job `validate`, runner Ubuntu standard, Python 3.11 e libreria standard, checkout e setup Python con pin integrali. Trigger PR (opened, synchronize, reopened, ready_for_review), push main e dispatch manuale; niente filtri path, segreti privati, cache, artifact, scritture o acquisizioni. La CI verifica la Control Room senza rigenerarla; annulla solo le run obsolete della stessa PR. Accettazione conclusa: PR #3, CI Draft e Ready e post-merge SUCCESS sul tree integrato. Il validatore strutturale ammette già il solo percorso previsto. Il check documentale non è un gate fidato di attribuzione; nessuna branch protection dichiarata attiva o modificata. La Control Room e i contatori correnti non cambiano. Ritiro di workflow storici, nuove acquisizioni, scritture private, pubblicazione del Garden e migrazione del ledger restano HOLD fino ai rispettivi gate. Il percorso di indipendenza implementativa è approvato; l’esecuzione M4L resta differita al ciclo autorizzato.

## Prima edizione documentale e transizione

L’edizione 0.3.0 separa la pubblicazione della conoscenza dal trasferimento delle funzioni produttive. Alla prima edizione, Control Room e validazione documentale erano disponibili localmente, senza CI hosted. La CI minima è operativa e verificata; Attribution Gate reale, acquisizione DataBrag e cutover DiGEST non attivati. La transizione preserva il vecchio sistema fino ad accettazione e rollback verificati. Le prove documentali non attestano i permessi di redistribuzione dei prodotti o la portabilità dei rispettivi runtime.

## Checkpoint operativo — 01/12/2026

Ordine di lavoro DES: CI documentale minima, gate di attribuzione del nuovo repository e definizione del cutoff, quindi transizione dei motori dopo i rispettivi gate. Nessun nuovo orchestratore o acquisizione privata da CI pubblica. Il sistema storico resta congelato e recuperabile; riattivazione soltanto per una necessità verificata. Non riaprire R10 o R1a per default. Il Garden pubblico resta invariato; release del profilo differita al cutover.

Ricognizione trasversale: nove repository esaminate, 951 file versionati e 76 gruppi di blob identici fra repository alla fotografia dell’audit. Non equivale a verifica semantica completa, runtime o permessi. Preservare asset/font autonomi, fixture di test necessarie e renderer storici fino a migrazione verificata; nessuna deduplica indiscriminata o nuova dipendenza centrale. Le osservazioni operative sono nei NEXT-STEPS dei progetti pertinenti. B4~M4L e HUB restano sulle baseline FINAL; manutenzioni differite non sono nuove attività censite. Pilot Copilot separato e non bloccante (vedere [Quality & Distribution](../RESEARCH/QUALITY-AND-DISTRIBUTION.md)).

## Convergenza verso il Garden

Primo obiettivo LIVE assistito: DataBrag acquisizione autorizzata, DES adapter e proiezione privata, consegna sigillata interoperabile via DataBrag/contratto concordato, DiGEST Inspector e Shadow reale con continuità botanica. INDEX #16 verificata e acquisita, non ancora adottata; replay n9 e segnale collaborativo simulato accettati. R4c U + L4 + L3 Centric e laboratori R0–R6/G3a/G3b-PREP accettati nei rispettivi perimetri sintetici. B1 autorità e B2 Owner Shadow candidato offline a delta zero OWNER ACCEPTED. Lineage storica ricognita, arricchimento differito; requisito futuro di validazione causale e privacy degli output intermedi in architettura. DELIVERY PREP OWNER ACCEPTED e trasferimento locale verificato; G3a-Binding read-only a pin fissi OWNER ACCEPTED; G3b-APPLICATION OWNER ACCEPTED nel seam locale e prove sintetiche. G3b-Migration PREPARATION, ACTIVATION e FIX01 OWNER ACCEPTED; migrazione R1b pending-only accettata. Confirmation PREPARATION e IMPLEMENTATION sintetica, launcher e P0 nativo accettati nei rispettivi perimetri. Il primo tentativo reale si è fermato; riconciliazione read-only ha confermato il pending integro. Corrigendum documentale e Authority Rebinding accettati con nuova qualificazione sintetica M5 e P0 nativo. Il successivo GO distinto ha completato Confirmation REAL, OWNER ACCEPTED: current revisione 1, snapshot storico preservato, candidati separati, nessuna applicazione numerica o nuovo credito. Entrambe le autorità consumate. G3c PREPARATION ONLY autorizzata: revisione counter-only, Real Shadow e accettazione visiva da definire in gate distinti. Esecuzione reale, G4 e G5 HOLD. HTTP/browser ed export reale non qualificati nell’ultimo incremento. Preservare mapping e memoria, distinguere progetti censiti e nuclei. Dopo Shadow, accettazione visiva, last-good, rollback e pubblicazione manuale autorizzata; automazione solo dopo gate distinto. Nessun nuovo orchestratore, writer pubblico o riattivazione DESp.

## Prossimo ciclo M4L

Direzione owner del 01/12/2026: indipendenza dalle derivazioni stock incorporate, non dal runtime Live/Max. COT-003 prepara R0, BRIDGE-009 integra l’audit in B0, BRIDGE-003 resta aperta; Bench4B e winREC recepiscono la regola nei gate pertinenti, senza riscrittura generale. Ripresa dopo i cantieri attuali, senza subordinare il percorso originale a una risposta Ableton. Nessuna modifica device o distribuzione implicita.
