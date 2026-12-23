# Ambienti e riproducibilità

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Reproducibility rule: distinguish local development, hosted CI and native acceptance, declaring OS, architecture, host/runtime versions, dependencies, profile and hardware in non-identifying form when needed.
>
> A test on Apple Silicon does not attest Intel, Windows or Safari: each combination must be tried. For M4L what counts are native hosts, mapping, recall, save/reopen, lifecycle, HELP, installation and rights; for the web, relevant browsers, desktop/mobile/touch, fonts, WebGL and fallback; for measurements, baseline, duration, samples, clock, requested and effective resolution, CPU/GPU, errors and variability.
>
> Prefer isolated environments and reversible setups, do not alter global installations. Missing prerequisites are declared BLOCKED, results are not invented.
<!-- plain:end -->

Distinguere sviluppo locale, CI hosted e native acceptance; dichiarare OS, architettura, versioni host/runtime, dipendenze, profilo e hardware in forma non identificativa quando utile. Inventari personali, percorsi e diagnostica dettagliata rimangono privati se necessari. Un test su Apple silicon non attesta Intel, Windows, Safari o altre combinazioni.

Per M4L: Max/Live nativi, compatibilità dichiarata per dispositivo, mapping, recall, salvataggio/riapertura, lifecycle, HELP, installazione e diritti. Per web: browser pertinenti, desktop/mobile/touch, font, WebGL e fallback. Per misure: baseline, durata, campioni, clock, risoluzione richiesta/effettiva, CPU/GPU, errori, variabilità e limiti. Nessun score assoluto senza condizioni. Test statici e fixture non sostituiscono le verifiche reali.

Preferire ambiente isolato e setup reversibile; non alterare installazioni globali. Conservare sorgente, build, prove e rollback pertinenti. Segnalare prerequisiti mancanti come BLOCKED; non inventare risultati.
