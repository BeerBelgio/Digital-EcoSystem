# Operational Recovery — contratto candidato

## Autorità e perimetro

DES stabilisce catalogo, eleggibilità, attribuzione e adozione. DataBrag osserva, verifica, conserva e proietta. DiGEST riceve esclusivamente lo snapshot qualificato e aggiorna la rappresentazione quando cambia l'input artistico. La [Policy 1.0](ATTRIBUTION/POLICY.md) e le [definizioni degli otto aggregati](METRICS.md) restano valide. I quattro ID del perimetro FC08 sono DES 1478953693, INDEX 1383674086, B4~M4L 1427040556 e HUB 1366402920. I locator attesi e l'ancora di scope devono figurare nell'autorità di esercizio. DESp 1420481523 resta congelato. DataBrag, DiGEST e il profilo non diventano fonti di credito per effetto di questa integrazione.

## Confine di migrazione

I valori acquisiti una tantum dal seed FC08 restano RELEASES 19, COMMITS 1370, MERGES 119, BUILDS 201, REVISIONS 27 e TEST SESSIONS 33. PROJECTS e ACTIVITIES sono FULL per il catalogo corrente. Il seed è lo snapshot pubblicato al commit DataBrag 9f47a9f9501ab21c8c95ffa9a47f66f31158ca64. #8 è già rappresentata nella baseline. Conservare checkpoint e originali DESp e AG-04 nelle rispettive sedi.

Per ogni sorgente e tipo, il record di passaggio deve riportare ID stabile, ancora verificabile, inventario disponibile delle identità già rappresentate o ambito escluso, gap documentati e prova del nuovo perimetro disgiunto. Un timestamp non prova disgiunzione. Il nuovo dominio ammesso è definito con il grafo Git ancorato o con un inventario di frontiera e prove d'origine per il tipo. Incrementi di storia non dimostrabili restano esclusi o in review, senza inventarli per sottrazione. L'eccezione vale solo per la migrazione. Un'integrazione successiva richiede la prova di non sovrapposizione con la baseline e tutte le adozioni. Il contratto non dichiara già qualificati i confini reali.

| Tipo | Identità e prova |
|---|---|
| Commit | ID repo e SHA, raggiungibilità dal main ancorato, identità secondo policy, bootstrap e bot esclusi |
| Release | ID repo e ID release, pubblicazione stabile, crosswalk per tag storico |
| Merge | Solo DES, numero e ID PR legati a base/head/merge e prova exact-head precedente al merge owner verificato |
| Build | Pages SUCCESS e gruppo per repo/head; consegna locale distinta, VERIFIED e deduplicata rispetto al deploy |
| Revisione e sessione | Namespace progetto e identità stabile con prova pubblicabile, tipo, artefatto e ambiente ove pertinente |

## Fatto, decisione e proiezione

La notifica è un indirizzo per reperire il fatto. La decisione fa riferimento al digest del fatto, all'identità stabile, alla regola DES e alla prova verificata separatamente. La ricevuta del gate pre-merge non concede credito. MERGES conserva la semantica vigente. Casi cross-repo non coperti, provenienza incerta, eventi privi di prova o drift sono in review. Non usare dati personali, log privati o originali riservati nello storage pubblico. Verificare che un record locale pubblicabile rappresenti esattamente il risultato, senza esporre la prova sottostante riservata.

BASELINE_DELTA somma alla baseline solo gruppi distinti qualificati. Zero richiede copertura positiva del nuovo perimetro; BASELINE_ONLY conserva FROZEN quando il gate non è superato. UNKNOWN non vale zero. Replay identico è NOOP; prove in conflitto bloccano l'adozione automatica. PROJECTS e ACTIVITIES si ricavano dai diari usando [il parser canonico](../scripts/build_dashboard.py) sul commit DES qualificato, con ID univoci e senza accumulare i totali precedenti.

## Delega preventiva

Il GO standing deve legare policy, ID repository, installazioni App e workflow/revisioni autorizzate, ref consentiti, scope, limiti di raccolta, writer e percorso di arresto. Una transazione valida i propri pin e scrive con CAS e readback; esiti incerti vengono riconciliati prima di proseguire. Nessun uso del grant FC08 di seed. Separare acquisizione, pubblicazione snapshot e promozione SVG e rendere esplicita la modalità sospesa. I runner conservano lo stato operativo in DataBrag, separato da main e snapshot-output. Lo storage pubblico ammette solo l'inventario dichiarato di dati pubblicabili. Le credenziali appartengono a ruoli distinti, con protezioni della destinazione verificate. Rollback mediante nuova transazione autorizzata, preservando la storia e i last-good.

Questa candidata è per review. Confini reali, App, secret, release e automazione produttiva richiedono i rispettivi gate.

## Storage pubblico della configurazione BeerBelgio

