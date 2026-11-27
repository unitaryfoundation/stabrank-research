---
id: S41161
aliases: [S41161]
kind: theorem
title: Exact-orthonormal superspace ceiling dim_perp(span(|0^n>, |+^n>)) in [n, n+1], stabilizer-code complement covering floor k, and healing barriers for S40887 and S4580
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4541, S4547, S40640, S40887]
assumes: []
concludes: []
related: [S4580, S41160]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [barrier, conditioning, superspace, orthonormal, stabilizer-basis, healing, full-support, round62]
lean:
statement_sha: 01e82b2aa8479ccf
---

## Statement

1. *(Exact-orthonormal superspace ceiling $\dim_\perp$ vs $\tau$):* For any nonzero subspace $V\subseteq(\mathbb C^2)^{\otimes n}$, define $\dim_\perp(V):=\min\{\dim W:W\supseteq V,\ W\text{ admits an orthonormal basis of stabilizer states}\}$. Then for every $n\ge1$, $V_n:=\mathrm{span}(|0^n\rangle,|+^n\rangle)$ satisfies
   $$n\ \le\ \dim_\perp(V_n)\ \le\ n+1,$$
   whereas $\tau_{\mathrm{stab}}(V_n)\le\frac2{1-2^{-n/2}}\le4$ for $n\ge2$ (and $\tau_{\mathrm{stab}}(V_1)=2$). For every even $n\ge2$, $V_n$ is Clifford-equivalent to $\mathrm{span}(1,\phi_{\mathrm{bent}})$ ($\phi_{\mathrm{bent}}(x)=(-1)^{\sum_{j=1}^{n/2}x_{2j-1}x_{2j}}$), which has full-support $\tau(\mathrm{span}(1,\phi_{\mathrm{bent}}))\le4$ yet $\dim_\perp\ge n$. Thus no $n$-independent bound on $\dim_\perp(V)$ exists even at $s=2$.
2. *(Stabilizer-code complement covering and Fourier-degree floor):* For any stabilizer code $\mathcal C=\mathcal C(H)\subseteq(\mathbb C^2)^{\otimes n}$ with $\dim H=k\ge1$:
   - (a) every covering $\mathcal C^\perp=\mathcal S_1+\dots+\mathcal S_B$ by stabilizer codes $\mathcal S_l\perp\mathcal C$ (not necessarily pairwise orthogonal) satisfies $B\ge k$;
   - (b) for any basis $g_1,\dots,g_k$ of $H$, no linear combination of products $\prod_{i\in S}\Pi_{g_i}^{\epsilon_i}$ of order $|S|<k$ equals $I-P_{\mathcal C}$, and every disjoint-subcube partition of $\mathcal C^\perp$ includes a branch of codimension $k$.
3. *(Code-merging + branching $c=1/2$ ceiling and full-support codimension obstruction):*
   - (a) On [[S4541]]'s two-arm chain $F_L$, every stabilizer code containing $\{B_1(x),\dots,B_r(x)\}$ ($2\le r\le L$) has dimension at least $2^r$; on [[S40640]]'s $d$-bit bent chain $F_{d,L}$, every stabilizer code containing $B_{1,a_1}(x),\dots,B_{r,a_r}(x)$ ($2\le r\le L$) has dimension at least $2^{d(r-1)+1}$. Thus every superspace recursion absorbing an $r$-element cluster ($r\ge2$) into a single stabilizer code and branching $B\ge2$ ways on the remaining $s-r$ states is floored at $\min_{2\le r\le s}\max(2^r,B^{\lfloor s/r\rfloor})=2^{\Omega(\sqrt{s\log B})}$.
   - (b) Every full-support superspace $W_{\mathrm{fs}}$ with $\tau(W_{\mathrm{fs}})\le T$ contains no stabilizer state of support codimension $t>\log_2 T$, obstructing direct transfer of order-$k$ telescoping ([[S40887]](1)) to full-support $\tau(V)$ ([[S4580]]).

## Description

Maps the exact boundaries of elementary superspace healing ([[S40887]], [[S41160]]):
- Clause (1) proves via two elementary dyadic lemmas (Dyadic Completion: $x=1-\sum_{j=1}^m 2^{-b_j}>0\implies x\ge2^{-m}$; Exponential Kraft Sum: $\sum_{b=1}^L 2^{-s_b}=1\implies\sum_{b=1}^L 2^{s_b}\le 3\cdot2^{L-1}-2<2^{L+1}$) and the single-state stabilizer uncertainty law $|\langle e|0^n\rangle|^2|\langle e|+^n\rangle|^2\le2^{-n}$ that exact orthonormality ($\lambda_{\min}=1$) cannot be bounded independently of $n$ even for $s=2$ phases, proving that relaxing $\lambda_{\min}=1$ to $\lambda_{\min}<1$ is strictly necessary.
- Clause (2) proves that the $k$-branch telescoping of [[S40887]](1) is optimal even for non-orthogonal stabilizer-code coverings of $\mathcal C(H)^\perp$, and that representing $I-P_{\mathcal C}$ via basis-generator products requires order $k$ (by the degree-$k$ real-Fourier coefficient of $\mathrm{OR}_k$).
- Clause (3) explains both why code-merging + branching superspace healing stalls at exponent $c=1/2$ and why order-$k$ telescoping (which generates stabilizer states of support codimension up to $k/2$) cannot transfer directly to full-support $\tau(V)$ ([[S4580]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.2 (Theorem 2).

## History

- 2026-11-25 created in round 62 by line 20.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
