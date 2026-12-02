# Card A2-L34 — Pre-Registered Expectations: Why Leaves `k = 18 mod 27` Stay Dark (`M92`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Protocol:** Expectations committed **prior** to running any mod-27, mod-81, mod-243, or mod-729 census script for `A2-L34`. Strictly data-free, object-terms only, **0 of 19**, **no Claim Card** (per `M92` and `M87` item 3).

---

## 1. Exact Mod-9 Reduction (Already Proved From First Principles)

On any leaf $x^2 + y^2 + z^2 - x y z \equiv k \pmod{3^m}$ ($m \ge 3$) with $3 \mid k$:
1. Over $\mathbb{F}_3$, $x^2 + y^2 + z^2 - x y z \equiv 0 \pmod 3$ has the unique solution $(0, 0, 0)$. Hence every point writes uniquely as $(x, y, z) = (3a, 3b, 3c)$ with $a, b, c \in \mathbb{Z}/3^{m-1}\mathbb{Z}$, satisfying:
   $$a^2 + b^2 + c^2 - 3 a b c \equiv \frac{k}{9} \pmod{3^{m-2}}.$$
   In reduced coordinates, $C(a, b, c) = (b, c, a)$ and $\sigma(a, b, c) = (b, a, 3ab - c)$.
2. Modulo $3$ on $(a, b, c)$ (i.e. mod $9$ on $(x, y, z)$), $\langle C, \sigma \rangle$ acts linearly as the octahedral rotation group $S_4 \subset \mathrm{SO}(3, \mathbb{F}_3)$ of order $24$:
   - **$k \equiv 9 \pmod{27}$ ($a^2 + b^2 + c^2 \equiv 1 \pmod 3$):** `6` octahedral vertices $\{(\pm 1, 0, 0), \dots\}$, stabilizer $\langle C \sigma \rangle \cong C_4$, `fix_C = 0`, `fix_sigma = 0`.
   - **$k \equiv 18 \pmod{27}$ ($a^2 + b^2 + c^2 \equiv 2 \pmod 3$):** `12` octahedral edge midpoints $\{(\pm 1, \pm 1, 0), \dots\}$, stabilizer $\langle \sigma \rangle \cong C_2$, `fix_C = 0`, `fix_sigma = 2` on the mod-9 quotient.

## 2. Two Concrete Candidate Stabilizer Obstructions to Trivial `psi` (Pre-Registered Hypotheses)

Recall that clean halving `(a')` requires trivial $\psi = \rho|_S$ (equivalently $|K_O| = 1$, i.e. the orbit graph admits a $\mathbb{Z}/6\mathbb{Z}$-potential where $C$ adds $+2$ and $\sigma$ adds $+3$, so **both** $\rho_2(S) = 1$ and $\rho_3(S) = 1$). Notice two elementary exact stabilizer elements available on $k \equiv 18 \pmod{27}$:

- **Mechanism M1 (Zero-coordinate / Vieta-twist $(C\sigma)^4$ obstruction, forces $3 \mid |K_O|$):**
  - If an orbit $O$ contains any point with a zero coordinate (w.l.o.g. $(0, y, z)$), then $T_x = C\sigma$ maps $(0, y, z) \mapsto (0, -z, y)$ of exact order $4$, so **$(C\sigma)^4 \in \mathrm{Stab}(0, y, z)$** with $\rho((C\sigma)^4) = 2 \pmod 6$ (order $3$). Thus **$3 \mid |K_O|$** (and if $\rho$ factors, $3 \mid |\psi|$), barring trivial $\psi$.
  - On $k \equiv 9 \pmod{27}$, orbits like $(3, 9, 9)$ avoid $x = 0$ via the invariant valuation triple $\{v_3(x), v_3(y), v_3(z)\} = \{1, 2, 2\}$ (since $v_3(xy) = 3 > 2 = v_3(z)$ preserves $v_3 = 2$ forever). On $k \equiv 18 \pmod{27}$, two coordinates have $v_3 = 1$ and one has $v_3 \ge 2$, so $v_3(xy) = 2$ is **not** strictly greater than $v_3(z)$ and can cancel $z$ to $0 \pmod{3^m}$.
- **Mechanism M2 ($\sigma$-fixed-point obstruction, forces $2 \mid |K_O|$):**
  - Any fixed point of $\sigma$ has $(x, x, \frac{1}{2} x^2)$ with leaf $k = 2x^2 - \frac{1}{4} x^4$. For $x = 3a$ ($3 \nmid a$), $k \equiv 18 a^2 \equiv 18 \pmod{27}$ (never $9 \pmod{27}$). Any orbit containing a $\sigma$-fixed point has $\sigma \in S$ with $\rho(\sigma) = -1$, forcing **$2 \mid |K_O|$** (barring trivial $\psi$).

## 3. Pre-Registered Predictions & Falsification Criteria

- **Prediction P1 (Full dark-leaf census at mod 27, 81, 243 — ALL orbit sizes, zero left out):**
  - Across **every** orbit on **every** leaf $k \equiv 18 \pmod{27}$ at mod 27 (`1` leaf), mod 81 (`3` leaves: `18, 45, 72`), and mod 243 (`9` leaves: `18, 45, ..., 234`), we predict **`0` orbits with $|K_O| = 1$** (hence `0` orbits with trivial $\psi$, `0` `(a')`, and `0` `(a)`).
- **Prediction P2 (Obstruction coverage test):**
  - We will test on every single orbit on $k \equiv 18 \pmod{27}$ at mod 27, 81, and 243 whether:
    - **(H1)** Every orbit hits at least one of M1 (contains a coordinate $\equiv 0 \pmod{3^m}$) or M2 (contains a $\sigma$-fixed point), OR
    - **(H2)** Some orbits escape both M1 and M2 — in which case we will inspect their exact Schreier loop weights $|K_O| \in \{2, 3, 6\}$ and shortest nontrivial-$\rho$ stabilizer words to identify the true invariant/obstruction (or prove whether one exists at all levels $3^m$, testing also at mod 729).
- **Prediction P3 (Contrast table by leaf mod 27):**
  - We will compute the exact distribution of Schreier loop-weight order $|K_O| \in \{1, 2, 3, 6\}$ (and exact `rho` factoring where tractable via `libgap`) across **all** leaves $k \equiv 0, 9, 18 \pmod{27}$ at mod 27, 81, and 243 (all orbit sizes, zero left out) so that even if no single universal mechanism covers all orbits, the complete table is delivered as requested by `M92`.
- **Falsification / Surprise Condition:**
  - If any orbit on $k \equiv 18 \pmod{27}$ at mod 243 (including large orbits `> 2,400`) or mod 729 turns out to have $|K_O| = 1$ (trivial $\psi$, hence `(a')` switching on!), we will report that immediately as a refutation of all-level darkness.
  - If some orbits on $k \equiv 18 \pmod{27}$ have neither a zero coordinate nor a $\sigma$-fixed point, we will record them explicitly and investigate what pins $|K_O| > 1$ on them (rather than forcing M1/M2).

0 of 19.
