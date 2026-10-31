---
id: S2342
slug: varpi3-phase-normalization-and-2cell-component-collapse
title: Modulo-varpi-cubed phase normalization and exact 2-cell coefficient-difference collapse
kind: theorem
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N38.md]
priority: high
tags: [padic-valuation, phase-normalization, 2-cell-confinement, pair-web]
uses: [S2242, S2240]
assumes: []
concludes: []
updated: 2026-04-13
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: c06b54d1c6549796
---

## Statement

Let $(R, \varpi)$ be the local DVR of $\mathbb{Z}[i]$ at $\varpi = 1+i$ ($\varpi^2 = 2i$, $v_\varpi(2) = 2$), and let $t_{\mathrm{deep}}(x) = \sum_{l \in H_{\mathrm{deep}}} c_l s_l(x)$ be the deep piece of a stabilizer decomposition on $\mathbb{F}_2^n \setminus U_{\le T_*}$ with shallow threshold $e_{\mathrm{sh}} \ge 0$, so that $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$.

1. **(Canonical $\varpi^3$-phase normalization)** The natural reduction map $\mu_4 = \{\pm 1, \pm i\} \to (R / \varpi^3 R)^\times$ is a bijection of $4$-element groups. Consequently, for every $l \in H_{\mathrm{deep}}$ with $c_l = \varpi^{-e_l} u_l$ ($u_l \in R^\times$), there is a unique fourth root of unity $\omega_l \in \mu_4$ such that $u_l \equiv \omega_l \pmod{\varpi^3 R}$. Absorbing $\omega_l$ into the stabilizer phase $\tau_l(x) \leftarrow \omega_l \tau_l(x)$ (which preserves the stabilizer state structure of $s_l$), every coefficient $c_l$ takes the normalized form
   $$
   c_l = \varpi^{-e_l}\bigl(1 + \varpi^3 r_l\bigr), \qquad r_l \in R.
   $$

