# CATALOG-SCHEMA · perché lo stato sta nel catalogo

## Il problema

Una skill è un testo. Che quel testo venga **caricato**, **applicato bene** e
**accettato** dipende dall'host, dal modello, dalla configurazione e dalla prova
eseguita. Se il catalogo elencasse solo i nomi, ogni macchina assumerebbe che la
skill funzioni ovunque: è lo stesso errore di attribuire a M5 un esito Intel.

## La regola

`CATALOG.json` registra per ogni skill:

- **identità**: `id`, `family`, `path`, `version`, `sha256`, `scope`;
- **relazioni**: `dependencies`, `supersedes`;
- **stato per host**: per ogni macchina una voce separata.

```json
"hosts": {
  "endurance": {
    "source_revision": "checkout DES e839f8ef",
    "loaded": "PASS",
    "behavior": "PASS",
    "qualification": "TECHNICAL_ASSISTED",
    "acceptance": "OWNER_ACCEPTED 2026-12-22",
    "activation": "ACTIVE",
    "last_evidence": "2026-12-22",
    "scenarios": ["Q01", "Q02", "Q16"],
    "note": null,
    "next_step": "rieseguire dopo la migrazione"
  },
  "formula1": {
    "loaded": "UNKNOWN",
    "behavior": "UNKNOWN",
    "qualification": "NOT_DEMONSTRATED",
    "acceptance": "UNKNOWN",
    "activation": "UNKNOWN",
    "last_evidence": null
  }
}
```

## Regola di revisione

`evidence_revision` e `evidence_date` registrano **dove e quando** è stata raccolta l'evidenza: sono un fatto storico e non si aggiornano a ogni push del DES. Una voce host vale solo per quella raccolta; se il testo pubblico cambia, gli stati restano storici finché non vengono rieseguiti.

## Vocabolario

| Campo | Valori |
|---|---|
| `loaded` | `PASS`, `FAIL`, `NOT_RUN`, `UNKNOWN` |
| `behavior` | `PASS`, `PASS_WITH_NOTE`, `FAIL`, `HOLD`, `UNKNOWN` |
| `qualification` | `NOT_DEMONSTRATED`, `TECHNICAL_ASSISTED`, `FORMAL` |
| `acceptance` | `UNKNOWN`, `PENDING`, `OWNER_ACCEPTED <data>`, `REJECTED` |
| `activation` | `UNKNOWN`, `INACTIVE`, `ACTIVE`, `SUSPENDED` |
| `scope` | `PUBLIC`, `PROJECT`, `PRIVATE` |

## Regole di manutenzione

1. Una riga per evidenza: ID, data, host, autore, versione, hash. L'esito
   precedente si conserva e il cambiamento si motiva.
2. `PASS` solo per un gate dimostrato e delimitato; `UNKNOWN` se non osservabile;
   `NOT_RUN` se si sa che la prova non è stata eseguita.
3. Nessuna promozione automatica: un `PASS` su Endurance non vale per Formula 1.
4. Una prova si riusa solo nel suo perimetro e alla sua revisione.
5. Il catalogo non concede autorità: l'attivazione è una decisione owner.

## Perché è importante

Senza questo livello, il DES diventerebbe una seconda fonte autorevole di
**stato** oltre che di **testo**: due macchine leggerebbero lo stesso catalogo e
crederrebbero entrambe di essere qualificate. Con questo schema il testo è
condiviso, lo stato è per host, e l'evidenza resta datata e attribuibile.
