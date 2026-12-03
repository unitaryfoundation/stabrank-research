---
id: S44900
aliases: [S44900]
kind: theorem
title: barrier - a closed list of 15 stabilizer states on 4 qubits forces exponent C >= 2.55 in IN-SPAN and C >= 3.46 in IN-FID, so neither in-span route gives rank-extent of degree 3
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-product-in-span-bases
uses: [S0001, S44220]
related: [S43822, S44540, S43823, S44541, S43110, S42120, S43820]
proofs: [attacks/auto-S43822-product-in-span-bases/README.md#01-exponent-barrier]
referees: [attacks/auto-S43822-product-in-span-bases/referees.md#02-referee-s44900]
superseded_by:
tags: [conditioning, barrier, computation]
lean:
statement_sha: 0e113fcbe749ef88
---

## Statement

Call a list of unit stabilizer states closed as in [[S44220]]. For a linearly independent list with Gram matrix $G$ and a nonzero $a\in\mathbb C^k$, put $R(a)=\|a\|_1^2/(a^*Ga)$.

1. Let $L$ be a linearly independent closed list of $k\ge2$ unit stabilizer states with $\lambda=\lambda_{\min}(G)$. If [[S43822]] (IN-SPAN) holds with constants $(A,C)$, then $C\ge\log(1/\lambda)/\log k$. If [[S44540]] (IN-FID) holds with constants $(A,C)$, then $C\ge\log R(a)/\log k$ for every nonzero $a$.
2. The 15 four-qubit states of `attacks/auto-S43822-product-in-span-bases/witness-k15.txt` form a linearly independent closed list with $\lambda_{\min}(G)\le0.0009953$, and the vector $a$ printed in `verify-k15.log` has $R(a)\ge11773$.
3. Consequently IN-SPAN requires $C\ge2.55$ and IN-FID requires $C\ge3.46$.

## Description

**Proof** (`01-exponent-barrier.md`).
- (1) A closed list's only in-span stabilizer bases are the list itself up to order and phases. With $u_i=a_i/|a_i|$ (or $u_i=1$ where $a_i=0$), the vector $v\propto\Phi G^{-1}u$ has fidelity exactly $1/(u^*G^{-1}u)$ with every list element. Cauchy–Schwarz in the $G$-inner product gives $u^*G^{-1}u\ge|u^*a|^2/(a^*Ga)=R(a)$. Tensor powers $L^{\otimes m}$ are closed with Gram matrix $G^{\otimes m}$ ([[S44220]] part 2). Apply the hypotheses to $L^{\otimes m}$, a list of $k^m$ states, and let $m\to\infty$. NORM-BASED.
- (2) This is an exhaustive computation over all 36720 four-qubit stabilizer states.
  - The 15 list states are the only stabilizer states within $10^{-8}$ of the span (residual $6\times10^{-16}$); the next nearest is at distance $0.0062$.
  - $\lambda_{\min}=0.000995250$, so $\log_{15}(1/\lambda)=2.5526$.
  - $R(a)=11773.57$ for the printed $a$ (found as $a=G^{-1}u$ by coordinate ascent over phases $u$), so $\log_{15}R=3.4614$.

**What it closes.**
- Through [[S43823]], IN-SPAN gives rank-extent of degree $C+1\ge3.55$. Through [[S44541]] part 2, IN-FID gives degree $C\ge3.46$.
- So neither in-span route can give rank-extent of degree 3 ([[S43110]]), which would reach the goal S43105.
- More precisely, by the Description of [[S43110]], rank-extent of degree $C$ reaches $c_T\ge0.07$ through S42121(2) only when $C\le3.2635$. Both $3.46$ and $3.55$ exceed this, so neither in-span route reaches S43105 this way at any degree it can give.
- Polynomial rank-extent ([[S42120]]) and the degree-16 cards are untouched.
- This improves $C\ge1$ of [[S44220]] part 5.
- The bound concerns in-span decompositions only. The global extent of $v$ may use stabilizer states outside the span.

## Evidence

- Script: `attacks/auto-S43822-product-in-span-bases/verify_witness.py`, which imports the stabilizer-state generator from `attacks/auto-S43822-product-in-span-bases/check_closed.py`.
- Log: `attacks/auto-S43822-product-in-span-bases/verify-k15.log`.
- Witness: `attacks/auto-S43822-product-in-span-bases/witness-k15.txt`.
- Search: `attacks/auto-S43822-product-in-span-bases/inspan_search.py`, annealing over closed lists at $n=4$. The best $\log_2(1/\lambda)$ found for $k=3,\dots,15$ is $1.66, 2.13, 2.57, 3.32, 4.07, 4.52, 4.98, 5.22, 5.82, 7.75, 8.08, 8.90, 9.97$.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 153); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S44900.md`: Correct, with no required fixes.
  - It checked Lemma 1, the tensor-power limit and the computation's margins, and re-proved the closedness of tensor products independently.
  - It could not open S44540 and covered both readings of IN-FID, fidelity and in-span extent. The Statement of S44540 is the squared-fidelity form $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$, one of those two.
  - Its optional fix, the 3.2635 threshold remark from S43110, is applied.
  - Status set to refereed.
