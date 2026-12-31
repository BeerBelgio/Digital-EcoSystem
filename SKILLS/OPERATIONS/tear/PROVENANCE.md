# tear — provenienza e attribuzione

| Campo | Valore |
|---|---|
| Progetto upstream | `anomalyco/tear` |
| Repository sorgente | <https://github.com/anomalyco/tear> |
| Revisione sorgente di riferimento | `ee5a48894db74b74219e7c8d5ac2a82b507db02f` |
| Pacchetto npm pinnato | `@anomaly/tear@0.4.0` |
| Integrità npm (SHA-512) | `sha512-qn9IZvQZnnf76S7FkC0sp9VvFrze9fDb5KbexRCrid4tB4SDkvkgB5yMZdxY9A6j3rLARLb2cJ0HBzCr3b2Y/w==` |
| SHA-256 tarball npm (shasum) | `29339da0d6b39d9a9883a244e6d4281b39eb49d1` |
| Licenza upstream | MIT — testo in [LICENSE.md](LICENSE.md) |
| SHA-256 upstream di `SKILL.md` | `894798a34319f9361a1b77e1a53cd8efded066b09a1ffbe43ed8efaa67ac5f67` |
| SHA-256 DES di `SKILL.md` | `b89fd27c6c33261ebb97b024146ee15838e0656766ab4af8bb740c33266a7c91` |
| Testo upstream nel bundle | [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md) |
| Data di import | 2026-12-31 |
| Modifiche | Scheda DES adattata in italiano con pin, prerequisiti e limiti; testo upstream conservato separato |

## Perimetro d'uso

- Strumento di supporto per Echo, disponibile su tutti gli host; non concede
  autorità e non implica endorsement degli autori upstream.
- Il runtime non è incluso nel bundle: va installato con il pin dichiarato
  (`bun`/`npm add` locale al progetto, oppure binario stabile
  `~/.local/bin/tear` già predisposto su M5); su Intel ripetere
  l'installazione dei pacchetti pinnati.
- Prova: `TRIALS-20261230.md` e `valutazione-esterni-20261229/trials/tear/TRIAL.md`.
