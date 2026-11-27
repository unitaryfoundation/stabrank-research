---
id: S4070
aliases: [S4070]
kind: lemma
title: Real and imaginary parts decouple on a mod-2 fibre of a single flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2462]
assumes: []
concludes: []
related: [S2900, S4071, S2902, S2904]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, mod2-fibre, real-imaginary-decoupling, successor]
lean:
statement_sha: b765a571d0aea089
---

## Statement

In the setting of [[S2462]], with $R$ as in [[S0100]], let $t=\sum_{l=1}^Mc_l\tau_l$ with $c\in\mathbb Q(i)^M$ and $t\in R^A$. For $a\in W$ write $D_ac=x(a)+iy(a)$ with $x(a),y(a)\in\mathbb Q^M$. Then for every $z\in K$,
$$\big(N_{F_a}^{\mathbb R}x(a)\big)(z)=\mathrm{Re}\,t(x_a+z)\in\mathbb Z_{(2)},\qquad\big(N_{F_a}^{\mathbb R}y(a)\big)(z)=\mathrm{Im}\,t(x_a+z)\in\mathbb Z_{(2)}.$$
Moreover, if $c=x+iy$ with $x,y\in\mathbb Q^M$, $a_l=\ell_l(x_a)$ and $s_l(a):=(-1)^{q_l(x_a)}$, then $x_l(a)=s_l(a)x_l$, $y_l(a)=s_l(a)y_l$ when $a_l=0$, and $x_l(a)=-s_l(a)y_l$, $y_l(a)=s_l(a)x_l$ when $a_l=1$.

## Description

Clauses (1) and (2) of S2900, unchanged. They are what S2902 and S3882 use. S2900 is false only in clause (3): a ray on $K$ need not lift to $A$ (`attacks/round35-repair/W3-E-report.md`). This card holds the true clauses so that their users need not cite S2900.

Proof. S2462(1) gives $t(x_a+z)=(N_{F_a}^{\mathbb R}D_ac)(z)$. The matrix $N_{F_a}^{\mathbb R}$ is real, so taking real and imaginary parts gives the display, and the real and imaginary parts of an element of $R=\mathbb Z_{(2)}[i]$ lie in $\mathbb Z_{(2)}$. The last sentence is $\tau_l(x_a)=i^{a_l}s_l(a)$.

## Evidence

- `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md`, Lemma 1.1(1), (2), and proof.
- `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md` passed the same text as S2900. `attacks/round35-repair/referee-X3.md`: clauses 1, 2, 4 of S2900 not at issue. Rechecked by hand by agent W3-E.

## History

- 2026-10-30 created in round 35 by agent W3-E, successor of S2900(1), (2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. $t(x_a+z)=(N^{\mathbb R}D_ac)(z)$ with $N^{\mathbb R}$ real, and $R=\mathbb Z_{(2)}[i]$; the sign rules are $\tau_l(x_a)=i^{a_l}s_l(a)$. Route 31 Lemma 1.1(1),(2). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
