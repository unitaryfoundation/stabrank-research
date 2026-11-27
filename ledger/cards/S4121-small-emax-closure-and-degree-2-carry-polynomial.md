---
id: S4121
aliases: [S4121]
kind: proposition
title: Small-E_max closure with rate (n/log n)^k and degree-2 carry polynomial on high cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0041, S0047, S0620, S2342, S3906, S4170]
assumes: []
concludes: []
related: [S2668, S0045, S0351, S0622, S2148, S2346, S2669]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round36-referee/referee-N06.md, attacks/round36-referee/Z5-note.md#s4121]
referees: [attacks/round37-referee/referee-R32.md]
superseded_by:
tags: [small-depth, carry-degree, 2-adic-closure, dicke-state, successor, round36]
lean:
statement_sha: 3694b306727c833f
---

## Statement

Let $k \ge 3$, $n \ge k$, $N = \binom{n}{k}$, $a_N = \lceil\log_2 N\rceil$ and $T(e) := a_N - 1 + \lceil\frac{k}{2}(e+3)\rceil$. Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ with $c_l \in \mathbb{Q}(i)$, $s_l = \tau_l \mathbf{1}_{A_l}$ and $\tau_l = \kappa_l i^{\lambda_l}(-1)^{q_l}$ on $A_l$ ($\kappa_l \in \mu_4$, $\lambda_l : A_l \to \{0,1\}$ affine, $q_l : A_l \to \mathbb{F}_2$ quadratic). Fix $T_* \ge k$, put $L = \{l : \dim A_l \le T_*\}$, $H = \{l : \dim A_l > T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$ and $E_{\max} := \max_{l \in H}(-v_\varpi(c_l))$, with $D_k$ as in [[S0041]]. Then:

1. **(Closure With No Exceptional Set):** If $E_{\max} \le 2$ and $T_* \ge T(2)$, or if $E_{\max} \le 0$ and $T_* \ge T(0)$, then $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*})$ and
   $$M \ge |L| \ge \frac{\binom{n}{k}}{D_k(T_*)}.$$
2. **(Rate):** For fixed $k$, $\binom{n}{k}/D_k(T(2)) = \Omega_k((n/\log n)^k)$. So every decomposition with $M = o((n/\log n)^k)$ has $E_{\max} \ge 3$ at $T_* = T(2)$, and if some decomposition with $M = \chi(D^n_k)$ has $E_{\max} \le 2$ at $T_* = T(2)$, then $\chi(D^n_k) = \Omega_k((n/\log n)^k)$.
3. **(Carry Polynomial on Any High Cell):** Let $T \subseteq H$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$ and $\max_{l \in T}(-v_\varpi(c_l)) \le 2$. Then there is an $\mathbb{F}_2$-affine combination $P_T : A_T \to \mathbb{F}_2$ of the functions $1$, $\lambda_l|_{A_T}$, $q_l|_{A_T}$ ($l \in T$) with $P_T(x) = \mathbf{1}_{\Lambda_k}(x)$ at every $x \in C_T^H \setminus U_{\le T_*}$. In particular $\deg_{\mathbb{F}_2}(P_T) \le 2 < k$, and $\deg_{\mathbb{F}_2}(P_T) \le e + 2$ whenever $e \in \{0, 1, 2\}$ bounds the depths of $T$.

## Description

Successor of S2668, stating what stands.

What was wrong in S2668 (`attacks/round36-referee/referee-N06.md`):

1. $\chi(D^n_k) \ge |L|$ for a general decomposition. At $n = 18$, $k = 3$, $T_* = 17$, the 816 point masses plus $1 \cdot \mathbf{1} + (-1) \cdot \mathbf{1}$ have $E_{\max} = 0$ and $|L| = 816$, while pairing coordinates gives $\chi(D^{18}_3) \le 408$. Here only $M \ge |L|$ is claimed.
2. The rate $n^k/(\log n)^{\lfloor k/2\rfloor}$. It rested on a formula for $D_k$ that S2140 does not contain. With the $D_k$ of S0041, $D_k(T_*) \ge \binom{T_*}{k}$ and $T_* \ge \log_2\binom{n}{k}$, so the true rate is $(n/\log n)^k$, as in 04 Corollary 4.3.
3. The "in particular" at $o(n^3/\log n)$ and $o(n^5/\log^2 n)$, and $|H_{\max}| \ge 2$. Not proved, truth unknown, so dropped. The proof of $|H_{\max}| \ge 2$ assumed a dimension bound that the card does not have.
4. The symbols $a_1, a_2$ are read as $a_N$, as in S3906.

Clause 3 is sealed clause 2, sharpened: the bound $e + 2$ becomes $2$. The route's expansion is wrong modulo $\varpi^4$, but modulo $\varpi^3$ suffices, because the digit-0 carries are constant.

## Evidence

- `attacks/round36-referee/Z5-note.md`, section S4121.
- `attacks/round24-k5/04-slack.md` Theorem 4.2 and Corollary 4.3, with the threshold of S0620.
- `attacks/round31-argon/19-top-shell-valuation-induction.md` section 9, Proposition 9.1.

## History

- 2026-10-30 created in round 36 by agent Z5, successor of S2668.
- 2026-10-30 Created in round 36 as successor of S2668, with the rate corrected and the carry bound sharpened; attacks/round36-referee/Z5-report.md.
- 2026-10-30 $k\ge3$: clause 1 is S4170(4) at $e\in\{0,2\}$; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R32.md`): Correct. S4170(4) at $e=2,0$ gives clause 1, S3906 the rate. The $\mathbb Z_4$ coordinate on $R/\varpi^3R$ gives clause 3, rechecked on all units and on small cells. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
