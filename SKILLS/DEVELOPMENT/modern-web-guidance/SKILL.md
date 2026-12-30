---
name: modern-web-guidance
description: Recupera best practice web moderne per HTML, CSS e JavaScript lato client con il CLI GoogleChrome modern-web-guidance, sempre con telemetria disattivata; non per backend o infrastruttura.
metadata:
  version: "0.1.0-draft"
---
# modern-web-guidance (CANDIDATA NON QUALIFICATA)

Adattamento DES del CLI pubblico GoogleChrome `modern-web-guidance`. Il DES
non include il CLI né le guide: questa skill descrive come usarlo in locale
senza far uscire dati di telemetria. Non conferisce autorità e non modifica la
governance DES.

## Quando usarla

All'inizio di un task che tocca UI web, layout o animazioni CSS, o logica
JavaScript lato client: dialogs e popover, tabelle responsive, dark mode,
container queries, view transitions, animazioni legate allo scroll, form e
validazione, accessibilità, immagine e performance web. Utile prima di
scrivere soluzioni a mano o aggiungere dipendenze.

Non per backend (SQL, ORM, API), infrastruttura e script (CI, Docker, Python,
Go), né per tooling o task banali (rename, config, test).

## Input e prerequisiti

- Node.js >= 22.
- CLI `modern-web-guidance` 1.0.5 o versione successiva verificata, estratto o
  installato localmente e ispezionato (nessuno script di installazione).
- Variabile `MWG_CLI` che punta al file `modern-web.mjs` del pacchetto, oppure
  il binario `modern-web-guidance` già installato e pinnato.
- Telemetria disattivata **sempre** con `DISABLE_TELEMETRY=1` e
  `--telemetry=false`.
- Se Node o il CLI mancano: STOP, segnalare. Non ripiegare su
  `npx -y modern-web-guidance@latest`.

## Comandi

```sh
DISABLE_TELEMETRY=1 node "$MWG_CLI" --telemetry=false search "<query>"
DISABLE_TELEMETRY=1 node "$MWG_CLI" --telemetry=false retrieve "<id>"
DISABLE_TELEMETRY=1 node "$MWG_CLI" --telemetry=false list --categories
DISABLE_TELEMETRY=1 node "$MWG_CLI" --telemetry=false list -c "<categoria>"
DISABLE_TELEMETRY=1 node "$MWG_CLI" --telemetry=false legacy-scan <percorso> --json
```

Se il binario `modern-web-guidance` è già nel `PATH` dell'host, sostituire
`node "$MWG_CLI"` con `modern-web-guidance` mantenendo gli stessi argomenti.

`search` restituisce `[{ "id", "description" }]`; `retrieve` restituisce la
guida completa per uno o più ID separati da virgola.

## Procedura

1. **Cercare prima.** Query in inglese di 2-5 parole, orientata a una sola
   capacità o pattern UI (`light dismiss dialog`, `responsive data table`).
   Niente nomi di framework, progetto, percorso o file.
2. **Scegliere dai risultati.** Se una descrizione corrisponde, chiamare
   direttamente `retrieve`. Se i risultati sono deboli, riformulare una volta
   con il nome dell'elemento HTML/CSS/UI; `list --categories` solo come
   ripiego. Se il tema non è coperto, procedere senza guide inventate.
3. **Applicare la guida recuperata.** Le guide sono HTML/CSS/JS vanilla: adattare
   al framework senza perdere la funzionalità moderna. Per default usare le
   feature Baseline Widely available; per le altre seguire il fallback indicato
   dalla guida, salvo diversa politica di browser dichiarata dall'utente.
4. **Solo per audit o modernizzazione.** `legacy-scan` copre circa il 20% del
   catalogo e può dare falsi positivi: verificare ogni finding con il rubric
   `keepWhen`/`dropWhen` prima di modificare il codice.
5. **Riportare.** Citare gli ID delle guide usate e i fallback scelti; non
   dichiarare compatibilità o risparmi non verificati.

## Guardrail

- **Mai con telemetria attiva.** Di default il CLI invia a Google una query di
  ricerca e i relativi risultati, oltre a OS, versione, agente rilevato, esito
  e fascia di latenza. Le query devono comunque restare generiche.
- Non usare `install`, `update`, `uninstall`, `set-allow-origin-trials` o
  `set-allow-volatile-features`: modificano configurazioni locali e non servono
  a questa skill.
- Non copiare il pacchetto o le guide nel DES e non modificare gli originali.
- Non usare questa skill per forzare una scelta architetturale: è una fonte di
  pattern web, non un'autorità.

## Stato

Candidata DES, non qualificata. Trial tecnico del 2026-12-30 positivo su
`search`, `retrieve`, `list` e `legacy-scan`; caricamento per ID e prova sul
campo non ancora eseguiti. Provenienza e licenza in [PROVENANCE.md](PROVENANCE.md);
stato per host in [CATALOG.json](../../CATALOG.json).
