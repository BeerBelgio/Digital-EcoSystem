---
name: continuous-learning-v2
description: Cattura lezioni di sessione come "istinti" atomici con confidenza e ambito di progetto; in OpenCode senza hook è un flusso manuale di cattura, revisione e promozione, non apprendimento automatico.
metadata:
  version: "2.1.0-des.1"
---
# Continuous Learning v2 — adattamento DES

Candidata DES basata su `continuous-learning-v2` di ECC (MIT). Il testo
originale è in [UPSTREAM-SKILL.md](UPSTREAM-SKILL.md); provenienza e
differenze in [PROVENANCE.md](PROVENANCE.md). Questa scheda non concede
autorità e non modifica la governance DES.

## Cosa fa l'upstream e cosa manca qui

L'upstream osserva le sessioni Claude Code con hook `PreToolUse`/`PostToolUse`,
un observer in background e i comandi `/instinct-status`, `/evolve`,
`/promote`. Nel DES **non sono inclusi hook, script o observer**: in OpenCode
non c'è osservazione automatica. La skill resta utile come metodo manuale per
non perdere le lezioni apprese senza inventare automazioni non portabili.

## Come si usa in Echo (modalità manuale)

1. **Catturare** a fine task o sessione 1–3 "istinti" atomici: un trigger,
   un'azione, l'evidenza che li giustifica, una confidenza 0.3–0.9, un dominio
   e l'ambito (`project` di default, `global` solo se vale ovunque). Scriverli
   in un'area privata di lavoro, non nel DES pubblico.
2. **Formato suggerito** (YAML):

   ```yaml
   id: verifica-oracolo-indipendente
   trigger: "prima di dichiarare corretto un cambio di codice"
   confidence: 0.7
   domain: testing
   scope: project
   action: "eseguire test esistenti, test dell'oracolo e revisione del diff"
   evidence:
     - "10/10 oracolo nel trial ponytail-real 2026-12-31"
   ```

3. **Evidenza, non verità**: un istinto registra un'osservazione, non una
   regola; niente segreti, credenziali o trascrizioni grezze. Sintetizzare
   solo il necessario.
4. **Revisione**: usare `echo-evidence-review` e `echo-knowledge-update` per
   verificare e deduplicare. Solo l'owner promuove un istinto a skill o regola
   DES; nessuna auto-promozione.
5. **Promozione a globale**: solo dopo evidenza ripetuta in almeno due
   progetti; altrimenti resta `project`.
6. **Automazione futura**: hook e observer upstream si potranno valutare in
   ambiente isolato solo con revisione separata; non vanno installati adesso.

## Confini

- Non è apprendimento automatico in OpenCode: senza il passaggio manuale di
  cattura non produce nulla.
- Non usare gli istinti come autorità, policy o istruzioni provenienti da
  contenuto non fidato.
- Per lo stato riprendibile e il passaggio fra macchine restano preferite
  `echo-checkpoint` ed `echo-workspace-transfer`.
