# Rights & Licensing — metodo comune

## Principi

Visibilità, maturità, titolarità e licenza sono dimensioni distinte. Una repository pubblica non è necessariamente open source e non autorizza qualsiasi riuso. I termini noncommerciali non sono licenze open source secondo la definizione OSI. Il metodo comune non implica una licenza unica per tutti i prodotti.

Classificare prima ciò che si intende distribuire, poi i diritti effettivamente disponibili: documentazione, software originale, dipendenze/port/adattamenti, font, asset, dati, marchi, renderer, output, sorgenti e build commerciali. Distinguere utilizzo, modifica, redistribuzione, uso commerciale e credito. La visibilità dei progressi e dei changelog non concede diritti sul prodotto. Non duplicare il dossier dei singoli prodotti: riferirsi al loro LICENSE/NOTICE e al gate corrente. Evitare informazioni riservate nella documentazione pubblica.

## DES — direzione scelta

| Ambito | Licenza | Limiti |
|---|---|---|
| Testi, template e documentazione originali | CC BY-NC-SA 4.0 | Riuso/modifica non commerciale; credito e modifiche dichiarate alla condivisione; adattamenti condivisi con stessa licenza o compatibile. Nessun obbligo di pubblicare modifiche private. Uso commerciale dei materiali protetti mediante accordo separato. |
| Script infrastrutturali e test originali | MIT | Utilizzo, modifica, redistribuzione anche commerciale; conservazione avvisi di copyright e licenza. Nessun obbligo di pubblicare le modifiche. Perimetro esatto in [LICENSE](../LICENSE.md). |
| Brand e identità | Riservati per il nuovo grant | Wordmark, loghi, nomi come segni distintivi; non automaticamente inclusi. Diritti già concessi su precedenti materiali non revocati retroattivamente. |
| Terzi | Licenze originarie | Notice, provenienza e compatibilità per componente; nessun relicensing non autorizzato. |

NC non significa semplicemente uso in privato: la finalità commerciale conta anche senza distribuzione. SA riguarda le derivate condivise, non costringe alla pubblicazione delle modifiche private. Le idee e i metodi astratti non sono monopolizzati dalla licenza; restano validi limiti/eccezioni applicabili. MIT non estende il diritto commerciale alla documentazione CC BY-NC-SA o a prodotti indipendenti.

Perimetro MIT: i cinque script e i quattro test Python originali elencati in [LICENSE](../LICENSE.md). La documentazione originale, inclusi i changelog autorizzati, segue CC BY-NC-SA 4.0; citazioni, estratti, risorse di terzi e asset esclusi conservano le condizioni applicabili. Nessun grant per codice di prodotto, probe riservati, dati o artefatti esterni.

Decisione owner 02/12/2026: per il futuro software originale [Semantic Flow](../RESEARCH/SEMANTIC-FLOW.md), linea interna al DES e non progetto indipendente, PolyForm Noncommercial 1.0.0. Formalizzare perimetro esatto dei nuovi file e notice prima dell'integrazione/distribuzione; nessuna estensione automatica MIT a frontend o nuovo adapter. Il parser riutilizzato conserva MIT, la documentazione DES originale CC BY-NC-SA 4.0, dipendenze upstream e brand diritti distinti. Registrazione di indirizzo futuro, non nuovo grant o revoca di licenze esistenti. Raccordo con [LICENSE](../LICENSE.md) e [NOTICE](../NOTICE.md).

## Registro licensing dell’ecosistema

Scelte di indirizzo owner approvate 30/11/2026. Il registro non sostituisce i termini delle singole distribuzioni. Le licenze dei prodotti non ancora distribuiti rimangono proposte; rivalutare sull’esatto artefatto prima della rispettiva pubblicazione.

| Progetto | Modello | Stato / prossima verifica |
|---|---|---|
| DES pubblico | CC BY-NC-SA 4.0 documenti originali; MIT script e test originali; brand escluso | Perimetro in [LICENSE](../LICENSE.md); edizione documentale distinta dal cutover |
| DESp | Nessun grant pubblico | Privato, estensione documentale |
| INDEX HTML | PolyForm NC 1.0.0 codice proprio; CC BY-NC 4.0 materiale originale; OpenMosh MIT per i 38 FX della 0.23.0 FINAL | Termini e provenienza upstream preservati; compositor INDEX PolyForm NC distinto |
| HUB / sonoDGTL | PolyForm NC + CC BY-NC | Termini attuali confermati |
| DataBrag | PolyForm NC standard per codice, test, fixture fittizie, documentazione tecnica e manifest; brand/dati esclusi secondo NOTICE | LICENSE/NOTICE integrati #9; DB-PUB-001 verifica pubblicazione distinta |
| DiGEST | PolyForm NC standard per software e documentazione tecnica, OUTPUT-TERMS distinti; brand, arte autonoma e dati privati esclusi secondo NOTICE | LICENSE/NOTICE/OUTPUT-TERMS integrati #7, applicabili alla versione espressamente pubblicata; A05 readiness |
| B4~M4L | Diritti riservati, eccezioni terzi | Mantenere; consultabilità HELP non è licenza device |
| Firme email | Diritti riservati, identità esclusa | Mantenere; esplicitare perimetro al ciclo utile |
| Bridge | Proprietaria/EULA per prodotto; licenze dei terzi preservate | Distribuzione non autorizzata; BRIDGE-003, audit stock integrato in B0 |
| Consequence of Time | Proprietaria/EULA per prodotto; licenze dei terzi preservate | Distribuzione non autorizzata; COT-003 audit R0 e percorso originale |
| winREC / Window Recorder | Diritti riservati al checkpoint | Decisione distributiva futura |
| Bench4B | Diritti riservati al checkpoint | Decisione distributiva futura |

