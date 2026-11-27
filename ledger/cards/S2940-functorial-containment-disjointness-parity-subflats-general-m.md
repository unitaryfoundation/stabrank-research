---
id: S2940
aliases: [S2940]
slug: functorial-containment-disjointness-parity-subflats-general-m
kind: lemma
title: Functorial containment and disjointness law for relative affine-phase subflats and hulls across general cell multiplicities
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2103, S2260, S2462]
assumes: []
concludes: []
related: [S2107, S2108]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R08.md]
tags: [zero-crosstalk, parity-fibre, affine-hull, functorial-containment, general-m, round31, wave3]
statement_sha: 1582cf313fec9c1a
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $\tau_l(x) = \kappa_l i^{\lambda_l(x)}(-1)^{q_l(x)} \in \mu_4$), fix any dimension threshold $T_* \ge k$ and shallow cutoff $e_{\mathrm{sh}} \ge 0$, and let $H_{\mathrm{deep}} = \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$. For any $T \in \binom{H_{\mathrm{deep}}}{m}$ ($m \ge 2$) with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, let $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, let $W_T := \mathbb{F}_2^T / \mathbb{F}_2 \mathbf{1}_T \cong \mathbb{F}_2^{m-1}$, and for each $a \in W_T$ define the relative affine-phase subflat $A_{T,a}$, the parity fibre $\Omega_{T,a}^\circ$, and its affine hull $F_*(T,a)$ by
$$A_{T,a} := \big\{x \in A_T : \lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2 \ \forall l, l' \in T\big\}, \qquad \Omega_{T,a}^\circ := \Omega_T^\circ \cap A_{T,a}, \qquad F_*(T,a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T.$$
Then for every integer $m \ge 2$ and every $T \in \binom{H_{\mathrm{deep}}}{m}$, $a \in W_T$:

1. (**Zero downward leakage to multiplicity $< m$**) We have $\Omega_{T,a}^\circ \subseteq F_*(T,a) \subseteq A_{T,a} \subseteq A_T \subseteq \mathrm{Ov}_m(H_{\mathrm{deep}})$, so
   $$F_*(T,a) \cap \big(\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})\big) = A_{T,a} \cap \big(\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})\big) = \emptyset.$$

2. (**Strict horizontal zero-crosstalk outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$**) For any two distinct pairs $(T, a) \ne (T', a')$ with $T, T' \in \binom{H_{\mathrm{deep}}}{m}$ ($|T| = |T'| = m$) and $a \in W_T$, $a' \in W_{T'}$:
   - If $T \ne T'$, then $|T \cup T'| \ge m + 1$, so
     $$F_*(T,a) \cap F_*(T',a') \subseteq A_{T,a} \cap A_{T',a'} \subseteq A_T \cap A_{T'} = A_{T \cup T'} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}).$$
   - If $T = T'$ and $a \ne a'$, then $F_*(T,a) \cap F_*(T,a') \subseteq A_{T,a} \cap A_{T,a'} = \emptyset$ everywhere on $\mathbb{F}_2^n$.
   Consequently, the flats $\{A_{T,a}\}_{|T|=m, a \in W_T}$ (and $\{F_*(T,a)\}_{|T|=m, a \in W_T}$) are pairwise disjoint on $\mathbb{F}_2^n \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.

3. (**Exact functorial vertical containment across levels $2 \le |S| \le |T| = m$**) For any $S \subseteq H_{\mathrm{deep}}$ with $2 \le |S| \le m$ and any $b \in W_S$:
   - If $S \subseteq T$ and $b = a|_S$, then $F_*(T,a) \subseteq A_{T,a} \subseteq A_{S, a|_S}$ and $\mathbf{1}_{A_{S, a|_S}}|_{A_{T,a}} \equiv 1$;
   - If $S \subseteq T$ and $b \ne a|_S$, then $A_{T,a} \cap A_{S,b} = \emptyset$ and $\mathbf{1}_{A_{S,b}}|_{A_{T,a}} \equiv 0$;
   - If $S \not\subseteq T$, then $|T \cup S| \ge m + 1$, so $A_{T,a} \cap A_{S,b} \subseteq A_{T \cup S} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ and $\mathbf{1}_{A_{S,b}}|_{A_{T,a} \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})} \equiv 0$.

4. (**Real-phase reduction on $A_{T,a}$ and $F_*(T,a)$**) On each non-empty $A_{T,a}$ (and hence on $F_*(T,a)$), fixing $x_a \in F_*(T,a)$ and $l_1 \in T$, every phase $\tau_l|_{A_{T,a}}$ ($l \in T$) factors as $\tau_l(x) = \eta_{l,T,a}\tau_{l_1}(x)(-1)^{\tilde{q}_{l,a}(x)}$ with constant $\eta_{l,T,a} \in \mu_4$ and quadratic $\tilde{q}_{l,a} : A_{T,a} \to \mathbb{F}_2$.

## Description

Establishes the foundational containment and disjointness properties of the poset of relative affine-phase subflats $A_{T,a}$ and parity-fibre affine hulls $F_*(T,a)$ across arbitrary cell multiplicities $m \ge 2$. Proves that $m$-cell parity subflats have zero downward leakage to multiplicity $< m$, strictly disjoint supports outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, and exact functorial containment $A_{T,a} \subseteq A_{S, a|_S}$ for all subsets $S \subseteq T$, enabling zero-crosstalk telescoping across multiple overlap levels simultaneously.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 1, Lemma 1.1).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Correct. All four clauses follow from the definitions; (4) checked by hand: on $A_{T,a}$ the integer $\lambda_l-\lambda_{l_1}$ has constant parity, so it is a constant plus twice an affine form. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802 entry unclear in the text.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; Lemma 1.1 is set theory plus S2462, S2900 and never invokes S2801 (R08).
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 33 proves clause 4 directly; S2900 is not invoked; edge dropped, status unchanged.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
