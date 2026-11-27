---
id: S2860
aliases: [S2860]
kind: lemma
title: Phase-ratio quadric geometry, symplectic rank drop, and isotropy codimension bound on flat intersections
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S4261]
assumes: []
concludes: []
related: [S2149, S2242, S2342, S2401, S2403]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N13.md]
superseded_by:
tags: [symplectic-rank, quadric-atom, isotropic-subflat, code-merging, phase-ratio, round31]
statement_sha: 6b63a87fc25ca01a
---

## Statement

Let $s_{l_1} = \tau_{l_1}\mathbf{1}_{A_{l_1}}$ and $s_{l_2} = \tau_{l_2}\mathbf{1}_{A_{l_2}}$ be two stabilizer pieces on $\mathbb{F}_2^n$ with non-empty intersection flat $A_{12} := A_{l_1} \cap A_{l_2} = x_0 + W_{12}$ of dimension $d_{12} = \dim_{\mathbb{F}_2} W_{12}$. Write their relative phase ratio $\omega_{12}(x) := \overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \mu_4$ on $A_{12}$ as
$$\omega_{12}(x) = i^{\ell_{12}(x)}(-1)^{\beta_{12}(x)},$$
where $\ell_{12} : A_{12} \to \mathbb{F}_2$ is affine-linear ($\deg_{\mathbb{F}_2} \ell_{12} \le 1$) with homogeneous linear part $\ell_{12}^{\mathrm{lin}} : W_{12} \to \mathbb{F}_2$, and $\beta_{12} : A_{12} \to \mathbb{F}_2$ is quadratic ($\deg_{\mathbb{F}_2} \beta_{12} \le 2$) with alternating bilinear polar form $B_{\beta_{12}}(w, u) = \beta_{12}(x+w+u) \oplus \beta_{12}(x+w) \oplus \beta_{12}(x+u) \oplus \beta_{12}(x)$. Let $W_{12}^0 := \ker(\ell_{12}^{\mathrm{lin}}) \le W_{12}$ and let
$$2r_{12} := \operatorname{rank}_{\mathbb{F}_2}\!\bigl(B_{\beta_{12}}\big|_{W_{12}^0 \times W_{12}^0}\bigr)$$
be the symplectic rank of $\beta_{12}$ on $W_{12}^0$. For $\zeta \in \mu_4$, let $Q_{12}(\zeta) := \{x \in A_{12} : \omega_{12}(x) = \zeta\}$. Then:
1. **(Exact Atom Sizes and Relation to Total Bilinear Rank):** On $W_{12}^0 \times W_{12}^0$, $B_{\beta_{12}}$ coincides with the total bilinear difference form $\widetilde{B}_{\tau_{l_1}} - \widetilde{B}_{\tau_{l_2}}$ of [[S2340]], whose rank $\tilde{r}_{12}$ on $W_{12}$ satisfies $\tilde{r}_{12} = 2r_{12}$ if $\ell_{12}$ is constant on $A_{12}$ and $\tilde{r}_{12} \in \{2r_{12}+1, 2r_{12}+2\}$ if $\ell_{12}$ is non-constant on $A_{12}$. On each non-empty fiber $H_a := \{x \in A_{12} : \ell_{12}(x) = a\}$ ($a \in \{0, 1\}$), the two atoms $Q_{12}(\pm i^a)$ have sizes $\frac{1}{2}|H_a|(1 \pm \varepsilon_a 2^{-r_{12}})$ ($\varepsilon_a \in \{\pm 1\}$) or $\frac{1}{2}|H_a|$.
2. **(Symplectic Rank Drop Under Subflat Restriction):** For every non-empty affine subflat $B \subseteq A_{12}$ of relative codimension $c := \mathrm{codim}_{A_{12}}(B)$ and every $a \in \{0, 1\}$ with $B_a := B \cap \{\ell_{12} = a\} \ne \emptyset$, the restricted alternating form $B_{\beta_{12}}$ on $U_B^0 := \operatorname{dir}(B_a) = \operatorname{dir}(B) \cap W_{12}^0$ has symplectic rank $2r_{12}(B_a)$ satisfying
   $$r_{12}(B_a) \ge r_{12} - \mathrm{codim}_{W_{12}^0}(U_B^0) \ge r_{12} - c.$$
