---
name: echo-knowledge-update
description: Propone aggiornamenti tracciabili e deduplicati alla conoscenza, senza auto-promozione.
metadata:
  version: "0.1.0-draft"
---
# echo-knowledge-update (CANDIDATA NON QUALIFICATA)

Questa candidata non conferisce autorità. Governance separata sempre applicabile.
Solo dati e fixture sintetiche nel perimetro di mandato: niente rete, scrittura
produttiva, esecuzione di sorgenti, accesso privato non autorizzato o
auto-promozione.

## Quando usarla

Quando emerge un'osservazione nuova o una correzione su conoscenza esistente:
per proporre un record candidato alla review owner. Non per scrivere nel
catalogo né per consolidare.

## Input e prerequisiti

- Osservazioni nuove con digest e contesto.
- Corpus esistente.
- Autorità di review.
- Conflitti noti.

Se manca l'autorità di review: HOLD.

## Procedura

1. **Identificare identità byte e contesto**: lo stesso hash non implica la
   stessa autorità.
2. **Distinguere** osservazione, deduzione e correzione.
3. **Linkare** fonte e record precedente.
4. **Classificare**: KEEP (già presente), NEW, DUPLICATE (idempotente),
   CONFLICT (HOLD).
5. **Non sovrascrivere** un record accettato: proporre una nuova versione con
   prima/dopo e manifest.
6. **Preservare lo storico** e lo stato di review.
7. **Fermarsi** prima della scrittura: l'owner decide.

## Output

```
record_id: <id o proposta>
classification: KEEP | NEW | DUPLICATE | CONFLICT
source: <fonte>
previous: <record collegato | nessuno>
delta: <prima/dopo>
review_status: proposta | HOLD
manifest: <hash>
```

## Casi HOLD / STOP

- HOLD: conflitto non risolto, duplicato con contesto diverso, review authority
  assente.
- STOP: richiesta di scrivere nel catalogo sigillato, cancellare, consolidare o
  apprendere automaticamente.

## Limiti di autorità

Nessuna scrittura su catalogo sigillato, nessuna cancellazione, nessun
consolidamento, nessun apprendimento automatico. Solo proposte.

## Fonti e revisioni

- Governance DES corrente: `AGENTS.md` e `SYSTEM/WORKFLOW.md`.
- Catalogo, stato per host ed evidenze: `SKILLS/CATALOG.json`.
- Derivata da CP040 (Workbench Echo Local, 19/12/2026), revisione pubblica r1.

## Verifiche

Nessun PASS senza prova. Caricamento, comportamento e accettazione per host
sono registrati nel catalogo: una skill non si dichiara qualificata da sola.
