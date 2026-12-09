# Claim S46463: the Friedrichs floor for lists mixing concentration bases

**Stacked on PR 217** (branch `auto/S46463-concentrated-states`): this claim cites [[S47380]] and [[S47381]] from that PR and must merge after it. Until then its diff also shows PR 217's files. It does not cite PR 216 (S47340, S47341).

## 01 Claim (run 132)

**Card.** [[S46463]] (Conj FF): for $r\le n/30$, every span $V_2$ of $k=o(n^2/\log n)$ stabilizer states should have Friedrichs gap $\mu(U_r,V_2)\ge2^{-\delta n}$ against $U_r=H^X_r+H^Y_r+H^Z_r$ ([[S46460]], [[S46461]]). Through [[S46464]] it gives mixed LOWCAP ([[S46465]]), the case of LOWCAP ([[S44260]], live) with near-symmetric spans of any length plus a short tail.

**Why.** PR 217 proves FF for lists concentrated in *one* Pauli basis ([[S47380]](2)), and the attempt line it records names the next case: lists mixing concentration bases. The supervisor asked for this as a new claim stacked on PR 217 (run 132), so that 217 stays mergeable as reviewed.

**Method (Theorem M, `02-proof-mixed-concentration.md`).**
1. Partition the list into groups $L_X,L_Y,L_Z$ by the basis in which each term has small support, with $\sum_{L_\sigma}\ell_\sigma\le\delta n$ in each group.
2. By support uncertainty, a $\tau$-concentrated span is spread in the $\sigma$-basis, so S2303(2) bounds its mass on any $w$ points of that basis. A $\sigma$-concentrated span lives on at most $w$ points of the $\sigma$-basis. Hence the group spans are pairwise nearly orthogonal, with cosine $\kappa=(w\mathcal B(w)2^{-n})^{1/2}$.
3. Each ball then sees essentially its own group: the Cauchy–Binet floor [[S46466]](2) per group, and the three-ball form [[S47380]](1) to sum.
4. Result: $U_r\cap V_2=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$ and $\mu\ge2^{-\delta n}-2^{6-0.2795n}$. Corollary N gives mixed LOWCAP for such lists.

**Ids reserved.** S47420-S47459 (S47382-S47419 from PR 217's block are left unused).

## Log

- Run 133: carded Theorem M as [[S47420]] and Corollary N as [[S47421]] (status proved, proof `02-proof-mixed-concentration.md`); build clean. Sent both to a fresh referee (`03-referee-s47420-s47421.md`).
- Run 132: claim opened as a stacked PR. The draft proof of Theorem M and Corollary N moved here from PR 217, which is restored to its run-131 state. Next: card M and N (S47420, S47421) and send them to a fresh referee.
