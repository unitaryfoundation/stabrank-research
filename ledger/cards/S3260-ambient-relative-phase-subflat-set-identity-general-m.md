---
id: S3260
title: Universal Ambient Relative-Phase Subflat and Reduced-Equation Set Identity for General m-Cells
kind: lemma
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N68.md]
priority: archived
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, zero-crosstalk, m-cells, reduced-equation, parity-locking]
uses: [S2260, S2940]
related: [S0622, S2107, S3103]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
statement_sha: 8383ca7640e47ab7
---

## Statement

Let $k \ge 3$ be odd, let $H = H_{\mathrm{sh}} \sqcup H_{\mathrm{deep}}$ be a shell-stratified hub decomposition at shallow cutoff $e_{\mathrm{sh}} \ge 0$, and let $U_{\le T_*}$ denote the union of all shallow flats $A_{l'}$ ($l' \in H_{\mathrm{sh}}$) and all low web pieces of dimension $\le T_*$. For any $m \ge 2$, any $T = \{l_1 < \dots < l_m\} \in \binom{H_{\mathrm{deep}}}{m}$, and any relative parity tuple $a = (0, a_2, \dots, a_m) \in W_T := \{0\} \times \mathbb{F}_2^{m-1}$, let
$$A_{T,a} := \bigl\{x \in A_T : (\lambda_{l_r}(x) - \lambda_{l_1}(x) \bmod 2) = a_r \text{ for all } 2 \le r \le m\bigr\} \subseteq A_T$$
be the ambient relative-phase subflat, and let $\Omega_{T,a}^\circ := C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*}$ be the punctured deep phase atom.

1. **(Exact ambient-to-core punctured set identity):** For every $m \ge 2$, every $T \in \binom{H_{\mathrm{deep}}}{m}$, and every $a \in W_T$,
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ,$$
   and on the punctured weight-$k$ Dicke layer $\Lambda_k \setminus \{0^n\}$,
   $$\bigl(A_{T,a} \cap (\Lambda_k \setminus \{0^n\})\bigr) \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ \cap (\Lambda_k \setminus \{0^n\}).$$

2. **(Reduced-equation parity-locked ambient subflats):** Suppose that on $\Omega_T^\circ$, $r_{\mathrm{lock}} \in \{1, \dots, m-1\}$ independent $\mathbb{F}_2$-linear combinations $\Pi_{\mathrm{lock}}(z(x)) = c_{\mathrm{lock}}(T)$ of the relative phases $z_r(x) = (\lambda_{l_r}(x) - \lambda_{l_1}(x) \bmod 2)$ hold identically, and let $\Pi_{\mathrm{free}} : W_T \to \mathbb{F}_2^{m-1-r_{\mathrm{lock}}}$ be a complementary projection that is bijective on $W_T^{\mathrm{lock}} := \{a \in W_T : \Pi_{\mathrm{lock}}(a) = c_{\mathrm{lock}}(T)\}$. For each $a \in W_T^{\mathrm{lock}}$, define the **reduced-equation ambient subflat**
   $$\widetilde{A}_{T,a} := \bigl\{x \in A_T : \Pi_{\mathrm{free}}(z(x)) = \Pi_{\mathrm{free}}(a)\bigr\} \subseteq A_T.$$
   Then $\widetilde{A}_{T,a}$ is an affine subflat of $A_T$ of codimension $\mathrm{codim}_{A_T}(\widetilde{A}_{T,a}) \le m - 1 - r_{\mathrm{lock}}$ ($\dim \widetilde{A}_{T,a} \ge \dim A_T - (m - 1 - r_{\mathrm{lock}})$) such that $\widetilde{A}_{T,a} \setminus A_{T,a} \subseteq U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, and hence
   $$\widetilde{A}_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ,$$
   with pairwise horizontal disjointness $(\widetilde{A}_{T,a} \cap \widetilde{A}_{T',a'}) \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})) = \emptyset$ for all $(T,a) \ne (T',a')$.

## Proof Summary

For (1), $\Omega_{T,a}^\circ \subseteq A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$ is immediate from $C_{T,a}^{\mathrm{deep}} \subseteq A_{T,a}$ and $|T_{\mathrm{deep}}(x)| = m < m+1$. Conversely, any $x \in A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$ satisfies $T \subseteq T_{\mathrm{deep}}(x)$ and $|T_{\mathrm{deep}}(x)| \le m$, forcing $T_{\mathrm{deep}}(x) = T$, while $x \notin U_{\le T_*}$ forces $x \notin \bigcup_{l' \in H_{\mathrm{sh}}} A_{l'}$, so $x \in \Omega_{T,a}^\circ$. For (2), any $a' \in W_T \setminus W_T^{\mathrm{lock}}$ has $\Omega_{T,a'}^\circ = \emptyset$ and hence $A_{T,a'} \subseteq U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ by (1); since $a$ is the unique element of $W_T^{\mathrm{lock}}$ with $\Pi_{\mathrm{free}}(a') = \Pi_{\mathrm{free}}(a)$, $\widetilde{A}_{T,a}$ agrees with $A_{T,a}$ outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. See Lemma 2.1 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01); every step checked. Remark: set-theoretic; cited cards say what is used
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; Lemma 2.1 is set theory and clause 2 takes the lock as a hypothesis.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Minor. Both identities are set theory plus bijectivity on $W_T^{\mathrm{lock}}$. The sealed text drops "nonempty": $\widetilde A_{T,a}$ can be empty, and then it is no flat of the stated dimension. |
- 2026-10-31 Per attacks/round36-referee/referee-N68.md, these are never invoked; S2940 is the one real use and S2260 supplies the setting.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
