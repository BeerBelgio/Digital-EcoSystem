# Roadmap dell'ecosistema

| Percorso | Stato / prossima condizione |
|---|---|
| INDEX | 0.23.0 FINAL e Benchmark 0.4.0 FINAL, #16–#20 integrate; handoff Bridge; CF-001 separato |
| Bridge | 1.3 Testing sigillata; B0 ricognizione documentale, audit stock integrato e verifica locale prima di B1; FX v2, multipass/history e diritti separati |
| DataBrag | 0.8.0 CANDIDATE PUBLIC; B06-B confronto quattro sorgenti storiche accettato; B06-C0 design, nuova acquisizione e Shadow HOLD |
| [DiGEST](../PROJECTS/digest/STATUS.md) | 0.14.0 PUBLIC/STAGING/PARTIAL, pre-release 0.13.0; F0–F4 accettate in locale; G Inspector offline, native/browser pending; continuità botanica e intake reale separati |
| DES storico | Recovery #119 chiuso, pubblicazione paused, checkpoint congelato; Actions disabilitate per decisione owner; R10 cumulativa superata, R1a differita |
| DES/DESp | Release DES 0.4.0; consolidamento documentale 0.4.2; AG-04 prima adozione privata accettata; cutover produttivo HOLD |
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

Primo obiettivo LIVE assistito: DataBrag acquisizione incrementale autorizzata, DES adapter e proiezione privata, DiGEST Inspector e Shadow reale con continuità botanica. Collaborazioni esterne riconosciute qualitativamente dal DES su prove verificabili, non credito personale: INDEX #16 è il caso di accettazione. Preservare mapping storico, separare stati di diario e numero dei nuclei; nessuna migrazione automatica. Dopo Shadow, accettazione visiva, last-good, rollback e pubblicazione manuale autorizzata; automazione solo dopo gate distinto. Nessun nuovo orchestratore, writer pubblico o riattivazione DESp.

## Prossimo ciclo M4L

Direzione owner del 01/12/2026: indipendenza dalle derivazioni stock incorporate, non dal runtime Live/Max. COT-003 prepara R0, BRIDGE-009 integra l’audit in B0, BRIDGE-003 resta aperta; Bench4B e winREC recepiscono la regola nei gate pertinenti, senza riscrittura generale. Ripresa dopo i cantieri attuali, senza subordinare il percorso originale a una risposta Ableton. Nessuna modifica device o distribuzione implicita.
