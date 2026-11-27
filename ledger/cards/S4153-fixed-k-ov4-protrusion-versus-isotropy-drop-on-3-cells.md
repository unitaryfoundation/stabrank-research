---
id: S4153
aliases: [S4153]
kind: theorem
title: Fixed-k outside-layer 4-overlap protrusion versus isotropy dimension drop on 3-cells with the corrected range of c
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S2860, S4090, S4152]
assumes: []
concludes: []
related: [S2862, S2863, S3683]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round36-referee/referee-N13.md]
referees: [attacks/round36-referee/referee-N81.md]
superseded_by:
tags: [round36, dicke-state, fixed-k, outside-layer-protrusion, symplectic-isotropy, 3-cell, 4-overlap-forcing]
lean:
statement_sha: 71431cb237f54a1b
---

## Statement

Fix $k \ge 3$ and let $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with cutoff $T_* \ge k$. Let $l_1, l_2, l_3$, $r_{12}$, $\gamma$ and $c$ be as in `S4152`, and let $d_{123} := \dim A_{123}$ satisfy
$$d_{123} \ge T_* + \lceil\log_2(16|L|)\rceil \qquad \text{and} \qquad 2^{d_{123}} \ge 16\, D_k(d_{123}).$$
Then at least one of the following holds:
1. **(Isotropy drop):** $c \ge r_{12} + \gamma$, so $\dim A_{123} \le \dim A_{12} - r_{12}$.
2. **(Protrusion):** $c < r_{12} + \gamma$, and
   $$\bigl|\bigl(A_{123} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{4}|A_{123}| - D_k(d_{123}) - |L|2^{T_*} \ge \frac{1}{8}|A_{123}|$$
   (and $\ge \frac{1}{4}|A_{123}|$ when $r_{12} \ge c + 2$). Consequently there is $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ with $A_{1234} := A_{l_1} \cap A_{l_2} \cap A_{l_3} \cap A_{l_4} \ne \emptyset$ and
   $$\mathrm{codim}_{A_{123}}(A_{1234}) \le \bigl\lceil\log_2(|H_{\mathrm{deep}}| - 3)\bigr\rceil + 3.$$

## Description

Successor of refuted S2862. The sealed alternatives miss $c = r_{12}$ with $\ell_{12}$ non-constant on $A_{12}$: alternative 1 needs $c \ge r_{12} + 1$ and alternative 2 needs $c < r_{12}$. Counterexample in `attacks/round36-referee/referee-N13.md`: $k = 3$, $n = 20$, $T_* = 3$, a zero-sum family with phases $1$, $i^{x_1}$, $(-1)^{x_1}$ on $\mathbb{F}_2^{20}$, so $c = r_{12} = 0$ and $\ell_{12} = x_1$. The bound in alternative 2 is true on the wider range $c < r_{12} + \gamma$. The side condition on $l_3$ of the sealed text is gone, since S4152 has none.

Proof. Let $X$ be as in S4152. The claim is $|A_{123} \setminus X| \ge \frac{1}{4}|A_{123}|$ when $c < r_{12} + \gamma$, and $\ge \frac{3}{8}|A_{123}|$ when $r_{12} \ge c + 2$.

- If $c < r_{12}$ this is S4152(2).
- If $c = r_{12}$ and $\gamma = 1$: when $\ell_{12}$ is non-constant on $A_{123}$, one fibre lies outside $X$ (S4152(1)), which is half. When $\ell_{12}$ is constant on $A_{123}$, then $\operatorname{dir}(A_{123}) \le W_{12}^0$ has codimension $r_{12} - 1$ in $W_{12}^0$, so S2860(2) gives rank at least $2$ on $\operatorname{dir}(A_{123})$. Then either $\ell_{12}$ is the wrong constant and $X = \emptyset$, or the opposite level set of $\beta_{12} \oplus \ell'_\delta$ has density at least $\frac{1}{4}$.

A point of $A_{123} \setminus X$ lies in $U_{\le T_*}$ or $\operatorname{Ov}_4(H_{\mathrm{deep}})$. By S4090(1), $|A_{123} \cap \Lambda_k| \le D_k(d_{123}) \le \frac{1}{16}|A_{123}|$; and $|A_{123} \cap U_{\le T_*}| \le |L|2^{T_*} \le \frac{1}{16}|A_{123}|$. Subtracting gives the display. Pigeonhole over the fourth deep piece gives $l_4$.

`uses`: S0065 and S2140 are never invoked. S2240, S2342 and S2400 to S2403 reach this card only through S4152.

## Evidence

Route 29 Theorem 3.1, whose proof sees the case $c = r_{12}$ but whose sealed text does not. Repair: `attacks/round36-referee/referee-N13.md`, sections 2 and 4.

## History

- 2026-10-30 created in round 36 by agent Z8 as the successor of S2862.
- 2026-10-30 Created as successor of S2862: second alternative widened to $c<r_{12}+\gamma$, which closes the dichotomy; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N81.md`): Correct. Alternatives exhaustive by construction. The case $c=r_{12}$, $\gamma=1$ checks in both sub-cases; all constants and the pigeonhole on $l_4$ check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
