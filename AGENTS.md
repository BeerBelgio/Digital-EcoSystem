# Istruzioni comuni — DES

## Prima di lavorare
Leggere la governance autorevole corrente, STATUS, NEXT-STEPS, Foundation e specifiche del progetto. Caricare le fonti invece di ricostruire le regole a memoria ([Rigore di contesto](SYSTEM/WORKFLOW.md#rigore-di-contesto)). Identificare fonte, revisione, compito, esecutore, gate, evidenze e rollback. Una candidata locale non sostituisce main. La governance 0.4.0 è stata attivata con il merge verificato; la revisione Foundation 0.4.1 decorre dal merge owner verificato del relativo consolidamento. Applicare [Attribution Policy 1.0](SYSTEM/ATTRIBUTION/POLICY.md). Nessuna acquisizione o adozione produttiva implicita. Segnalare accessi mancanti senza indovinare o promuovere copie locali.

## Autorità
L'owner decide direzione, visibilità, normativa, permessi, release, cancellazioni e cutover. Echo e Codex operano nel mandato autorizzato; non modificano altri progetti, non delegano automaticamente e non scrivono direttamente su main. Le modifiche normative a Foundation, System, schema del diario o AGENTS richiedono approvazione, versione e changelog. Nessuna promozione FINAL implicita.

## Metodo
[Workflow](SYSTEM/WORKFLOW.md), [Git workflow](SYSTEM/GIT-WORKFLOW.md), [ambienti](SYSTEM/ENVIRONMENTS.md), [metriche](SYSTEM/METRICS.md). Ogni mandato include Configurazione AI consigliata (modello, sforzo, motivo). Usare il livello e l'ambiente adeguati, non il massimo per default. Distinguere decisioni, esiti verificati, riferiti, FAIL, BLOCKED e NOT_RUN. Conservare identità delle prove e non sommare ripetizioni. Nessun accesso generalizzato a DESp.

## Consegne
Aggiornare STATUS e NEXT-STEPS, CHANGELOG se pertinente e ROADMAP solo per nuove direzioni. Mantenere una sola fonte per ogni informazione; riferire le specifiche di prodotto senza duplicarne codice. Non pubblicare prompt, conversazioni, percorsi locali, credenziali, sorgenti commerciali, strategie riservate o dati personali. Gli agenti rispettano la policy di attribuzione vigente, la fonte canonica [`authorized-identities.json`](SYSTEM/ATTRIBUTION/authorized-identities.json), il [contratto di integrazione](SYSTEM/ATTRIBUTION/INTEGRATION-CONTRACT.md) e i gate exact-head. La revisione cross-repository 0.4.6 è attiva dal 31/12/2026: i controlli locali restano preventivi e advisory; il gate hosted `attribution / authorized identity` è required nelle otto repository. Installazione e conformità live sono verificate; la qualificazione ordinaria resta `PENDING_NATURAL_QUALIFICATION` per le sei repository satellite e per la pubblicazione naturale Recovery Publisher. Non usare override Git, non inserire co-autori nei commit interni e non modificare fonte, policy, verificatore o workflow fuori da una finestra owner separata.

Per consegne comprensibili e approvazioni aggregate applicare [Comunicazione comprensibile](SYSTEM/WORKFLOW.md#comunicazione-comprensibile).

## Revisione corrente e proporzionalità
Prima di una scrittura verificare la revisione corrente autorevole; la chat non accede automaticamente ai file locali. Segnalare impatti interprogetto senza estendere il mandato. NEXT-STEPS breve e operativo, separato dalla roadmap. Chiusura dei branch temporanei soltanto dopo merge e verifica positiva; preservare il lavoro non integrato. Per le verifiche applicare il criterio di proporzionalità di [Workflow](SYSTEM/WORKFLOW.md#proporzionalità-delle-verifiche), senza indebolire i gate obbligatori.
