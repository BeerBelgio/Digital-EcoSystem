---
name: artex
description: Scheda operativa DES per ARTEX, piattaforma self-hosted di penetration testing multi-agente, utilizzabile solo in un laboratorio isolato con mandato esplicito; nessuna esecuzione sulle macchine Echo.
metadata:
  version: "0.2.0-draft"
---
# artex (CANDIDATA NON QUALIFICATA — SOLO LABORATORIO ISOLATO)

ARTEX è una piattaforma self-hosted, guidata da LLM, di penetration testing
multi-agente (Go + Next.js, PostgreSQL, Docker, proxy MITM, estensione browser).
Questa è una **scheda di riferimento DES**: ARTEX non fornisce una propria
`SKILL.md` e il DES non include codice upstream. Non conferisce autorità.

## Quando usarla

- Solo su richiesta esplicita dell'owner, per un esercizio di sicurezza
  autorizzato in un laboratorio isolato dedicato (VM o host effimero).
- Per capire cosa richiede ARTEX e quali controlli preparare prima di qualsiasi
  installazione.
- **Mai** come strumento quotidiano sulle macchine Echo (Endurance, Formula 1,
  Intel, M5) o contro sistemi Echo, di terzi o di produzione.

## Divieti (precedono ogni altro passo)

- Nessuna installazione, build o esecuzione su un host Echo senza un mandato
  datato che nomini l'host di laboratorio, i target consentiti, la finestra
  oraria, il budget e la condizione di arresto.
- Nessun target fuori dall'allowlist scritta; nessuno scanning opportunistico
  di reti o domini.
- Nessuna credenziale reale di Echo o di terzi; niente traffico o dati Echo nel
  laboratorio.
- Non copiare codice ARTEX (AGPL-3.0) nel DES o in altri repository senza
  verifica di licenza; non esporre un'istanza modificata tramite rete senza
  offerta del sorgente.
- Non lasciare proxy, CA, container o volumi accesi dopo il test.

## Prerequisiti di laboratorio

- Host/VM dedicato e distruttibile, su rete segmentata, senza route verso le
  reti di lavoro Echo.
- Docker con Compose (su Docker Desktop macOS/Windows serve l'overlay
  `docker-compose.desktop.yml` per l'isolamento dei worker).
- PostgreSQL (incluso nello stack Compose) e password/token generati per
  l'occasione.
- Un endpoint LLM scelto per il laboratorio: Ollama locale oppure provider
  esterno esplicito; valutare dove finiscono prompt e dati di traffico.
- Proxy MITM con CA generata: da usare solo nel laboratorio, mai nel trust
  store di sistema personale.
- Estensione browser e browser del test solo nella VM isolata.
- Revisione upstream fissata (commit `80e73dab1ab3dfe7ca3b6fc9d2d9f9592e768091`,
  release 0.7.1+): leggere `INSTALL.md`, `SECURITY.md` e `docs/SANDBOX.md`
  prima dell'uso.

## Procedura

1. **Mandato prima di tutto.** Scrivere target allowlist, esclusioni, orari,
   budget token/turni, revisore umano e condizione di arresto.
2. **Preparare il laboratorio.** Host effimero, snapshot pulito, rete
   separata, nessun mount o chiave delle macchine Echo.
3. **Ottenere ARTEX.** Clonare dal repository ufficiale
   <https://github.com/BaaRai/ARTEX> su commit o release verificata; non
   eseguire script di installazione non ispezionati.
4. **Configurare.** `cp .env.example .env`, impostare `POSTGRES_PASSWORD` e
   `ARTEX_RUNNER_TOKEN` casuali, scegliere il profilo LLM.
5. **Avviare in Compose.** Compilare anche `artex-worker` e
   `artex-egress-proxy` (servizi build-only); su Docker Desktop usare
   l'overlay di isolamento. Aprire la UI solo su loopback.
6. **Primo accesso.** Recuperare il setup token dai log, completare
   `/setup`, configurare LLM in System → LLM e i worker in System → Settings.
7. **Creare il task.** Scope e allowlist espliciti, concorrenza minima,
   rotazione LLM solo se decisa; approvazioni umane attive.
8. **Eseguire e osservare.** Fermarsi alla condizione di arresto; non
   allargare lo scope durante il test.
9. **Chiudere.** Esportare i finding con la loro evidenza, distruggere stack,
   volumi, snapshot e CA; ruotare eventuali credenziali usate.

## Licenza e sicurezza

- ARTEX è distribuito sotto **AGPL-3.0**: uso interno ammesso; modifiche
  condivise o servizio di rete modificato richiedono di offrire il sorgente
  corrispondente. La skill DES non concede diritti sul software upstream.
- Il runner ha accesso al socket Docker (equivalente a privilegi di root
  sull'host): usare solo host di laboratorio dedicati.
- Il proxy MITM registra traffico: può contenere credenziali o dati sensibili.
- ARTEX esegue tool offensivi reali: un errore di scope può avere conseguenze
  legali. In caso di dubbio: STOP.

## Note dal test di laboratorio (2026-12-30)

- Provata la release GHCR **0.7.2** con un modello locale 30B a 32K di contesto
  contro un target web sintetico in una VM Linux usa-e-getta: in due comandi
  Bash il worker ha trovato una nota privata esposta senza autenticazione, letto
  il token e creato un finding `high` con evidenza `curl` riproducibile.
- **Modelli locali lenti:** in 0.7.2 il budget iniziale del seed è il 20% del
  timeout del task; con un primo turno di 3–4 minuti un timeout di 900 s lo
  interrompe a metà tool. Usare timeout >= 3600 s oppure una versione che
  include il floor a 10 minuti (presente su `main` dopo 0.7.2). Verificare
  sempre il comportamento della versione usata.
- **Budget:** un budget intent di 40k token può esaurirsi prima di
  `traffic_search`, lasciando un finding con `traffic_count: 0`. Per un finding
  legato al traffico servono budget più ampi (indicativamente >= 120k per
  intent e >= 300k per task) e la verifica di `traffic_count > 0`.
- **API:** in 0.7.2 `task_mode: ctf` non esiste (usare `goal`), `seed_first_intent`
  e `turbo` funzionano; cattura traffico e `agent_traffic_binding` vanno
  abilitati esplicitamente. Lo scope va dichiarato sull'IP LAN del target,
  perché l'egress proxy rifiuta loopback, subnet Docker ed egress-net.
- **Host macOS/VM:** i bind mount possono far fallire il self-test di
  isolamento del panel (`Bash can create files in /app/data`). L'overlay con
  volumi nominati è la strada prevista; l'opt-out `ARTEX_ALLOW_UNISOLATED=1`
  va usato solo in una VM effimera, mai sulle macchine Echo. Il sandbox worker
  resta `ARTEX_SANDBOX=required`.
- Il ciclo autonomo è utile su target piccoli e autorizzati, ma su un M5 da
  24 GB con modello locale il costo è di minuti per turno: non è un flusso
  quotidiano. La qualifica operativa resta da fare con un laboratorio dedicato.

## Stato

Candidata di riferimento aggiornata con il trial di laboratorio del 2026-12-30:
**non qualificata** e mai eseguita su host Echo. Provenienza e licenza in
[PROVENANCE.md](PROVENANCE.md); stato per host in
[CATALOG.json](../../CATALOG.json).
