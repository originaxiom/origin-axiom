# The full read of 2026-12-22: coverage lists

What was read for `docs/THE_PATH.md`, one line per item, so the next reader can see what was covered and need not read it again.

- `arcs.tsv`: all 1,725 arcs that hold a verdict file. Fields: folder; the choices or rows it bears on; kind; what it gives; what
  carries it; live (0 nothing further, 1 used or superseded, 2 a positive the text does not show being used or closed: 74 of them).
- `open.tsv`: the 313 open register rows and 55 open leads. Fields: id; bears on; what; what decides it; worth (0, 1, 2).

**What these lists are not.** They are readers' notes, made from claim and hypothesis lines, not from the arcs' bodies, and they
carry no verdict. Coverage was checked by a script (every arc once); fourteen rows were checked against their source. A cell is
a pointer: read the arc before relying on it. The codes are the scoreboard's (`docs/TOTAL_INPUTS_SCOREBOARD.md`).
