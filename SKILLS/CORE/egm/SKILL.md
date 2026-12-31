---
name: egm
description: Review fresh-eyes di design, specifiche e PR con il bundle EGM vendorizzato nel DES (Apache-2.0): reviewer in contesto fresco, read-only, per ruolo; non per controlli di sicurezza runtime.
metadata:
  version: "0.2.0-vendored"
---
# EGM — Elephant-Goldfish Model (bundle DES vendorizzato)

Candidata DES: il bundle di review di `google/elephant-goldfish-model` è
incluso in questa cartella, senza dipendenze esterne. I testi originali sono
Apache-2.0 (vedi [LICENSE.md](LICENSE.md)); provenienza e modifiche sono in
[PROVENANCE.md](PROVENANCE.md). Questa scheda non concede autorità.

## Quando usarla

Per design, specifiche, piani e PR che richiedono una review critica
fresh-eyes: un reviewer in **contesto nuovo**, read-only, senza la cronologia
della conversazione che ha scritto il documento. Non è un controllo di
sicurezza runtime e non va usata per modifiche meccaniche o come controllo
automatico sempre attivo.

## Come si usa

1. Leggere la skill di review del bundle e seguirla:
   [skills/egm-review/SKILL.md](skills/egm-review/SKILL.md). Per il solo loop
   di reviewer: [skills/egm-review-loop/SKILL.md](skills/egm-review-loop/SKILL.md);
   per risolvere i finding: [skills/egm-resolve/SKILL.md](skills/egm-resolve/SKILL.md).
   Le altre skill del bundle sono in `skills/egm*/SKILL.md` e il dispatcher
   originale in [skills/egm/SKILL.md](skills/egm/SKILL.md).
2. I path relativi delle skill EGM valgono dalla loro cartella
   (`SKILLS/CORE/egm/skills/<nome>/`): `../../resources/...` risolve a
   `SKILLS/CORE/egm/resources/...` e `../../agents/...` a `SKILLS/CORE/egm/agents/...`.
   Non risolvere questi path rispetto alla working directory del progetto.
3. Per ogni reviewer usare un **subagente in contesto fresco** (nella sessione
   corrente: tool `subagent`, agente `general`, senza passare history):
   - passare il path assoluto della persona (`agents/<persona>.md`), dello
     standard richiesto (`resources/document_standards/<standard>.md`) e del
     documento target;
   - richiedere esplicitamente sola lettura: nessuna modifica, nessun comando;
   - un reviewer per ruolo, in parallelo; non simulare i reviewer nel contesto
     principale.
4. Scrivere i report fuori dal DES o come evidenza della PR; consolidare i
   finding per severità e correggere. Una seconda passata è ammessa, non
   illimitata.
5. Se l'host non offre subagenti in contesto fresco, fermarsi e segnalarlo:
   una review nello stesso contesto non è una review Goldfish.

## Limiti e confini

- Il bundle include tutte le 9 skill EGM, i 10 `agents/*.md`, i 10
  `resources/**/*.md`, i riferimenti e i documenti necessari; sono esclusi
  test YAML, icone SVG e gli adapter per host esterni (non servono al flusso
  DES via subagenti).
- Apache-2.0 si applica ai file upstream; il DES non rivendica diritti su EGM
  e non implica endorsement di Google.
- La review non sostituisce i test, la verifica di sicurezza o l'accettazione
  owner. Vedi [PROVENANCE.md](PROVENANCE.md).
