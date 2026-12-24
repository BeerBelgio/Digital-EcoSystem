---
project: "Bridge"
phase: "CANDIDATE"
work_state: "PAUSED"
next_owner: "MATTE / ECHO"
priority: "HIGH"
effort: "UNVERIFIED"
observed_at: "2026-12-23"
build_ref: "1.3 Testing · History accettata su M5, candidata corrente non fissata"
next_action: "BRIDGE-003 — Diritti e decisione di distribuzione"
---

## Sviluppi 22-23/12/2026

Registrazione degli sviluppi; la candidata corrente non è fissata perché cambia rapidamente.

- Host adapter: harness PASS (6 check); nativo M5 parziale (INDEX PROJECT RESOURCES risolto). Osservatore del trasporto e fallback standalone non testati esplicitamente.
- Allineamento INDEX: multipass 1-3 pass, FX seriali, BG opzionale; parity harness PASS (37 probe stateless, history A/B, serial, BG).
- Dual FX: motore, banco A+B e UI in harness; UI nativa provata dall'owner su M5. Parity nativa di pixel: NOT_RUN.
- BG: UI nel device verificata nativamente dall'owner (layout 5 colonne). Equivalenza pixel: harness.
- BRIDGE-011 OWNER ACCEPTED il 22/12 nel perimetro qualificato (riferimento M5). Questa nota non qualifica i residui.
- Residui dichiarati: HELP H4; Intel PENDING; UPDATE/UPDATE ALL e rete offline; wet host (non presente); parity nativa multipass/serial/Dual FX; rerun nativo M5 come evidenza formale; pausa prolungata/limite texture.

# Bridge — Stato

<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised 2026-12-24
>
> The owner accepted BRIDGE-011 in the tested M5 scope on 22 December. Intel and native pixel comparisons remain unverified. BRIDGE-003 is paused pending the rights review. No release or distribution is authorized.
<!-- plain:end -->

## Storico all’11 dicembre 2026

**BRIDGE-010, 11 dicembre: DONE / ECHO TECHNICAL ACCEPTED / OWNER ACCEPTED, M5 Testing, qualified scope.** Nuova baseline di sviluppo 1.3 Testing · Stateless Controls & Color (M5); smoke creativo Matte 5/5 PASS riferito, incluso mapping manuale LFO. Mirror v1.0 (46 file) resta il rollback immediato. Preservare Project Resources del 10 dicembre e il suo perimetro di portabilità, B1, C/A/B, 006 e 1.3 sigillata. La build resta CANDIDATE.

Bridge conserva nel progetto Ableton le revisioni dei tool confermati con LOAD. Più Set nello stesso progetto condividono la stessa revisione. Save As in un altro progetto crea una copia indipendente. DOWNLOAD, UPDATE e UPDATE ALL alimentano la libreria generale. Il musicista sceglie quando attivare la revisione con LOAD, attraverso il preflight B1. Se il candidato è in attesa o viene rifiutato, il modulo attivo, i valori Live e il recall restano disponibili.

La prova di portabilità riguarda Cellular Field su L2, tra due installazioni isolate sullo stesso M5. Dopo il ricollegamento manuale del device in File Manager, Live ha richiamato a freddo l’HTML esatto dall’archivio del progetto. Sul Set di prova sono stati verificati parametri, Macro, automazioni, configurazione MIDI e riferimenti di modulazione. Per il trasferimento attendere la conferma ARCHIVED e verificare la presenza delle risorse. Gli altri layer, le combinazioni di versioni e Intel richiedono prove proprie.

BRIDGE-009 Mirror v1.0 resta il primo pilot single-pass stateless accettato. Primo salvataggio Set senza nome PROVISIONAL→ARCHIVED (Linking Nodes), dedup due istanze e cold recall da archivio copiato senza sorgente/pin locali, RENDER chiuso, Amount, MIDI CC1, sostituzione, CLEAR, rifiuto shader invalido e isolamento RENDER qualificati nel perimetro originario; timeout background INCONCLUSIVE e retry foreground PASS.

BRIDGE-010 ammette quattro digest FX API v2 (Mirror, Channel Split, Grain e Duotone v1.0), respinge gli altri 34. Adapter condiviso single-pass stateless; controlli discreti, colore, mapping e recall qualificati nel perimetro M5 Testing. AMXD byte-identico, 89 voci registro preservate; parity Chromium 28/28 riferita da Codex, smoke owner separato. LOAD con RENDER in primo piano resta limitazione Testing. Intel PENDING; UPDATE/UPDATE ALL nativi verso byte diversi, rete di sistema disattivata e nuova prova a due istanze NOT_RUN. Caption OPACITY cosmetica differibile; rischio statico statelessFailure condiviso a parità di risoluzione, nessuna regressione nativa dimostrata. Wet, history, multipass, serial FX, Dual FX e BG non ancora qualificati. Allora previsto per BRIDGE-011: Feedback v1.0 poi Melt v1.0 soltanto dopo A PASS, history per istanza; mandato pronto. Vedere [evidenze e limiti](CHANGELOG.md).

[INDEX 0.25.0 FINAL](../index-html/STATUS.md) include Background e due FX seriali nello stesso layer, accettati in INDEX soltanto. Censimento dei 38 manifest completato; allocazione dinamica condivisa dei controlli approvata come direzione Bridge, anziché due banche rigide da sei. A quella data il doppio FX host era ancora da progettare e qualificare; la direzione INDEX non costituisce implementazione Bridge. I diritti di redistribuzione restano aperti in BRIDGE-003.

[HELP pubblica Bridge](https://beerbelgio.github.io/b4-m4l/bridge/#help) aggiornata con B4~M4L #9, Pages SUCCESS e H4 documentale OWNER ACCEPTED (QA visuale 7/7 riferita dall'owner). Non è un nuovo gate nativo H1–H3 né una qualifica Intel, Mirror o distribuzione. Vedi [B4~M4L](../b4-m4l/STATUS.md).

[Prossimi passi](NEXT-STEPS.md) · [Changelog ed evidenze](CHANGELOG.md) · [Roadmap](ROADMAP.md)

**Ultima FINAL/baseline:** Nessuna release pubblica FINAL di Bridge.
