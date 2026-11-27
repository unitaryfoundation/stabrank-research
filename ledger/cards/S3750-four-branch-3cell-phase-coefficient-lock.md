---
id: S3750
aliases: [S3750]
kind: lemma
title: Four-branch phase and coefficient lock on varpi^3-normalized pure deep 3-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342]
assumes: []
concludes: []
related: [S3461, S3081, S2401, S2681, S2682, S3000, S3085, S3086]
proofs: [attacks/round35-repair/succ-10-12-note.md, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-21]
referees: [attacks/round36-referee/referee-N18.md]
superseded_by:
tags: [2-adic, 3-cell, phase-lock, coefficient-lock, unit-pivot, successor]
lean:
statement_sha: 878d4f67df6a68a3
---

## Statement

In the setting of `S2240` (an exact decomposition $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $T_*\ge k$, $e_{\mathrm{sh}}\ge0$, with $L$, $H$, $U_{\le T_*}$, $H_{\mathrm{deep}}$ as there), write $e_l=-v_\varpi(c_l)$ and $C_T^{\mathrm{deep}}=\bigcap_{l\in T}A_l\setminus\bigcup_{l'\in H_{\mathrm{deep}}\setminus T}A_{l'}$. Let $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ with $e_{l_1}=e_{l_2}=:e_1>e_3:=e_{l_3}\ge e_{\mathrm{sh}}+3$, put $\delta:=e_1-e_3$, and suppose $c_{l_j}=\varpi^{-e_{l_j}}(1+\varpi^3r_{l_j})$ with $r_{l_j}\in R$ for $j=1,2,3$. Let $\zeta\in\mu_4$ be such that
$$\Omega_{T,\zeta}:=\{x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}:\tau_{l_2}(x)=\zeta\,\tau_{l_1}(x)\}\ne\emptyset.$$
Then $\zeta=-1$ if $\delta\ge3$, $\zeta=+1$ if $\delta=2$, and $\zeta\in\{+i,-i\}$ if $\delta=1$. Moreover $\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\in R^\times$, and if $\eta\in\mu_4$ is the unique element with $\eta\equiv-\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\pmod{\varpi^3R}$, then $\tilde c:=c_{l_3}+\bar\eta(c_{l_1}+\zeta c_{l_2})\in\varpi^{-e_{\mathrm{sh}}}R$ and for every $x\in\Omega_{T,\zeta}$,
$$\tau_{l_3}(x)=\eta\,\tau_{l_1}(x),\qquad \sum_{j=1}^3c_{l_j}\tau_{l_j}(x)=\tilde c\,\tau_{l_3}(x).$$

## Description

Corrected form of the 3-cell clause of S3461 and of clauses 1, 3, 4 of S3081. It is route 40 Theorem 2.1 with every piece $\varpi^3$-normalized and the explicit table of $\eta$ replaced by its definition.

What was wrong. S3461(2) gave the $\delta=2$ atom as $\tau_{l_2}=-\tau_{l_1}$ (the truth is $+\tau_{l_1}$), claimed $\tilde\lambda_{l_2}\oplus\tilde\lambda_{l_1}=0$ on both atoms (at $\delta=1$ the ratio is $\pm i$, parity 1), and claimed $\delta\in\{1,2\}$ on every active deep 3-cell (without a co-lock of the leaders $\delta\ge3$ occurs). S3081(2) has a false table of $\eta_b$ and only a mod-$\varpi^2$ normalization; R14 refutes it and notes that clauses 1, 3, 4 hold.

What changed. $\delta\ge3$ is a branch, not excluded. $\eta$ is defined by a congruence, so nothing depends on a closed formula. The hypothesis $e_3\ge e_{\mathrm{sh}}+3$ and normalization of all three pieces are explicit. Corollary: at most two of the four relative parity classes of $(\tilde\lambda_{l_2}\oplus\tilde\lambda_{l_1},\tilde\lambda_{l_3}\oplus\tilde\lambda_{l_1})$ meet the cell, and only at $\delta=1$.

Proof. Three short steps, using only the ambient congruence of S2240(1) and the bijection of S2342(1): reduce the 3-term congruence mod $\varpi^3$ after scaling by $\varpi^{e_1}$ (value of $\zeta$), then after scaling by $\varpi^{e_3}$ (value of $\eta$), then substitute (value of $\tilde c$).

Use. S3085 and S3086 need only this card and S2342 (R14, R15), so they can be re-pointed here and off S3081, S3084, S3080. The pure 3-cell locus outside $\mathrm{Ov}_4$ is what the unit-pivot forest elimination acts on.

## Evidence

- Proof: `attacks/round35-repair/succ-10-12-note.md`, section 1.
- Route: `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md`, section 2, equations (2.1)-(2.5), found correct by `attacks/round35-repair/referee-R14.md`.

## History

- 2026-10-30 created in round 35 by agent succ-10-12 as successor of S3461 (clause 2) and carrier of the true clauses of S3081.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N18.md`): Correct. Reductions mod $\varpi^3$ at scales $\varpi^{e_1}$, $\varpi^{e_3}$ redone; every clause follows from S2240(1), S2342(1). Hypotheses $e_3\ge e_{\mathrm{sh}}+3$ and three-piece normalization are sealed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
