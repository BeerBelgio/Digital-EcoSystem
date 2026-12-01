# Roadmap dell'ecosistema

| Percorso | Stato / prossima condizione |
|---|---|
| INDEX | 0.22.1 FINAL; #16–#19 da integrare secondo dipendenze; componenti mature prima della conclusione UI #19, poi Pages e release; benchmark accettati preservati |
| Bridge | Ripresa dopo INDEX; OpenMosh, WebGL2 v2, multipass/history, due layer FX seriali, mapping e rendering; doppio FX nello stesso layer distinto; diritti/portabilità separati |
| DataBrag | 0.8.0 CANDIDATE PUBLIC, pre-release sorgente pubblicata, B06 live-prep accettato; confronto reale INDEX PENDING GO, Shadow/cutover HOLD |
| [DiGEST](../PROJECTS/digest/STATUS.md) | 0.13.0 PUBLIC/STAGING/PARTIAL, pre-release sorgente pubblicata; D/E chiuse nel perimetro sintetico, F Playground in preparazione; recupero artistico WildFlowers come direzione separata; LIVE/cutover non attivati |
| DES storico | Recovery #119 chiuso, pubblicazione paused, checkpoint congelato; Actions disabilitate per decisione owner; R10 cumulativa superata, R1a differita |
| DES/DESp | Pubblicazione documentale 0.3.0 completata; consolidamento 0.3.2; CI minima, Attribution Gate e cutoff storico prossimi; cutover produttivo ancora separato |
| Licenze / pipeline | Indirizzo Studio 04 approvato; Studio 05 CI minima CLOSED/PASS; Attribution Gate AG-01 CLOSED/PASS; AG-02 CLOSED/PASS; AG-03a Policy 1.0 / governance 0.4.0 attiva (#7), AG-03b primo gate automatico PENDING; [AG-04a cutoff candidato](../RESEARCH/CONTINUITY-CUTOFF.md), adozione HOLD |
| Research | Creative Chronicle solo dopo Bridge; integrazione INDEX/DiGEST dopo DiGEST pubblico e LIVE; R3 differito |

Non costituisce nuove attività censite, release o date obbligatorie. Ciascuna accettazione mantiene il proprio perimetro.

## Studio 03 — checkpoint candidata 02

Consolidamento semantico mirato e Control Room locale; 03e in verifica. Contratto transizione sintetico in review privata. Restano audit semantico completo, privacy, licenze, 03f/03g e gate reali. Questo checkpoint storico precede la pubblicazione documentale, il recovery chiuso del 01/12 e la decisione di non integrare R10 cumulativa.

## Studio 05 — checkpoint candidato

La candidata dello Studio 05 è ripresa in `.github/workflows/document-validation.yml`: un job `validate`, runner Ubuntu standard, Python 3.11 e libreria standard, checkout e setup Python con pin integrali. Trigger PR (opened, synchronize, reopened, ready_for_review), push main e dispatch manuale; niente filtri path, segreti privati, cache, artifact, scritture o acquisizioni. La CI verifica la Control Room senza rigenerarla; annulla solo le run obsolete della stessa PR. Accettazione conclusa: PR #3, CI Draft e Ready e post-merge SUCCESS sul tree integrato. Il validatore strutturale ammette già il solo percorso previsto. Il check documentale non è un gate fidato di attribuzione; nessuna branch protection dichiarata attiva o modificata. La Control Room e i contatori correnti non cambiano. Ritiro di workflow storici, nuove acquisizioni, scritture private, pubblicazione del Garden e migrazione del ledger restano HOLD fino ai rispettivi gate. Il futuro percorso di indipendenza dai componenti stock per B4~M4L è differito a dopo il cantiere attuale.

## Prima edizione documentale e transizione

L’edizione 0.3.0 separa la pubblicazione della conoscenza dal trasferimento delle funzioni produttive. Alla prima edizione, Control Room e validazione documentale erano disponibili localmente, senza CI hosted. La CI minima è operativa e verificata; Attribution Gate reale, acquisizione DataBrag e cutover DiGEST non attivati. La transizione preserva il vecchio sistema fino ad accettazione e rollback verificati. Le prove documentali non attestano i permessi di redistribuzione dei prodotti o la portabilità dei rispettivi runtime.

## Checkpoint operativo — 01/12/2026

Ordine di lavoro DES: CI documentale minima, gate di attribuzione del nuovo repository e definizione del cutoff, quindi transizione dei motori dopo i rispettivi gate. Nessun nuovo orchestratore o acquisizione privata da CI pubblica. Il sistema storico resta congelato e recuperabile; riattivazione soltanto per una necessità verificata. Non riaprire R10 o R1a per default. Il Garden pubblico resta invariato; release del profilo differita al cutover.

Ricognizione trasversale: nove repository esaminate, 951 file versionati e 76 gruppi di blob identici fra repository alla fotografia dell’audit. Non equivale a verifica semantica completa, runtime o permessi. Preservare asset/font autonomi, fixture di test necessarie e renderer storici fino a migrazione verificata; nessuna deduplica indiscriminata o nuova dipendenza centrale. Le osservazioni operative sono nei NEXT-STEPS dei progetti pertinenti. B4~M4L e HUB restano sulle baseline FINAL; manutenzioni differite non sono nuove attività censite. Pilot Copilot separato e non bloccante (vedere [Quality & Distribution](../RESEARCH/QUALITY-AND-DISTRIBUTION.md)).