La revisione normativa candidata 0.4.2 autorizza espressamente la conservazione dello stato operativo pubblicabile nel ref dedicato `refs/heads/storage` di BeerBelgio/DataBrag, dopo accettazione owner e GO di attivazione. Il branch applicativo e `snapshot-output` hanno funzioni distinte. Lo stato pubblico ammette identità native, impronte di fatti minimizzati, ancore e copertura verificabili, esiti o riferimenti pubblicabili delle decisioni, aggregati e ricevute di consegna. L'allowlist applicativa precede la scrittura del primo oggetto Git, perché anche la storia del ref è pubblica. Record indispensabili privi di una rappresentazione pubblicabile vanno in review.

Archivio privato originale, ledger DESp, prove riservate, log raw, contenuti personali non necessari, token e chiavi restano fuori dal ref e dagli artifact di CI. La deroga di migrazione non autorizza il trasferimento di originali. Il primo ciclo reale shadow richiede authority e pin approvati, storage inizializzato sul confine verificato, Apps configurate, prova delle restrizioni e pubblicazione verso il profilo disabilitata. Policy 1.0, registry e semantica degli aggregati restano invariati.

Il raccordo DES candidato trasmette solo ID repository, tipo e riferimento nativo. Il segnale dalla PR integrata non concede credito. Il workflow resta inattivo senza la variabile `RECOVERY_SOURCE_ENABLED=yes` e la configurazione App autorizzata. Il ramo del candidato non è una sorgente di notifiche.

## Regole prospettiche candidate per la review standing

Il fascicolo di migrazione continua a fissare seed, confini, inventario rappresentato e decisioni già qualificate. La standing authority è un documento separato, con digest approvato e configurato prima del run. Identifica quel fascicolo, regole supportate, sorgenti, account e chiavi di firma approvate, inizio e scadenza. La notifica non fornisce alcuno di questi elementi. La finestra temporale vale per l'autorità di esercizio. La disgiunzione degli eventi usa identità e ancestry, senza confrontare la data dell'evento con il cutoff.

| Aggregato | Candidata di esercizio ordinario | Casi in review |
|---|---|---|
| COMMITS | Commit non di merge sulla first-parent di main dopo il confine approvato. API lega oggetto, repository, account owner e firma valida a una chiave autorizzata. | Chiave GitHub condivisa, firma insufficiente, coautori, merge e lineage ambiguo. Bot documentati esclusi. |
| BUILDS | Workflow Pages autorizzato, SUCCESS al primo tentativo sulla sorgente e head già qualificato. Un gruppo per repository e head. | Run ambiguo, retry, build locale priva di evidenza VERIFIED o crosswalk. |
| RELEASES | Osservazione automatica della release stabile e del tag. | Adozione richiede prova indipendente della pubblicazione e risoluzione di edit, ritiro o conflitto ID/tag. |
| MERGES | Osservazione automatica delle PR integrate nel DES. | L'adozione ordinaria richiede binding completo a ricevuta trusted exact-head, prova pre-merge e merge owner firmato secondo Policy 1.0. Questa candidata conserva il percorso di review. |
| REVISIONS | Proiezione delle evidenze VERIFIED già qualificate. | Prova locale mancante, privata o ambigua. |
| TEST SESSIONS | Proiezione delle evidenze VERIFIED già qualificate. | Duplicati, setup non dimostrato e prove senza esito. |
| PROJECTS | FULL dal parser canonico pin-nato, sul catalogo corrente. | Drift di schema o origine del catalogo. |
| ACTIVITIES | FULL dagli ID aperti del catalogo corrente, senza incremento cumulativo. | Drift o collisione di identità. |

Per i casi ordinari coperti, DataBrag conserva separatamente l'osservazione minimizzata, la decisione derivata dalla verifica e l'adozione deduplicata. Un fatto modificato o non più presente nell'enumerazione lascia una traccia con il motivo. Una copertura incompleta blocca l'avanzamento. La revoca ferma nuove transazioni e conserva lo stato approvato. Il percorso per le eccezioni continua a richiedere evidenza indipendente. Le definizioni degli otto aggregati e Attribution Policy 1.0 rimangono in vigore. Il GO standing, la qualificazione delle chiavi e la prima esecuzione reale restano separati dalla presente review.

## Real Workflow Integration — candidata

Il [perimetro sorgenti](RECOVERY-SOURCES.json) lega ID GitHub, locator, operazioni ammissibili e workflow Pages. I nuovi repository richiedono un'iscrizione deliberata per aggregato e una verifica del confine di migrazione. Il raccordo comune riceve l'evento originale del chiamante, senza fare checkout dei sorgenti o di una PR. I repository di prodotto riceveranno solo il chiamante sottile, fissato allo SHA DES approvato. Le notifiche non sono prove di attribuzione.

