---
id: S2240
aliases: [S2240]
kind: theorem
title: "Ambient Congruence Law, Global Deep 1-Cell Emptiness Off U_{<=T_*}, and Protrusion Kraft Sum Rule"
status: refereed
priority: normal
date: 2026-10-14
round: 30
uses: [S2140]
assumes: []
concludes: []
related: []
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [ambient-vanishing, outside-layer, deep-pieces, 1-cell-emptiness, kraft-sum-rule, protrusion]
lean:
statement_sha: aec2ef35c426c09d
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, where $\phi_l(x) = \mathbf{1}_{A_l}(x)\tau_l(x)$ with $\tau_l(x) \in \mu_4$, and let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$. For any dimension threshold $T_* \ge k$ and any integer $\varpi$-adic cutoff $e_{\mathrm{sh}} \ge 0$, set
$$L := \{l\in[M] : \dim A_l \le T_*\}, \quad H := \{l\in[M] : \dim A_l > T_*\}, \quad U_{\le T_*} := \bigcup_{l\in L} A_l,$$
$$H_{\mathrm{sh}} := \{l\in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \quad H_{\mathrm{deep}} := \{l\in H : v_\varpi(c_l) \le -e_{\mathrm{sh}}-1\}.$$
Then:
1. **(Global Ambient Congruence Off $U_{\le T_*}$):** For every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$,
   $$t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R,$$
   and at every outside-layer point $x \in (\mathbb{F}_2^n \setminus U_{\le T_*})\setminus\Lambda_k$, $t_H(x) = 0$ and $t_{\mathrm{deep}}(x) = -t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$.
2. **(Global Emptiness of Deep Private 1-Cells Off $U_{\le T_*}$):** For every $l \in H_{\mathrm{deep}}$, the deep private 1-cell $C_{\{l\}}^{\mathrm{deep}} := A_l \setminus \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} A_{l'}$ is globally empty outside $U_{\le T_*}$:
   $$C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset, \qquad\text{so}\qquad A_l \setminus U_{\le T_*} \subseteq \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} (A_l \cap A_{l'}).$$
3. **(Kraft Covering Sum Rule and Minimum Codimension Bound):** If $l \in H_{\mathrm{deep}}$ is not contained in any other deep flat ($c(l,l') := \operatorname{codim}_{A_l}(A_l\cap A_{l'}) \ge 1$ for all $l'\in H_{\mathrm{deep}}\setminus\{l\}$), then
   $$\sum_{l'\in H_{\mathrm{deep}}\setminus\{l\}} 2^{-c(l,l')} \ge 1 - |L|\cdot 2^{T_* - \dim A_l},$$
   $$\sum_{l'\in H_{\mathrm{deep}}\setminus\{l\}} |(A_l\cap A_{l'})\setminus(\Lambda_k\cup U_{\le T_*})| \ge 2^{\dim A_l} - \binom{\dim A_l}{\le k} - |L|\cdot 2^{T_*}.$$
   In particular, if $\dim A_l \ge T_* + \lceil\log_2(2|L|)\rceil$, then $\min_{l'\in H_{\mathrm{deep}}\setminus\{l\}} \operatorname{codim}_{A_l}(A_l\cap A_{l'}) \le \lceil\log_2(|H_{\mathrm{deep}}|-1)\rceil + 1$.

## Description

Unconditionally repairs `S2147(1)` by replacing the flawed $E_{\mathrm{low}} = \operatorname{supp}(t_{\mathrm{low}})$ set from Route 24 §4 with the explicit low-dimension union $U_{\le T_*}$ ($h_{U_{\le T_*}}(k) \le |L|D_k(T_*)$) and exploiting the $\varpi$-adic congruence $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}}R$ across all of $\mathbb{F}_2^n\setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$). Full proof in `attacks/round30-structure/29-referee-24-layer-protrusion.md`, Theorem 2.1.

## History

- 2026-10-30 Proof in round 30 route 29, Theorem 2.1, is valuations and counting; no closure step; attacks/round36-referee/Y1-report.md.
