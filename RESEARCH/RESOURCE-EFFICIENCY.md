# Resource Efficiency — sintesi corrente

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Measures the seconds of the runners, not the billing: for example the CI of #119 is 699 s over 15 jobs, of which 586 s in four graphical validations. The number of files does not measure the minutes.
>
> Studies R0–R2.3 with results in the reported perimeters: R0 closed; R1a only technical candidate, no savings observed; R1b 47/47 scenarios, no authorized production selection; R2 shows that the intermediate transitions matter; R2.1/R2.2/R2.3 partial verifications in their perimeters; R1b2 44/44 on integrity, which is not authenticity. R3 is DEFERRED.
>
> Rule: do not introduce orchestrators, cache, TTL or reductions of the gates only to save runners. R10 is SUPERSEDED after the recovery of 01/12 and remains as evidence; R1a is DEFERRED.
>
> The 'Evidence Portability' proposal (identity by content, reconstructible baseline, originals separate from shareable copies) is to be evaluated, it is not active policy.
<!-- plain:end -->

Misure di runner, non billing: campione #118 304 s / 9 job; #119 CI 699 s / 15 job, 586 s quattro validazioni grafiche. Il numero di file non misura minuti. R0 chiuso nel perimetro; R1a sola candidata tecnica, 155 s / 5 allocazioni controfattuali, non risparmio osservato. R1b studio dipendenze 47/47, non autorizza selezione produttiva; stessa proiezione non prova fingerprint identico. R2: transizioni intermedie contano (1→20→1 non equivale a saltare il picco); R2.1 checkpoint 31/31, 15/15, 10/10, 4/4 nei perimetri riportati. R2.2 31/31, separare freshness e runtime/retained; R2.3 18/18 e 3/3 probe, lost ACK richiede review, no blind retry; R1b2 44/44, integrità non autenticità, niente gate reuse autorizzato. R3 DEFERRED.

Non introdurre orchestratori, cache, TTL o riduzione dei gate solo per risparmiare runner. Valutare trasferimento reale delle elaborazioni verso prodotti pubblici; misurare prima/dopo senza trasferire dati riservati. R10 era candidata non integrata; dopo il recovery del 01/12/2026 la cumulativa è SUPERSEDED e conservata come evidenza. R1a DEFERRED: non applicare la patch storica alla nuova baseline; rivalutare solo per necessità concreta, con delta minimo e gate pertinenti. Nessuna adozione hosted o risparmio osservato.

## Risultati quantitativi e limiti recuperati

| Coorte storica | Runner con job | Secondi |
|---|---:|---:|
| Post-merge #118 | 9 | 304 |
| Draft iniziale #119 | 6 | 161 |
| Head numerato + Ready #119 | 9 | 538 |
| CI #119 complessiva | 15 | 699 |
| Post-merge incompleto #119 | 4 | 202 |

Durate job assegnati (startup/teardown inclusi, coda esclusa); campione non billing. Quattro validazioni grafiche 586/699 s; classificazione e audit 166/304 s nel #118. R0: modifiche prosa STATUS o material_ref cambiano fingerprint pur con conteggi invariati; phase cambia maturity; duplicato phase respinto dal parser; stesso conteggio non prova equivalenza.

- R1a: 155 s / 5 allocazioni controfattuali, solo Draft interno iniziale, 6 red attesi, 11 Node green, 125/125 valutazioni eventi, 13 Python mirati. Conservare synchronize/reopened/ready/non-draft/fork/manual; skipped non è SUCCESS. Non approvata adozione hosted.
- R1b: 47/47 scenari; 5 riusi lab, 29 full, 12 blocked, 1 no-change. Same-count non implica identità task o input completi. Nessuna selezione produttiva autorizzata.
- R2: intermediazione 1→20→1 ha biomassa 76,03% contro 6,89% se si salta il picco nel caso sperimentale; mantenere evoluzione sequenziale. R2.1: verifiche 31/31,15/15,10/10,4/4 nei perimetri riportati; non prova power-loss/CAS distribuito.
- R2.2: 31/31 (19 FULL, 7 BLOCKED, 3 runtime candidate, 2 no-op); rimozioni e sostituzioni a conteggio uguale invalidano presunzione di freshness. Runtime-only non chiude obbligo FULL né aggiorna coverage. Nessuna acquisizione reale aggiuntiva.
- R2.3: 18/18 e 3/3 probe; intento persistito prima dell'effetto, risposta persa indistinguibile da crash pre-POST senza ulteriore prova; niente retry cieco. Differimento Publisher da studiare solo con fallback, 10 s lordi nel campione; 29 e 23 s ulteriori ipotetici, nessun risparmio netto misurato. Nessun orchestratore adottato.
- R1b2: 44/44 (2 REUSE_ELIGIBLE_LAB, 11 FULL, 31 BLOCKED); receipt/catalogo/log risigillati accettati se anche anchor sostituito: hash ≠ autenticità. Nessuna policy TTL 24h o riuso di gate autorizzati. R3 DEFERRED.

Preservare i risultati, non rieseguire i laboratori senza nuova ragione. Le misure sono riferimenti storici, non stime di consumo futuro o accrediti.

## Evidence Portability — proposta da valutare

Il consolidamento DataBrag 0.7.1 ha mostrato che l’accettazione deve poter sopravvivere al workspace temporaneo: i tentativi R1–R3 sono stati interrotti per prerequisiti/percorsi, non regressioni; R4 ha ricostruito la baseline e prodotto evidenze portabili. Proposta, non policy attiva: identità per contenuto (pin e manifest), baseline ricostruibile, originali separati dalle copie condivisibili, preflight osservabile, recovery isolato, accettazione indipendente dal workspace. Distinguere archivio sorgente/evidenze, backup Git e metadati della piattaforma; non moltiplicare copie né ripetere gate già validi. Da valutare come estensione del metodo proporzionato, senza nuova automazione.
