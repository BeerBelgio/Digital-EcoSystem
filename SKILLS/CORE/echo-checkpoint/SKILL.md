---
name: echo-checkpoint
description: Registra uno stato riprendibile, durevole e verificabile prima e dopo ogni effetto.
metadata:
  version: "0.1.1-draft"
---
# echo-checkpoint (CANDIDATA NON QUALIFICATA)

Questa candidata non conferisce autorità. Governance separata sempre applicabile.
Solo dati e fixture sintetiche nel perimetro di mandato: niente rete, scrittura
produttiva, esecuzione di sorgenti, accesso privato non autorizzato o
auto-promozione.

## Quando usarla

Prima e dopo un effetto sintetico, e dopo un'interruzione: per lasciare uno
stato riprendibile senza ripetere azioni incerte. Non per ripristinare in
produzione né per replicare automaticamente.

## Input e prerequisiti

- Mandato corrente e percorso autorizzato per il nuovo checkpoint.
- Ultimo checkpoint valido.
- Eventi, intent/attempt/outcome, prove, contesto e artefatti.

Se manca un percorso autorizzato: HOLD.

## Procedura

1. **Registrare l'intento prima dell'effetto**: target, digest atteso, data,
   versione della skill. L'intento registra anche l'identità **one-use** del
   permesso: un restore o un fork non riattiva un'autorizzazione consumata o
   revocata.
2. **Separare** tentativo ed esito dalla conferma letta: "ho scritto" ≠ "ho
   riletto".
3. **Conservare** l'ultimo stato noto e la cronologia completa. In caso di
   revisioni concorrenti, conservare entrambi i rami e nominarli.
4. **Scrivere in un nuovo percorso autorizzato**, mai sovrascrivere un
   checkpoint valido.
5. **Verificare manifest e readback**: il checkpoint è valido solo se rileggibile.
6. **Dopo un'interruzione**, riconciliare vecchio/nuovo/UNKNOWN leggendo lo
   stato reale. Mai ripetere automaticamente l'azione incerta.
7. **Emettere una ricevuta indipendente** dello stato registrato.
8. **Handoff**: al cambio modello o a contesto quasi esaurito, preservare
   transcript e checkpoint verificato con fonti e mandato; telemetria esatta o
   `ESTIMATE`/`UNKNOWN`; nessuna deriva di autorità.

## Output

```
checkpoint_id: <versione>
intent: <azione, target, digest atteso>
attempt: <cosa è stato tentato>
outcome: <esito osservato | UNKNOWN>
readback: <conferma indipendente | assente>
manifest: <file e hash>
authority: <mandato>
state: <ultimo stato verificato>
doubts: <UNKNOWN aperti>
next_action: <prossima azione sicura>
```

## Casi HOLD / STOP

- HOLD: percorso non autorizzato, manifest non coincidente, stato incerto dopo
  un'interruzione, checkpoint precedente illeggibile.
- STOP: richiesta di replay automatico, restore produttivo, sovrascrittura di
  uno stato valido.

## Limiti di autorità

Solo nuovi checkpoint nel sandbox previsto. Niente replay automatico, niente
restore produttivo, niente cancellazione della cronologia.

## Fonti e revisioni

- Governance DES corrente: `AGENTS.md` e `SYSTEM/WORKFLOW.md`.
- Catalogo, stato per host ed evidenze: `SKILLS/CATALOG.json`.
- Derivata da CP040 (Workbench Echo Local, 19/12/2026), revisione pubblica r1.

## Verifiche

Nessun PASS senza prova. Caricamento, comportamento e accettazione per host
sono registrati nel catalogo: una skill non si dichiara qualificata da sola.
