---
id: S3830
aliases: [S3830]
kind: proposition
title: k = 3 stratified 3-overlap bound by the exact layer identities
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2561, S2700, S2721, S3829]
assumes: []
concludes: []
related: [S2726, S3828]
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round37-referee/referee-R28.md]
superseded_by:
tags: [Dicke, high-deep-locus, overlap, origin-dichotomy, layer-3, successor]
lean:
statement_sha: e75f2ee612934351
---

## Statement

In the notation of [[S3829]] at $k=t=3$, $\mu\ge3$, with $P$ as in [[S2700]], $N_r^{\mathrm{odd}}$ as in [[S2561]], and $b_T$ the right-hand side of a parity system of $A_T$:
$$\begin{aligned}
\binom\mu3|Y|\ &\le\sum_{T\in\mathcal N_3^{(0)}}\left(\binom{s_0(A_T)}3+s_0(A_T)P(A_T)+N_3^{\mathrm{odd}}(A_T)\right)\\
&\quad+\sum_{T\in\mathcal T_3^{(1)}}\left(s_1(A_T)\binom{s_0(A_T)}2+\binom{s_1(A_T)}3+s_1(A_T)\sum_{v\notin\{0,b_T\}}\binom{s_v(A_T)}2\right)\\
&\quad+\sum_{T\in\mathcal N_3\setminus\mathcal N_3^{(0)}}\big(s_0(A_T)N_2^{\mathrm{odd}}(A_T)+N_3^{\mathrm{odd}}(A_T)\big).
\end{aligned}$$

## Description

The display of clause 2 of the deprecated [[S2726]]. Each $x\in Y$ lies in $A_T$ for at least $\binom\mu3$ tuples $T\in\mathcal N_3$. Evaluate $|A_T\cap\Lambda_3|$ by [[S2700]](1) when $T\in\mathcal N_3^{(0)}$ and by [[S2700]](2) otherwise, where $0\notin A_T$, with $s_b=s_1$ ([[S2721]](1)) and $P_b=N_2^{\mathrm{odd}}$. On $T\notin\mathcal T_3^{(1)}$ the terms with $s_1$ vanish.

The root's last sentence is [[S3828]], which bounds each term of the third sum by $\frac38s_{\max}(A_T)\binom n2$. The route's proof of that sentence is invalid; it used the false link of [[S2723]] and said nothing on $\mathcal T_3^{(1)}$.

## Evidence

Route 22, Theorem 6.1(2). Display checked by `attacks/round35-repair/referee-R06.md`.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2726, clause 2.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R28.md`): Correct. Double count over $\mathcal N_3$, S2700(1) where $0\in A_T$, S2700(2) otherwise, $P_b=N_2^{\mathrm{odd}}$, $s_b=s_1$. Both identities rederived by hand. |
