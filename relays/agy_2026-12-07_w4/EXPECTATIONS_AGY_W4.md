# Pre-Registered Expectations for AGY-W4 (Joined Cusp Pointwise Charge Criterion & `Step 5` Mirror/Parity Check, `0 of 19`)

Committed prior to writing or executing any `AGY-W4` script (`P-887`, Guardrails 7–11, zero tuning, honest No-Go capable):

1. **`S1` (`Q0205`'s uncomputed open test on actual `Q0008` + `Q0183` joined cusp Dirac eigenspaces):**
   - In `Q0008` (`2de93d2e6`), the geometric `PSL(2, 25) <= SO(13)` connection acts trivially on the `Spin(3)` doublet `S_3`,
     while the joined dihedral sheet lift (`order 20`) acts on `S_3` via diagonal fourth roots `(+i, -i) = exp(+- i pi / 2)`
     (`meridian character +-5 mod 20, longitude 10 mod 20`), reducing the commuting `Spin(3)` centralizer to the diagonal
     `U(1)` generator `T_3 = sigma_3` (`[D_cusp, I tensor sigma_3] = 0`).
   - Across the exact separable hyperbolic cusp Dirac modes (`ds^2 = dt^2 + e^{-2t}(dx^2 + dy^2)`) with `Q0008` peripheral
     characters `(m_r, l_r) mod 20`, every degenerate joined eigenspace `M_lam` pairs each spinor-charge mode `(phi, q = +1)`
     with its orthogonal `J`-partner `(J_s phi, q = -1)` (`J^2 = -I`, `[D_cusp, J] = 0`).
   - **Pre-registered expectation:** While any `J`-commuting rank-`>= 2` density matrix `rho` gives `Tr(rho (I tensor T_3))
     = 0` identically (`Q0202`), on **pure unit vectors** `u in M_lam` (`Q0205`), because `J u` is always orthogonal to `u`
     (`no pure eigenstate can be J-invariant when J^2 = -I`), the compressed pointwise charge matrix `<u_i(x), (I tensor T_3)
     u_j(x)>` **does NOT vanish** whenever `M_lam` carries nonzero internal charge (`max C(u) > 0`), whereas only the `q = 0`
     neutral sub-bundle (`4`-multiplicity trivial `Spin(13)`-weight? Wait: all `128` odd weights `S_13 tensor S_3` transform in
     the doublet `S_3`, so EVERY odd mode in `Q0008` carries `q in {+1, -1}`!). Thus on pure cusp eigenspaces `M_lam`,
     `max C(u) > 0` holds unconditionally for all `m, n`, while `J`-paired equal occupation still forces `j^0 = 0` (`requiring
     the occupation/density condition of Q0202 rather than an internal cancellation inside Q0205`).
2. **`S2` (`Step 5` curved-cusp mirror disagreement: `Re tau = 0` modular reality vs `Q_216` oriented transport):**
   - **Modular cusp axis `Re tau = 0` (`B1831 / Q0112`, checked across negative fundamental discriminants `D in {-3, -4, -7,
     -8, -11, -12, -15, -19, -20, -24}`):** Complex conjugation commutes with `q = e^{2 pi i tau}` for every `tau = i y` on the
     imaginary axis (`Re tau = 0`), forcing all real-coefficient `Theta_even` and `Theta_odd` overlaps `V` (`before and after
     CRT decomposition`) to have real entries modulo diagonal row/col phases and vanishing Jarlskog invariant `J = 0`
     identically (`confirming W1 remains closed everywhere on Re tau = 0 without an explicit mirror-breaking bit`).
   - **Conjugacy/orientation test on `Q_216 = O_243 / K_27` (`Q0180`, checking Wall `W1` directly):** On `Q_216` itself, the
     directed Cayley walk `W_+` (`!= W_+^T`) produces a non-zero skew-Hermitian Schur complement `Sigma_DN` (`Q0180`).
     We test explicitly whether orientation reversal `P : L <-> R` (`and triple coordinate reversal`) maps the defining kernel
     `K_27` (`27` elements in `G_5`) **to itself (`P(K_27) == K_27`)** or **to a distinct mirror subgroup `P(K_27) != K_27`**:
     * If `P(K_27) != K_27`, `Q_216` carries an intrinsic chiral sign (`K_27` vs `P(K_27)`) only inside a `{Q_216, P(Q_216)}`
       mirror pair (`respecting W1 at the ensemble level while individually directed`), whereas if `P(K_27) == K_27` AND maps
       `W_+ -> W_+^T` via an inner permutation of `Q_216`, then `Q_216`'s chiral invariant is parity-flipped (`Sigma -> -Sigma`)
       under `P` rather than selecting one chirality uniquely! Either way, we record the exact group-theoretic theorem!

0 of 19.
