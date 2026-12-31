---
name: strobe
description: Arbitro per affermazioni di performance con Strobe (MIT): coppie alternate, intervalli di confidenza e verdetto esplicito; pin @hona/strobe@0.44.1, richiede Bun.
metadata:
  version: "0.44.1-des.1"
---
# Strobe — scheda DES

Candidata DES per misurare e difendere affermazioni di performance. Testo
upstream completo in [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md); provenienza e pin
in [PROVENANCE.md](PROVENANCE.md). Questa scheda non concede autorità.

## Prerequisiti

- **Bun** nel PATH (su M5: 1.4.5 via Homebrew; su Intel installarlo prima).
- Per confronti rapidi di comandi: usa il binario stabile pinnato
  `~/.local/bin/strobe` (o `bunx strobe` dalla cartella del progetto).
- Per bench di progetto: `bun add -d @hona/strobe@0.44.1` (lockfile, mai
  `@latest`); `strobe init` genera `strobe.json` e `perf/smoke.bench.ts`.
- Non serve il daemon/MCP (`strobe up`) per l'uso base; non installarlo senza
  necessità.

## Quando usarla

- Prima/dopo una modifica che dichiara un miglioramento o una regressione di
  performance (CLI, libreria, server, pagina web).
- Per verificare che un confronto A/A restituisca `same` e non un falso
  positivo.
- Non per stimare prestazioni senza un caso reale o con carichi non
  riproducibili.

## Flusso rapido

1. Scegliere due comandi o varianti; verificare con
   `strobe run --base "<cmd base>" --head "<cmd head>" --check` che partano.
2. Confronto CLI:
   `strobe run --base "<cmd base>" --head "<cmd head>" --pairs 8 --json`.
   In alternativa per progetto: `strobe bench perf/smoke.bench.ts --base
   <base> --head <head>`.
3. Leggere il verdetto: `better`/`worse`/`same (±2%)`/`underpowered`.
   `underpowered` non è un verdetto: aumentare le coppie o non concludere.
   Con `--require-verdict` un risultato incerto esce 5; un confronto rifiutato
   esce 4.
4. Su macchina a batteria usare `--power keep` e segnalare il limite di clock;
   non cambiare il piano energia senza necessità.
5. Registrare comando, versione, numero di coppie e verdetto; non riportare
   numeri senza l'intervallo o senza dire che il confronto è stato rifiutato.

## Limiti e confini

- La skill è una scheda di supporto; non esegue nulla da sola.
- Il trial M5 2026-12-31 ha validato CLI e A/A su `validate_docs.py`; i casi
  web/browser/native non sono stati provati.
- Il testo completo (target web, recording, profiler, CI) è in
  [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md).
