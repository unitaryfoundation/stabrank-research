---
id: S2680
aliases: [S2680]
kind: theorem
title: Universal top-shell 3-layer modulo-varpi^3 congruence and 4-atom shell-multiplicity transition law off U_<=T*
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2342]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2403, S2404, S2681, S2682, S2683, S2684]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N07.md]
superseded_by:
tags: [top-shell, varpi3-normalization, parity-transition, 4-atom-splitting, odd-cell-emptiness, round31, wave2]
statement_sha: 3c24b4e34a7e4899
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$ ($\varpi^2 = 2i$, $R/\varpi R \cong \mathbb{F}_2$), fix $T_* \ge k$, and set $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. Suppose $E_{\max} := \max_{l \in H}(-v_\varpi(c_l)) \ge 3$, and apply the canonical $\varpi^3$-phase normalization of [[S2342]](1) so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$, $e_l = -v_\varpi(c_l)$) for all $l \in H$. For each integer $e$, let $H_{=e} := \{l \in H : -v_\varpi(c_l) = e\}$, $H_{\ge e} := \{l \in H : -v_\varpi(c_l) \ge e\}$, $H_{\max} := H_{=E_{\max}}$, and at $x \in \mathbb{F}_2^n$ let $T_e(x) := \{l \in H_{=e} : x \in A_l\}$ and $T_{\max}(x) := T_{E_{\max}}(x)$. Write $\tau_l(x) = i^{q_l(x)} = i^{\tilde{\lambda}_l(x)}(-1)^{\tilde{q}_l(x)}$ with $\tilde{\lambda}_l(x) = q_l(x) \bmod 2 : A_l \to \mathbb{F}_2$ affine linear. Then:
1. **(Universal 3-Shell Modulo-$\varpi^3$ Congruence Off $U_{\le T_*}$):** Since $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R$ and $E_{\max} \ge 3$, we have $\varpi^{E_{\max}}\mathbf{1}_{\Lambda_k}(x) \in \varpi^3 R$ at every $x \in \mathbb{F}_2^n$ (both on $\Lambda_k$ and outside $\Lambda_k$). Consequently, every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ satisfies
   $$\sum_{l \in T_{\max}(x)} \tau_l(x) + \varpi \sum_{l \in T_{E_{\max}-1}(x)} \tau_l(x) + \varpi^2 \sum_{l \in T_{E_{\max}-2}(x)} \tau_l(x) \equiv 0 \pmod{\varpi^3 R}.$$
   In particular, $|T_{\max}(x)| \equiv 0 \pmod 2$ at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (even when lower shells $H_{\le E_{\max}-1}$ are active at $x$), so $|T_{\max}(x)| \notin \{1, 3, 5, \dots\}$ and $\operatorname{Ov}_{2r+1}(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_{2r+2}(H_{\max}) \setminus U_{\le T_*}$ for all $r \ge 0$.
2. **(Exact 4-Atom Shell-Multiplicity Transition Law at $|T_{\max}(x)| = 2$):** For any $l_1 \ne l_2 \in H_{\max}$ with $A_{12} := A_{l_1} \cap A_{l_2} \ne \emptyset$, let $Q_{12}(\zeta) := \{x \in A_{12} : \tau_{l_2}(x) = \zeta \tau_{l_1}(x)\}$ ($\zeta \in \{\pm 1, \pm i\}$) and $\ell_{12}(x) := (q_{l_2}(x) - q_{l_1}(x)) \bmod 2 = \tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x) \pmod 2$. At every point $x \in C_{\{l_1, l_2\}}^{H_{\max}} \setminus U_{\le T_*} = A_{12} \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\max}))$ (where $T_{\max}(x) = \{l_1, l_2\}$):
   - **(2a) On $Q_{12}(-1)$ ($\tau_{l_2}(x) = -\tau_{l_1}(x)$, $\ell_{12}(x) = 0$):** $\sum_{l \in T_{\max}(x)} s_l(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0$ vanishes **identically in $\mathbb{Z}[i]$**, $|T_{E_{\max}-1}(x)| \equiv 0 \pmod 2$ is even, and if $T_{E_{\max}-1}(x) = \emptyset$ then $|T_{E_{\max}-2}(x)| \equiv 0 \pmod 2$ is even.
   - **(2b) On $H_{12}^{\mathrm{odd}} := Q_{12}(+i) \sqcup Q_{12}(-i) = \{x \in A_{12} : \ell_{12}(x) = 1\}$:** $v_\varpi(\tau_{l_1}(x) + \tau_{l_2}(x)) = 1$, forcing $|T_{E_{\max}-1}(x)| \equiv 1 \pmod 2$ (odd, in particular $|T_{E_{\max}-1}(x)| \ge 1$).
   - **(2c) On $Q_{12}(+1)$ ($\tau_{l_2}(x) = +\tau_{l_1}(x)$, $\ell_{12}(x) = 0$):** $v_\varpi(\tau_{l_1}(x) + \tau_{l_2}(x)) = 2$, forcing $|T_{E_{\max}-1}(x)| \equiv 0 \pmod 2$ (even), and if $T_{E_{\max}-1}(x) = \emptyset$ then $|T_{E_{\max}-2}(x)| \equiv 1 \pmod 2$ (odd, in particular $|T_{E_{\max}-2}(x)| \ge 1$).

## Description

Establishes the universal 3-layer modulo-$\varpi^3$ congruence at the top valuation shell $H_{\max}$ ($E_{\max} \ge 3$) across all of $\mathbb{F}_2^n \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$). Under canonical $\varpi^3$-phase normalization, the remainder terms $\varpi^3 r_l$ drop out of the top three valuation shells completely, locking the parity of $|T_{E_{\max}-1}(x)|$ and $|T_{E_{\max}-2}(x)|$ on every top-shell 2-cell $T_{\max}(x) = \{l_1, l_2\}$ to the four relative phase atoms $Q_{12}(-1), Q_{12}(\pm i), Q_{12}(+1)$.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 1 (Theorem 1.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: only the parity law is used, S2400; the atom law (2a)-(2c) is proved directly and agrees with S2401.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Correct. (1.1) and the parity law are direct from the decomposition off $U$; the three transition cases match valuations 1, 2, $\infty$ of $\tau_1+\tau_2$. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: the theorem is direct from the decomposition off $U$ (attacks/round36-referee/referee-N07.md).
- 2026-10-30 Round 36: uses trimmed per referee N07; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
