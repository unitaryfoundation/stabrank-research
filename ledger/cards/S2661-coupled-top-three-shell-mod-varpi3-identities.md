---
id: S2661
aliases: [S2661]
kind: theorem
title: "Coupled top-three-shell modulo-varpi^2 and modulo-varpi^3 identities and parity-transfer law on F2^n \\ U_<=T*"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2342, S2660]
assumes: []
concludes: []
related: [S2344, S2401, S2502, S2506, S2662, S2663]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [top-shell, modulo-varpi-cubed, parity-transfer, valuation-shells, dicke-state, round31]
statement_sha: 6990b4cfd37e3349
---

## Statement

In the setting of [[S2660]], assume all high pieces $l \in H$ ($\dim A_l > T_*$) are $\varpi^3$-normalized via [[S2342]](1) so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$, $e_l = -v_\varpi(c_l)$). For each $e \in \mathbb{Z}$, let $H_{=e} := \{l \in H : e_l = e\}$, $T_{=e}(x) := \{l \in H_{=e} : x \in A_l\}$, and $\Sigma_e(x) := \sum_{l \in H_{=e}} s_l(x) = \sum_{l \in T_{=e}(x)} \tau_l(x) \in \mathbb{Z}[i]$. Then at **every** point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (including all in-layer points $x \in \Lambda_k \setminus U_{\le T_*}$):

1. **(Modulo-$\varpi^2$ Two-Shell Identity for $E_{\max} \ge 2$):**
   Whenever $E_{\max} \ge 2$, $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^2 R$, and
   $$\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) \equiv 0 \pmod{\varpi^2 R} \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
2. **(Modulo-$\varpi^3$ Three-Shell Identity for $E_{\max} \ge 3$):**
   Whenever $E_{\max} \ge 3$, $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^3 R$ everywhere on $\mathbb{F}_2^n$, and the top three valuation shells satisfy
   $$\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 \Sigma_{E_{\max}-2}(x) \equiv 0 \pmod{\varpi^3 R} \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
3. **(Exact Parity-Transfer Law Between Top Shells):**
   Since $\Sigma_e(x) \equiv |T_{=e}(x)| \pmod{\varpi R}$ for all $e \in \mathbb{Z}$, for $E_{\max} \ge 2$ and every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$:
   $$v_\varpi\big(\Sigma_{E_{\max}}(x)\big) = 1 \iff |T_{=E_{\max}-1}(x)| \equiv 1 \pmod 2, \qquad v_\varpi\big(\Sigma_{E_{\max}}(x)\big) \ge 2 \iff |T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2.$$
   Moreover, when $E_{\max} \ge 3$, at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $T_{=E_{\max}-1}(x) = \emptyset$:
   $$v_\varpi\big(\Sigma_{E_{\max}}(x)\big) = 2 \iff |T_{=E_{\max}-2}(x)| \equiv 1 \pmod 2, \qquad v_\varpi\big(\Sigma_{E_{\max}}(x)\big) \ge 3 \iff |T_{=E_{\max}-2}(x)| \equiv 0 \pmod 2.$$

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 2 (Theorem 2.1). Because $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R$, whenever $E_{\max} \ge 3$ the scaled target $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x)$ vanishes modulo $\varpi^3 R$ at every point of $\mathbb{F}_2^n$ (including on $\Lambda_k$), while under [[S2342]](1) normalization $\varpi^{E_{\max}} c_l \equiv \varpi^{E_{\max}-e_l} \pmod{\varpi^3 R}$. This couples the top three valuation shells $H_{=E_{\max}}, H_{=E_{\max}-1}, H_{=E_{\max}-2}$ across all of $\mathbb{F}_2^n \setminus U_{\le T_*}$ and locks the $\varpi$-adic valuation of $\Sigma_{E_{\max}}(x)$ to the parities of $|T_{=E_{\max}-1}(x)|$ and $|T_{=E_{\max}-2}(x)|$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §2 (Theorem 2.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Correct. Normalized coefficients give both congruences; the parity laws follow from $\Sigma_e\equiv\lvert T_e\rvert$ mod $\varpi$. Every clause matches the proof. |
- 2026-10-30 Round 36: uses trimmed per referee N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
