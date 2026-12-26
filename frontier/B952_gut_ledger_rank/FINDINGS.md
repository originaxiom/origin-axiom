# B952 — THE GUT REQUIREMENTS LEDGER, and THE RANK OBSTRUCTION

**Date:** 2026-08-08 · **Seat:** cc (banking) · **Lane:** MATHEMATICS. Gate 5 untouched.
**Directive:** *"what else should we know"* → the GUT-side companion to B950.

---

## 1. The second missing inventory, written

`docs/GUT_REQUIREMENTS_LEDGER.md` now states what a grand unified theory is actually
required to satisfy — eleven rows: embedding and rank, anomaly freedom, matter fits,
**coupling unification** (which the non-SUSY SM fails), **proton decay** (Super-K's
τ(p→e⁺π⁰) > 2.4×10³⁴ yr, which *excludes minimal SU(5)*), **doublet–triplet splitting**
(a 10¹⁴ tuning, unsolved in minimal models), fermion mass relations (m_b = m_τ works;
m_s = m_μ and m_d = m_e fail by ~3 and ~9), neutrino mass, **monopoles** (requiring
inflation after breaking), baryogenesis via B−L, and an **explicit breaking sector**.

Plus the E₆ specifics: rank 6, the chain E₆ ⊃ SO(10)×U(1)_ψ ⊃ SU(5)×U(1)_χ×U(1)_ψ, and
**27 = 16 + 10 + 1** — where the **10 + 1 are twelve EXOTIC states per generation that a
model must make heavy.** The record does not address them anywhere: **a named gap.**

## 2. THE RANK OBSTRUCTION — and it is a theorem, not an estimate

Writing row 1 produced the sharpest structural statement the programme can currently make
about its own distance from the Standard Model.

| algebra | rank |
|---|---|
| E₆ | **6** |
| su(3) ⊕ su(2) ⊕ u(1)³ — the second measurement (B892) | **2 + 1 + 3 = 6** |
| the Standard Model | **2 + 1 + 1 = 4** |

**The second measurement preserves rank exactly.** This is forced, not incidental:

> **The centralizer of a set of COMMUTING semisimple elements contains a maximal torus, and
> therefore has full rank.** [Corrected 2026-11-10 (B1862; the advisor seat's audit, finding E4, reproduced on
> main): this read "a set of semisimple elements". That is false without "commuting": in sl(2) the elements
> diag(1, −1) and the swap matrix are both semisimple and their common centralizer is zero. The cascade's
> elements are charges, which lie in one torus and commute, so the conclusion drawn here is unchanged.] The measurement cascade computes centralizers of charges — elements of
> the torus. **So every measurement in the cascade is rank-preserving, and no number of
> them can ever reach rank 4.**

B950 recorded that su(3)⊕su(2)⊕u(1)³ is dim 14 against the SM's 12 and called it "two steps
away". **That was too gentle.** The correct statement is stronger and cleaner:

> **The two extra U(1)s are the unbroken rank, and they are unbroken by construction.
> Reaching the Standard Model requires RANK REDUCTION — which is precisely what a
> measurement cannot do.**

Rank reduction requires a genuine breaking mechanism: a **Higgs VEV**, a **Wilson line /
Hosotani flux**, or an **orbifold projection** — requirement #11 of the ledger, which the
object does not supply. *[2026-12-26, P-603: too strong, since B964 of the next day. The object does supply Higgs values, the adjoint ones: a measurement and an adjoint value leave the same group. What it lacks is the kind that lowers the rank (27). The rank argument on this page stands.]*

## 3. What this explains retroactively

The three sealed crossings failed in three different ways (B915 desert MISS at 16σ; B925
not-Pati–Salam by algebra; B929 right shape wrong magnitude). The rank obstruction gives a
single structural reason to expect difficulty in all three: **they were comparing a rank-6
structure against rank-4 physics.** Nothing in the cascade had ever removed the two extra
abelian directions, and no arc had noticed, because the target was never written down —
which is exactly the gap B950 opened by writing it down.

**This is not a retrofit excuse for the negatives.** The crossings were sealed, ran, and
failed on their own stated criteria; those verdicts stand exactly as banked. What changes
is the *diagnosis* available afterwards, and it is now structural rather than numerical.

## 4. What it does NOT say

- It does **not** refute the measurement cascade. FMT/SMT stand; the mathematics is
  untouched and locked.
- It does **not** say the object cannot reach the SM — only that **measurement alone
  cannot**, because measurement is a centralizer operation. A breaking mechanism supplied
  from elsewhere is not excluded; it is simply **not present**.
- It does **not** make the extra U(1)s unphysical. In E₆ descent they are the standard
  U(1)_χ, U(1)_ψ directions with a real Z′ phenomenology (LHC bounds ≳ 4–5 TeV). Whether
  the object's two extra directions ARE those is **open** — and is part of L132's scouting.

## 5. Registered

- **L133 — THE RANK-REDUCTION QUESTION.** The cascade is rank-preserving by construction.
  Does the object supply *any* rank-reducing structure — a natural VEV direction, a Wilson
  line from its own π₁, an orbifold action — or is rank reduction an input it cannot
  provide? **This is now the single most important structural question between the object
  and the Standard Model**, and it is prior to every value question.
  Note the object *does* have a candidate mechanism worth checking: it has a fundamental
  group and a cusp, so Wilson lines / holonomy are natural objects here, and requirement #4
  of `LITERATURE_GAUGE_SM_2026-07-13.md` already records that the centralizer-of-holonomy
  (Hosotani) route is one of the literature's forced mechanisms for the unbroken subgroup.
- **L134 — THE TWELVE EXOTICS.** E₆'s 27 = 16 + 10 + 1 leaves twelve exotic states per
  generation that any model must make heavy. The record has never addressed them.

---

**Verdict: RECORD + one theorem-grade structural finding.** The GUT ledger is written; and
its first row proves that the measurement cascade, being a centralizer construction, is
rank-preserving and therefore **structurally cannot reach the Standard Model without a
breaking mechanism the object does not currently supply.** B950's "two steps" is sharpened
to a rank obstruction; L133 and L134 registered.
