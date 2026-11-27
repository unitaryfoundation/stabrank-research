---
id: S4147
aliases: [S4147]
kind: theorem
title: Polylogarithmic carry-cutoff bound for D_k(T_*) and linear-in-L layer slicing at shallow cutoff zero
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S0047, S2342, S2880, S4170]
assumes: []
concludes: []
related: [S3220, S2343, S2346, S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N10.md, attacks/round36-referee/referee-N14.md]
referees: [attacks/round36-referee/referee-N45.md]
superseded_by:
tags: [round36, Dicke, pair-web-exchange, carry-parameter, polylogarithmic-cutoff, successor]
lean:
statement_sha: e352eedc2e46b5a0
---

## Statement

Let $k\ge2$ be any fixed integer, let $n\ge k$, and let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be any exact stabilizer decomposition of the Dicke state $|D^n_k\rangle$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$.

1. The carry parameter $a_N:=\lceil\log_2\binom nk\rceil$ satisfies $a_N\le k\lceil\log_2n\rceil=O_k(\log n)$, so $T_*:=a_N-1+\lceil5k/2\rceil$ and $D_k(T_*)=\sum_{j=0}^k\binom{T_*}j$ satisfy, for every fixed $k\ge2$,
$$T_*\le k\lceil\log_2n\rceil+\lceil5k/2\rceil-1=\Theta_k(\log n),\qquad D_k(T_*)\le\sum_{j=0}^k\binom{k\lceil\log_2n\rceil+\lceil5k/2\rceil-1}{j}=\Theta_k\big((\log n)^k\big).$$

2. With $L=\{l\in[M]:\dim A_l\le T_*\}$, $U_{\le T_*}=\bigcup_{l\in L}A_l$, $H_{\mathrm{deep}}=\{l\in[M]\setminus L:v_\varpi(c_l)\le-1\}$, and $\Delta_3(H_{\mathrm{deep}})$ the discrepancy locus of [[S2880]] at $e_{\mathrm{sh}}=0$ after the normalization of [[S2342]](1),
$$\binom nk\le|L|\cdot D_k(T_*)+h_{\Delta_3(H_{\mathrm{deep}})}(k)\le|L|\cdot D_k(T_*)+h_{\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k).$$

## Description

Corrected form of S3220, which is Overclaimed in one sentence. The root ended clause 1 with "on the layer-hull / parity-split closure, $\tilde D_k(T_*)=D_{\lfloor k/2\rfloor}(T_*)$". $\tilde D_k$ is defined nowhere, neither S2140 nor S2820 gives it, and as a layer capacity it is false: $\{x\in\mathbb F_2^{T+1}:|x|\text{ odd}\}$ is a $T$-flat in the parity hyperplane, is the hull of its weight-3 points for $T\ge3$, and holds $\binom{T+1}3$ of them, more than $D_1(T)=T+1$ for $T\ge4$ (`attacks/round36-referee/referee-N10.md`). No card used it, so the sentence is simply deleted.

Also changed: $c_l\in\mathbb Q(i)$ is stated, since clause 2 is S2880(3). The deprecated S2346 is no longer named. S2343 is not invoked (N14). S0065, S0623 were never invoked, and S2140, S2820 served only the deleted sentence.

Clause 2 is S2880(3) at $e_{\mathrm{sh}}=0$ after S2342(1), with $T_*\ge k$; zero-coefficient pieces are harmless by subadditivity of $h$. Its last step needs the exceptional-set form of S0052, which is the proof of Theorem 4.2 of `attacks/round24-k5/04-slack.md`, as `attacks/round36-referee/referee-N14.md` records under S2880.

Proof of clause 1: $\binom nk\le n^k/k!\le n^k$ gives $a_N\le\lceil k\log_2n\rceil\le k\lceil\log_2n\rceil$, and the rest is substitution.

## Evidence

- `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md`, Theorem 4.1(1),(2).
- `attacks/round36-referee/referee-N10.md`, S3220; `attacks/round36-referee/referee-N14.md`, S2880.

## History

- 2026-10-30 created in round 36 by agent Z7, corrected form of S3220.
- 2026-10-30 attacks/round36-referee/Z7-report.md: corrected form of S3220.
- 2026-10-30 $k\ge2$: the last step of clause 2 is S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Correct. Clause 1 is arithmetic. Clause 2 rederived before opening any pointer: cells of size $\le2$ cancel, S4170(3) at $e=2$, $a=a_N$, $E=U\cup\Delta_3$, then subadditivity of $h$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