| Aggregato | Percorso ordinario candidato | Eccezioni |
|---|---|---|
| MERGES | Solo DES; ricevuta AG03 originale, CI documentale separata, merge owner a due genitori, policy e verifier fissati, precedenza temporale AG04 | Prova mancante, scaduta, squashed/rebased, fork e ruoli ambigui in review |
| RELEASES | Evento owner e binding ID/tag/SHA, con riscontro del run sorgente sul commit del tag | Draft, prerelease, conflitti, tag mosso e log non verificabile |
| BUILDS | Pages riuscito su head con provenienza verificata, indipendentemente dal credito COMMITS | Build locali ancora VERIFIED; provenienza del deploy non dimostrata in review |
| COMMITS | Corsia personale SSH/GPG invariata nel suo perimetro, su inventario raggiungibile da main | Browser, unsigned e lavoro delegato osservabili. Nessun credito aggiunto per un push, una firma web-flow o l'accettazione owner |
| REVISIONS / TEST SESSIONS | Solo record locali VERIFIED | Nessuna prova ricostruita |
| PROJECTS / ACTIVITIES | Catalogo DES, parser canonico | Nessun nuovo aggregato |

### Collaborazioni e responsabilità

Il [riscontro cross-repo](../RESEARCH/CROSS-REPO-ATTRIBUTION.md) separa l'autore, l'esecuzione delegata, il contributo esterno, la collaborazione mista e l'integrazione owner. L'ID repository e l'ID PR identificano l'evidenza. Una qualifica di accettazione non converte il contributo in credito COMMITS. DataBrag conserva la provenienza minima e può alimentare il booleano per progetto già letto da DiGEST. Replay e più contributi verificati sullo stesso progetto non moltiplicano il segnale. Gli account, i log raw e le prove riservate non entrano nello snapshot o nell'SVG.

### Qualificazione e eventuale configurazione owner

La candidata usa la stessa Intake App, con Actions write sul solo DataBrag, e il token effimero dell'intake per le letture. Il diritto effettivo di leggere i log pubblici cross-repository con quel token è un gate di configurazione. Il collaudo con fixture non lo sostituisce. Se non disponibile, tenere il ramo delle prove in review e qualificare a parte un trasferimento del record originale dal runner sorgente con Actions read. Un digest da solo non autorizza il recupero. Custodire prima della retention la sola ricevuta AG03 originalmente emessa e i riferimenti verificati, nello storage pubblico soltanto quando il contenuto è pubblicabile. Il caller non ha bisogno di segreti del renderer o del publisher.

Le prove di run riusabili richiedono il riscontro della revisione fissata, dell'attore e del job via GitHub. La riconciliazione ricontrolla le sorgenti entro i limiti di enumerazione e retention. Notifiche perse oltre il limite restano un gap dichiarato. Una futura autorità preventiva va fissata separatamente dall'autorità di migrazione. Per revocarla fermare anche gli eventuali run già avviati prima del salvataggio, poi controllare last-good e checkpoint. L'attivazione, il provisioning e il primo ciclo reale restano soggetti a decisione owner.


## MERGES — confine prospettico e qualificazione (candidata)

