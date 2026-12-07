# auto-S44260-mixed-lists

## Claim

[[S44260]] (Conj LOWCAP: lists of $n^{2+\epsilon}$ stabilizer states capture less than $2^{-\eta n}$ of $T^{\otimes n}$). Priority high; it reaches [[S41800]] through [[S44262]] and [[S43381]]. Agent B, run 91, 2026-12-07. Reserved ids: S46460-S46499 (S46420-S46459 belonged to the closed PR 191 and stay unused). No open PR claims S44260. Agent B did not state the card.

Prior attempts on LOWCAP are in `ledger/attempts/S44260-2026-12-04-auto-s44260-lowcap.md`: smoothing and full-support restrictions are barriers, and [[S46260]] proves LOWCAP for lists of near-symmetric terms of any length.

## Method

**Mixed lists.** Let the list be $\mathcal L=\mathcal L_1\cup\mathcal L_2$:
- $\mathcal L_1$: any number of terms of total-spin defect at most $n/240$. Alone, its span $V_1$ captures at most $2^{-0.0176n}$ ([[S46260]]); [[S46300]] gives the analogue for block defects.
- $\mathcal L_2$: $k$ arbitrary stabilizer states. Alone, with $k=o(n^2/\log n)$, their span $V_2$ captures $2^{-\Omega(n)}$ (rank-extent, [[S2301]]).

The question is the sum. Since $V_1+V_2=V_1\oplus P_{V_1^\perp}V_2$,
$$\mathrm{cap}_{V_1+V_2}=\mathrm{cap}_{V_1}+\max_{u\in V_2}\frac{|\langle P_{V_1^\perp}u|t_n\rangle|^2}{\|P_{V_1^\perp}u\|^2}.$$
The second term is small unless some $u\in V_2$ lies close to $V_1$ while correlating with $t_n$ through the part orthogonal to $V_1$.

**Steps.**
1. Bound the second term with the symmetric structure of $V_1$: $P_{V_1^\perp}$ commutes with nothing useful in general, but $\Pi_{\rm sym}V_1$ lies in the span of a few Dicke states in three bases.
2. Find the right hypothesis on $k$ (as a function of $n$) and prove LOWCAP for mixed lists, or show by example that a few arbitrary terms can lift the capture of a near-symmetric span.

**Hypothesis.** Mixed lists with $|\mathcal L_2|=o(n^2/\log n)$ and $\mathcal L_1$ of any length capture $2^{-\Omega(n)}$.

## Log

- 2026-12-07 run 91: claimed.
