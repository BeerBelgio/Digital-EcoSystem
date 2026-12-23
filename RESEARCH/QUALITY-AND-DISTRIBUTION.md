# Quality & Distribution Labs

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Verification per artifact, not only per source: in the GitHub distribution separate release, tag, artifact, download, licenses, integrity, packaging, compatibility and rights. Publication decisions remain with the owner.
>
> Minimum distribution path: public repo + documented CLI/library (A), reusable Action as a thin adapter (B), App only if installations or granular permissions are needed (C). The A+B preference is a candidate, not an implementation; the gates go from G0 (baseline) to G6 (publication with distinct GO).
>
> Integrity Auditor: a single manual read-only pilot, with prioritized findings and Markdown+JSON output; not run, to be resumed on G0 with verified permissions and budget. Historical Copilot Lab: 276 invocations recorded, no Git certification; avoid monolithic audits.
>
> The common method for rights is in SYSTEM/RIGHTS.md: CC BY-NC-SA 4.0 documentation, MIT infrastructure scripts is the direction, not a concession already in force.
<!-- plain:end -->

Verifica per artefatto, non solo per sorgente. Distribuzione GitHub: separare release, tag, artifact, download, licenze, integrità, packaging, compatibilità e diritti. Le decisioni di pubblicazione restano owner-only; nessun costo o disponibilità runner dedotto dal numero di file. Workflow su runner pubblici standard possono evitare quota compute privata, ma storage e altri servizi restano distinti.

Integrity Auditor: pilot/weekly review separato, non bloccante per i laboratori; ripresa subordinata a disponibilità e mandato. Copilot Lab: valutare capacità e costo reali, non equiparare AI Credits, token, quote Actions e REST. Assegnazione per ambiente e prova, non delega automatica. Report E3/R02 storici preservano risultati e limiti, non sono nuove policy o ledger sostitutivi. Rimangono da consolidare i dettagli metodologici utili dopo confronto con i dossier originali.

## Distribuzione: percorso minimo e alternative

A repository pubblica + CLI/libreria documentata; B reusable Action come adapter sottile, valutare composite/JS/Docker; C App solo quando installazioni, permessi granulari o webhook costituiscono requisito reale. Preferenza candidata A+B, non implementazione. G0 baseline stabile; G1 motore sintetico autonomo; G2 contratto/versione e fixture; G3 confronto opzioni/costi/permessi; G4 audit IP/privacy/history; G5 pilot isolato con GO; G6 pubblicazione con GO distinto. Marketplace e Developer Program non sono prerequisiti; requisiti da ricontrollare se pertinenti. Nessuna registrazione o automatismo.

## Integrity Auditor — perimetro riutilizzabile

Personal approvato come modalità, non prova di invisibilità o isolamento. Un solo pilot manuale read-only, baseline release verificata e SHA, inventario riutilizzabile, audit specialistici per piccoli gruppi, massimo cinque finding prioritari con ID stabile/evidenza/coverage. Output Markdown + JSON, consegna parziale prima del cap; no retry identici, patch, PR, issue, workflow o acquisizione privata. Permessi e budget reali da verificare prima del GO. G0 permessi/budget/mandato, G1 run read-only, G2 review Echo, G3 eventuale periodicità solo dopo GO. Pilot non eseguito; crediti AI non equivalgono a token, runner o quota REST. Ripresa degli studi il 01/12/2026: proposta di primo pilot delimitato sul nuovo DES pubblico, anziché sul sistema storico; cambio di target e isolamento da approvare in G0. Valutare anche review indipendente di PR e manutenzione circoscritta, senza adottare nuovi agenti operativi o automazioni periodiche prima di evidenze di utilità, costo e permessi.

Copilot Lab storico: 276 invocazioni registrate in una conversazione, 4B1 tre tentativi senza report finale (113 invocazioni); 72 richieste YAML, 22 path unici per tentativo, 50 acquisizioni eccedenti una per file. Sette record unsupported non dimostrano assenza protezioni. Nessuna scrittura identificata nell'export, non certificazione Git; causa tecnica esaurimento quota non dimostrata. Evitare audit monolitici e riesecuzioni senza delta; pilot incrementale unico. Dati di billing/crediti personali e raw non pubblicati.

## Metodo comune per i diritti

Il metodo unico, con licenze distinte per oggetto e prodotto, è raccolto in [Rights & Licensing](../LICENSING/README.md). La direzione owner per la documentazione DES è CC BY-NC-SA 4.0 e per gli script infrastrutturali MIT (scelta approvata); nessuna concessione effettiva in questa candidata.
