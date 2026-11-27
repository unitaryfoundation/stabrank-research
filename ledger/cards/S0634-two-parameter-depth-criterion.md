---
id: S0634
aliases: [S0634]
kind: theorem
title: two-parameter criterion - e_min <= C n^a M^b with a + 2b < 1 for rank-attaining spans of 0/1 vectors gives chi(T^m) >= m^alpha for every alpha < (1-a)/b
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0302, S0303, S0620, S0623, S4180]
assumes: []
concludes: []
related: [S0626, S0631, S0632, S0125, S0546, S0124, S0123]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, qubits, general-k]
lean:
statement_sha: e9db4b7c58de6822
---

## Statement

Let $C\ge1$, $a,b\ge0$. Suppose that for all large $n$ every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ that is a rank-attaining span of some $0/1$ vector $t$ has $e^{\min}(V,t)\le Cn^a(\dim V)^b$ (implied by $a_{\max}(V)\le Cn^a(\dim V)^b$ for all stabilizer-spanned $V$). Then for every $k\ge2$ and all large $n$
$$\chi(D^n_k)\ \ge\ \min\Big\{\Big(\frac n{10k^2\log_2n}\Big)^k,\ \Big(\frac{n^{1-a}}{k^2C}\Big)^{k/(1+kb)}\Big\}.$$
Hence if $a+2b<1$ then $\chi(T^{\otimes m})\ge m^\alpha$ for every $\alpha<(1-a)/b$ (every $\alpha$ if $b=0$) and all large $m$, and in particular [[S0023]] holds. If $a\ge1$, the inequality is implied by $\chi(D^n_k)\ge1$ for large $n$ (the method gives nothing).

## Description

The two-parameter form of the reductions (route file §7). General principle ([[S0620]]): for a function $f(n,M)$ bounding $e^{\min}(V,\mathbf 1_{\Lambda_k})$ at the single dimension $M=\chi(D^n_k)$, one has $M\,(k\log_2n+2+\frac k2(f(n,M)+3))^k\ge(n/k)^k$. The power form takes $f=Cn^aM^b$; $\sup_kk(1-a)/(1+kb)=(1-a)/b$, which exceeds $2$ iff $a+2b<1$. Special cases: $a=0$ is [[S0626]] (for spans rather than $A_{01}$); a bound polynomial in the dimension restricted to $\dim V\le n^{2+\epsilon}$ is [[S0632]]. Remarks: a **linear** bound $a_{\max}\le Cn$ (round 28 route 01 Q 3.7) gives nothing; the qubit-only form ($b=0$, $a<1$) is false for $a_{\max}$ over all spans, by sieve towers $V_2^{\otimes m}$ ($2m$ on $5m$ qubits, [[S0125]]) and $V_4^{\otimes m}$ ($4m$ on $4m$ qubits, [[S0546]]), whose dimensions are exponential; for $e^{\min}$ of $0/1$ targets it is open. Sharpness of the method: if $f(n,M)\ge\frac2{k^2}nM^{-1/k}$ then $M=n^2$ satisfies the inequality, so at polynomial dimension the threshold depth is $n^{1-o(1)}$.

Referee notes (route 09). (i) The transfer for a general exponent $\alpha=k(1-a)/(1+kb)$ is [[S0303]] (or [[S0623]] with $\epsilon=\alpha-2$ when $\alpha>2$); [[S0302]], [[S0303]] added to `uses`. (ii) The value $a_{\max}(V_4^{\otimes m})=4m$ in the Remarks rests on [[S0546]] (rigidity of $V_4$, computed; status proved) together with [[S0124]] (a rigid factor is Pauli-pair-free, so $a_{\max}$ is additive) and [[S0123]] (rigidity of the power), not on the sub-additivity [[S0104]]. The Remarks are not part of the Statement, so these cards stay in `related`.

## Evidence

`attacks/round29-depth/01-general-k.md` §7, Theorem 7.1, Corollary 7.2, Remarks 7.3.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §5, §8: both cases of the minimum, $(1-a)/b>2\iff a+2b<1$, the $a\ge1$ clause and the sharpness remark checked; `uses` completed with S0302, S0303; $V_4$ citation note added). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
