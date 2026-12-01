# Dependency Registry — M4L

Inventario per artefatto: origine, funzione, versione, presenza sul sistema, meccanismo di risoluzione, packaging, test runtime/portabilità, licenza e decisione. Separare osservazione da autorizzazione. Nessuna redistribuzione di sorgenti stock sulla base della disponibilità nel proprio sistema.

| ID | Elemento osservato | Vincolo |
|---|---|---|
| A-001 | Abl.Map | Astrazione interna; non API pubblica presunta |
| A-002 | Abl.MapUi | UI e mapping da qualificare |
| A-003 | Abl.MultiMap | Dipendenze e lifecycle da verificare |
| A-004 | getObjectRect.js | Helper stock, diritti distinti |
| A-005 | SVG stock mapping | Risorsa grafica, non automaticamente redistribuibile |
| A-006 | efsc / InitScope | Frammenti stock, verificare origine e perimetro |
| A-007 | M4L.bal2~ | Astrazione stock, disponibilità e diritti da verificare |

Le prove COT sono specifiche della build, non clearance generale. Mantenere inventario tecnico per dispositivo; l'unico registry comune integra le informazioni utili del vecchio rimando root. Nessuna copia di codice, binario o evidenza privata in questo documento.

## Osservazioni riutilizzabili

- A-001/002/003: caricamento fallito nel precedente COT 0.1.4, risolto nel Freeze B06 con QA circoscritto. Non assumere search path globale né riutilizzo in altri host.
- A-004: helper geometria UI; dipendenza transitiva di MultiMap, copiare soltanto le tre astrazioni non chiude il grafo.
- A-005: risorse polarità, unmap e overlay; distinguere immagini da oggetti Max.
- A-006: frammenti embedded; non tutti i componenti stock sono file esterni.
- A-007: risorsa installata Max; inclusione Freeze non dimostra diritto di redistribuzione.
- Titoli di uso, modifica, incorporazione e redistribuzione gratuiti/commerciali distinti e, dove non provati, UNKNOWN. Alternative documentate o originali da qualificare senza riscrittura automatica. Registry aggiornato in base a prova specifica, non generalizzazione.

## Perimetro verificato e fonti di riferimento
I sette gruppi A-001–A-007 non sono una lista di divieti, né un inventario completo di ogni device. Nel precedente COT B06 Freeze, root e 18 risorse risultavano presenti, senza symlink; i componenti stock restano distinti da oggetti/API standard installati nell'host. La prova runtime circoscritta non dimostra portabilità generale o titoli di distribuzione. Il caso Bridge va verificato sull'artefatto proprio, senza ereditare automaticamente il blocco COT.

Per ogni nuova voce: origine e versione identificabile, funzione, inclusione diretta/transitiva o embedded, meccanismo di risoluzione, fonte dei diritti, stato tecnico e condizioni di utilizzo/modifica/incorporazione/redistribuzione separati. Se manca un titolo specifico mantenere UNKNOWN. Le [linee guida di produzione Max for Live](https://github.com/Ableton/maxdevtools/blob/main/m4l-production-guidelines/m4l-production-guidelines.md) orientano il packaging, non concedono automaticamente diritti sulle astrazioni interne. La sostituzione originale delle derivazioni stock problematiche è il percorso principale approvato (vedere [Foundation](M4L-FOUNDATION.md)); sviluppo differito al ciclo autorizzato. Nell'inventario del singolo device classificare ORIGINAL / HOST_NATIVE / THIRD_PARTY_COMPATIBLE / STOCK_DERIVED / UNKNOWN. UNKNOWN non autorizza uso o distribuzione. A-001–A-007 restano osservazioni storiche, non prova di presenza nelle build attuali; verificare il payload effettivo e le dipendenze transitive.