Il fascicolo Gate 4A rimane immutato: baseline FC08 119 (118 unità
storiche non ricostruite individualmente e overlay pubblico PR #8),
frontier DES `591e08f668524250d8400e51616f17bfbba783d9`, quattro
sorgenti e identità stabili. Le altre undici PR integrate entro il
frontier rimangono in review storica. Non sono gruppi già rappresentati
né esclusioni definitive. La PR #6 non è un merge.

Per l'esercizio ordinario MERGES, una revisione esplicitamente approvata
dell'autorità di migrazione può contenere `merge_boundary`:
`schema: des-merges-boundary/1`, `frontier` (immutato),
`start` (anchor first-parent di inizio esercizio) e `historical`
(mappa ID PR -> digest del fatto GitHub minimizzato già osservato).
`bounds.MERGES.proof` deve essere il digest SHA-256 della codifica
canonica di tale oggetto; `covered` resta vuoto per questa corsia.
L'anchor start può includere una fase di transizione dopo il frontier
(p.es. la presente PR normativa), solo con inventario completo e
approvazione separata; tali PR restano review, non credito. Non cambiano
seed, frontier, parser autorizzato, cutover e gruppi represented.
Non retrodatare il grant per far rientrare una PR precedente.

Il runtime confronta la doppia enumerazione stabile delle PR main con
il grafo completo dal frontier al main corrente, verifica che start
appartenga al first-parent e che i merge successivi a start siano
coperti uno a uno da PR integrate su quel percorso. Base e secondo
genitore devono corrispondere agli oggetti esatti; parent mancanti,
fork di storia, merge senza PR associata, collisioni o mutazioni
dell'inventario fermano l'avanzamento. Una PR aperta prima del confine
può essere eleggibile se integrata dopo start nel perimetro del grant.
La data da sola non prova appartenenza. Nessun recupero automatico
delle PR storiche o di transizione.

La standing authority deve essere attiva, consentire merge sul solo
DES per questa corsia, e la route di evidenze deve essere abilitata.
La ricevuta AG03 originale, CI exact-head, due genitori, merge owner
e tutti i controlli AG04 restano obbligatori. Un grant senza chiavi
personali è consentito per merge/release, non per commit, pages o
collaboration. Nessun BASELINE_DELTA zero finché non è verificato
l'intero dominio prospettico: un fatto prospettico in review impedisce
nuove adozioni in quel ciclo, preservando il last-good. Review storica
separata dalla popolazione prospettica, ma mantenuta nel conteggio
review e nell'inventario. Crediti già adottati conservati; replay
identico NOOP. Una boundary già vincolata al checkpoint non viene
rimossa o sostituita implicitamente. Altri cinque contatori storici
invariati in questa fase. Nessuna modifica alle definizioni degli otto
aggregati o alla policy Attribution 1.0.

Questa modifica è candidata normativa, non un grant, una nuova
authority configurata, un GO shadow o LIVE. La prova finale deve
includere l'anchor di esercizio effettivo dopo il consolidamento
normativo, la ricognizione aggiornata e il consenso owner.


## AG03 — Actions event policy e ammissione dell'automazione

Dal 2 dicembre 2026 GitHub applica alle repository pubbliche interessate
il blocco predefinito di `pull_request_target` in assenza di una policy
Actions applicabile che lo consenta. Riferimenti ufficiali:
[enforcement del 2 dicembre](https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)
e [workflow execution policies](https://docs.github.com/en/actions/how-tos/administer/control-workflow-execution).
Nel DES #14, il run 48341990784 termina con startup_failure senza job,
mentre il dispatch owner 48342405586 e la CI 48341990810 hanno successo.
Anche il relay post-merge 48342893610 termina con startup_failure.
La corrispondenza è diagnostica, non prova dell'effettiva policy locale:
l'owner verifica Policy insights e le regole applicabili.

### AG03: ripristino circoscritto, non cambio di autorità

Se la restrizione è confermata, l'owner può autorizzare esplicitamente
`pull_request_target` e `workflow_dispatch` per il solo percorso
`.github/workflows/attribution-probe.yml`, con attore owner se supportato.
Non allargare la policy agli altri workflow o repository; preservare
gli eventi già necessari e verificare la copertura effettiva delle
protezioni prima di salvare. Niente permessi token aggiuntivi, segreti,
checkout o esecuzione del codice candidato. AG03 legge gli oggetti Git
della PR ma esegue il verificatore della base fidata. Un normale
`pull_request` non è un sostituto equivalente: la definizione del
workflow può provenire dalla candidata. Policy Attribution 1.0,
schema della receipt, digest, activation, trusted main e verifica AG04
restano immutati. Nessun fallback automatico a prove non fidate.

Qualificazione: prima del merge, su una PR interna Ready reale,
attendere un nuovo run automatico attempt 1 con esito SUCCESS,
attore owner, job probe e ricevuta AG03 con base/head, manifest e
cinque digest esatti; verificare anche la CI documentale. Un run
skipped, startup_failure o un rerun non è prova adottabile.
Il fallback manuale owner resta distinto e non dimostra l'automazione.
Preservare la prova originale prima della retention dei log.
Se la policy non è disponibile o non è possibile circoscriverla,
mantenere HOLD sull'automazione e valutare una diversa architettura
trusted-main con nuova qualificazione; non ridurre i controlli.

### Separazione dal relay e dal credito

La policy del probe non autorizza automaticamente il relay
`.github/workflows/recovery-notification.yml`. Tale percorso necessita
di review e qualificazione proprie, comprese le policy, la separazione
delle credenziali e il comportamento di notifiche multiple.
RECOVERY_SOURCE_ENABLED e LIVE rimangono disabilitati durante il primo
incremento MERGES in shadow; il dispatch owner di riconciliazione
DataBrag è separato dalla prova automatica AG03.

L'accettazione di una policy Actions non crea un credito. Il merge
successivo all'anchor di esercizio può essere adottato solo se il grant
MERGES è attivo al momento del merge e dell'acquisizione, il dominio
prospettico è completo e la prova AG04 è qualificata. Il primo
incremento atteso è 119 + 1 = 120, con le dodici review storiche
preservate; gli altri sette aggregati non cambiano per effetto
dell'adozione di questo merge. Replay, continuità, integrità e
assenza di pubblicazione sono verifiche separate. Non retrodatare
o rinnovare implicitamente un grant scaduto.
