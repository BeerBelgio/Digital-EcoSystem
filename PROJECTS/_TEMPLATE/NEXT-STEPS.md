# Prossimi passi — PROJECT NAME

**TL;DR:** prossimo intervento in una frase.

## Azione immediata — PROJECT-001 / Titolo
- **Owner:** ECHO · **Stato:** TO_PREPARE · **Priorità:** MEDIUM.
- **Input da usare:** build/percorso relativo/commit e documenti pertinenti.
- **Esegui:** max 3–5 istruzioni operative brevi, nel mandato autorizzato.
- **Consegna / verifica:** output atteso e condizione concreta per chiudere questa attività, con gate distinti.

Sostituire i valori di esempio con quelli approvati e far corrispondere l'azione principale a STATUS.next_action, work_state, priority e next_owner. Non inventare priorità: se ancora assente, UNVERIFIED.

Per ogni altra attività aperta usare `## Azione in coda — PROJECT-002 / Titolo` e la stessa riga di metadati. Per un'attività in pausa usare `## Azione in pausa — PROJECT-003 / Titolo` con stato PAUSED; se è in pausa il progetto, quella è l'unica azione principale. Tutte restano nella Work Queue unica.

Il DONE/COMPLETED di una singola attività non impone FINAL al progetto. Quando il lavoro documentato è concluso e non restano attività aperte, STATUS.work_state può essere DONE lasciando phase invariata. La chiusura dell'intero progetto (COMPLETED) richiede approvazione esplicita, phase FINAL e gate pertinenti soddisfatti. Conservare le sezioni chiuse con etichetta esplicita; le idee future vanno in [ROADMAP.md](ROADMAP.md).

Prima di agire, caricare le fonti autorevoli del progetto (STATUS, NEXT-STEPS, governance) invece di ricostruire le regole a memoria: [Rigore di contesto](../../SYSTEM/WORKFLOW.md#rigore-di-contesto).
