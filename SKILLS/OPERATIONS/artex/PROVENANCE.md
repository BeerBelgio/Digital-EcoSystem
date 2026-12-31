# artex — provenienza e attribuzione

Questa è una **scheda DES originale**, scritta per descrivere requisiti, rischi
e condizioni d'uso di ARTEX. Non è una skill ufficiale di ARTEX e non include
codice né documentazione copiata dall'upstream.

| Campo | Valore |
|---|---|
| Progetto upstream | BaaRai / ARTEX |
| Repository sorgente | <https://github.com/BaaRai/ARTEX> |
| Revisione esaminata | `80e73dab1ab3dfe7ca3b6fc9d2d9f9592e768091` (2026-12-29) |
| Licenza upstream | AGPL-3.0 — testo in <https://github.com/BaaRai/ARTEX/blob/main/LICENSE> |
| SHA-256 di `README.md` upstream | `9912cd92b51ec5b13ac8326589b0a6bf246337e46443c6ebcd74f88852c30478` |
| SHA-256 di `LICENSE` upstream | `0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0` |
| Data di redazione | 2026-12-30 |
| Modifiche | Scheda nuova in italiano; nessun codice upstream copiato |

## Perimetro d'uso

- Riferimento documentale per valutare un eventuale laboratorio ARTEX isolato,
  su mandato esplicito dell'owner.
- Nessuna esecuzione sulle macchine Echo; nessuna installazione su M5,
  Endurance, Formula 1 o Intel.
- Il contenuto DES è documentazione originale; il software ARTEX resta sotto
  AGPL-3.0 con i propri obblighi di sorgente.
- ARTEX non è affiliato al DES e la scheda non implica endorsement.

## Prova

Trial di laboratorio del 2026-12-30 su VM Linux effimera con immagini GHCR
`0.7.2`, modello locale 30B a 32K e target web sintetico: il ciclo planner →
worker → sandbox → egress si è chiuso con un finding `high` (accesso diretto a
una nota privata) e un'evidenza curl riproducibile, con audit e cattura
traffico attivi. Limiti emersi: budget seed di 0.7.2 al 20% del timeout,
budget intent insufficiente per legare il traffico, 3–4 minuti per turno su
un M5 da 24 GB. Dettagli nel trial locale; nessun dato del trial è stato
pubblicato in questo repository.

## Stato

Candidata di riferimento con trial di laboratorio positivo (2026-12-30), non
qualificata e non eseguita su host Echo. Lo stato per host è in
[CATALOG.json](../../CATALOG.json).
