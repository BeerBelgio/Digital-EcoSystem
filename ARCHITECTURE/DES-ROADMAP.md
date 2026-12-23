# Roadmap dell'ecosistema

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> It is the roadmap of the whole ecosystem: for each project it says where it stands and what the next condition is. INDEX is at 0.23.0 FINAL with benchmark 0.4.0; Bridge is at 1.3 Testing sealed, with B0 to reconcile before B1; DataBrag is at 0.8.0 public candidate; DiGEST is at 0.14.0 STAGING/PARTIAL.
>
> The historical DES is frozen and with Actions disabled. The latest published DES release is 0.5.0, with 0.6.0 in preparation; governance 0.4.1 is in force and the production cutover is in HOLD.
>
> The following sections are historical checkpoints (Semantic Flow, Studio 03/05, Garden convergence, next M4L cycle): they contain decisions and limits already recorded, not new activities.
<!-- plain:end -->

| Percorso | Stato / prossima condizione |
|---|---|
| INDEX | 0.27.0 FINAL / AFE, Benchmark 0.4.2 (58 tool) preservato; porting e CF-001 separati |
| Bridge | 1.3 Testing / Stateless Controls & Color M5 OWNER ACCEPTED (BRIDGE-010 DONE); BRIDGE-011 History READY_FOR_CODEX, Intel PENDING; BG/Dual FX host differiti, allocazione dinamica approvata; diritti BRIDGE-003 separati |
| [DataBrag](../PROJECTS/databrag/STATUS.md) | 0.10.0 pre-release pubblicata; sorgente 0.11.0 integrata, release HOLD; MC01 R2 e MC02 Patrimony LIVE; DATABRAG-002 DONE, fase CANDIDATE preservata |
| [DiGEST](../PROJECTS/digest/STATUS.md) | 0.16.0 pre-release pubblicata; sorgente 0.17.0 integrata, release HOLD; Garden 8/8 LIVE, DIGEST-002 DONE, fase STAGING preservata; Evolution/Workbench/labor limae HOLD |
| DES storico | Recovery #119 chiuso, checkpoint congelato, Actions disabilitate; Garden storico preservato come rollback, sostituito dall'edizione FC08 |
| DES/DESp | Release DES 0.5.0 pubblicata; edizione documentale 0.6.0 integrata, release HOLD; governance 0.4.1 in vigore, 0.4.2/0.4.3/0.4.4 candidate; Standing 03 MERGES/DES fino al 09/01/2027 16:47:24 UTC; AG-04 preservato |
| [B4~M4L](../PROJECTS/b4-m4l/STATUS.md) | 0.13.3 FINAL pubblicata; 0.13.4 PATCH documentale del sito integrata, rilascio dopo verifica Pages; nessuna promozione device |
| Licenze / pipeline | Studio 05, AG-01/02/03 CLOSED/PASS; Policy 1.0 attiva; [AG-04 continuità](../RESEARCH/CONTINUITY-CUTOFF.md) ACCEPTED_PRIVATE nel perimetro approvato; revisione Foundation 0.4.1 (efficace dopo merge owner), Attribution Policy 1.0 invariata |
| Research | Creative Chronicle solo dopo Bridge; integrazione INDEX/DiGEST dopo DiGEST pubblico e LIVE; R3 differito |

Ordine corrente concordato con owner (22/12/2026): MC02 Patrimony, readiness Garden 8/8 e Shiny Cleanup strutturale consolidati; release DES 0.5.0, DataBrag 0.10.0 e DiGEST 0.16.0 già pubblicate. Le quattro nuove revisioni documentali/sorgente sono integrate; prima della pubblicazione resta il riallineamento tecnico coordinato, un solo Intake autorizzato e readback di snapshot, ricevuta e Garden. Pubblicazione delle quattro release solo dopo tale verifica e i rispettivi gate (una sorgente armata alla volta ove previsto; readback per ciascuna). Nessun credito anticipato o nuova autorità. Semantic Flow/ATLAS è integrato come frontend consultivo pubblico; Evolution/Workbench/labor limae restano in HOLD fino a nuova decisione owner. Nessuna nuova attività censita o data obbligatoria.

## Ricerca interna — Semantic Flow

[Semantic Flow](../RESEARCH/SEMANTIC-FLOW.md) è il futuro portale consultivo interno al DES pubblico, non un progetto censito separato. SF-A0 concluso; LAB 0.1–0.4.1 OWNER ACCEPTED nei rispettivi perimetri, SF-A3 chiuso sperimentale. SF-A4 / LAB 0.5 candidata: refresh controllato e replay verificati nativamente Intel sullo snapshot pubblico originale; nuovo pin reale, browser senza cache e difetto intermittente mobile simple-layout da verificare. A4 integrazione, revisione UI/UX, QA e pubblicazione richiedono i gate successivi. Decisione owner 11/12: Semantic Flow e ATLAS in HOLD fino alla conclusione del ripristino Garden. Il 23/12 ATLAS r2 è stato integrato nel DES pubblico come frontend consultivo; restano aperti i gate di verifica mobile, cross-browser e accessibilità. Nessun nuovo cantiere o modifica a Control Room, metriche o governance per questo filone.

## Consolidamento operativo — 11/12/2026

MO01 e ciclo ordinario #20 qualificati. Audit delle 20 notifiche GitHub Actions del 10/12: quattro CI DES su README non sincronizzato, cinque startup failure relay su pull_request_target, quattro run diagnostici FIX01, un relay #16 con private-key assente, una CI FIX01 con test contratto sorgente falliti, cinque run INDEX su candidate antecedenti alla FINAL o retry FIX01. I gate successivi hanno superato le anomalie bloccanti; intermittenza software INDEX e causa degli eventi grafici restano aperte. I cinque startup failure sono coerenti con policy relay push-only, ma la causa amministrativa puntuale non è verificata dal connettore. Esempio #20: [push SUCCESS](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/48618738442), [pull_request_target startup_failure](https://github.com/BeerBelgio/Digital-EcoSystem/actions/runs/48618741537), pubblicazione LIVE SUCCESS. Preparare Control Room prima dell'apertura PR per ridurre i fallimenti prevedibili. Allineamento candidato del solo caller DES alla policy push-only: rimuovere i trigger release e pull_request_target (closed), mantenere push su main e guard esplicito evento/ref. Il push continua a riconciliare le PR DES tramite DataBrag; il workflow riutilizzabile conserva le corsie release e PR-close per futura qualificazione MC01. AG03, CI documentale, policy amministrative, secret, authority e pin LIVE invariati. Nuove regressioni caller/locator e verifica post-merge richieste; nessuna attivazione MC01 implicita. Non disabilitare globalmente notifiche né test.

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
