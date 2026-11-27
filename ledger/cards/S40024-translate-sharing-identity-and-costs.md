---
id: S40024
aliases: [S40024]
kind: theorem
title: translate sharing - fs(W_m) <= sum over a point decomposition of fs((sum_i X_i) phi_j); full-rank terms cost ceil(m/2), the Hamming-weight route is linear, the tower loses m/4
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S0030, S39601, S39401]
assumes: []
concludes: []
related: [S40025, S40023, S4487, S4532, S39600, S4484]
proofs: [attacks/round61-gain/04-constructions.md]
referees: [attacks/round61-gain/08-referee-04.md]
superseded_by:
tags: [full-support, W-state, gain, translates, construction, barrier, round61]
lean:
statement_sha: f2f306cdc3f9d508
---

## Statement

Let $\delta_0=\sum_jc_j\varphi_j$ on $\mathbb F_2^m$ ($D$), $\varphi_j=\kappa_ji^{a_j}$, $a_j(x)=\sum_ic_{ji}x_i+2\sum_{i<k}b_{j,ik}x_ix_k$. Let $M_j$ be the symmetric $\mathbb F_2$ matrix with $(M_j)_{ii}=c_{ji}\bmod2$ and $(M_j)_{ik}=b_{j,ik}$, and $\varepsilon_{ji}=i^{c_{ji}}$.
1. $(\sum_iX_i)\varphi_j=\varphi_jS_j$ with $S_j(x)=\sum_i\varepsilon_{ji}(-1)^{(M_jx)_i}$. So $\mathrm{fs}(W_m)\le\mathrm{TS}(D):=\sum_j\mathrm{fs}(S_j)$, and $G(m)\le2\,\mathrm{TS}(D)/Q(m)$ when $|D|=Q(m)$.
2. $\mathrm{fs}(S_j)\ge\chi(C_j)$ with $C_j=\sum_i\varepsilon_{ji}\delta_{M_je_i}$. If $M_j$ is invertible, $\mathrm{fs}(S_j)\ge\lceil m/2\rceil$.
3. $M_j$ is singular iff $X_r\varphi_j=\pm\varphi_j$ for some $r\ne0$.
4. With $h(n)=\mathrm{fs}(x\mapsto|x|)$ on $\mathbb F_2^n$: $\mathrm{fs}(S_j)\le1+4h(m)$ for all $j$, and $\lceil n/2\rceil-1\le h(n)\le n+1$.
5. For the tower decomposition on $m=2t$ bits, $\frac m4\,2^{m/2}\le\mathrm{TS}\le\frac{3m}4\,2^{m/2}$.

## Description

Proofs (report §1.5).
- (1) $a(x+e_i)=a(x)+c_{i}+2(Mx)_i$; multiplying by a phase preserves $\mathrm{fs}$.
- (2) $H^{\otimes m}$ maps $S_j$ to a multiple of $C_j$; phases are stabilizer states; $\chi$ is Clifford invariant. For invertible $M_j$, the CNOT map $M_j^{-1}$ and $\mathrm{diag}(1,\varepsilon_{ji}^{-1})$ give $W_m$, and [[S0030]] applies.
- (3) $\varphi(x+r)/\varphi(x)=i^{a(r)}(-1)^{\langle Mr,x\rangle}$, and $a(r)\equiv r^{\mathsf T}Mr\pmod2$.
- (4) $S_j=g\circ M_j$ with $g(y)=\sum\varepsilon_i-2\sum_{\zeta\in\mu_4}\zeta|y_{P_\zeta}|$. For the lower bound on $h$: $H^{\otimes n}|x|\propto n\delta_0-W_n$, and $\chi(W_n)\le1+\chi(n\delta_0-W_n)$.
- (5) A product term with $s$ blocks of type $i^{x_1+x_2}$ ($M=I_2$) restricts, on those coordinates, to $iW_{2s}$; the other blocks ($M=J_2$) give single points off that subspace. Then $\sum_s\binom ts s=t2^{t-1}$. The upper bound counts characters, $t+s$ per term.

Meaning. Translate sharing is the natural "one point decomposition, $m$ translates" construction. It refutes GAIN exactly when some near-optimal $D$ has $\mathrm{TS}(D)\le m^{o(1)}Q(m)$ ([[S40025]]). The bound through $h$ is useless ($G=O(m)$), so the route must use the structure of $D$:
- almost all of its terms must be degenerate, i.e. Pauli $X_r$-eigenvectors;
- their column states must have small $\chi$ on coordinate subspaces;
- the tower fails, losing a factor $m/4$ as pairs do.

A new consequence: $\mathrm{fs}(|x|)\ge\lceil n/2\rceil-1$, i.e. the Hamming-weight function needs linearly many phases.

## Evidence

`attacks/round61-gain/04-constructions.md` §1.5, with the check at $m=2$: $\mathrm{TS}(\text{tower})=2+1=3$ against $\mathrm{fs}(W_2)=2$.

## History

- 2026-11-23 created in round 61 by line 04.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