3. **(Lower Bound on Both Quadric Level Sets When $c < r_{12}$):** Whenever $c = \mathrm{codim}_{A_{12}}(B) < r_{12}$, for every non-empty fiber $B_a = B \cap \{\ell_{12} = a\}$ and every affine-linear form $\ell' : A_{12} \to \mathbb{F}_2$, the shifted quadratic function $\beta_{12} \oplus \ell'$ has symplectic rank $2r_{12}(B_a) \ge 2(r_{12} - c) \ge 2$ on $B_a$, so both level sets $b \in \{0, 1\}$ satisfy
   $$\bigl|\{x \in B_a : \beta_{12}(x) \oplus \ell'(x) = b\}\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|B_a| \ge \frac{1}{4}|B_a| \ge \frac{1}{8}|B|$$
   (and $\ge \frac{3}{8}|B_a| \ge \frac{3}{16}|B|$ when $r_{12} \ge c + 2$).
4. **(Symplectic Isotropy Codimension Bound):** If $B \subseteq A_{12}$ is a non-empty affine subflat contained inside $\{x \in A_{12} : \ell_{12}(x) = a,\ \beta_{12}(x) \oplus \ell'(x) = b\}$ for some $a, b \in \{0, 1\}$ and some affine-linear form $\ell' : A_{12} \to \mathbb{F}_2$ (in particular, if $B \subseteq Q_{12}(\zeta)$ for some $\zeta \in \mu_4$), then $\operatorname{dir}(B)$ is a totally isotropic subspace of $(W_{12}^0, B_{\beta_{12}})$, forcing
   $$\mathrm{codim}_{A_{12}}(B) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0), \qquad |B| \le 2^{d_{12} - r_{12} - \mathrm{codim}_{W_{12}}(W_{12}^0)}.$$

## Description

Establishes the exact symplectic geometry of the four relative phase atoms $Q_{12}(\pm 1), Q_{12}(\pm i)$ on a pairwise flat intersection $A_{12} = A_{l_1} \cap A_{l_2}$. Because the alternating polar form $B_{\beta_{12}}$ of the quadratic bit $\beta_{12}$ has rank $2r_{12}$ on $W_{12}^0 = \ker(\ell_{12}^{\mathrm{lin}})$ and is invariant under adding any affine-linear form $\ell'$, restricting to an affine subflat $B \subseteq A_{12}$ of codimension $c < r_{12}$ leaves a non-degenerate quadratic form of rank $\ge 2(r_{12} - c) \ge 2$ on every non-empty fiber $B \cap \{\ell_{12} = a\}$, forcing both quadric level sets to have density $\ge \frac{1}{2}(1 - 2^{-(r_{12}-c)}) \ge \frac{1}{4}$ on that fiber. Conversely, any subflat $B$ on which $\ell_{12}$ and $\beta_{12} \oplus \ell'$ are constant must be totally isotropic for $B_{\beta_{12}}$, forcing $\mathrm{codim}_{A_{12}}(B) \ge r_{12}$.

## Evidence

Proved in `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md` Section 1 (Lemma 1.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 29.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route 29 names S2520 only in its focus line; proofs use S2340, S2522, S2524.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N13.md`): Correct. Every clause checked. The step $\tilde r_{12}\ne 2r_{12}$, left to "standard classification", follows because the radical lies in $W_{12}^0$. |
- 2026-10-30 Referee N13: listed, never invoked in the proof; attacks/round36-referee/Z8-report.md.
- 2026-10-31 Uses the form $\widetilde B_{\tau}$ and its rank, which stand in S4261; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
