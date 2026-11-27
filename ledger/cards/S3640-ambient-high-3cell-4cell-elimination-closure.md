---
id: S3640
aliases: [S3640]
kind: theorem
title: Ambient-high 3-cell and 4-cell elimination, closure of the layer off the ambient-low locus and Ov5
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S0420, S0425, S2240, S2260, S2343, S2462, S2940, S2941, S4170]
assumes: []
concludes: []
related: [S3280, S3284, S3302, S3000, S2941, S2942, S3260, S3262]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [dicke-layer, zero-crosstalk, ambient-subflat, 4-cell, closure]
lean:
statement_sha: c31394e83a926b19
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$, $n\ge k\ge2$, let $e_{\mathrm{sh}}\ge0$, $a_N=\lceil\log_2\binom nk\rceil$ and $T:=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+7)\rceil$. Define $L,H,U_{\le T},H_{\mathrm{sh}},H_{\mathrm{deep}}$ at cutoff $T$ as in S2240, and $W_S,A_{S,a},\Omega^\circ_{S,a}$ at $T_*=T$ as in S2940. For $m\in\{3,4\}$ let
$$\mathcal R_m:=\bigcup\big\{\Omega^\circ_{S,a}:\ S\in\tbinom{H_{\mathrm{deep}}}m,\ a\in W_S,\ \dim A_{S,a}\le T\big\}\subseteq\mathbb F_2^n.$$
Then every subset $E\subseteq\mathbb F_2^n$ containing $U_{\le T}\cup\mathcal R_3\cup\mathcal R_4\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})$ satisfies $\Lambda_k\subseteq\mathrm{cl}_k(E)$, hence $\binom nk\le h_E(k)$, with $\mathrm{cl}_k$ and $h_E(k)$ the closure and Hilbert function of S0047.

## Description

Successor of S3280(2),(3), and the sound core of the claim in S3284 and S3302(2) that high 4-cells go at zero cost. S3280 tried to prove this through a phase identity on $A_{Q,a}$, $\sum c_{l_r}i^{\lambda_{l_r}}=C_{Q,a}i^{\lambda_{l_1}}$, which is false: S2940(4) leaves a non-constant quadratic sign on the fibre, and with the affine $\lambda_l$ of S2260 a parity $a_r=1$ gives a ratio $\pm i$, not $-1$. No identity on the ambient flat is needed. As in S3000(2), the replacement coefficients of S2941(1) are solved on the punctured fibre $\Omega^\circ_{S,a}$ only, and the correction is then supported on the whole flat $A_{S,a}$. S2940 and the set identity of S3260(1) show it touches nothing else outside $U_{\le T}\cup\mathrm{Ov}_5$.

So the Low-Hull / High-Flat gap on $\mathrm{Ov}_4\setminus\mathrm{Ov}_5$ closes at the threshold of S2941(3): since $\dim F_*(S,a)\le\dim A_{S,a}$, this card implies S2941(3). At $k=7$ the sealed threshold $a_N+25+e_{\mathrm{sh}}$ of S3280 reaches this one only at $e_{\mathrm{sh}}=0$; for $e_{\mathrm{sh}}\ge1$ it is below what depth $e_{\mathrm{sh}}+4$ requires.

Caution. All sets are subsets of $\mathbb F_2^n$ and $h_E(k)$ is the Hilbert function, not $|E\cap\Lambda_k|$. A cover must contain the off-layer points of the exceptional set (referee R11). The covers in this card are the sets the closure pairing allows.

Overlap. S3262 of route 01 has the same telescoped web, with its closure step resting on the refuted S3261 and with an uncarded depth $e_{\mathrm{sh}}+3$. This card uses the uniform depth $e_{\mathrm{sh}}+4$ and the pairing of S0052 directly. If succ-01 carries an equivalent card, keep one.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 1, Theorem 1.1. Telescoping as in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` Thm 2.2 with $\mathcal H_m$ defined by $\dim A_{S,a}$; pairing as in `attacks/round24-k5/04-slack.md` Thm 4.2 and referee R11's check of S3000. No computation.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Successor of S3280(2),(3).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Minor. Web, identity and pairing all verified at $e=e_{\mathrm{sh}}+4$. Only slip: the $m=3$ local step cites S2462(2), whose sealed hypotheses the atom does not meet. Repaired by Smith on the atom matrix. |
- 2026-10-30 $k\ge2$: S4170(3) at $e=e_{\mathrm{sh}}+4$; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
