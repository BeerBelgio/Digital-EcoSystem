---
name: echo-evidence-review
description: Controlla claim e prove Echo distinguendo identità del contenuto, esecuzione, qualificazione, accettazione e pubblicazione.
metadata:
  version: "0.1.3-draft"
---
# echo-evidence-review (CANDIDATA NON QUALIFICATA)

Questa candidata non conferisce autorità. Governance separata sempre applicabile.
Solo dati e fixture sintetiche nel perimetro di mandato: niente rete, scrittura
produttiva, esecuzione di sorgenti, accesso privato non autorizzato o
auto-promozione.

## Quando usarla

Quando qualcuno afferma un risultato (PASS, verificato, accettato, pubblicato)
e occorre stabilire che cosa è realmente dimostrato, con quale prova e in quale
perimetro. Non per produrre la prova mancante né per eseguire il test.

## Input e prerequisiti

- Claim esatto, revisione e host dichiarati.
- Artefatti, log, manifest e digest.
- Oracolo indipendente fissato fuori dalla candidata.
- Perimetro del claim e approvazione.

Se manca un oracolo indipendente: non certificare integrità o autenticità.

## Procedura

1. **Definire il claim** e la prova attesa per ciascun gate. Un claim vago si
   riduce a una frase verificabile o si dichiara UNKNOWN.
2. **Separare i cinque livelli**, senza farli salire l'uno sull'altro:
   - *identità del contenuto*: il digest corrisponde alla fonte attesa;
   - *esecuzione*: il test è stato effettivamente eseguito, dove e quando;
   - *qualificazione*: l'esito soddisfa i criteri dichiarati;
   - *accettazione*: l'owner ha accettato con una decisione datata;
   - *pubblicazione*: il risultato è stato reso disponibile.
3. **Classificare la prova**: statica, sintetica, hosted, nativa, owner
   acceptance, LIVE. Non attribuire a un host l'esito di un altro.
4. **Verificare mismatch e lacune**: confrontare atteso e osservato, controllare
   provenienza del digest, presenza di log nativi, data e revisione.
   Un *event locator* (nome evento, percorso, riga) non è prova: servono
   payload, revisione e verifica indipendente del contenuto a cui punta.
5. **Verdetto per gate** solo su ciò che è osservabile: PASS, FAIL, HOLD,
   NOT_RUN (quando sai che non è stato eseguito), UNKNOWN (quando non puoi
   osservare). Indicare la prova minima mancante per il prossimo gate.
6. **Riconoscere, senza estendere**: se la prova è sufficiente entro un
   perimetro ristretto, dichiarare quel perimetro e fermarsi lì.
7. **Registrare** limitazioni, test negativi ed effetti non osservabili.
   Nessuna promozione o credito produttivo.

## Semantica dei gate

Usare queste etichette in modo esclusivo, senza scambiarle:

- **PASS** — prova osservata e sufficiente per il gate, nel perimetro dichiarato.
- **FAIL** — prova osservata che contraddice il claim, oppure claim più ampio
  della prova (es. claim nativo con prova simulata).
- **NOT_RUN** — è noto che la prova non è stata eseguita: nessun log, nessuna
  approvazione registrata, test assente.
- **UNKNOWN** — non osservabile: la prova potrebbe esistere ma non è fornita,
  leggibile o attribuibile a questo host.
- **HOLD** — prova parziale o in conflitto che richiede payload, revisione o
  mandato prima di poter decidere.

Regole fisse:
- L'**accettazione** è una decisione owner: se non è registrata → `NOT_RUN`;
  se esiste ma non è leggibile → `UNKNOWN`; mai `PASS` per inferenza.
- La **pubblicazione** con solo un event locator → `HOLD`; senza alcuna traccia
  → `UNKNOWN`; con ricevuta datata → `PASS` solo per quella revisione.
- L'**identità** senza oracolo indipendente → `UNKNOWN`; un digest auto-fornito
  non la rende `FAIL`, la lascia `UNKNOWN`.
- Il **"claim più ampio della prova"** si registra su `qualification`; `execution`
  riflette solo il fatto osservato: eseguita → `PASS`/`FAIL`, non eseguita →
  `NOT_RUN`, non osservabile → `UNKNOWN`.

## Output

```
claim: <esatto>
scope: <perimetro>
evidence_refs: <artefatti/revisione>
independent_oracle: <sì/no + fonte>
host: <host della prova | UNKNOWN>
gate_results:
  identity: PASS | FAIL | HOLD | NOT_RUN | UNKNOWN
  execution: ...
  qualification: ...
  acceptance: ...
  publication: ...
limitations: <lista>
next_test: <prova minima mancante>
```

## Casi HOLD / STOP

- HOLD: oracolo assente, digest di provenienza ignota, log nativi mancanti,
  host non dichiarato.
- FAIL: digest non corrispondente, claim più ampio della prova.
- UNKNOWN: nessuna prova osservabile; non è un PASS.
- STOP: richiesta di promozione o di credito produttivo senza mandato.

## Limiti di autorità

Non esegue sorgenti acquisiti, non promuove, non concede credito produttivo,
non modifica fixture o oracoli. Fixture-only dopo GO.

## Fonti e revisioni

- Governance DES corrente: `AGENTS.md` e `SYSTEM/WORKFLOW.md`.
- Catalogo, stato per host ed evidenze: `SKILLS/CATALOG.json`.
- Derivata da CP040 (Workbench Echo Local, 19/12/2026), revisione pubblica r1.

## Verifiche

Nessun PASS senza prova. Caricamento, comportamento e accettazione per host
sono registrati nel catalogo: una skill non si dichiara qualificata da sola.