2. **(Exact sign anti-alignment and difference collapse on deep 2-cells)** Under the normalization of Part 1, let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ satisfy $\max(e_{l_1}, e_{l_2}) \ge e_{\mathrm{sh}} + 3$, and suppose the deep 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is non-empty. Then:
   - $e_{l_1} = e_{l_2} =: e$;
   - For every $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, the normalized phases satisfy the exact anti-alignment identity
     $$
     \tau_{l_2}(x) = -\tau_{l_1}(x), \qquad \text{i.e.,} \qquad s_{l_2}(x) = -s_{l_1}(x);
     $$
   - On $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, the deep sum collapses to a single state multiplied by the coefficient difference:
     $$
     t_{\mathrm{deep}}(x) = (c_{l_1} - c_{l_2}) \tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R,
     $$
     and therefore
     $$
     c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \Longleftrightarrow \qquad \varpi^{-(e-3)}(r_{l_1} - r_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R.
     $$

3. **(Pair-web component collapse)** Define the deep 2-cell graph $G_2 = (H_{\mathrm{deep}}, E_2)$ by placing an edge $\{l_1, l_2\} \in E_2$ whenever $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$. On every connected component $\mathcal{K} \subseteq H_{\mathrm{deep}}$ of $G_2$ of depth $e_{\mathcal{K}} \ge e_{\mathrm{sh}} + 3$, fixing a root $l_0 \in \mathcal{K}$ gives
   $$
   c_l - c_{l_0} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \text{for every } l \in \mathcal{K}.
   $$

## Proof / Evidence

**Part 1.** Since $R / \varpi R \cong \mathbb{F}_2$, the unit group $(R / \varpi^3 R)^\times$ consists of the classes of $1 + a\varpi + b\varpi^2$ with $a, b \in \{0,1\}$, so $|(R / \varpi^3 R)^\times| = 4$. In $R = \mathbb{Z}[i]_{(1+i)}$, we have $1 - (-1) = 2 = -i\varpi^2 \in \varpi^2 R \setminus \varpi^3 R$, $1 - i = -i(1+i) = -i\varpi \in \varpi R \setminus \varpi^2 R$, and $1 - (-i) = 1+i = \varpi \in \varpi R \setminus \varpi^2 R$. Thus the pairwise differences of $\{1, -1, i, -i\}$ all have $\varpi$-adic valuation $1$ or $2 < 3$, so the four elements of $\mu_4$ are pairwise distinct modulo $\varpi^3 R$. Since $|\mu_4| = |(R/\varpi^3 R)^\times| = 4$, the map $\mu_4 \to (R/\varpi^3 R)^\times$ is a bijection. Replacing $\tau_l$ by $\omega_l \tau_l$ and $u_l$ by $\omega_l^{-1} u_l \equiv 1 \pmod{\varpi^3 R}$ gives $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ with $r_l \in R$.

**Part 2.** By S2241, non-emptiness of $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ forces $e_{l_1} = e_{l_2} =: e \ge e_{\mathrm{sh}} + 3$. For any $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, the only active deep indices at $x$ are $l_1$ and $l_2$, so
$$
t_{\mathrm{deep}}(x) = c_{l_1} \tau_{l_1}(x) + c_{l_2} \tau_{l_2}(x) = \varpi^{-e}\bigl(\tau_{l_1}(x) + \tau_{l_2}(x)\bigr) + \varpi^{-(e-3)}\bigl(r_{l_1}\tau_{l_1}(x) + r_{l_2}\tau_{l_2}(x)\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.
$$
Multiplying by $\varpi^e \tau_{l_1}(x)^{-1} \in R$ and setting $\zeta(x) := \tau_{l_2}(x)/\tau_{l_1}(x) \in \mu_4$, we obtain
$$
1 + \zeta(x) + \varpi^3\bigl(r_{l_1} + r_{l_2}\zeta(x)\bigr) \in \varpi^{e - e_{\mathrm{sh}}} R \subseteq \varpi^3 R.
$$
Hence $1 + \zeta(x) \equiv 0 \pmod{\varpi^3 R}$, i.e., $\zeta(x) \equiv -1 \pmod{\varpi^3 R}$. By the injectivity of $\mu_4 \to (R/\varpi^3 R)^\times$ from Part 1, $\zeta(x) = -1$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ for every $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. Substituting $\tau_{l_2}(x) = -\tau_{l_1}(x)$ back into $t_{\mathrm{deep}}(x)$ gives $t_{\mathrm{deep}}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Since $\tau_{l_1}(x) \in \mu_4 \subseteq R^\times$ is a unit, $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$.

**Part 3.** Along any path $l_0 = v_0, v_1, \dots, v_s = l$ in a connected component $\mathcal{K}$ of $G_2$ of depth $\ge e_{\mathrm{sh}}+3$, Part 2 gives $c_{v_j} - c_{v_{j-1}} \in \varpi^{-e_{\mathrm{sh}}} R$ for each $1 \le j \le s$. Summing over $j$ in the $R$-module $\varpi^{-e_{\mathrm{sh}}} R$ yields $c_l - c_{l_0} \in \varpi^{-e_{\mathrm{sh}}} R$.

## Obstructions / Notes

- In S2242-S2243, coefficients were only normalized modulo $\varpi^2 R$ (using $\mu_4 \twoheadrightarrow (R/\varpi^2 R)^\times$, which has kernel $\{\pm 1\}$), leaving a residual sign ambiguity $\zeta_* \in \{\pm 1\}$ and requiring edge-by-edge expansion into $\binom{|H_{\mathrm{deep}}|}{2}$ pairwise intersection flats $A_l \cap A_{l'}$.
- Exploiting the full bijection $\mu_4 \stackrel{\sim}{\to} (R/\varpi^3 R)^\times$ eliminates all ambiguity up to $\varpi^3$: at depth $e \ge e_{\mathrm{sh}}+3$, $\tau_{l_2} = -\tau_{l_1}$ holds identically on the 2-cell, and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ directly on the original state $s_{l_1}$.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N38.md`): Minor. Bijection, anti-alignment and collapse hold; the card cites S2241 for $e_{l_1}=e_{l_2}$, which it does not say, and $e_{\mathcal K}$ is undefined; both repaired in two lines from the sealed hypothesis. |
- 2026-10-30 Never invoked, as N38 reports; attacks/round36-referee/Y1-report.md.
- 2026-10-30 Referee N38: S2240 defines $H_{\rm deep}$, $U_{\le T_*}$; the four removed are never invoked. attacks/round36-referee/Y3-report.md.
