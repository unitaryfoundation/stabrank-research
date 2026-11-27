---
id: S3641
aliases: [S3641]
kind: theorem
title: Cubic-budget ambient-pruned closure inequality with the jump 4-cell and Ov5 remainder
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S2940, S3640, S2260]
assumes: []
concludes: []
related: [S3284, S3302, S3281, S3304, S3271, S3569, S2947, S2955]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round36-referee/referee-N104.md]
superseded_by:
tags: [dicke-layer, 4-cell, jump-cell, slicing, closure]
lean:
statement_sha: c99e38ce1554331d
---

## Statement

In the setting of S3640 put $M_d=|H_{\mathrm{deep}}|$ and let $d_3\ge T+3$ be an integer. Let
$$\mathcal J_4(d_3):=\bigcup\big\{\Omega^\circ_{Q,a}:\ Q\in\tbinom{H_{\mathrm{deep}}}4,\ a\in W_Q,\ \dim A_{Q,a}\le T,\ \dim A_S>d_3\ \ \forall S\in\tbinom Q3\big\}$$
and $\mathcal E(d_3):=\mathcal J_4(d_3)\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})\subseteq\mathbb F_2^n$. Then
$$\binom nk\le|L|\,D_k(T)+\binom{M_d}3D_k(d_3)+h_{\mathcal E(d_3)}(k),$$
with $D_k$ as in S0041 and $h$ the Hilbert function of S0047.

## Description

Successor of S3284(2),(3) and of S3302(4), the master inequality those cards aimed at, with every charge correct. What changed:
- $D_k(d)=\sum_{j\le k}\binom dj$, so at $k=7$ and $d_3=O(\log n)$ the budget is $O(M^3(\log n)^7)$, not $O(M^3(\log n)^3)$. The degree-$\lfloor k/2\rfloor$ bound "by S2140" is false: a $d$-subcube has $\binom dk$ layer points.
- The threshold is the one of S2941(3), and survival is decided by the ambient flat $A_{Q,a}$ (S3640).
- Low triples absorb every ambient-low 3-cell and every 4-cell containing them. The extra fibre count $2\binom M3$ of S2955 and the pair budget are not needed.
- Conditions (iii) hub-irregular and (iv) non-domino of S3284 are dropped, and the $e_{\mathrm{cut}}=2$ branch with them. S3025(1) is a local inequality for layer points of $A_{12}$; taking a hub cell out of the exceptional set needs the web identity at its off-layer points, and no card supplies it. The sound part of (iv) is S3651. The $e_{\mathrm{cut}}=2$ cards S3088-S3090, S3093 were found Wrong by referee R15; $T_*(2)$ of S3093 is a hull parameter, not a closure threshold.

Each $Q$ in $\mathcal J_4(d_3)$ has $\dim A_Q\le T+3$ and all triples above $d_3$, so it is a jump cell of S3569 with $(T_3,T_4)=(d_3,T+3)$. This is the sound part of S3281(1),(2), kept as a remark because it is two lines of dimension count. By S3569 no argument that sees only the supports can bound the remainder: $O(n^2\log n)$ subcubes realize jump cells exhausting $\Lambda_7$.

The last term is a Hilbert count of a subset of $\mathbb F_2^n$. It is not the layer count $|\mathcal E(d_3)\cap\Lambda_k|$; compare the remark on S3103 in the Description of S3642.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 2, Theorem 2.1: apply S3640 with $E=U_{\le T}\cup\bigcup_{\dim A_S\le d_3}A_S\cup\mathcal E(d_3)$. The absorption $A_Q\subseteq A_S$ is the sound clause S2947(2), restated by a one-line inclusion, so this card does not depend on S2947, whose clause 3 referee R08 found Wrong.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Successor of S3284(2),(3) and S3302(4).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N104.md`): Correct. Theorem 2.1 is the sealed text. $\mathcal R_3,\mathcal R_4\subseteq B\cup\mathcal J_4(d_3)$ checked; S3640 applies; subadditivity gives every charge. Codimension step needs S2260 (`uses` fix only). |
- 2026-10-31 Per attacks/round36-referee/referee-N104.md, the codimension step needs $\lambda_l$ affine, stated in S2260 and not in sealed S2940; effective status is unchanged.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
