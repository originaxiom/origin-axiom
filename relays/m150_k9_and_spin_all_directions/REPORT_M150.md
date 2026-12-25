# REPORT_M150 — Strict Audit of `K9` (`E08` Out) & Blind Count of Spin in All $(D+3)$ Directions (`P-920`, `P-923`, `P-924`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M150` (Part 1: `K9` `RELAY_K9.md` + `K9/hostile/HOSTILE_READING.md` on `origin/cld/intelligent-fermat-4en5k8`; Part 2: **strictly blind**, `main`'s seal `1da287bb...` and `agy-exp`'s branch unread).
- **Pre-registration:** [`EXPECT_M150.md`](./EXPECT_M150.md) committed **strictly unread** at `30271398a` (SHA-256 `873e135de3e066b7b8cc10b3f66838024633e53e39dc6474a81a8de94e470369`) prior to fetching `cld/intelligent-fermat-4en5k8` or running verification.
- **Standalone verification:** [`m150_audit.py`](./m150_audit.py) / [`m150_audit_run.txt`](./m150_audit_run.txt) (exit code `0`, all identities verified directly from explicit matrices to `< 1e-12`).
- **Data discipline:** Strictly **`0 of 19`** (zero empirical data).

---

## Executive Verdict

- **Part 1 (`E08` out: `15 + 1` vs. `16 + 1`): BOTH sides are right about their own phrasing — and on the cleanest wording without the places, `main` is right at `15` choices and `1` whole number (`three`).**
  - `K9`'s hostile reader is **right about `K9`'s own proposed `E13`** (*"matter's things are the places of a count of so many, and the half-turn does $j \to -j$"*): that literally sneaks `E08`'s cyclic $\mathbb{Z}/5\mathbb{Z}$ places back into `E13`, leaving the count at **`16 + 1`**.
  - **`main` is right at `15 + 1` once the places are dropped cleanly** — provided `E12` is stated of the whole theory (*history and forces are read up to a non-trivial half-turn*, matching `P08` in `M149`/`B2082`) and `E13` is purely the binary choice (*the half-turn turns two of the five*, i.e., `3 + 2` over `1 + 4`, matching `P09`, `0` whole numbers since `3 + 2` and `1 + 4` are the only two non-trivial $\det=+1$ $\mathbb{Z}_2$ classes in $SU(5)$). This matches `M149`/`B2082` (`10 + 1` plain + `5` remaining history-only lines `E01`–`E04`, `E16` = `15 + 1`).
  - *Unwelcome note:* dropping `E08` only buys that `-1` by **severing the five from the history completely** (all `5` remaining history-only lines `E01`–`E04`, `E16` still pay for `0` lines of Plain $SU(N)$, and the choice of which history is now wide open out of infinitely many).
