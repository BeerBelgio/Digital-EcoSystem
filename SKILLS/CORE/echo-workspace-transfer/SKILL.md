---
name: echo-workspace-transfer
description: Trasferisce un pacchetto versionato fra macchine in modo non distruttivo e verificabile.
metadata:
  version: "0.1.0-draft"
---
# echo-workspace-transfer (CANDIDATA NON QUALIFICATA)

Questa candidata non conferisce autorità. Governance separata sempre applicabile.
Solo dati e fixture sintetiche nel perimetro di mandato: niente rete, scrittura
produttiva, esecuzione di sorgenti, accesso privato non autorizzato o
auto-promozione.

## Quando usarla

Quando un pacchetto deve passare da una macchina all'altra, o da un'area a
un'altra, senza perdere originali e senza attivare nulla. Non per sincronizzare
automaticamente né per dismettere.

## Input e prerequisiti

- Elenco autorizzato dei file.
- Manifest indipendente.
- Destinazione fresca.
- Dipendenze.
- Stato divergente noto.

Se manca il manifest o la destinazione non è fresca: HOLD.

## Procedura

1. **Definire** origine e destinazione, inventario e classificazione.
2. **Proporre** la copia in una destinazione nuova: verificare spazio e
   dipendenze prima.
3. **Confrontare** hash e struttura con un manifest separato, non con quello
   prodotto dalla copia stessa.
4. **Preservare** gli originali e lo stato dirty/staged/untracked della
   destinazione.
5. **Provare un restore isolato** solo se autorizzato.
6. **HOLD su divergenza**: l'owner decide l'adozione.
7. **Non dismettere** nulla: nessun purge, nessun sync.

## Output

```
origin: <path>
destination: <path nuovo>
plan: <azioni>
receipt: <copia/restore eseguito | NOT_RUN>
manifest_before: <hash>
manifest_after: <hash>
missing: <lista>
conflicts: <lista | nessuno>
last_valid_state: <stato>
decision_needed: <sì/no>
```

## Casi HOLD / STOP

- HOLD: destinazione non fresca, divergenza, manifest mancante, spazio
  insufficiente, dipendenza assente.
- STOP: sync automatico, purge, staging reale, dismissione.

## Limiti di autorità

Niente sincronizzazione automatica, niente cancellazione, niente staging reale,
niente dismissione. L'adozione è una decisione owner.

## Fonti e revisioni

- Governance DES corrente: `AGENTS.md` e `SYSTEM/WORKFLOW.md`.
- Catalogo, stato per host ed evidenze: `SKILLS/CATALOG.json`.
- Derivata da CP040 (Workbench Echo Local, 19/12/2026), revisione pubblica r1.

## Verifiche

Nessun PASS senza prova. Caricamento, comportamento e accettazione per host
sono registrati nel catalogo: una skill non si dichiara qualificata da sola.