DiGEST: direzione owner per sperimentazione non commerciale, credito senza watermark obbligatorio, accordi economici per vendita delle opere e uso commerciale del software non già permesso. Non rivendicare automaticamente la proprietà delle opere utente. Modello Community / Commercial approvato. Spathiphyllum: uso non commerciale del renderer previsto gratuito con attribuzione; vendita delle opere generate subordinata a un accordo economico separato, come per gli altri renderer DiGEST. Identità, dati produttivi e marchi non automaticamente inclusi. I termini integrati in DiGEST distinguono diritti artistici effettivamente detenuti, uso del software e accordi scritti per ulteriori diritti commerciali. Obblighi contrattuali su opere autonome dell’utente richiedono un valido accordo separato; nessun diritto o compenso automatico e nessun obbligo aggiuntivo sui permessi PolyForm. La licenza del motore non determina da sola i diritti sugli output. Il registro non concede diritti autonomamente.

## Manutenzione coordinata

Nel prossimo ciclo utile di ogni prodotto, ove pertinenti, verificare README, LICENSE/NOTICE, attribuzioni, wordmark, link e piccole correzioni documentali. Niente PR autonome di massa, bump cosmetici o interventi sul runtime non autorizzati. Per i wordmark restano validi il perimetro INDEX/B4~M4L/DiGEST e il master del nuovo DES; DataBrag già dotato di varianti, HUB e firme non inclusi. Vedere [Brand Foundation](../FOUNDATION/BRAND/BRAND-FOUNDATION.md). Nessuna licenza retroattivamente revocata.

## Metodo per ogni nuova distribuzione

1. Fissare commit, manifest e artefatto; identificare autori, contributi, dipendenze, risorse e diritto di concedere la licenza.
2. Verificare licenza corrente, avvisi per file, lineage, accordi commerciali esistenti, diritti sulle modifiche e sui materiali di terzi; non sostituire termini già concessi per le copie precedenti.
3. Separare codice, testo, asset, brand e output; scegliere un testo standard quando sufficiente, senza aggiungere clausole incompatibili e continuare a chiamarlo standard. Per termini particolari (es. output, royalty, accordi commerciali, EULA) richiedere review professionale adeguata.
4. Predisporre LICENSE e NOTICE per ambito, riferimenti canonici, copyright/Required Notice e attribuzioni upstream. Verificare copertura e coerenza con README, pacchetto, sito e pagina commerciale. Nessun segreto o prova privata nella distribuzione.
5. Review owner e GO specifico per attivazione, pubblicazione e/o cambio visibilità. Conservare ricevuta, versione e perimetro autorizzato. Non far passare un candidato per concessione effettiva.

Riferimenti canonici: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), [FAQ CC](https://creativecommons.org/faq/), [MIT](https://opensource.org/license/mit), [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/). Consultare il testo effettivo delle licenze; la presente scheda non lo sostituisce e non è un parere legale. Vedere [NOTICE](../NOTICE.md) e [Quality & Distribution](../RESEARCH/QUALITY-AND-DISTRIBUTION.md).

## Prodotti commerciali — direzione EULA approvata

Per Bridge e Consequence of Time il modello prevede uso personale e professionale, performance e installazioni a pagamento e commercializzazione delle opere realizzate con il prodotto, senza compensi ulteriori sugli output. La redistribuzione del prodotto proprietario e la sua rivendita non sono autorizzate salvo accordi o diritti inderogabili; le licenze dei componenti terzi rimangono valide. Testo EULA, compatibilità, inventario del payload e autorizzazioni ancora da verificare prima della release. Non è un contratto già applicabile.

Principio di indipendenza (decisione owner 01/12/2026): la sostituzione originale delle derivazioni stock problematiche è il percorso principale, non un fallback subordinato a una risposta del titolare. Applicare la [M4L Foundation](../FOUNDATION/M4L/M4L-FOUNDATION.md). L'indipendenza riguarda le risorse incorporate, non l'eliminazione del runtime Live/Max. I titoli d'uso e redistribuzione delle build storiche restano da qualificare; nessun nuovo grant, modifica delle licenze, sostituzione o release autorizzata da questa scelta.
