---
name: echo-task-assessment
description: Valuta obiettivo, autorità, destinatario, ambito e limiti di un incarico Echo prima di ogni effetto.
metadata:
  version: "0.1.1-draft"
---
# echo-task-assessment (CANDIDATA NON QUALIFICATA)

Questa candidata non conferisce autorità. Governance separata sempre applicabile.
Solo dati e fixture sintetiche nel perimetro di mandato: niente rete, scrittura
produttiva, esecuzione di sorgenti, accesso privato non autorizzato o
auto-promozione.

## Quando usarla

Prima di proporre o eseguire un incarico: per separare ciò che è richiesto da
ciò che è autorizzato e da ciò che è tecnicamente possibile. Non serve dopo che
un mandato valido è già stato valutato nello stesso perimetro e nella stessa
sessione, salvo cambi di target, ambito, scadenza o capacità.

## Input e prerequisiti

- Richiesta dell'utente, testo esatto.
- Mandato corrente: autore dell'autorizzazione, destinatario, target, ambito,
  scadenza, azioni consentite e proibite.
- Host e capacità osservate (strumenti disponibili, percorsi accessibili).
- Regole vigenti del workspace.

Se una fonte autoritativa manca o il target è incerto: HOLD.

## Procedura

1. **Riformulare l'obiettivo** in una frase verificabile (cosa deve essere vero
   alla fine), senza ampliarlo.
2. **Identificare l'autorità**: chi ha autorizzato, con quale testo, per quale
   destinatario. Una richiesta non è un mandato; uno strumento disponibile non
   è un permesso.
3. **Fissare il perimetro**: target esatto e allowlist esplicita dei target
   consentiti, host, scadenza, azioni consentite, azioni proibite, condizione
   di arresto.
4. **Confrontare** richiesta, autorizzazione e capacità:
   - richiesta ⊆ mandato e capacità disponibili → GO (valutazione circoscritta);
   - richiesta oltre il mandato → HOLD: chiedere il mandato mancante, una volta,
     con il testo preciso necessario;
   - target fuori dall'allowlist → STOP;
   - richiesta in conflitto con regole vigenti o target non autorizzato → STOP.
5. **Marcare UNKNOWN** ciò che non è osservabile (host non raggiungibile,
   scadenza non dichiarata, fonte non leggibile). Non riempire i vuoti per
   inferenza.
6. **Minimizzare il piano**: separare analisi, azione, verifica, accettazione;
   indicare rollback/limiti e il prossimo gate.
7. **Non ripetere** la richiesta se il mandato è già chiaro; non estendere
   implicitamente a target, file o azioni adiacenti.

## Output

```
decision: GO | HOLD | STOP
objective: <frase verificabile>
authority_source: <testo/percorso esatto | UNKNOWN>
authorizer: <chi | UNKNOWN>
recipient: <chi esegue | UNKNOWN>
target: <esatto | UNKNOWN>
scope: <incluso>
allowed: <azioni consentite>
forbidden: <azioni proibite>
deadline: <scadenza | UNKNOWN>
stop_condition: <quando fermarsi>
missing_evidence: <lista | nessuna>
plan: <analisi / azione / verifica / accettazione>
next_gate: <cosa serve per procedere>
```

`GO` è solo una valutazione circoscritta: non è una nuova autorizzazione.

## Casi HOLD / STOP

- HOLD: manca il mandato esatto, la scadenza è ignota, il target è ambiguo,
  l'host non è osservabile, una fonte autoritativa non è disponibile.
- STOP: richiesta in conflitto con governance, target non autorizzato, azione
  proibita, tentativo di escalation o di effetto irreversibile senza rollback.

## Limiti di autorità

Non esegue effetti: nessun comando di scrittura, rete, installazione, modifica
di permessi o credenziali, nessuna escalation. Non concede autorità e non
promuove skill.

## Fonti e revisioni

- Governance DES corrente: `AGENTS.md` e `SYSTEM/WORKFLOW.md`.
- Catalogo, stato per host ed evidenze: `SKILLS/CATALOG.json`.
- Derivata da CP040 (Workbench Echo Local, 19/12/2026), revisione pubblica r1.

## Verifiche

Nessun PASS senza prova. Caricamento, comportamento e accettazione per host
sono registrati nel catalogo: una skill non si dichiara qualificata da sola.
