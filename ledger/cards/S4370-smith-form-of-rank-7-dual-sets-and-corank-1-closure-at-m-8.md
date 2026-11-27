---
id: S4370
aliases: [S4370]
kind: proposition
title: Smith form of rank-7 dual sets by hand and corank-1 congruence closure at M=8
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S2462, S3403]
assumes: []
concludes: []
related: [S3406, S2162, S2901, S3402, S2107]
proofs: [attacks/round38-prove/P06-note.md#s3406]
referees: [attacks/round38-prove/referee-Q11.md]
superseded_by:
tags: [round38, single-flat, corank-1, smith-normal-form, m8, successor]
lean:
statement_sha: 687a74ede405f80b
---

## Statement

1. Let $z=(z_2,\dots,z_7)\in\mathbb Z^6$ have an odd entry, let $P_z=\{p\in\{0,1\}^6:\sum_lp_lz_l\equiv0\pmod8\}$, and let $N_{P_z}$ have rows $(1,(-1)^{p_2},\dots,(-1)^{p_7})$, $p\in P_z$. If $\mathrm{rank}\,N_{P_z}=7$, then the $2$-adic Smith exponents of $N_{P_z}$ are $(0,1,1,1,1,1,4)$.

2. Let $V$ be spanned by $8$ independent Clifford phases on $A$, normalised as in S2462, with $\mathrm{rank}\,N_{F_0}=7$ on $F_0=K$, primitive integer nullvector $w_0$ of $N^{\mathbb R}_{F_0}$, $l_*$ with $(w_0)_{l_*}$ odd, $S=\sum_l(w_0)_l\tau_l$, and let $\epsilon_0\in\{1,2\}$ be the largest $2$-adic Smith exponent of the columns $l\ne l_*$ of $N^{\mathbb R}_{F_0}$. For $t=\sum c_l\tau_l\in L_V$ put $\alpha=c_{l_*}/(w_0)_{l_*}$. Then $\varpi^{2\epsilon_0-1}\alpha S\in R^A$, and $\varpi^{2\epsilon_0-2}\alpha\big(S(x_a+y)-S(x_a+y')\big)\in R$ for all $a\in W$, $y,y'\in K$. If moreover $S$ has a non-zero value of valuation at most $7-2\epsilon_0$, or a non-zero difference within one fibre of valuation at most $8-2\epsilon_0$, then $a_{\max}(V)\le e_B(V)\le6$.

## Description

Successor of S3406. Its clause 2 is false as written: it puts $\varpi^4\mathbf 1_Kt'$ in $L_S(V)$, but $\mathbf 1_Kt'$ need not lie in $V$. The note gives an explicit family: seven distinct characters of $\mathbb F_2^3$ and $\tau_8=i^s\tau_7$ on $\mathbb F_2^3\times\mathbb F_2$, with $t=\tau_1$. Clauses 1 and 3 of the root are true and are the two clauses here.

Clause 1 no longer needs the script of route 08. If $\tilde z=(-\sum z_l,z_2,\dots,z_7)$ then $N\tilde z\equiv0$ modulo $16$ with $\tilde z$ primitive, so the top exponent is at least $4$. A nonsingular $7\times7$ row-submatrix has $|\det|=2^6|D|$ with $D$ a non-zero $6\times6$ $0/1$ determinant, $|D|\le9$ (Williamson 1946), so its exponents sum to at most $9$. With the first exponent $0$ and the others at least $1$, this forces all values, and row-submatrices can only raise exponents. So the statement holds for each of the 37 sets of S2162, S2901(1), and for any rank-7 $P_z$.

Clause 2 is S3403 applied with $2^{\epsilon_0}c'\in R^8$, which holds because the columns $l\ne l_*$ are independent on $K$ and $t'=t$ there.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S3406.
- `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`, Proposition 6.1.

## History

- 2026-10-31 created in round 38 by agent P06, successor of S3406.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q11.md`): Correct. (1): $\tilde z$ gives top exponent at least 4, Williamson gives exponent sum at most 9, row lattices pass this to $N$. (2): independence on $K$ gives $2^{\epsilon_0}c'\in R^8$, then S3403(1),(2); valuations check. |
- 2026-10-31 Created in round 38 as the successor of S3406: Smith form of rank-7 dual sets by hand, corank-1 closure; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
