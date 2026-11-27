---
id: S2762
aliases: [S2762]
kind: theorem
title: "Even-swap coset Kraft inequality and forced column-class splitting on active Venn cells"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2240, S2242, S2421, S2560, S2566, S2568, S2760, S2761]
assumes: []
concludes: []
related: [S2149, S2763, S2766]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, kraft-inequality, even-swap-coset, column-class-splitting, reed-muller, venn-cell]
superseded_by: S4133
statement_sha: f61c9d6289b7012d
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, fix a dimension threshold $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H = [M] \setminus L$. Let $T \subseteq H$ be a non-empty subset with intersection flat $A_T = \bigcap_{l \in T} A_l$, and define the column-splitting subsets of $H \setminus T$:
$$\mathrm{Split}_H(C) := \big\{l' \in H \setminus T : C \text{ is split into } r_{l'} \ge 2 \text{ column classes by } A_{l'}\big\} \qquad \big(C \subseteq [n]\big),$$
$$\mathrm{Split}_H\big(\mathcal{P}_{\mathrm{nz}}(A_T)\big) := \bigcup_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Split}_H\big(C_v(A_T)\big).$$
Then:

1. **(Splitting-Only Even-Swap Kraft Inequality on $E_0 = E_{\mathrm{pair}}^{(0)}(x_0)$ and $E = x_0 + \mathrm{Even}(C_v)$):** Suppose $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, and let $E_0 := E_{\mathrm{pair}}^{(0)}(x_0) \subseteq A_T$ have dimension $d_0 := d_{\mathrm{pair}}^{(0)}(x_0) \ge d_{\mathrm{pair}}(A_T) - k$. Then every $l' \in (H \setminus T) \setminus \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ satisfies $E_0 \cap A_{l'} = \emptyset$, every $l' \in \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ with $E_0 \cap A_{l'} \ne \emptyset$ has relative codimension $c_{E_0}(A_{l'}) := \operatorname{codim}_{E_0}(E_0 \cap A_{l'}) \ge 1$, and whenever $d_0 \ge 2\rho_{T, E_0} + r_\lambda(T, E_0)$:
   $$\sum_{\substack{l' \in \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T)) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{-c_{E_0}(A_{l'})} \ge 2^{-(2\rho_{T, E_0} + r_\lambda(T, E_0))} - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}} \ge 2^{-3|T|} - \frac{1 + |L| \cdot 2^{T_*}}{2^{d_0}}.$$
   Similarly, on the single-class coset $E = x_0 + \mathrm{Even}(C_v(A_T))$ ($s_v = |C_v(A_T)|$, $r_0 = |x_0 \cap C_v(A_T)|$), every $l' \in (H \setminus T) \setminus \mathrm{Split}_H(C_v(A_T))$ satisfies $E \cap A_{l'} = \emptyset$, and for $s_v - 1 \ge 3|T|$:
   $$\sum_{\substack{l' \in \mathrm{Split}_H(C_v(A_T)) \\ E \cap A_{l'} \ne \emptyset}} 2^{-c_E(A_{l'})} \ge 2^{-(2\rho_{T, E} + r_\lambda(T, E))} - \frac{\binom{s_v}{r_0} + |L| \cdot 2^{T_*}}{2^{s_v - 1}} \ge 2^{-3|T|} - \frac{\binom{s_v}{r_0} + |L| \cdot 2^{T_*}}{2^{s_v - 1}}.$$

2. **(Deep 1-Cell and 2-Cell Even-Swap Kraft Bounds):** Fix $e_{\mathrm{sh}} \ge 0$ and let $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$.
   - For any $l \in H_{\mathrm{deep}}$ and any $x_0 \in A_l \setminus U_{\le T_*}$ with $E = x_0 + \mathrm{Even}(C_v(A_l))$ ($s_v \ge 2$),
     $$\sum_{\substack{l' \in H_{\mathrm{deep}} \setminus \{l\} \\ E \cap A_{l'} \ne \emptyset}} 2^{-c_E(A_{l'})} \ge 1 - |L| \cdot 2^{T_* - (s_v - 1)}.$$
   - For any deep pair $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ with $\min(-v_\varpi(c_{l_1}), -v_\varpi(c_{l_2})) \ge e_{\mathrm{sh}} + 3$, any $x_0 \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, and any even-swap coset $E \subseteq A_{l_1} \cap A_{l_2}$ through $x_0$ of dimension $d_E$ on which $\bar{\tau}_{l_1}\tau_{l_2}|_E \not\equiv \zeta_{12}$ is non-constant, only $l_3 \in \mathrm{Split}_{H_{\mathrm{deep}}}(\mathcal{P}_{\mathrm{nz}}(A_{12}))$ can meet $E$, and
     $$\sum_{\substack{l_3 \in \mathrm{Split}_{H_{\mathrm{deep}}}(\mathcal{P}_{\mathrm{nz}}(A_{12})) \\ E \cap A_{l_3} \ne \emptyset}} 2^{-c_E(A_{l_3})} \ge \frac{1}{4} - |L| \cdot 2^{T_* - d_E}.$$

3. **(Forced Low-Codimension Column-Class Splitting):** Under the hypothesis of (1), whenever $d_0 \ge T_* + \lceil \log_2(2|L| + 2) \rceil + 3|T| + 1$, the set $\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ is non-empty and contains at least one flat $l' \in \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ with $E_0 \cap A_{l'} \ne \emptyset$ and
   $$1 \le c_{E_0}(A_{l'}) \le \left\lceil \log_2 \big|\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))\big| \right\rceil + 3|T| + 1,$$
   which splits at least one non-zero column class $C_v(A_T)$ into $r_v \ge 2$ subclasses while preserving a zero-support even-swap subflat $E_0 \cap A_{l'} \subseteq A_{T \cup \{l'\}}$ of dimension $d_0 - c_{E_0}(A_{l'})$.

## Description

Applies the Reed-Muller minimum distance bound (`S2421` / `S2142`) and the column-class refinement law (`S2760`) directly to the zero-support even-swap subflat $E_0 = E_{\mathrm{pair}}^{(0)}(x_0)$ (`S2761`) and single-class even-swap coset $E = x_0 + \mathrm{Even}(C_v(A_T))$. Because any flat $l' \in H \setminus T$ that does not split the column classes of $A_T$ is completely disjoint from $E_0$, the Kraft sum over $H \setminus T$ restricts exclusively to the column-splitting flats $\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$ and replaces the full-flat binomial term $D_k(d)$ by $1$ on $E_0$.

## Evidence

Proved in `attacks/round31-argon/24-swap-pair-subcube-protrusion.md` (Section 3, Theorem 3.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N09.md`, under this card.

## History

- 2026-10-22 created and proved in round 31 by Agent 24.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N09.md`): Wrong. Clause 2, second bullet: a coset with $C\subseteq C_0(A_{12})$ meets a third flat that splits no non-zero class. Explicit $n=6$, $k=1$ decomposition: Split is empty, yet the sum must be $\ge 1/16$. |
- 2026-10-30 Round 36 N09: clause 2, second bullet, fails for $C$ in the free cone, explicit $n=6$ decomposition; corrected in S4133; attacks/round36-referee/Z6-report.md.