- **Part 2 (Blind — spin in all $(D+3)$ directions alike vs. `E04 + E05 + E06` = `3` lines):**
  - **A bare $(D+3)$D spinor $S_{D+3}$ CANNOT stand alone** — killed by **both** `B2076` §3 ($\operatorname{spin}(\ell) = -1 \implies$ net hand `0`) **and** `B2076` §4 ($h_{\text{spin}}^2 = -1$ on $N/\langle h \rangle$, which $SU(5)$ cannot cancel since $\det(-I_5) = -1$ and $SU(5)$ acts trivially on $\Lambda^0 = \nu^c$). Nor can a second $(D+3)$D spinor $S_{D+3}^*$ fix it ($S_{D+3} \otimes S_{D+3}^*$ is a 4D **boson**, `[M150-5]`).
  - **Therefore, a second doublet living on the 3D history ALONE is mandatory** (breaking "all directions alike" right back into $D + 3$!). The two working completions cost:
    1. **Route 2A ($S_{D+3} \otimes S_3^*$, pairing with the history's own 3D spinor bundle $S_3^*$ — literally `B2071`'s $\mathcal{H}_+$ in spinor form):** **`2` lines** by Frame E's exact `E06`-bundling rule (`-1` vs. `E04 + E05 + E06 = 3`, because one irreducible $(D+3)$D spinor $S_{D+3}$ automatically locks $D$-dim chirality to $T$ via $U_T = \Gamma_D \Gamma_{D+1} \Gamma_{D+2} = i \gamma_{D+1} \otimes I_2$, **absorbing `E05`!**) — or **`3` lines** if one refuses to bundle "further dimensions" with "spin in all directions" or charges separately for breaking $(D+3)$D Lorentz invariance back to $D + 3$.
    2. **Route 2B ($S_{D+3} \otimes V_{\text{flat}}$, pairing with `B2064`'s flat undisturbed state):** **`4` lines** (`+1` **worse** than `E04 + E05 + E06 = 3`!), because $V_{\text{flat}}$ fails on half-turns of the cube (`index = 0`, `[M150-4]`) and forces back both the flat-move lift and the least-axis/cube condition.

---

## Part 1: Dropping `E08` — `15 + 1` (`main`) vs. `16 + 1` (`K9` Hostile Reader)

### 1. Why `K9`'s hostile reader got `16 + 1` (and why they were right about `K9`'s draft!)
In `RELAY_K9.md` §3, `K9` proposed:
- `E08`: out
- `E13`: *"matter's things are the places of a count of so many, and the half-turn does to them what it does to a count, $j \to -j$"*
- `E15`: *"matter's index is a number of things with which what stands leaves exactly one number of further dimensions"*

`K9`'s hostile reader (`HOSTILE_READING.md` Finding 5) rightly caught that `K9`'s rewritten `E13` **puts `E08`'s cyclic-places structure ($\mathbb{Z}/5\mathbb{Z}$) back in as a hidden clause** inside `E13`! If you insist on deriving `3 + 2` from *"matter's things are the places of a cyclic count $\mathbb{Z}/5$, and $h$ acts by $j \mapsto -j$"*, then *"matter's things are the places of a count"* IS an extra choice (`+1`), returning `K9`'s own proposal to **`16` choices and `1` whole number**.

### 2. Why `main`'s clean rewrite IS `15 + 1` (consistent with `M149` / `B2082`)
`main` does **NOT** keep *"the places of a count"*! Instead, `main` drops `E08` AND drops the places completely, rewriting `E13` outright as *"the half-turn turns two of the five"*.

Let's check every line affected against the exact rules of `M149` (`B2082`):
1. **`E08` out (`-1`):** `E15` (*matter's index is a number with which what stands leaves exactly one number of further dimensions*) selects $N = 5, D = 4$ uniquely across all integers $N \ge 1$ (`M149` / `B2082`) with zero help from `E08`.
2. **`E09` (`1` choice, unchanged):** Without `E08`, `E09` reads *"a special unitary group $SU(N)$ is gauged"* — literally our `P03` (`1` choice by Frame E's own granularity; if one splits "$SU(N)$ family" from "gauged", both Plain $SU(N)$ and Frame E move up by `+1` together, leaving the exact `-1` delta unchanged).
3. **`E12` + `E13` (`2` choices, `0` whole numbers — provided `E12` is worded cleanly!):**
   - Verified in `[M150-1]`: inside $SU(5)$ ($\det = +1$), there are **three** $\mathbb{Z}_2$ conjugacy classes: trivial `5 + 0` ($I_5$), `3 + 2`, and `1 + 4`, i.e., **exactly two non-trivial classes** (`3 + 2` and `1 + 4`).
   - **Important wording condition:** On the old board, `E12` (*a history is read up to the half-turn*) was purely geometric ($N \to N/\langle h \rangle$), and `E13` used `E08` to make $h$ act non-trivially on $SU(5)$ AND pick `3 + 2`. Without `E08`, if `E12` stayed purely geometric and `E13` had to choose `3 + 2` out of all three `{5+0, 3+2, 1+4}` (both turning on a non-trivial action on $SU(5)$ AND picking `3 + 2` over `1 + 4`), that would hide `2` decisions inside `E13`.
   - **Clean fix (`15 + 1` airtight):** State **`E12`** of the whole theory — *"the history and its group are read up to a non-trivial half-turn"* (= `P08`, ruling out `5 + 0`: **`1` choice**) — and **`E13`** as the pure binary choice *"the half-turn turns two of the five (`3 + 2` rather than `1 + 4`)"* (= `P09`, **`1` choice, `0` whole numbers**).
   - **Consistency check with `M149` (`B2082`):** In `M149`, Frame E (`16 + 1`) had `10` twin lines + `6` history-only lines (`E01`, `E02`, `E03`, `E04`, `E08`, `E16`). Removing the idle line `E08` leaves `10` twin lines + `5` history-only lines (`E01`–`E04`, `E16`) = **`15` choices and `1` whole number (`three`)**.

### 3. What is unwelcome about `15 + 1`
- As `RELAY_K9.md` §4 honestly notes, removing `E08` **severs the five from the history**: the board drops from `16 + 1` to `15 + 1` ONLY by making `E09`, `E12`, `E13`, `E15` identical to Plain $SU(N)$ (`P03`, `P08`, `P09`, `P07`). The remaining `5` history-only lines (`E01`–`E04`, `E16`) still pay for `0` lines of Plain $SU(N)$ (`10 + 1`), and nothing on the board now restricts which of the infinitely many closed odd histories is taken. *(Also check `K9` §2's claim that `E16` stays: confirmed — flat phases on the two records survive `B2075` on every history of trace $\ge 2$, so `E16` stays.)*

---

## Part 2 (Blind): Matter Has Spin in All $(D+3)$ Directions Alike (vs. `E04`, `E05`, `E06`)

### 1. Why a bare $(D+3)$-dimensional spinor $S_{D+3}$ CANNOT stand alone (`[M150-2]`, `[M150-5]`)
Suppose matter is a single irreducible spinor $S_{D+3}$ of $\mathrm{Cl}(1, D+2)$ ($\dim_{\mathbb{C}} S_{D+3} = 2^{(D+2)/2}$: `4` in 5D, `8` in 7D, `16` in 9D, `32` in 11D).
- **What DOES work nicely on $S_{D+3}$ (`[M150-2]`):** Writing $\Gamma_\mu = \gamma_\mu \otimes I_2$ ($\mu = 0, \dots, D-1$) and $\Gamma_{D+a} = \gamma_{D+1} \otimes \sigma_a$ ($a = 1, 2, 3$), the canonical $\mathrm{Pin}(1, D+2)$ lift of 3D inversion $T: (x^\mu, y^a) \mapsto (x^\mu, -y^a)$ is:
  $$U_T = \Gamma_D \Gamma_{D+1} \Gamma_{D+2} = i\,\gamma_{D+1} \otimes I_2, \qquad U_T^2 = -I.$$
  Verified to `< 1e-12` for all $D \in \{2, 4, 6, 8\}$: the $(D+3)$D Dirac action $\int \bar\psi D_{D+3} \psi$ (with $\beta = i \Gamma_0$) is **strictly $T$-invariant** ($U_T^\dagger \beta \Gamma_\mu U_T = +\beta \Gamma_\mu$, $U_T^\dagger \beta \Gamma_{D+a} U_T = -\beta \Gamma_{D+a}$ cancelling $\nabla_a \mapsto -\nabla_a$), and a $(D+3)$D bulk mass term $\bar\psi \psi$ is **killed** ($U_T^\dagger \beta U_T = -\beta$). Thus $S_{D+3}$ automatically ties $D$-dimensional chirality $\gamma_{D+1}$ to $T$.
- **Why $S_{D+3}$ STILL FAILS ALONE — Two fatal obstructions (`[M150-2]`):**
  1. **Obstruction A — Zero net chirality on every closed odd history (`B2076` §3):** On the closed odd history $N/\langle T \rangle$, the spin lift around the commutator $\ell = [a, b]$ is $\operatorname{spin}(\ell) = -I_2$ (verified explicitly on `Pbca`: $\hat{a} = i\sigma_1,\; \hat{b} = i\sigma_2 \implies [\hat{a}, \hat{b}] = -I_2$, zero common eigenvectors, zero constant modes!). Thus $T$ and $T\ell$ act with opposite signs at the two special points, and their orbifold index contributions cancel identically for **any** axis $n \ge 1$ and **any** abelian phase $\chi$ ($\chi([a,b]) = +1$):
     $$L(T) + L(T\ell) = +\frac{1}{4} - \frac{1}{4} = \mathbf{0}.$$
  2. **Obstruction B — Incompatible with `E12`–`E13`'s half-turn strands (`B2076` §4):** Around each codimension-2 half-turn strand of $N/\langle h \rangle$, $h_{\text{spin}} = i\sigma_3$ has **$h_{\text{spin}}^2 = -I_2$**, so $S_{D+3}$ is double-valued and cannot live on $N/\langle h \rangle$. Nor can $SU(5)$ cancel this: $\det(-I_5) = (-1)^5 = -1 \neq +1 = \det(M)^2$ (no $M \in SU(5)$ satisfies $M^2 = -I_5$), and $SU(5)$ acts trivially as $+1$ on $\Lambda^0 = \nu^c$!
- **Why a second $(D+3)$D spinor $S_{D+3}^*$ CANNOT fix it (`[M150-5]`):** Tensoring $S_{D+3} \otimes S_{D+3}^* \cong \Omega^*(M_{D+3})$ cancels $\ell = -1$ and $h^2 = -1$, **but** a $D$-dimensional $2\pi$-rotation acts as $(-1)(-1) = +I_{64}$ — producing **$D$-dimensional BOSONS**, not spin-$\frac{1}{2}$ fermions!

### 2. What HAS to be said, line by line, for the same matter to stand

To keep $D$-dimensional spin while cancelling BOTH $\operatorname{spin}(\ell) = -1$ and $h_{\text{spin}}^2 = -1$, matter **MUST** be tensored with a **rank-2 non-abelian doublet living on the 3D history ONLY** (which immediately breaks "all directions alike" back into $D + 3$!). There are two ways to supply it:

#### Route 2A (Cheapest): $S_{D+3} \otimes S_3^*$ (pairing with the history's own 3D spinor bundle $S_3^*$, Levi-Civita connection)
Verified in `[M150-3]` (explicit `16 x 16` matrices for $D = 4$, holding for all even $D = 2, 4, 6, 8$):
- $\ell_{\text{tot}} = (-I_2)\otimes(-I_2) = +I_{16}$, $h_{\text{tot}}^2 = (-I_2)\otimes(-I_2) = +I_{16}$ (single-valued on $N/\langle h \rangle$!).
- With $T_{\text{dual}} = -i I_2$ on $S_3^*$ (forced by $T_{\text{tot}}^2 = +I_{16}$ on $N/\langle T \rangle$; overall sign $\pm 1$ only swaps left $\leftrightarrow$ right), we obtain **$T_{\text{tot}} = U_T \otimes T_{\text{dual}} = +\gamma_{D+1} \otimes I_4$** identically (`< 1e-12`).
- On `Pbca`, exact projection gives **`1` 4D left-Weyl fermion (`2` complex comps) and `0` right-Weyl**; on every closed odd history and every axis, $L(T) + L(T\ell) = +\frac{1}{2} + \frac{1}{2} = \mathbf{+1}$.
- **Exact isomorphism:** $S_{D+3} \otimes S_3^* \cong (S_{D,L} \otimes \Omega^{\text{even}}(N)) \oplus (S_{D,R} \otimes \Omega^{\text{odd}}(N))$ (`dim 16` in 7D) is **literally `B2071`'s chiral subspace $\mathcal{H}_+$** (`E04 + E05 + E06`), with `E05` built automatically into the irreducible $(D+3)$D spinor $S_{D+3}$!

**Line-by-line count of Route 2A (replacing `E04`, `E05`, `E06` = `3` lines):**
1. **Line S1 (`1` choice):** *There are further dimensions, with lengths and a time, and matter is a spinor in all $(D+3)$ directions alike ($S_{D+3}$).* *(Matches Frame E's exact `E06`-bundling rule: `E06` already bundled "further dimensions with lengths and a time" + "in which matter has a spin" into `1` line, and `E04`'s $d + d^*$ already used a 3D metric implicitly.)*
2. **Line S2 (`1` choice):** *Matter also carries the 3D spinor bundle $S_3^*$ of the history's three directions* (required to cancel $\operatorname{spin}(\ell) = -1$ and $h_{\text{spin}}^2 = -1$).
- **No third line (`E05` is genuinely absorbed!):** Unlike `E04 + E06` ($S_4^{\text{Dirac}} \otimes \Omega^*$, `32` components, vector-like until `E05` cuts it in half), $S_{D+3} \otimes S_3^*$ starts at `16` components and derives the chirality-parity lock $T_{\text{tot}} = +\gamma_{D+1} \otimes I_4$ directly from the $(D+3)$D Clifford algebra!
- **Strict count for Route 2A:** **`2` lines** (saving **`1` line** vs. `E04 + E05 + E06 = 3`) — **or `3` lines** (no saving!) if one refuses to bundle "further dimensions" with "spin in all directions" or charges `+1` for breaking $(D+3)$D Lorentz invariance back into $D + 3$ to attach $S_3^*$ with its 3D Levi-Civita connection.

#### Route 2B (Flat doublet): $S_{D+3} \otimes V_{\text{flat}}$ (pairing with `B2064`'s undisturbed state)
If instead of a second curved 3D spin bundle $S_3^*$ one pairs $S_{D+3}$ with an internal flat $SU(2)$ doublet $V_{\text{flat}}$ carrying the history's moves (`B2064`), **`4` lines** are needed (worse than `E04 + E05 + E06 = 3`!):
1. *Further dimensions with lengths and a time, and matter is a spinor in all $(D+3)$ directions alike ($S_{D+3}$)* [`1` — absorbs `E05`];
2. *Matter carries an extra $SU(2)$ doublet $V_{\text{flat}}$* [`1`];
3. *The doublet carries the history's moves at the quarter (the undisturbed state, $a \mapsto i, b \mapsto j$)* [`1`];
4. *Least-axis / cube-unturned closing condition* [`1` — verified in `[M150-4]`: on a cube half-turn like `L L F F F` ($t = 8$), $T_{\text{flat}} = i\sigma_1$ has $\operatorname{tr} = 0$, giving net index **`0`** instead of `1`!].

### 3. Summary Table for Part 2 (and What Is Unwelcome)

| Replacement for `E04 + E05 + E06` (`3` lines) | Stands with same matter? | Strict line count | Delta vs. `E04–E06` (`3`) |
|---|---|---|---|
| Bare $(D+3)$D spinor $S_{D+3}$ alone | **NO** (net hand `0`; fails $h^2 = -1$ on $N/\langle h \rangle$) | — | impossible |
| $S_{D+3} \otimes S_{D+3}^*$ (all directions alike) | **NO** (4D **boson**, not a fermion) | — | impossible |
| **Route 2A: $S_{D+3} \otimes S_3^*$** (3D Levi-Civita spinor) | **YES** (exact iso to `B2071`'s $\mathcal{H}_+$) | **`2`** *(or **`3`** charging $D+3$ split / unbundling `E06`)* | **`-1`** *(or `0`)* |
| **Route 2B: $S_{D+3} \otimes V_{\text{flat}}$** (`B2064` flat state) | **YES** (only on least-axis / non-half-turn histories) | **`4`** | **`+1`** (worse) |

**What is unwelcome:**
1. **"Spin in all directions alike" CANNOT actually stay alike:** any working theory must tack on a **3D-only** doublet ($S_3^*$ or $V_{\text{flat}}$), explicitly breaking $(D+3)$D Lorentz invariance back to $D + 3$.
2. **Route 2A ($S_{D+3} \otimes S_3^*$) IS `B2071`'s forms in spinor disguise:** it genuinely shows that `E05` was redundant once 3D and $D$D spin are combined into one irreducible odd-dimensional spinor $S_{D+3}$ (shaving `1` line from `E04–E06` under `E06`'s bundling rule: **`2` lines instead of `3`**!), bringing Frame E to **`14` + `1`** (with `E08` out) or **`15` + `1`** (with `E08` kept) — **still `4` to `5` choices LONGER than Plain 4D $SU(N)$ (`10 + 1`)!**
