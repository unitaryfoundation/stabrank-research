---
id: S4345
aliases: [S4345]
kind: theorem
title: Chain cascade on cells with one leader pair and a strictly decreasing tail - phase lock, single shallow term, parity injectivity
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S2680, S3920]
assumes: []
concludes: []
related: [S3332, S3660, S3661, S3662, S3321, S3672, S3750]
proofs: [attacks/round38-prove/P03-note.md#s4345]
referees: [attacks/round38-prove/referee-Q06.md]
superseded_by:
tags: [round38, unit-pivot, even-cell-cascade, phase-locking, parity-injectivity]
lean:
statement_sha: c37cd59b843b284d
---

## Statement

In the setting of S3920 with $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, $M := \varpi^{-e_{\mathrm{sh}}}R$, $U := U_{\le T_*}$, let $p \ge 3$ and $T = \{l_1, \dots, l_p\} \subseteq H_{\mathrm{deep}}$, $e_j := e_{l_j}$, with $e_1 = e_2 > e_3 > \dots > e_p \ge e_{\mathrm{sh}} + 3$. For $\xi = (\xi_2, \dots, \xi_{p-1}) \in \mu_4^{p-2}$ put
$$\Omega_{T,\xi} := \{x \notin U : J(x) = T,\ \tau_{l_j}(x) = \xi_j\tau_{l_{j-1}}(x)\ (2 \le j \le p - 1)\},$$
$C_1 := c_{l_1}$, and $C_j := c_{l_j} + \overline{\xi_j}C_{j-1}$ for $2 \le j \le p - 1$. Let $\xi$ be realized, that is, $\Omega_{T,\xi} \ne \emptyset$. Then:

1. $v_\varpi(C_j) = -e_{j+1}$ for $2 \le j \le p - 1$.
2. With $\xi_p \in \mu_4$ such that $\varpi^{e_p}C_{p-1} \equiv -\xi_p \pmod{\varpi^3 R}$ and $C_p := c_{l_p} + \overline{\xi_p}C_{p-1}$, at every $x \in \Omega_{T,\xi}$ one has $\tau_{l_p}(x) = \xi_p\tau_{l_{p-1}}(x)$ and $\sum_{j=1}^p c_{l_j}\tau_{l_j}(x) = C_p\tau_{l_p}(x)$, and $C_p \in M$.
3. For $d \in \mathbb{Q}(i)^p$ put $D_1 := d_{l_1}$, $D_j := d_{l_j} + \overline{\xi_j}D_{j-1}$ $(2 \le j \le p)$. Then $D_p$ is a linear form in $d$ with coefficients in $\mu_4$, $D_p = C_p$ at $d = c$, and $\sum_{j=1}^p d_{l_j}\tau_{l_j} = D_p\tau_{l_p}$ on $\Omega_{T,\xi}$.
4. Let $a(\xi) \in \mathbb{F}_2^{p-1}$ be the parities of $(\xi_2, \dots, \xi_p)$, a root in $\{\pm 1\}$ having parity $0$ and a root in $\{\pm i\}$ parity $1$. Then $\xi \mapsto a(\xi)$ is injective on realized $\xi$, and there are at most $2^s$ of them, with $s := \#\{2 \le j \le p - 1 : e_j - e_{j+1} = 1\}$. If $A_{T,a} \subseteq A_T$ is the flat on which $\tau_{l_j}\overline{\tau_{l_{j-1}}}$ has parity $a_j$ for $2 \le j \le p$, then $\dim A_{T,a(\xi)} \ge \dim A_T - (p - 1)$ and $A_{T,a(\xi)} \setminus (U \cup \mathrm{Ov}_{p+1}(H_{\mathrm{deep}})) = \Omega_{T,\xi}$.

## Description

Successor of S3332 clause 1 (Cascade Type A), at every $p \ge 3$. $p = 3$ is S3750, $p = 4$ is S3660 and S3321. There is no induction on cells: one recursion $C_j$ and two facts. Valuations run down the chain from the last term, and at each gap $\delta_j = e_j - e_{j+1}$ the root $\xi_j$ is fixed by a residue up to the binary choice $\pm i$ at $\delta_j = 1$. That choice flips the parity of the next root, which is why parity is injective even at runs of gap one.

Proof, in the note: partial sums collapse to $C_j\tau_{l_j}$; valuations by the ultrametric inequality from the top index down; the last lock by reduction modulo $\varpi^3$ and the bijection of S2342(1); $\varpi^{e_j}C_j \equiv 1 - \overline{\xi_j}\xi_j^*$ gives the table of $\xi_j$; and at gap one, $\varpi^{e_{j+1}}C_j \equiv 1$ or $-i$ modulo $\varpi^2$ on the two roots.

## Evidence

`attacks/round38-prove/P03-note.md`, sections S4345 and S3332.

## History

- 2026-10-31 created in round 38 by agent P03, successor of S3332 clause 1.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q06.md`): Correct. Partial sums, valuations down the chain, lock mod $\varpi^3$, table (4), and the mod $\varpi^2$ step at gap one all recomputed; hand test at depths $(5,5,4,3)$ gives four roots with four distinct parities, so $2^s$ is at
- 2026-10-31 attacks/round38-prove/P03-report.md: successor of S3332 clause 1, every $p \ge 3$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
