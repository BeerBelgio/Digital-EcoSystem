# Semantic Flow

A self-contained, navigable view of the DES knowledge graph: the consultative
frontend for this repository. Open `index.html` in a browser; no server, build
step or network connection is required.

## Status

Experimental candidate, not FINAL. It embeds a **pinned snapshot** of the DES
graph (commit `298cdd10cde9a5485b43029c7e764b09e0eff56a`), not live data: what
you see may be older than `main`. The source of every document remains the
repository, and each card links to it.

## What it shows

- Projects, Architecture and Control Room as progressive levels.
- Project status, next steps, changelogs, roadmaps, research, foundation and
  system documents.
- A short "In chiaro" synthesis for each document: an **interpretation**, not
  the source, always followed by the link to the original document.
- A drag-and-lock layout for desktop views.

## License perimeter

See [LICENSE-NOTICE.md](LICENSE-NOTICE.md). In short: the Semantic Flow software
is intended for PolyForm Noncommercial 1.0.0 (owner decision, 2 December 2026);
original DES documentation is CC BY-NC-SA 4.0; brand assets stay reserved;
third-party components keep their own licenses (the OFL font notices and
provenance are included in the page under Options → Information and licenses).
The owner confirmed this license register on 22 December 2026. The package
remains experimental; the merge is the owner's decision.

## Refreshing the snapshot

The standalone is rebuilt from the pinned DES snapshot with the Semantic Flow
kit (source-lock, canonical index, embedded assets). The refresh is a
controlled step: it requires the exact public pin and must not update `main`
implicitly.
