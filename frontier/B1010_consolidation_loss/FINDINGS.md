# B1010 — the consolidation-loss audit, first pass: the owner was right, and the biggest loss is the matter face

**Date:** 2026-08-10 · **Seat:** cc (verification) · Gate 5 untouched.

**Verdict: PROVED** (an audit with computed checks). **The owner's suspicion — "I think we lost one
of the most important laws we got, exactly regarding matter" — is CONFIRMED, and the loss is
structural: the law that connects the founding axiom to the entire SM-structure campaign is in
NEITHER consolidated document.**

---

## 1. THE LOST LAW: the κ-unification (B309, upgraded by B518)

> **κ = tr[a,b] — one commutator trace, four faces: existence, geometry, MATTER, quantum.**
> κ = 2 ⟺ the cancellation completes ⟺ "nothing." **κ − 2 = ω², |κ − 2| = 1** — the *unit*
> obstruction; the founding sentence as an equation. Real form κ = 2 + λ² (P008, the Fricke–Vogt
> positivity). **The matter face: arg(κ) = ∓π/6 at u = ω, and κ−2 = ω² → ℚ(√−3) → 2T → McKay-E₆ →
> the cascade.**

**B518's upgrade:** κ is a **substrate-independent, scale-free universality class**, and the four
faces derive from the two SL(2,ℤ) letters.

**Re-verified here before restoration** (sympy, exact): κ−2 = ω² ✓ · |κ−2| = 1 ✓ ·
arg(κ) = −π/6 at u = ω ✓ · κ = 2+λ² ⟹ κ−2 = λ² ✓. (`verify_kappa.py`)

**The loss, measured:**

| document | born | carried the law? |
|---|---|---|
| `LAW_MAP.md` | 2026-07-16, *after* B309 | **No** — B309: 0 citations, B518: 0; sixteen scattered κ mentions, never the unification |
| `THE_FRAMEWORK.md` | 2026-08-09 | **No — zero occurrences of κ at all.** Layers 0→2 jump the bridge equation |

**Why it matters:** every arc of the SM-structure campaign (B860+) is downstream of face 3. The
framework asserted the chain (algebra → cascade) while omitting the one equation that says *why*
ℚ(√−3), hence why E₆, hence why the cascade. And B309's own text records the cost of exactly this
omission: *"two web-Opus seats independently 're-discovered' the κ-obstruction as if it were a
buried center"* — the recompute-3-4-times pattern, already operating on this law in June.

**Restored:** LAW_MAP §D (the meta-laws) gains the row; THE_FRAMEWORK Layer 0 gains the bridge.

## 2. THE SECOND CATCH (the owner's, again): u†Mu — the value-as-coupling law

The chain **B592/B593** (access: A_t − A_u = −2ε²·u†M_odd u) → **B641/B654** (five absolute tones
{0, 1/(2φ), 1/2, φ/2, 1} = |χ_golden|/2) → **B856** (the family law: period-5 across the metallic
family, h(5) = −1 exact, Re h listener-invariant — **"the coupling FORCES a value rather than
carrying one"**).

**Not lost from LAW_MAP** (§B holds it, three rows). **Lost three sharper ways:**

1. **THE_FRAMEWORK's value layer: zero occurrences.** The layer discusses values without the one
   banked law where a value is *forced by the coupling* — the observer-coupling reorientation made
   theorem.
2. **The two value eras never met — zero co-citations** (checked all four pairings: B592×B912,
   B641×B928, B654×B936, B593×B909). The old law computes u†M_odd u; the modern layer computes
   v†Hv on the 27. **Same shape, two eras, no join.** Whether the D₂/twist-norm data *is* an
   instance of the coupling form is a computable, never-asked question — **registered L150**.
3. **B1005 never weighed it.** The "no live Tier-2 candidate" adjudication scanned B687's atlas and
   B743's tower; the coupling-form family is in neither. *Honest scope:* B856's one SM reading
   (JUNO) was **refuted on kind**, so this is not automatically a live candidate — but "refuted on
   kind once" and "considered by the falsifier adjudication" are different states, and the record
   only supports the first. `WHAT_WOULD_COUNT` falsifier 2's scope note now says so.

## 3. THE SMALLER LOSSES, same mode (recorded; restoration = one row each, not urgent)

- **B132** — field content = word-spin-mod-4 quantum-group arithmetic; m = 1 uniquely coherent. *[2026-12-26, P-733: that m = 1 word has trace 1 and is not LR; see B132's note.]*
  LAW_MAP: 0.
- **B221–B223** — matter from multiplicity: the golden chain's c = 7/10 **is** M(4,5), the first
  N=1 superconformal model; emergent SUSY, IR-only (B223's honest negative). LAW_MAP: 0.
- **The matter map** (B285/B289/B294/B297, sharpened by B303) — π/6 magnitude *bulk* · CP-sign-
  exists *seam* · which-sign external, = the sign of the CS clock (two named [LEAP]s) · η_B
  external. Survives only as the B303/B340 fragment "collected by B944", stripped of the map
  structure. The full map lives in HINT_LEDGER archaeology and B297's FINDINGS.

## 4. THE MECHANISM OF LOSS — why refreshing, not spot-fixing

Both consolidations were **born after** the laws they lost (LAW_MAP 2026-07-16; THE_FRAMEWORK
2026-08-09) and were populated **from the era in which they were written**, not from the corpus.
B1008 measured the same epoch-blindness in the atlas (0.995 coverage where its lexicon was
authored, 0.629 where it was not). **Three instruments, one failure mode: a consolidation
describes its own era unless forced to read the whole record.** This is the computed justification
for the owner's directive — the systematic B0→B1010 refresh — now registered as **the
CONSOLIDATION REFRESH campaign** in `THE_CAMPAIGN.md`, with the diff-against-corpus discipline
stated there.

---

**Verdict: PROVED. The κ-unification and the u†Mu junction are restored to the consolidations;
L150 registered; the refresh campaign is the standing fix.**
