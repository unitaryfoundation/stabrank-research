# auto-S44540-css-two-basis (agent E, run 44, 2026-12-03)

**Card.** [[S44540]] (Q IN-FID): every unit vector of a span $W$ of $k$ stabilizer states has fidelity at least $A^{-1}k^{-C}$ with a stabilizer state lying in $W$. It reaches the goal S41800 through S44541 → [[S42120]] → S42121.

**Ids reserved.** S45140-S45179, above PR 158's block S45100-S45139.

**Pending cards used in text only.** PR 157 (not merged) shows that IN-FID on lists with at most two Lagrangians is equivalent, up to constants, to **TBF** (its card S45060): for $S,T\subseteq\mathbb F_2^d$ and $V=V_{S,T}=\ell^2(S)+H^{\otimes d}\ell^2(T)$, every unit $w\in V$ has fidelity at least $A^{-1}2^{-Cd}$ with a stabilizer state lying in $V$. Nothing here cites those cards in `uses`.

**Why this card, and how it could help the goal.** IN-FID implies polynomial rank-extent (S44541 → S42120), which gives the approximate-rank goal through S42121. Two Lagrangians are the first case past orthonormal lists. PR 157's notes show that no Friedrichs gap of the list (or of its basis closure or period reduction) controls TBF. The stabilizer states of $V$ outside the list have to be used, and the natural ones are CSS coset states $|c+U,\psi\rangle$.

**Method.**
1. Describe exactly which CSS coset states lie in $V_{S,T}$, and describe the "hard" vectors (those with small overlap with the list) as normalised tails $P_{S^c}f$ of functions $f$ with Fourier support in $T$.
2. Test numerically whether CSS states alone achieve the in-span fidelity at $d\le5$ ("CSS-TBF").
3. Prove CSS-TBF in structured cases, or find a family on which in-span fidelity decays faster than any power of $2^d$. Such a family would refute IN-FID through the easy direction (IN-FID ⇒ TBF, reproved here).

## Log

- 2026-12-03 claim opened.
