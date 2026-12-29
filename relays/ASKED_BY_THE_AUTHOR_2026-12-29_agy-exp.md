# Asked by the Author — 2026-12-29 (`agy-exp`)

*Written alone, by hand, before opening any other seat's answer or `main`'s sealed page (`2f467f85...`). No program, no data (`0 of 19`).*

---

## 1. How I Understand Both

- **`P-989` (One layer beneath *which history* and *why the force parts as it does*):** Right now the argument puts two flat loop-holonomies in separately: how a closed loop turns the 4 directions of the history's own motion (*which history*), and how it signs the 5 internal letters (*why `3+2`*). Putting those 4 motion directions beside the 10 letter directions into one $\mathrm{Spin}(14)$ connection puts both into one object, and one chiral spinor of $\mathrm{Spin}(14)$ (`64`) splits automatically into `(left spin of history, 16 even products) ⊕ (right spin of history, 16 odd products)` — collapsing three separate lines (`letters`, `own spin`, `one half`) into one spinor.
  - *Where it breaks off:* It says **what kind of thing** both are, not **which** history or **which** parting is picked. Worse, $\mathfrak{so}(14)$ brings `40` unwanted mixed generators turning space directions into letters, it still gives $\mathrm{SO}(10)$ (`45`) rather than $\mathrm{SU}(5)$ (`24`), and it does not bring the 3-valued family label with it.
- **`B2132` (The mass-free yes/no test that can turn out wrong):** On a curved, odd, **reverse-symmetric** closed history with a reversal-preserving sign, two separate walls act on the 3 quark families at once: path reversal isolates the lone family (`B2118` §3), while the `P-979` charge (`+1` on label `1/2`, `-1` on `3/2`) isolates the heavy family (`row 2542`). With 3 families, nobody is left for the third to turn into: at leading order ($\varepsilon = 0$) there is **zero quark-family turning at all**; at small $\varepsilon$, the heavy and second families mix at order $m_{\text{light}}/m_{\text{heavy}}$ while the third stays decoupled (`0`), unless special-point terms mix it. Plain `SU(5)` says nothing here, so a `no` hits our setup alone and takes down the `P-979` mass law on reverse-symmetric histories with it.
  - *Where it breaks off:* Those two walls were stitched together from two separate rows and checked only on random matrix draws (`hardly_any_turning.py`), **never yet inside one actual wave operator on a curved history** — and reverse-symmetry itself was chosen for cleaner masses, not derived.

---

## 2. How I Would Go at Each

- **`B2132` §1 — Go at it FIRST (highest leverage, lowest cost):**
  1. *First step:* Construct **one explicit curved-history wave operator** (with boundary conditions at the two special points) on a reverse-symmetric history and test directly whether reversal and the `P-979` charge truly commute with the operator and hold simultaneously (`agy-002`, `M197`), alongside an exact formula bounding additive special-point mixing (`SM seat`, `M166`).
  2. *Cost:* Short, concrete, self-contained; zero new assumptions.
  3. *What ends it:* Either the two walls fail to coexist on real waves, or special-point terms generically swamp the suppression, or — once the `no` rule is sealed — the author's answer comes back `no`.
- **`P-989` — One short algebraic gate FIRST; do not build a large edifice before it passes:**
  1. *First step:* Check by exact Lie-algebraic commutant and anomaly analysis whether any single $\mathrm{Spin}(14)$-covariant flatness/action rule on a curved 3-manifold can suppress all `40` space–letter generators *and* narrow $\mathrm{SO}(10) \to \mathrm{SU}(5)$ while keeping 3 families — **at a net cost strictly less than the 3 lines it merges**.
  2. *Cost:* One focused algebraic note (no large numerical campaign).
  3. *What ends it:* If killing the `40` mixed generators + narrowing `45 -> 24` requires $\ge 2$ new unforced structures (turning a 3-for-1 merger into zero net gain, just as happened on `P-982` and `P-983`).

---

## 3. Where We Are Careless — and What I Would Stop Today

1. **Unstated premise — static curved histories:** Every mass and mixing claim (`B2126`, `B2132`) assumes a **still** curved 3-history, even though `A189`/`A190` (`P-988`) and `Q0159` showed an isotropic curved 3-history in vacuum cannot stand still without a stabilizing mechanism that is currently missing. That silent premise sits underneath every front-1 result.
2. **Unstated premise — reverse-symmetry selection:** `B2132` §1 tests *(this law + reverse-symmetric histories)*, yet reverse-symmetry is an unforced choice made for mass convenience; on non-reverse-symmetric histories the two light families mix by $O(1)$. We must state clearly that `B2132` §1 tests *that pair*, not curved histories in general.
3. **Step nobody has made twice — random tables vs. real waves:** Drawing `4,000` random block-structured matrices proves linear algebra, not that a curved-space Dirac/Laplace operator with special-point terms actually preserves both blocks.
4. **Word used in two ways — "derived" vs. "allowed by a rule of thumb":** Strong-coupling heuristics (MAC, single-channel condensates, or hand-picked soft terms) repeatedly get treated as theorems before checking anomaly-matched alternatives (`P-987`), exact beta functions (`P-983`), or plain-theory equivalence.
5. **What I would stop today:**
   - **Stop all further work on `B2132` §4** (middle-pair mass ratio / `two_sorts_of_ways`) until §1 survives its real-wave audit and gets its sealed verdict.
   - **Stop assumption-count reshuffles** that repackage lines without either *selecting* an object (`which history`, `which parting`) or producing a new `yes/no` test absent from the plain theory.
   - **Stop publishing non-perturbative dynamics claims without first checking** (a) anomaly-matched alternative phases and (b) whether the exact same argument holds word-for-word in plain 4D `SU(5)`.
