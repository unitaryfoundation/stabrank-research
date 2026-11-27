---
id: S4232
aliases: [S4232]
kind: proposition
title: Dicke code projection: alpha(C) <= d gamma_k / binom(n,k) with gamma_k = max_r 2^(-r) D_k(r)^2, the flat-code bounds of the route, and the insertion into the extent recurrences of S2360
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S1640, S2360, S4171]
assumes: []
concludes: []
related: [S2365, S0047, S0314, S0543, S2362, S2363]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md, attacks/round36-referee/referee-N49.md]
referees: [attacks/round36-referee/referee-N114.md]
superseded_by:
tags: [dicke-states, stabilizer-fidelity, stabilizer-codes, extent-recurrence, successor, round36]
lean:
statement_sha: 5d2b130ec1111be7
---

## Statement

Let $n\ge k\ge1$, $|D^n_k\rangle=\binom nk^{-1/2}\mathbf 1_{\Lambda_k}$, and let $\mathcal C$ be an $[n,n-m]$ stabilizer code, $1\le m\le n$, of dimension $d=2^{n-m}$ with orthogonal projector $P_{\mathcal C}$. Put $\alpha=\|P_{\mathcal C}|D^n_k\rangle\|_2^2$, let $F_{\mathcal S}(\psi)=\sup_{\sigma}|\langle\sigma|\psi\rangle|^2$ over stabilizer states, let $D_k(r)=\binom r{\le k}$, and put $\gamma_k=\max_{r\ge0}2^{-r}D_k(r)^2<\infty$.

1. $\mathcal C$ has an orthonormal basis of stabilizer states $\sigma_1,\dots,\sigma_d$, and
$$\alpha=\sum_{i\le d}|\langle\sigma_i|D^n_k\rangle|^2\le dF_{\mathcal S}(|D^n_k\rangle)\le d\,\gamma_k\binom nk^{-1}.$$

2. If the stabilizer group of $\mathcal C$ is diagonal, so that $P_{\mathcal C}=\mathbf 1_{A_{\mathcal C}}$ for an affine flat $A_{\mathcal C}$ of dimension $d_{\mathcal C}=n-m$, then
$$\alpha=\binom nk^{-1}|A_{\mathcal C}\cap\Lambda_k|\le\binom nk^{-1}D_k(d_{\mathcal C}),$$
and if moreover $d_{\mathcal C}\ge k$, with $\sigma=\sigma(A_{\mathcal C})$ the largest swap class of [[S1640]],
$$\alpha\le\binom nk^{-1}\Big(1+\big(\tfrac k2+\tfrac1k\big)\sigma\Big)D_{k-1}(d_{\mathcal C}).$$

3. Take $v=|D^n_k\rangle$ in [[S2360]]. Under the hypothesis of S2360(2) with constant $b$,
$$\Lambda_S(|D^n_k\rangle)\le d\sqrt\alpha+\sqrt{(2-2^{1-m})b(1-\alpha)}\le d^{3/2}\gamma_k^{1/2}\binom nk^{-1/2}+\sqrt{(2-2^{1-m})b}.$$
Under the hypothesis of S2360(3) with constant $b$, with $C_m$ as there and $P_{\mathcal C}v\ne v$,
$$\Lambda_S(|D^n_k\rangle)\le\sqrt{d\alpha}+C_m\sqrt{b(1-\alpha)}\le d\,\gamma_k^{1/2}\binom nk^{-1/2}+C_m\sqrt b.$$
For fixed $k$: if $d=o(\binom nk^{1/3})$ then the first term of the first bound is $o(1)$, and if $d=o(\binom nk^{1/2})$ then $\alpha$ and the first term of the second bound are $o(1)$.

## Description

Successor of [[S2365]], which is Wrong in `attacks/round36-referee/referee-N49.md`. The sealed text differs from route Proposition 6.1, which holds. This card states the route, plus the part of clause 3 that follows from it.

What was wrong.

- Clause 1 sealed $F_{\mathcal S}\le\binom nk^{-1}\max_r2^{-r}\binom kr$. For $n\ge2$, $k=1$, $d=1$, $\mathcal C$ spanned by $(|e_1\rangle+|e_2\rangle)/\sqrt2$ gives $\alpha=2/n>1/n$. Its side claims on $C_k$ were also false.
- Clause 2 replaced S1640(b)'s $\dim A$ by the minimum weight, and $\sigma$ by the number of weight-2 vectors. For $n=6$, $k=2$, $A=\{12,34,56,1^6\}$: minimum weight $4$, no weight-2 vector, three layer points, against the claimed $\le2$. Disjoint edges show that no bound independent of the dimension exists.
- Clause 3 replaced $\alpha$ by $\alpha_{\max}$ in $\sqrt{1-\alpha}$, which goes the wrong way. It failed at $n=2$, $k=1$, $\mathcal C=\mathrm{span}\,W_2$.

What changed. The constant is the route's, written $\gamma_k$ here because S2360 uses $C_m$. So $\gamma_1=9/4$, the true fidelity of $W_n$ times $n$ at large $n$. Clause 2 is the route's, with $d_{\mathcal C}=\dim A_{\mathcal C}$ and $\sigma$ the largest swap class. In clause 3 the inner bounds carry $\alpha$ itself. The closing sentence is for fixed $k$ only: for $k$ growing with $n$ the referee found no proof and no counterexample. "Nearly all of the extent lies in the complement" is dropped: an upper bound on one term says nothing about where the extent lies. The range is the route's $n\ge k\ge1$, not $k\le n/2$.

Proof. Clause 1: an orthonormal stabilizer basis of $\mathcal C$ is the image of $\{|x\rangle|0^m\rangle\}$ under a Clifford. For a stabilizer state on a flat $A$ of dimension $r$, S4171(1) gives $|\langle u|\mathbf 1_{\Lambda_k}\rangle|^2\le2^{-r}|A\cap\Lambda_k|^2\le2^{-r}D_k(r)^2\le\gamma_k$. Clause 2: S4171(1), then S1640(b). Clause 3: S2360(2) and (3) at $\|v\|=1$, then clause 1 in the first term and $1-\alpha\le1$ in the second.

The `uses` drop S0303, S1641 (never invoked) and add S4171(1), which the route cites as S0065 Lemma 2.1.

## Evidence

- `attacks/round31-argon/04-telescoping-block-elimination-dicke.md`, section 6, Proposition 6.1.
- `attacks/round36-referee/referee-N49.md`, the note on S2365: the three counterexamples and the clauses that stand.

## History

- 2026-10-31 created in round 36 by agent Y7 as the successor of [[S2365]] (`attacks/round36-referee/Y7-report.md`).
- 2026-10-31 Successor of S2365: the route's constant and flat bound, clause 3 with $\alpha$ itself, closing sentence at fixed $k$; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N114.md`): Correct. S4171(1) gives $2^{-r}|A\cap\Lambda_k|^2\le\gamma_k$; S1640(b) is quoted exactly; clause 3 is S2360(2),(3) at $\|v\|=1$ with $1-\alpha\le1$; the $o(1)$ exponents check at fixed $k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
