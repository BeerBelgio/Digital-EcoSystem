# Gate di verifica automatica per Ponytail

Promossa su decisione owner il 2026-12-31. Ponytail può essere usata come
modalità di scrittura, ma **nessun cambiamento è pronto senza il gate**:

1. **Test eseguiti**: eseguire i test esistenti del progetto e i test aggiunti
   o modificati; un test che fallisce va corretto (test o codice) prima della
   consegna. Non basta che Ponytail dichiari di averli scritti.
2. **Oracolo indipendente**: per i comportamenti richiesti, verificare con un
   controllo scritto dai requisiti (CLI, test separato, asserzioni su casi
   reali) e non ricopiato dall'implementazione.
3. **Verifica completa**: seguire `verification-loop` (build, typecheck, lint,
   test, scan segreti, diff) e registrare gli esiti effettivi.
4. **Blind spot**: applicare `ai-regression-testing` quando lo stesso modello
   scrive e rivede; per diff delicati o di sicurezza usare EGM in contesto
   fresco.
5. **Revisione del diff**: il controllo tecnico è fatto da Echo; l'owner non
   deve leggere il codice riga per riga, ma riceve l'esito e le evidenze.

Se un controllo obbligatorio non è stato eseguito, il risultato è `NOT READY`.
