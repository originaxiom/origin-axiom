# Pre-Read Hostile Audit Expectations: `M184` (`B2124` §4 — Genus to Remainders for Even & Odd Histories)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-27  
**Custody:** Written and committed **before** opening the updated `B2124` §4 or harvest row `2484` on `origin/main @ da0d41275`, solely from the statement of `M184` on `docs/seats/agy-002.md`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Read Expectations & Hostile Attack Checklist

1. **Retraction Check on Our Level-5 Remark:**
   - Expect `main`'s catch to hold for **$\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$** / **$\mathrm{PGL}_2(\mathbb{Z}/N\mathbb{Z})$** (where the swap $J = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ is in the group, so $M$ and its mirror $J M J$ are conjugate at every level $N$!).
   - **Hostile test to run immediately:** Check the **group distinction** between $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$ (includes $J$) and **$\mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$ / $\mathrm{PSL}_2(\mathbb{Z}/N\mathbb{Z})$** (even histories only, $J \notin \mathrm{SL}_2$). For $p \equiv 3 \pmod 4$ (e.g. $p = 3, 7$), $L$ and $R = J L J$ are **NOT** conjugate in $\mathrm{SL}_2(\mathbb{F}_p)$ (unipotent classes split into two!), and $\mathrm{PSL}_2(\mathbb{F}_7)$ has complex-conjugate 3D characters taking $\frac{-1 \pm i\sqrt{7}}{2}$ on those two classes! Check whether any chiral hyperbolic even word $w$ has $M_w$ unipotent mod $p$ ($T \equiv \pm 2 \pmod p$, $M_w \not\equiv \pm I \pmod p$) — if so, $M_w$ and $J M_w J$ ARE split by a complex character of $\mathrm{SL}_2(\mathbb{F}_p)$ / $\mathrm{PSL}_2(\mathbb{F}_p)$, even though they are fused in $\mathrm{PGL}_2(\mathbb{F}_p)$!

2. **Hostile Attack on the Genus-to-Remainders Step for Odd Histories ($\det M = -1$) and Even Histories ($\det M = +1$):**
   - Check three potential gaps in moving from *"same genus of quadratic forms"* to *"same conjugacy class mod $N$ (in $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$ or $\mathrm{PGL}_2(\mathbb{Z}/N\mathbb{Z})$)"*:
     1. **Sign flip for $\det M = -1$:** For $M \in \mathrm{GL}_2(\mathbb{Z})$, $S^{-1} M^T S = (\det M) M^{-1}$. When $\det M = +1$, $M^T$ is conjugate to $+M^{-1}$; when $\det M = -1$, $M^T$ is conjugate to **$-M^{-1}$** (NOT $+M^{-1}$!), which only agrees with $M^{-1}$ **projectively** ($\mathrm{PGL}_2$), NOT in $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$ for $N \ge 3$!
     2. **Proper ($\mathrm{SL}_2$) vs. improper ($\mathrm{GL}_2$) local equivalence & non-primitive forms:** Gauss's genus theorem applies directly to **primitive** binary quadratic forms ($\gcd(A, B, C) = 1$). A hyperbolic matrix $M = \begin{pmatrix}a&b\\c&d\end{pmatrix}$ can have $\gcd(c, d - a, b) = g > 1$ (imprimitive form!), and its discriminant $D = T^2 \pm 4$ can be non-fundamental ($D = f^2 D_0$). Check whether `B2124`'s genus step handles **imprimitive forms / non-fundamental discriminants** AND whether $Q_{M^T} = -Q_M \circ S$ stays in the same **$\mathrm{SL}_2(\mathbb{Z}_p)$** genus vs. **$\mathrm{GL}_2(\mathbb{Z}_p)$** genus for $\det M = -1$!
     3. **Direct conjugacy of $M$ and $M^T$ over $\mathbb{Z}/N\mathbb{Z}$ (prime powers $p^k$):** Over any field $\mathbb{F}_p$, every $M \in \mathrm{GL}_2(\mathbb{F}_p)$ is conjugate to $M^T$ in $\mathrm{GL}_2(\mathbb{F}_p)$ (via a symmetric invertible matrix $P$ solving $c x + (d-a) y - b w = 0$, $\det P = x w - y^2 \neq 0$). Test directly whether this **always** holds over $\mathbb{Z}/p^k\mathbb{Z}$ ($N = 2..100$, especially $p = 2$, $N = 4, 8, 16$, and odd $p^2 = 9, 25$), and whether it holds in $\mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$ vs. $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$ — watch for any counterexample at $N = 4, 8, 12, 16, \dots$ or for $\det = -1$!
