---
id: S3874
aliases: [S3874]
kind: theorem
title: ambient-low subcriticality and phase-atom dichotomy on high-dimension leader pairs
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S3000, S3870, S3871, S4080]
related: [S3003, S2403, S2803, S2804, S3872]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md#thm-51, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N92.md]
superseded_by:
tags: [project-b, leader-pair, 4-overlap, kraft-inequality]
statement_sha: e09060cc8b9c87ff
---

## Statement

In the setting of [[S3870]], let $\{l_1,l_2\}$ be a leader pair with $e_1\ge e_{\mathrm{sh}}+3$, $d_{12}:=\dim A_{12}\ge T_*+\lceil\log_2M_{\mathrm{deep}}\rceil+7$ and $d_{12}\ge T_*+\lceil\log_2(16|L|+1)\rceil$. Let $\mathcal A\subseteq\mathbb F_2^n$ be the union of $\mathrm{Ov}_4(H_{\mathrm{deep}})$ and all slices $\Omega_{T,a}^\circ$ with $\dim A_{T,a}>T_*$. Then $|A_{12}\cap(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}},T_*)\setminus U_{\le T_*})|\le2M_{\mathrm{deep}}2^{T_*}\le2^{-6}|A_{12}|$, and for $Q=H_{12}^{\mathrm{odd}}$, for $Q=Q_{12}(-\zeta_{12})$, and, when $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$, for $Q=Q_{12}(\zeta_{12})$,
$$|Q\cap\mathcal A|\ \ge\ |Q|-\tfrac5{64}|A_{12}|.$$
In particular $|Q\cap\mathcal A|\ge\frac{27}{64}|A_{12}|$ if $Q=H_{12}^{\mathrm{odd}}$ is a hyperplane of $A_{12}$, and $|Q\cap\mathcal A|\ge\frac3{64}|A_{12}|$ if $Q$ is a nonempty even atom.

## Description

Successor of S3003 (all three clauses in one count).

What was wrong. S3003(3) has $\frac5{64}$. Its proof uses $|U_{\le T_*}\cap A_{12}|\le\frac1{32}|A_{12}|$, but the hypothesis $d_{12}\ge T_*+\lceil\log_2(16|L|+1)\rceil$ gives $\frac1{16}$, the value clause 2 uses. So the constant is $\frac18-\frac1{16}-\frac1{64}=\frac3{64}$; R11's padded gadget stays below $\frac5{64}$. Also "$a_{13}$ is one parity per $l_3$" is the false bullet of S3001; $\frac1{64}$ is already the two-parity bound, so nothing is lost. The number in the display of the Statement is the loss $\frac1{16}+\frac1{64}$, not the sealed lower bound.

Why $\mathcal A$ matters: by [[S3000]](2), the slices in $\mathcal A$ are eliminated at zero closure cost.

Proof. A point of $A_{12}$ in the ambient-low locus lies in $\Omega_{T,a}^\circ$ with $T_{\mathrm{deep}}(x)=T\supseteq\{l_1,l_2\}$ and $\dim A_{T,a}\le T_*$; there are at most $M_{\mathrm{deep}}$ such $T$ and two values of $a$. Also $|A_{12}\cap U_{\le T_*}|\le|L|2^{T_*}\le\frac1{16}|A_{12}|$. Let $x\in Q\setminus U_{\le T_*}$ off $\mathrm{Ov}_4(H_{\mathrm{deep}})$. By [[S2240]](1) and [[S3871]], $|T_{\mathrm{deep}}(x)|=2$ would force $e_{12}(\zeta)\le e_{\mathrm{sh}}$ for the phase $\zeta$ of $x$, which the hypotheses on $e_1$, $e_{\mathrm{diff}}$ exclude. So $T_{\mathrm{deep}}(x)$ is a triple $T\ni l_1,l_2$, and $x$ lies in a slice $\Omega_{T,a}^\circ$ ([[S2401]] for $b_{12}$), either in $\mathcal A$ or in the ambient-low locus. Hence $|Q\setminus\mathcal A|\le(\frac1{16}+\frac1{64})|A_{12}|$. Sizes: a hyperplane has $|Q|=\frac12|A_{12}|$; a nonempty even atom is the support of a nonzero degree-$\le2$ function on $H_{12}^{\mathrm{even}}$, so $|Q|\ge\frac18|A_{12}|$.

The third piece has $e_3=e_{12}(\zeta)$ by S3872. The route's dichotomy "$\frac{11}{32}$ or a large $l_3$" was not sealed and no card uses it.

## Evidence

W2-E-note section 6. Route 36 Theorem 5.1. S2804 is not used: the count above replaces it.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S3003.
- 2026-10-30 attacks/round36-referee/Z1-report.md: leaders and $b_{12}$ are S4080(1), (5).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N92.md`): Minor. Every count checked. $M_{\mathrm{deep}}$ is undefined in S3870, read $|H_{\mathrm{deep}}|$. The proof cites refuted S2401 for $b_{12}$; S4080(5), in `uses`, gives it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
