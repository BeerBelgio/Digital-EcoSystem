# Semantic Flow

A navigable view of the DES knowledge graph: the consultative frontend for this
repository. The public site is served by GitHub Pages at the repository root
from the `semantic-flow-pages` workflow.

## How it works

- `index.html` is a runtime shell: it reads `graph.json`, `source-lock.json`
  and the document text from the same origin. It needs Pages or a local server,
  not `file://`.
- On every push to `main`, the workflow regenerates the graph from the current
  revision (`scripts/semantic-flow/prepare.py`), derives the source lock
  (`make-lock.py`) and publishes the Pages artifact.
- The graph is a snapshot of the revision that generated it. The header shows
  that commit; nothing is live data.

## What it shows

- Projects, Architecture and Control Room as progressive levels.
- Project status, next steps, changelogs, roadmaps, research, foundation and
  system documents.
- A "In chiaro" synthesis for each document: an **interpretation**, not the
  source, always followed by the link to the original document.
- A drag-and-lock layout, with separate standard positions for landscape and
  portrait views.

## Plain-language block

The synthesis lives inside the document it describes, so it is revised in the
same change as the text. Convention:

```md
<!-- plain:begin -->
> **In plain words** (English, non-normative) · revised YYYY-MM-DD
>
> summary paragraphs
<!-- plain:end -->
```

Rules: at most one block per document, placed after the title; English;
explicitly non-normative; never a substitute for the source. The validator
checks the markers and the header line; the frontend extracts the block from
the document itself.

## License perimeter

See [LICENSE-NOTICE.md](LICENSE-NOTICE.md). In short: the Semantic Flow software
is intended for PolyForm Noncommercial 1.0.0 (owner decision, 2 December 2026);
original DES documentation is CC BY-NC-SA 4.0; brand assets stay reserved;
third-party components keep their own licenses (the OFL font notices and
provenance are included in the page under Options → Information and licenses).
The owner confirmed this license register on 22 December 2026. The package
remains experimental; the merge is the owner's decision.
