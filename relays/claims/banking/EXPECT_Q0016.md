# Expectation, Q0016 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-28_p879_m3_in_the_queue_form.md on chat1/web-seat at
8de29cc2ded4e79796fbc0de56cc041f939915ca (the queue's record). Read: the card, its recorded decisive output, the queue
record; on main, B1736's section 4 (the coupling), a premise the card names. Not read: card_m3.py's and m3_scope.py's
bodies, the peer note, the other seat's verify script. No code run yet.*

## The claim

With Y_f[a, b] = Tr(sigma_a H_f sigma_b M_f)/2 (a, b = 1, 2, 3), rho the larger second-to-first singular value ratio over
the two sectors, and the floor F(t, S) as the card defines it: (i) with H_u = conj(h).sigma, H_d = h.sigma, rho >= F holds
(no violation in 120 000 sampled trials, least margin 4.2e-3); (ii) with H_u = H_d = h.sigma it fails (58 violations, least
margin -5.2e-2, at rho = 0.0216, F = 0.0736, |V33| = 0.9996).

## How this seat will recompute

Own code with numpy from the card's definitions. Its own sampler (its own seed and distributions over generic, nearly
null and nearly real Higgs, nearly rank-one channels, aligned and orthogonal top right vectors), not the producer's six
modes, so the counts will differ and only their sign is banked: none in (i), some in (ii). Then an adversarial search
(random restarts of a local minimisation of rho - F over channels and Higgs) in each reading, which tests (i) harder than
sampling and should find (ii)'s counterexamples at or below the recorded margin.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | reading (i): no violation by sampling | 85% |
| X2 | reading (i): no violation by the adversarial search either | 65% |
| X3 | reading (ii): violations found, least margin at or below -0.05 under the search | 80% |
| V | ACCEPT (with counts not banked as numbers) | 60%; REFUSE if (i) is broken 25% |
