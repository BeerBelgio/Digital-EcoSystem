# SKILLS · competenze operative del DES

Questa directory raccoglie le competenze procedurali riutilizzabili dagli agenti
che lavorano sul Digital EcoSystem. Non è una seconda governance: le skill
applicano `AGENTS.md`, `SYSTEM/WORKFLOW.md` e le policy vigenti, non le
sostituiscono.

## Tre livelli

| Livello | Cosa contiene | Dove |
|---|---|---|
| Governance | ciò che va sempre rispettato | `AGENTS.md`, `SYSTEM/` |
| Knowledge | ciò che si conosce o si può recuperare | `FOUNDATION/`, `RESEARCH/`, `PROJECTS/` |
| Skills | come si svolge un'operazione | `SKILLS/` |

## Struttura

```text
SKILLS/
├── README.md
├── CATALOG.json
├── CATALOG-SCHEMA.md
├── CORE/          competenze trasversali
├── DEVELOPMENT/   sviluppo per piattaforma (web, M4L…)
└── OPERATIONS/    git, trasferimenti, manutenzione
```

Ogni skill è `SKILLS/<famiglia>/<id>/SKILL.md`. ID in kebab-case, stabile,
uguale al nome della cartella. Eventuali script e riferimenti stanno nella
stessa cartella e si richiamano con path relativi.

## Uso su una macchina

Le skill di questa directory si possono usare senza installarle globalmente,
puntando la configurazione OpenCode al checkout locale del DES:

```json
{
  "instructions": ["~/Sandbox/Local/DES-sorgente/AGENTS.md"],
  "skills": ["~/Sandbox/Local/DES-sorgente/SKILLS"]
}
```

Percorsi illustrativi: ogni host usa il proprio checkout e la propria revisione
pinnata. La precedenza è per ID: se lo stesso ID esiste in due sorgenti, vince
la sorgente registrata più tardi. Per questo non si tengono copie autonome degli
stessi ID.

## Regole

- Il DES è pubblico: niente percorsi locali, credenziali, dati personali,
  configurazioni di macchina o materiale privato. Le preferenze locali stanno
  nel progetto o nel patrimonio privato.
- Un progetto può avere skill proprie (colori, funzioni specifiche) accanto a
  quelle comuni: `scope` nel catalogo distingue `PUBLIC`, `PROJECT`, `PRIVATE`.
- Una skill non concede autorità e non promuove se stessa.
- Il testo della skill e lo stato su un host sono oggetti distinti: lo stato sta
  in `CATALOG.json`, con evidenze datate.
