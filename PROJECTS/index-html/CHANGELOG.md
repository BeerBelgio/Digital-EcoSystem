# Changelog — INDEX HTML

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> History from the historical October baseline to Release 0.23.0 FINAL with Benchmark 0.4.0 FINAL (01/12/2026), PR #16–#20 merged, 58 tools and 2,308 records accepted.
>
> Latest events: audit of PR #16–#19 (dependent chain, legacy relay absent from main) and owner decision to merge the mature components before closing the UI review, without restoring relay or duplicating contributions. Benchmark 0.4.0 candidate with Global and Serial Intel/M5 completed, UI in review and merge in HOLD; automated community collection deleted.
>
> The results remain tied to two environments and the FHD60 default.
<!-- plain:end -->

Cronologia consolidata del progetto; non costituisce una nuova release o un conteggio di eventi acquisiti.

## 2026-12-16
- 0.27.0 Advanced FX Engine pubblicata; 20 GEN + 42 FX; Benchmark 0.4.2 preservato.
- Vedere il [checkpoint corrente](STATUS.md).

## 2026-12-14
- Checkpoint 0.26.0 / Benchmark 0.4.2 accettato. 11 generatori ottimizzati, 4.046 osservazioni PASS e 58 revisioni classificate.

## 2026-12-13
- MC02: producer INDEX opzionale integrato (#29); admission REV3 e cross-check sintetico accettati, epoch autentica HOLD.
- [PR #29](https://github.com/BeerBelgio/index-html/pull/29) owner merge, AG-04 accettato, Pages SUCCESS; preflight filesystem/toolchain Intel/M5 e cross-check sintetico PASS/FAIL alternativi accettati. Nessun credito MC02, nuova release o sessione autentica. L'evento reale #29 è usato esclusivamente per il pilot COMMITS isolato; OPT-014 NO_CREDIT.

## 2026-12-10
- [Release 0.25.0](https://github.com/BeerBelgio/index-html/releases/tag/0.25.0) FINAL / OWNER ACCEPTED, PR #21–#25 integrate; main/tag `81cf40aa1195c562eef03cb6e01339b526c81cdc`, tree `fe1ba809bbb1be11250c006ac6c0c324a49edb45`, head qualificato `a9b41df8c36b0f0a52b66015fdcf7c7e67453dc7`. [CI finale](https://github.com/BeerBelgio/index-html/actions/runs/48612237934) e [Pages](https://github.com/BeerBelgio/index-html/actions/runs/48612400962) SUCCESS. Candidata 0.24.0 superata senza release intermedia.
- Editorial #22: overlay separato, documentazione inglese 58 tool / 393 controlli, nessuna modifica creativa. Background #21: sotto i cinque layer, input reale per FX, OFF iniziale, stato di sessione; nove verifiche LIVE Intel accettate secondo owner; M5 manuale NOT_RUN e overhead nativo non misurato.
- Dual FX #23 e FIX01 #24: due FX WebGL2 seriali nello stesso layer, parametri, Wet e history indipendenti, rimozione e reset selettivi, sostituzione non distruttiva, rack A/B a tutta larghezza. Accettazione LIVE riferita dall'owner, tre prove FIX01 PASS; hardware non specificato.
- Benchmark Gate 102/102, Editorial 28/28, Dual FX 21/21, Experimental A/B e HTTPS PASS documentati. Intermittenza B1 software cadence-accounting: primo FAIL, retry PASS senza modifica, causa non accertata. Benchmark 0.4.0 FINAL, 2.308 record, 20 generatori e 38 FX creativi invariati, contratto generatori v1.0 preservato; FX API v2 provvisoria. Nessuna nuova acquisizione prestazionale nativa o qualifica Bridge. [Note di consolidamento](https://github.com/BeerBelgio/index-html/blob/81cf40aa1195c562eef03cb6e01339b526c81cdc/docs/releases/0.25.0.md).
- Raccordo Bridge: censimento dei 38 manifest e indirizzo owner di allocazione dinamica condivisa anziché due banche rigide da sei. Il porting host resta da progettare e qualificare dopo Mirror.

## 2026-12-01
- [Release 0.23.0](https://github.com/BeerBelgio/index-html/releases/tag/0.23.0) FINAL, Benchmark 0.4.0 FINAL, PR #16–#20 integrate; 58 tool, 2.308 record accettati, relay assente dal main. Provenienza OpenMosh conservata; handoff Bridge separato.
- Audit delle PR #16–#19: catena dipendente, relay legacy assente dal main e dagli head aggiornati #17–#19; #16 conserva il riferimento storico. Decisione owner: integrare le componenti mature prima di chiudere la review UI #19, senza ripristinare relay o duplicare contributi. Nessun merge o nuova release verificati a questo checkpoint.

## 2026-11-30
- INDEX Benchmark 0.4.0 CANDIDATE, [#19](https://github.com/BeerBelgio/index-html/pull/19): Global e Serial Intel/M5 completati, dataset 2.308 record PASS, classi 58 tool approvate e implementate sul ramo candidato. UI in review, HOLD MERGE; nessuna promozione live. Raccolta comunitaria automatizzata cancellata; benchmark browser-local ed export volontari.
- Performance Laboratory 0.3.0: smoke, pilot e STOP/RESUME positivi secondo report; Global Benchmark 0.3.0: 980/980 acquisizioni Intel riferite dal rapporto; evidenza singolo ambiente, classificazione metodologica non ancora pubblicata nelle pagine tool. QA-03.1 seriale: 172/172 PASS riferiti dal checkpoint INDEX, history indipendente; doppio FX nello stesso layer HOLD. CSV FHD candidato; raccolta comunitaria allora proposta, successivamente cancellata.

## 2026-11-27
- PR #16–#18 OpenMosh integrazione e lab; 38 FX, toggle/choice, 6 matrici complete Intel, 1402 acquisizioni riportate; nessuna promozione.

## 2026-11-25
- 0.22.1 FINAL Playground Refinements: orientamento ImageBitmap, preflight compatibilità, import non distruttivo e Diagnostics.

## 2026-11-21
- 0.22.0 FINAL: cinque layer, WebGL2, FX HTML, multipass/history; contratto FX provvisorio.

## 2026-11-20
- PR #9/#10 integrate su main; validazione nativa completa e parità host ancora aperte.

## 2026-11-15
- 0.21.3 FINAL, consolidamento e QA DES-F; CF-001 causa non provata.

## 2026-10-21
- Evoluzione del catalogo e del Playground.

## 2026-10-19
- Baseline storica INDEX.
