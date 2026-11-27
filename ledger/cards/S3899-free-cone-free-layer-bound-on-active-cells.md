---
id: S3899
aliases: [S3899]
kind: theorem
title: Free-cone-free layer bound on an active cell under the zero-support kernel cutoff
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2560, S2820, S2821, S4134]
assumes: []
concludes: []
related: [S3044, S3042, S2761]
proofs: [attacks/round35-repair/W2-F-note.md#sec-7, attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
referees: [attacks/round36-referee/referee-N78.md]
superseded_by:
tags: [round35, Dicke, layer-hull, free-cone-elimination, hull-swap-class]
lean:
statement_sha: 19d023bdf62a069b
---

## Statement

In the setting of [[S2763]] with $k \ge 2$, let $\mu_0 \ge 1$, let $d_{\mathrm{cut}}$ be as in [[S2763]], and let $T \subseteq H$ ($1 \le |T| \le \mu_0$) and $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ be such that every proper flat-closed superset $T' \supsetneq T$ in $H$ meeting $(E_{\ker}^{(0)}(x_0) \setminus \{x_0\}) \setminus U_{\le T_*}$ satisfies $\dim(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}(|T| + 1)$. Then $s_0(A_T)$, $s_{\max}(A_T)$ and $s_{\max}^{(k)}(A_T)$ ([[S2821]]) are all at most $d_{\mathrm{cut}}(|T|) + k$, and
$$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le |A_T \cap \Lambda_k| \le \big(1 + c_k(d_{\mathrm{cut}}(|T|) + k)\big) D_{k-1}\!\big(d^{(k)}(A_T)\big), \qquad c_k = \frac{k-1}{2} + \frac{1}{k}.$$

## Description

Successor of the main bounds of clause (2) of S3044, which R13 confirms. Three items are dropped. The rate $O_{k, \mu_0}(\log(nM))$ needs $T_* = O(\log(nM))$. The bound $s_0(A_T) \le d_{\mathrm{cut}}^{\mathrm{fc}}(|T|) + k$ does not follow, because the hypothesis gives $d_{\mathrm{cut}}$, not $d_{\mathrm{cut}}^{\mathrm{fc}}$, at the next level. The intermediate form in $D_{k - 1 - r_1}$ degenerates at $r_1 = k$.

The clauses (i), (iii) of S3044(3) are false for cells with shallow pieces: R13's decomposition has $s_0 = n$, $|\Omega_T^{\mathrm{cone}}(k)| = 1$, all $W_w = 0$. Clause (3)(ii) is S2821(3) at $A = A_T$ and needs no card.

Proof: S2763(2), whose proof needs the cutoff only for supersets meeting the kernel flat off $x_0$; then S2821(1), (3).

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 7.
- `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md`, Theorem 5.1(2).
- `attacks/round35-repair/referee-R13.md`, S3044 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3044(2).
- 2026-10-30 Uses the setting, $d_{cut}$ and clause 2 of S2763, which stand; S4134 has exactly this hypothesis at $x_0$; attacks/round36-referee/Z6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N78.md`): Correct. S4134(2) caps $s_0$, $s_{\max}$ under the same hypothesis; S2821(1) caps $s_{\max}^{(k)}$; S2821(3) gives the bound. I rechecked S4134(1)-(2), including $d_{\mathrm{cut}}(m)-d_{\mathrm{cut}}(m+1)=3m+\lceil\log_2M\rceil+1
- 2026-10-31 Per attacks/round36-referee/referee-N78.md, S0001 is listed and never invoked; S2761 and S4133 stay reached through S4134.
