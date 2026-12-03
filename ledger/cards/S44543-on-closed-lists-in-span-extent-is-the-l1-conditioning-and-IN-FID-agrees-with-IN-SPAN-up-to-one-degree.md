---
id: S44543
aliases: [S44543]
kind: theorem
title: on a linearly independent closed list, in-span extent is the l1 conditioning of the list coefficients, between 1/lambda_min and k/lambda_min, so IN-FID and IN-SPAN agree there up to one degree
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S42120-in-span-fidelity
uses: [S43820, S44541]
related: [S44540, S43822, S43821]
proofs: [attacks/auto-S42120-in-span-fidelity/README.md#01-in-span-fidelity]
referees: [attacks/auto-S42120-in-span-fidelity/referees.md#04-referee-s44543]
superseded_by:
tags: [conditioning, superspace, barrier]
lean:
statement_sha: 9f1738d561ecfe6e
---

## Statement

Let $\phi_1,\dots,\phi_k$ be a linearly independent list of unit stabilizer states that is closed in the sense of [[S43820]], with span $W$, Gram matrix $G$ and $\lambda=\lambda_{\min}(G)$. Let $\xi_W$ be the in-span extent of [[S44541]] and $\rho(W)=\max_{c\ne0}\|c\|_1^2/(c^*Gc)$. Then:

1. $\xi_W(\sum_ic_i\phi_i)=\|c\|_1^2$ for every $c\in\mathbb C^k$;
2. $\sup_{0\ne v\in W}\xi_W(v)/\|v\|^2=\rho(W)$, and $\lambda^{-1}\le\rho(W)\le k\lambda^{-1}$.

Consequently:
- if $\lambda<A^{-1}k^{-C}$, the list refutes [[S44540]] with constants $(A,C)$;
- if [[S44540]] holds with constants $(A,C)$, every such list has $\lambda\ge A^{-1}k^{-C}$.

## Description

**Proof** (`attacks/auto-S42120-in-span-fidelity/README.md#01-in-span-fidelity`, Theorem 5).
- Closedness: the stabilizer states in $W$ are the $\phi_i$ up to phases, so any decomposition over them collects into coefficients on the $\phi_i$ without increasing the $\ell^1$ norm.
- Independence: those coefficients are $c$.
- The bounds on $\rho$ come from $\|c\|_2\le\|c\|_1\le\sqrt k\|c\|_2$ and the eigenvector for $\lambda$.
- The consequences use [[S44541]](1).

**Use.** IN-FID is weaker than IN-SPAN only on spans that hold stabilizer states beyond their spanning list. On closed lists the two are the same question up to one degree. So conditioning counterexamples among closed lists (for instance word lists over the closed pair of [[S43821]]) are counterexamples to both.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S42120, PR 141); awaiting a referee.
- 2026-12-03 fresh-context referee `04-referee-S44543.md`: Correct, with no required fixes. It checked closedness, the collection of the $\ell^1$ norm, independence, the identity with $\rho(W)$ (attained since $\lambda>0$), both bounds and both consequences, which lose no degree.
  - Optional fixes: the proof file now writes $S(W)\subseteq\{\theta\phi_i\}$, and notes that for $k=1$ (outside the $k\ge2$ of [[S43820]]) every list is closed. The quantity $\rho(W)$ depends only on $W$, because the list is determined by $W$ up to order and phases.
  - Status set to refereed.
