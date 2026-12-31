# modern-web-guidance — provenienza e attribuzione

Questa è una skill **DES originale**, un adattamento operativo del CLI pubblico
GoogleChrome `modern-web-guidance`; non è una copia del testo upstream e non
include codice o guide upstream.

| Campo | Valore |
|---|---|
| Progetto upstream | GoogleChrome / `modern-web-guidance` |
| Repository sorgente | <https://github.com/GoogleChrome/modern-web-guidance-src> |
| Revisione sorgente esaminata | `c51a67c` (2026-12-22) |
| Pacchetto pubblicato | npm `modern-web-guidance@1.0.5` |
| Licenza upstream | Apache-2.0 |
| SHA-256 del tarball npm 1.0.5 | `d0aa194d0742ac5649a374adef427f05a2cfac290f801e9d4e8c84cadf53a754` |
| SHA-256 di `skills/modern-web-guidance/SKILL.md` nel pacchetto | `a7d4ef83cd43097ba2f79da609c1c608602802b1a9d53ac49d7f656e09d42b91` |
| Data di adattamento | 2026-12-30 |
| Modifiche | Testo DES in italiano; invocazione locale pinnata al posto di `npx ... @latest`; telemetria obbligatoriamente disattivata; guardrail su comandi distruttivi e privacy |

## Perimetro d'uso

- Solo progetti web del DES (ad esempio INDEX HTML) come fonte di best practice
  moderne.
- Usare sempre con `DISABLE_TELEMETRY=1` e `--telemetry=false`; il CLI di
  default invia telemetria a Google, incluse la query di ricerca e la lista dei
  risultati.
- Il CLI e le guide non sono distribuiti nel DES: vanno ottenuti dal pacchetto
  npm verificato e ispezionato (nessun `postinstall`, nessuna dipendenza) e
  tenuti fuori dal repository.

## Prova

Trial tecnico del 2026-12-30: comandi `search`, `retrieve`, `list --categories`
e `legacy-scan` eseguiti sul pacchetto 1.0.5 estratto, senza `npx` e con
telemetria disattivata. Esito positivo; caricamento come skill DES e prova sul
campo ancora da osservare. Lo stato per host è in
[CATALOG.json](../../CATALOG.json).
