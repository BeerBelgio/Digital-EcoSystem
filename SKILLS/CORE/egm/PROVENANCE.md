# egm — provenienza e attribuzione

Bundle di review **Elephant-Goldfish Model (EGM)** vendorizzato nel DES per
avere il metodo disponibile su ogni host senza cloni esterni.

| Campo | Valore |
|---|---|
| Progetto upstream | Google / `elephant-goldfish-model` |
| Repository sorgente | <https://github.com/google/elephant-goldfish-model> |
| Revisione sorgente | `b3f67f34b64fa86fee6fb5998915a2f1fb5cb496` (2026-12-29) |
| Licenza upstream | Apache-2.0 — testo in [LICENSE.md](LICENSE.md) |
| Versione dichiarata upstream | 0.2.0 |
| Data di import | 2026-12-30 |
| Modifiche | Solo correzioni di link per `validate_docs.py`: rimossi tag `<img>` SVG da `README.md`, sostituiti esempi di link con path assoluti in `docs/codex.md` e `skills/egm-draft/SKILL.md`; `LICENSE` rinominato `LICENSE.md`; aggiunta questa scheda `SKILL.md` e `PROVENANCE.md` |

## Contenuto

Inclusi: tutte le 9 skill `skills/*/SKILL.md` (con `skills/egm-draft/references/design_doc.md`,
`skills/egm-bootstrap/references/templates.md` e `worker-return.schema.json`),
i 10 `agents/*.md`, i 10 `resources/**/*.md`, i documenti `docs/*.md`
necessari e `README.md`. Esclusi: test YAML, file `TEST.md`, icone SVG e gli
adapter per host esterni. Il comportamento delle skill e dei reviewer non
dipende da questi esclusi.

## Perimetro d'uso

- Review fresh-eyes di design, specifiche e PR; i reviewer sono subagenti in
  contesto nuovo, read-only, e non modificano file.
- Non è una qualifica di sicurezza runtime né un'autorità; l'accettazione
  resta all'owner.
- Apache-2.0 si applica ai file upstream; nessun endorsement di Google è
  implicito.

## Prova

Trial del metodo il 2026-12-30: tre reviewer in contesto fresco su una bozza
di design hanno prodotto 17 finding utili (definizioni mancanti, decisioni
rinviate, provenienza duplicata, gate di caricamento). Dopo il vendor, la
verifica di parità consiste nell'usare gli stessi file di persona/standard
dalla copia DES e nel far passare `validate_docs.py`; dettagli nel trial
locale `trials/egm/TRIAL.md` e `trials/egm/INTEGRATION.md`.
