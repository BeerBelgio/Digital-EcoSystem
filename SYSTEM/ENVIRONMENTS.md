# Ambienti e riproducibilità

Distinguere sviluppo locale, CI hosted e native acceptance; dichiarare OS, architettura, versioni host/runtime, dipendenze, profilo e hardware in forma non identificativa quando utile. Inventari personali, percorsi e diagnostica dettagliata rimangono privati se necessari. Un test su Apple silicon non attesta Intel, Windows, Safari o altre combinazioni.

Per M4L: Max/Live nativi, compatibilità dichiarata per dispositivo, mapping, recall, salvataggio/riapertura, lifecycle, HELP, installazione e diritti. Per web: browser pertinenti, desktop/mobile/touch, font, WebGL e fallback. Per misure: baseline, durata, campioni, clock, risoluzione richiesta/effettiva, CPU/GPU, errori, variabilità e limiti. Nessun score assoluto senza condizioni. Test statici e fixture non sostituiscono le verifiche reali.

Preferire ambiente isolato e setup reversibile; non alterare installazioni globali. Conservare sorgente, build, prove e rollback pertinenti. Segnalare prerequisiti mancanti come BLOCKED; non inventare risultati.
