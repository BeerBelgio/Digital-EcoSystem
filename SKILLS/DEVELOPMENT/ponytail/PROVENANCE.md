# ponytail — provenienza e attribuzione

| Campo | Valore |
|---|---|
| Progetto upstream | `DietrichGebert/ponytail` |
| Repository sorgente | <https://github.com/DietrichGebert/ponytail> |
| Revisione sorgente | `c01848810e995f356b91dfcf5d1d24fa8c5dda67` (2026-12-30) |
| Percorso sorgente | `skills/ponytail/SKILL.md` |
| Licenza upstream | MIT — testo in [LICENSE.md](LICENSE.md) |
| SHA-256 upstream di `SKILL.md` | `9badd22a32e19cb884e46dfa8d3aae82bb81dfa5484105b8b4f0262df823a509` |
| SHA-256 DES di `SKILL.md` | `9badd22a32e19cb884e46dfa8d3aae82bb81dfa5484105b8b4f0262df823a509` |
| Data di import | 2026-12-31 |
| Modifiche | Testo upstream copiato senza modifiche; nessun hook o script del repo Ponytail incluso. Promossa su decisione owner il 2026-12-31 con gate di verifica automatica (verification-loop + test/oracolo indipendenti). |

## Gate di verifica

L'uso di Ponytail richiede il gate automatico in [GATE.md](GATE.md): test eseguiti, oracolo indipendente, `verification-loop`, `ai-regression-testing` e revisione del diff da parte di Echo; nessuna revisione umana riga per riga richiesta.

## Perimetro d'uso

- Riduce il diff e il codice non necessario; usare con test eseguiti e verifica indipendente.
- La skill è testo di supporto: non concede autorità, non modifica la
  governance DES e non implica endorsement degli autori upstream.
- Prova: vedi `TRIALS-20261230.md` e i trial in
  `valutazione-esterni-20261229/trials/` (per Ponytail:
  `trials/ponytail-real/TRIAL.md`; per le altre: studio
  `STUDIO-ECC-20261231.md`).
