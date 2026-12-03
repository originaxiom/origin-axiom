# Listening 37 — post hoc 1, committed before it ran (main, 2026-12-03)

**Why.** H67: the orbits' spectra are shared widely across leaves (7 classes crossing leaves at mod 27, 21 at mod 81).
The classes were formed by a hash of the rounded spectrum. They are not known to be isomorphic graphs.

**The question.** Within each class that crosses leaves, are the orbits isomorphic, and in what sense?
- **(i) As graphs:** W's support as a multigraph, unlabelled.
- **(ii) As actions of the moves:** a bijection carrying each of the six moves to the same move. This is the stronger
  sense: the orbits are then the same permutation set of the move group, on different leaves.

**The run** (`posthoc1.py`): each orbit in a crossing class is compared with the class's first orbit, by networkx's
VF2. For (ii) the edges are coloured by the move.

**Expectations:**
- **PH1:** every class that crosses leaves consists of orbits isomorphic in sense (i). A rounded-spectrum hash at 1e-8
  is not expected to join non-isomorphic graphs often.
- **PH2:** no prediction for sense (ii). If it holds, the leaves of a class carry the same action of the moves, and a map
  between those leaves is to be looked for. If it fails while (i) holds, the graphs agree but the moves are relabelled.

0 of 19.

**Amended before any output (2026-12-03).** The first version used networkx's VF2 for both senses. It ran 30 minutes
without printing a line, since VF2 can take exponentially long on large regular graphs, and was stopped. Before any
result, the method was changed:
- **Sense (ii):** checked directly. An orbit is a transitive action of the moves, so a move-preserving bijection is
  forced once the image of one base point is chosen. Every image is tried, and the forced map is checked on every point
  and move.
- **Sense (i):** decided first by (ii) where (ii) holds. Otherwise VF2, only on orbits of at most 200 points; larger pairs
  that fail (ii) are reported undecided for (i).

The expectations are unchanged.
