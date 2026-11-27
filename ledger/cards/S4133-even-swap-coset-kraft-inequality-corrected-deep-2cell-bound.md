---
id: S4133
aliases: [S4133]
kind: theorem
title: Even-swap coset Kraft inequality and forced column-class splitting, corrected deep 2-cell bound
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S2142, S2240, S2242, S2560, S2760, S2761]
assumes: []
concludes: []
related: [S2762, S2421, S2566, S2568, S2766, S4134]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round36-referee/referee-N09.md]
referees: [attacks/round36-referee/referee-N46.md]
superseded_by:
tags: [round36, Dicke, kraft-inequality, even-swap-coset, column-class-splitting, reed-muller, venn-cell]
lean:
statement_sha: a390e9924bd84c64
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, fix a dimension threshold $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H = [M] \setminus L$. Let $T \subseteq H$ be non-empty with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, and put $C_T^H := A_T \setminus \bigcup_{l' \in H \setminus T} A_{l'}$. For an affine subflat $F \subseteq A_T$ let $\rho_{T, F}$, $r_\lambda(T, F)$ be the ranks of [[S2142]] computed from the restrictions $\tau_l|_F$, $l \in T$. For $G \subseteq H$ and $C \subseteq [n]$ define
$$\mathrm{Split}_G(C) := \big\{l' \in G \setminus T : C \text{ is split into } r_{l'} \ge 2 \text{ column classes by } A_{l'}\big\}, \qquad \mathrm{Split}_G\big(\mathcal{P}_{\mathrm{nz}}(A_T)\big) := \bigcup_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Split}_G\big(C_v(A_T)\big).$$
Then:

1. **(Splitting-only Kraft inequality):** Suppose $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, and let $E_0 := E_{\mathrm{pair}}^{(0)}(x_0) \subseteq A_T$ ([[S2761]]) have dimension $d_0 := d_{\mathrm{pair}}^{(0)}(x_0) \ge d_{\mathrm{pair}}(A_T) - k$. Then every $l' \in (H \setminus T) \setminus \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ satisfies $E_0 \cap A_{l'} = \emptyset$, every $l' \in \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ with $E_0 \cap A_{l'} \ne \emptyset$ has $c_{E_0}(A_{l'}) := \operatorname{codim}_{E_0}(E_0 \cap A_{l'}) \ge 1$, and whenever $d_0 \ge 2\rho_{T, E_0} + r_\lambda(T, E_0)$:
   $$\sum_{\substack{l' \in \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T)) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{-c_{E_0}(A_{l'})} \ge 2^{-(2\rho_{T, E_0} + r_\lambda(T, E_0))} - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}} \ge 2^{-3|T|} - \frac{1 + |L| \cdot 2^{T_*}}{2^{d_0}}.$$
   Similarly, on $E = x_0 + \mathrm{Even}(C_v(A_T))$ ($s_v = |C_v(A_T)|$, $r_0 = |x_0 \cap C_v(A_T)|$), every $l' \in (H \setminus T) \setminus \mathrm{Split}_H(C_v(A_T))$ satisfies $E \cap A_{l'} = \emptyset$, and for $s_v - 1 \ge 3|T|$:
   $$\sum_{\substack{l' \in \mathrm{Split}_H(C_v(A_T)) \\ E \cap A_{l'} \ne \emptyset}} 2^{-c_E(A_{l'})} \ge 2^{-(2\rho_{T, E} + r_\lambda(T, E))} - \frac{\binom{s_v}{r_0} + |L| \cdot 2^{T_*}}{2^{s_v - 1}} \ge 2^{-3|T|} - \frac{\binom{s_v}{r_0} + |L| \cdot 2^{T_*}}{2^{s_v - 1}}.$$

2. **(Deep 1-cell and 2-cell Kraft bounds):** Assume in addition $c_l \in \mathbb{Q}(i)$ and $\tau_l$ is $\mu_4$-valued. Let $R$, $\varpi$ be as in [[S2240]], fix $e_{\mathrm{sh}} \ge 0$, and let $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$.
   - For any $l \in H_{\mathrm{deep}}$ and any $x_0 \in A_l \setminus U_{\le T_*}$ with $E = x_0 + \mathrm{Even}(C_v(A_l))$ ($s_v \ge 2$),
     $$\sum_{\substack{l' \in H_{\mathrm{deep}} \setminus \{l\} \\ E \cap A_{l'} \ne \emptyset}} 2^{-c_E(A_{l'})} \ge 1 - |L| \cdot 2^{T_* - (s_v - 1)}.$$
   - Let $T = \{l_1, l_2\} \subseteq H_{\mathrm{deep}}$ with $\min(-v_\varpi(c_{l_1}), -v_\varpi(c_{l_2})) \ge e_{\mathrm{sh}} + 3$, write $A_{12} = A_{l_1} \cap A_{l_2}$, and let $x_0 \in A_{12} \setminus U_{\le T_*}$ lie on no $A_{l'}$ with $l' \in H_{\mathrm{deep}} \setminus T$. Let $C$, $|C| \ge 2$, lie in a single column class of $A_{12}$, let $E = x_0 + \mathrm{Even}(C)$ have dimension $d_E = |C| - 1$, and suppose $\bar{\tau}_{l_1}\tau_{l_2}$ is non-constant on $E$. Then
     $$\sum_{\substack{l_3 \in H_{\mathrm{deep}} \setminus T \\ E \cap A_{l_3} \ne \emptyset}} 2^{-c_E(A_{l_3})} \ge \frac{1}{4} - |L| \cdot 2^{T_* - d_E}.$$
     If moreover $C \subseteq C_v(A_{12})$ with $v \ne 0$, then every $l_3 \in H_{\mathrm{deep}} \setminus T$ meeting $E$ lies in $\mathrm{Split}_{H_{\mathrm{deep}}}(\mathcal{P}_{\mathrm{nz}}(A_{12}))$, so the sum runs over that set only.

3. **(Forced low-codimension splitting):** Under the hypothesis of (1), whenever $d_0 \ge T_* + \lceil \log_2(2|L| + 2) \rceil + 3|T| + 1$, the set $\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ is non-empty and contains a flat $l'$ with $E_0 \cap A_{l'} \ne \emptyset$ and
   $$1 \le c_{E_0}(A_{l'}) \le \left\lceil \log_2 \big|\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))\big| \right\rceil + 3|T| + 1,$$
   which splits at least one non-zero column class $C_v(A_T)$ into $r_v \ge 2$ subclasses while preserving the even-swap subflat $E_0 \cap A_{l'} \subseteq A_{T \cup \{l'\}}$ of dimension $d_0 - c_{E_0}(A_{l'})$.

## Description

Successor of S2762. Its clause 2, second bullet, claimed for every even-swap coset that only $\mathrm{Split}$ flats meet $E$. That fails for $C \subseteq C_0(A_{12})$: N09's decomposition at $n = 6$, $k = 1$ has $\mathrm{Split}$ empty and a third flat meeting $E$ at $e_2$, while the bound needs $\ge \frac{1}{16}$. Now the bound holds over all $l_3 \in H_{\mathrm{deep}} \setminus T$, and the restriction to $\mathrm{Split}$ holds for $C$ in a non-zero class. Everything else is unchanged. Clause 2 now states $c_l \in \mathbb{Q}(i)$ and $\mu_4$-valued $\tau_l$, which it needs for $v_\varpi$, and $\rho_{T, F}$, $r_\lambda(T, F)$ are defined.

Proof. Clause 1 is route 24, Theorem 3.1. The indicator of $g \ne 0$ on $F$ is a function of $\rho_{T, F}$ quadratics and $r_\lambda(T, F)$ affine forms, so it has degree $\le 2\rho_{T, F} + r_\lambda(T, F)$; S2142 seals only $B_T$, and this is the atom argument of its Description. $|E \cap \Lambda_k| = \binom{s_v}{r_0}$ is a direct count, so S2568 is not needed. Clause 2, first bullet: S2240(2) on $E \setminus U_{\le T_*}$; S2240 and S2242 state $T_* \ge k$, but their 1-cell and 2-cell arguments never use it (N09). Second bullet: S2242(1) gives equal depths, S2242(2) puts $x_0$ in $Q_{12}(\zeta_{12})$, S2242(3) covers $E \setminus Q_{12}(\zeta_{12})$ off $U_{\le T_*}$ by third deep flats, and that set has density $\ge \frac{1}{4}$ in $E$ directly: a non-constant linear part leaves level set density $\le \frac12$, otherwise it is a non-constant quadric, density $\le \frac34$. If $C \subseteq C_v(A_{12})$, $v \ne 0$, then $l_3$ misses $x_0$, so S2760(2) forces $A_{l_3}$ to split $C$. Clause 3: the threshold gives error $\le 2^{-3|T| - 2}$; average.

S0001, S2421, S2566 are never invoked (N09).

## Evidence

- `attacks/round31-argon/24-swap-pair-subcube-protrusion.md`, Theorem 3.1.
- `attacks/round36-referee/referee-N09.md`, sections 2 and 4 (S2762).

## History

- 2026-10-30 created in round 36 by agent Z6, successor of S2762.
- 2026-10-30 Successor of S2762 with the deep 2-cell bound corrected; attacks/round36-referee/Z6-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Correct. Clause 1 atom degree, RM distance, union bound; clause 2 needs only depth arguments, no $T_*\ge k$; density $\frac14$ by linear or quadric case; clause 3 threshold gives $2^{-3|T|-2}$. |
