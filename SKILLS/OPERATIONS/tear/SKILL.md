---
name: tear
description: Test deterministici model-based e property-based per stato, concorrenza e protocolli con Tear (MIT); usa il pin @anomaly/tear@0.4.0 e richiede Bun per i model test TypeScript.
metadata:
  version: "0.4.0-des.1"
---
# Tear — scheda DES

Candidata DES per test di stato/concorrenza/protocollo. Testo upstream completo
in [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md); provenienza e pin in
[PROVENANCE.md](PROVENANCE.md). Questa scheda non concede autorità.

## Prerequisiti

- **Bun** nel PATH per i model test TypeScript (`tear test *.tear.ts`); Node
  18+ per il launcher `tear`. Su M5: Bun 1.4.5 installato via Homebrew.
- Installazione **per progetto**, mai globale: `bun add -d @anomaly/tear@0.4.0`
  oppure `npm install --save-dev @anomaly/tear@0.4.0`; il lockfile fissa la
  versione. Non usare `@latest`.
- Su un altro host (es. Intel) ripetere gli stessi passi nella cartella del
  progetto; nessun file di questo bundle contiene binari.

## Quando usarla

- Bug di stato, concorrenza, race condition, protocolli o code con `await` fra
  lettura e scrittura.
- Property test su parser, strutture dati e invarianti; model test su servizi
  piccoli (`*.tear.ts`) con `concurrency: 2` quando il codice è asincrono.
- Non serve per siti statici o per semplici test unitari già coperti.

## Flusso rapido

1. Aggiungere il pacchetto pinnato al progetto e leggere il codice da testare.
2. Scrivere un test piccolo: un target, 2–4 azioni, una o due invarianti,
   `maxSteps` ~10; per model test usare `host(...)` e un invariante verificato
   dopo ogni passo.
3. Eseguire `npx tear test test/esempio.tear.ts --runs 200` (o
   `node_modules/.bin/tear`); vedere prima il baseline passare.
4. Provare che il test sappia fallire: piantare un bug o usare
   `--plant-bug`; leggere il controesempio ridotto e il replay
   `--replay <token>`; riprodurlo una volta; rimuovere il bug piantato e
   verificare che passi.
5. Riferire solo comandi ed esiti realmente eseguiti; non dichiarare un test
   "provato" se non lo si è visto fallire almeno una volta.

## Limiti e confini

- La skill è una scheda di supporto; non esegue nulla da sola.
- I test modello richiedono Bun; verificare `tear doctor` prima di usare.
- Non usare su sistemi non autorizzati; per la sicurezza offensiva resta il
  laboratorio ARTEX.
- Per dettagli su API, host, concurrency, replay e token: seguire
  [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md).
