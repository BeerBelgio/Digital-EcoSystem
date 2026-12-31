# strobe — provenienza e attribuzione

| Campo | Valore |
|---|---|
| Progetto upstream | `anomalyco/strobe` |
| Repository sorgente | <https://github.com/anomalyco/strobe> |
| Revisione sorgente di riferimento | `ded12958992176de6e4027ad1495f6b665384fc5` |
| Pacchetto npm pinnato | `@hona/strobe@0.44.1` |
| Integrità npm (SHA-512) | `sha512-9HKNumRLqJm9OlAPCSNcB8HykhF5F7I4wcTwRf+CJ78xzDcMUSIekjRWz8MjpsTL5t4GdIckmMtyY7duiwo46A==` |
| SHA-256 tarball npm (shasum) | `3010bebfc9d9a9bc264c1651f0744eace1098b65` |
| Licenza upstream | None |
| SHA-256 upstream di `SKILL.md` | `e404cc5064e4a6828f1f859f6e2dadd10760550661943a28199391a15453550c` |
| SHA-256 DES di `SKILL.md` | `f9d113a4918e9dccf9990ac4bed02d3a89825deceb1b9c268fa713c80f75776c` |
| Testo upstream nel bundle | [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md) |
| Data di import | 2026-12-31 |
| Modifiche | Scheda DES adattata in italiano con pin, prerequisiti e limiti; testo upstream conservato separato |

## Perimetro d'uso

- Strumento di supporto per Echo, disponibile su tutti gli host; non concede
  autorità e non implica endorsement degli autori upstream.
- Il runtime non è incluso nel bundle: va installato con il pin dichiarato
  (`bun`/`npm add` locale al progetto, oppure binario stabile
  `~/.local/bin/strobe` già predisposto su M5); su Intel ripetere
  l'installazione dei pacchetti pinnati.
- Prova: `TRIALS-20261230.md` e `valutazione-esterni-20261229/trials/strobe/TRIAL.md`.
