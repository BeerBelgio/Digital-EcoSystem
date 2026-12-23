# Web Foundation

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-23
>
> Independent sites with semantic structure, consistent language/canonical/hreflang, navigation and accessibility. HUB coordinates the sitemap and links to the projects without duplicating the catalogs of the others. Footer, privacy, contacts and rights must describe actual services; no unnecessary tracking or banners; approved copy and social artwork.
>
> Quality checklist: desktop/mobile portrait and landscape, touch and pointer, keyboard, contrast, focus, reduced motion, layout shift, cache, images, licensed local fonts, fallback and performance. Distinguish laboratory Lighthouse, PageSpeed and field Core Web Vitals: the presence of a sitemap does not prove indexing. No automatic design change for a score.
>
> Isolated preview, test on the exact build, links and regressions before FINAL; do not remove historical fonts or assets without proof of uselessness.
>
> Inventory to preserve: HUB/sonoDGTL with M PLUS Rounded 1c; INDEX and B4~M4L with M PLUS Rounded 1c + Barlow Condensed (historical TTFs kept). HUB coordinates the central sitemap; canonical/hreflang verified only on historical samples. The approved exceptions of each site prevail over the common default.
<!-- plain:end -->

Siti indipendenti con struttura semantica, lingua/canonical/hreflang coerenti, navigazione e accessibilità. HUB coordina sitemap e link ai progetti senza duplicare i rispettivi cataloghi. Footer, privacy, contatti e diritti devono descrivere servizi effettivi. Niente tracking o banner non necessari. Open Graph e anteprime social: copy e artwork approvati, URL assoluti pubblici; verificare piattaforme pertinenti.

Qualità: desktop/mobile portrait/landscape, touch e pointer, tastiera, contrasto, focus, reduced motion, layout shift, cache, immagini, font locali licenziati, fallback e performance. Distinguere Lighthouse di laboratorio, PageSpeed e Core Web Vitals di campo; presenza di sitemap non prova indicizzazione. Nessuna modifica automatica del design per un punteggio. Preview isolata, test su build esatta, link e regressioni prima di FINAL. Non rimuovere font o asset storici senza prova di inutilità. Font e licenze per artefatto in Brand e nelle fonti dei siti.

INDEX, HUB e B4~M4L hanno baseline pubbliche; verifiche future devono essere riferite a ciascun sito, non a una certificazione globale. CF-001 resta aperto. Non riaprire SEO o conversioni font già concluse senza nuova evidenza.

## Inventario tecnico corrente da preservare

HUB/sonoDGTL: M PLUS Rounded 1c WOFF2. INDEX e B4~M4L: M PLUS Rounded 1c + Barlow Condensed WOFF2, TTF Barlow storici conservati. Licenze OFL presenti nei rispettivi alberi; non prova di caricamento effettivo o clearance di ogni asset. HUB sitemap centrale richiama quelle dei singoli siti; robots.txt pubblicizza indice; canonical/hreflang nei campioni verificati, non audit completo. Non ripetere conversioni. Open Graph: HUB e INDEX con immagini proprie; B4 aveva copy OG e immagine specifica da approvare nel checkpoint storico. Verificare anteprime reali senza modificare FINAL già accettate.

**Gate:** regressioni su URL/build esatti; privacy reale, licenze e attribuzione per artefatto; test desktop e mobile, tastiera, focus, contrasto, reduced motion; Search Console e dati CWV non sostituiti dai risultati statici.

## Requisiti WEB da non perdere nel consolidamento

Title e meta description specifici, robots/indexability, eventuali structured data verificabili. Hreflang solo dove applicabile; nessun segnale di indicizzazione incoerente. Controllare `og:title`, `og:description`, `og:image`, `og:url` e Card metadata se presenti. Se mancano copy o artwork approvati chiedere all'owner; non inventare asset. Verificare anteprime LinkedIn, WhatsApp e altre piattaforme pertinenti. Search Console soltanto con accesso e mandato autorizzati; assenza di dati = UNKNOWN. PageSpeed/Lighthouse: registrare URL/build, data, ambiente e copertura; nessuna automazione senza mandato. Verificare WOFF2, subset, pesi, preload e fallback. Privacy/consenso in base ai servizi reali, non boilerplate; controllare redirect, cache/versioni e riferimenti README/CHANGELOG. La presenza dei file e le verifiche storiche non costituiscono nuove prove di caricamento, indicizzazione o performance.

## Baseline di navigazione e metadati recuperata
HUB coordina l'indice sitemap centrale, la sitemap HUB e le sitemap dei prodotti; robots pubblicizza l'indice. I prodotti mantengono le proprie sitemap. Nei campioni storici HUB EN/IT e sonoDGTL EN: canonical e hreflang EN/IT/x-default; INDEX e B4 home: canonical. HUB e INDEX disponevano di immagini Open Graph dedicate; B4 home aveva metadati testuali ma non og:image nel campione 13/11. Non riaprire la FINAL del sito per questa sola osservazione. Verificare anteprime LinkedIn/WhatsApp e metadati sulle URL effettive dopo interventi pertinenti, senza confondere la presenza di file con indicizzazione, caricamento o QA live.

## Confini della standardizzazione
Le eccezioni approvate di ciascun sito prevalgono sul default comune; non imporre margini, componenti o font identici. PR web preferita soltanto se esiste una preview isolata e testabile, senza pubblicare main dal branch di prova. Registrare difetti, ambiente e approvazioni prima di FINAL. Non introdurre automazione PageSpeed o modificare animazioni/motori creativi per inseguire un punteggio. Il prossimo audit prestazionale è separato, non attivato da questa Foundation.
