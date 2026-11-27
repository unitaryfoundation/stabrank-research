---
id: S4372
aliases: [S4372]
kind: proposition
title: Corank-1 fibre with a weight-2 or weight-4 relation and complementary Smith exponent at most 2 gives a_max at most 6
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S2462, S3794, S3795]
assumes: []
concludes: []
related: [S2904, S2902, S4163, S2107, S4370]
proofs: [attacks/round38-prove/P06-note.md#s2904]
referees: [attacks/round38-prove/referee-Q11.md]
superseded_by:
tags: [round38, single-flat, corank-1, mod2-fibre, successor]
lean:
statement_sha: 4bfc290b1ffad107
---

## Statement

Let $\tau_1,\dots,\tau_M$ be independent Clifford phases on $A$, normalised as in S2462, with $\mathrm{rank}\,N_{F_0}=M-1$ on $F_0=K$ and primitive integer nullvector $w_0$ of $N^{\mathbb R}_{F_0}$ with $(w_0)_{l_*}=\pm1$. Let $\epsilon_0$ be the largest $2$-adic Smith exponent of the columns $l\ne l_*$ of $N^{\mathbb R}_{F_0}$. If $\epsilon_0\le2$ and $w_0$ is $\pm(e_a-e_b)$ or $\pm(e_a+e_b-e_c-e_d)$ with distinct indices, then $a_{\max}(V)\le6$.

## Description

Successor of S2904, for the part of its clause 2 that holds. What was wrong with the root.

- Clause 2 places $\varpi^4c'$ in $L_{\rm char}(V)$, a lattice S2162 defines for real patterns only, and proves it by S2900(3), which is false since rays on $K$ need not lift to $A$. Without $\epsilon_0\le2$ no $\varpi^4$ on $c'$ is available.
- Clause 3 claims $2\overline\Lambda_a\subseteq\Lambda_a$ on every non-$H_4$ fibre. As sealed it fails at rank 5, because the exception for $H_4$-extended fibres was dropped: the note gives an $M=7$ family with $\rho_{\max}=5$ and a fibre of Smith exponents $(0,1,1,1,2)$. Its final claim rests on refuted cards and has no proof.
- Clause 1 is S2902.

Proof: on $K$, $t'=t-\gamma S$ agrees with $t$ and has $c'_{l_*}=0$, and the columns $l\ne l_*$ are independent, so $2^{\epsilon_0}c'\in R^M$ and $\varpi^4c'\in R^M$ for every $t\in L_V$. Then S3794 and S3795 apply with $a=l_*$.

The cases with $\epsilon_0=3$ stay open: they are in S2107, and S3794 still reduces the weight-2 one to $\varpi^4t'\in L_S(V)$.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S2904.
- `attacks/round35-repair/referee-X3.md`, `attacks/round35-repair/W3-E-report.md`.

## History

- 2026-10-31 created in round 38 by agent P06, successor of S2904.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q11.md`): Correct. Smith form on $K$ gives $\varpi^4c'\in R^M$; $\gamma w_0=c_a(e_a-e_b)$ is S3794's $t'$; relabelling gives S3795's hypotheses exactly; $S\vert_K=0$ since $x_0=0$. |
- 2026-10-31 Created in round 38 as the successor of S2904: corank-1 fibre, weight 2 or 4 relation, $\epsilon_0\le2$; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
