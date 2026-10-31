---
id: S2624
aliases: [S2624]
kind: theorem
title: Pair-eliminated general-mu0 2-adic layer slicing theorem starting at multiplicity 3
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0052, S0420, S0425, S2102, S2161, S2162, S2221, S2260, S2261, S2342, S2343, S2420, S2424, S2580, S4060]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2150, S2346, S2405, S4115]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4115
tags: [dicke, pair-elimination, general-mu0, 2-adic-slicing, spanning-tree, shell-free, round31]
statement_sha: 1aac22ac877005a7
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)$), fix any integers $\mu_0 \ge 2$ and $e_{\mathrm{sh}} \ge 0$ (default $e_{\mathrm{sh}} = 0$), and put
$$e_{\mathrm{cell}}^*(\mu_0) := e_{\mathrm{sh}} + 2 + \bar{e}_{\mathrm{cell}}(\mu_0), \qquad e_{\mathrm{acell}}^*(\mu_0) := e_{\mathrm{sh}} + 2 + \bar{e}_{\mathrm{acell}}(\mu_0),$$
where $\bar{e}_{\mathrm{cell}}(2) = \bar{e}_{\mathrm{acell}}(2) = 0$, and for $\mu_0 \ge 3$, $\bar{e}_{\mathrm{cell}}(\mu_0) = s_{\mu_4}(\mu_0)$ and $\bar{e}_{\mathrm{acell}}(\mu_0) = s_{\mathbb{R}}(\mu_0)$ (`S0420`, `S2260`, `S2261`). For $e_* \in \{e_{\mathrm{cell}}^*(\mu_0), e_{\mathrm{acell}}^*(\mu_0)\}$, set
$$a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil, \qquad T_*(\mu_0) := a_N - 1 + \left\lceil \frac{k}{2}(e_* + 3) \right\rceil,$$
$$L := \{l \in [M] : \dim A_l \le T_*(\mu_0)\}, \qquad U_{\le T_*(\mu_0)} := \bigcup_{l \in L} A_l, \qquad H_{\mathrm{deep}} := \{l \in [M] : \dim A_l > T_*(\mu_0),\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$
Then:
1. **(Spanning-Tree Elimination of All 1-Cells and 2-Cells Before Möbius Expansion):**
   By [[S2343]](1) (with $\varpi^3$-normalized pieces [[S2342]]), there exist replacement coefficients $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ on the **original high flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$** such that the residual deep web $r_{\mathrm{deep}}(x) := \sum_{l \in H_{\mathrm{deep}}} (c_l - \tilde{c}_l) \tau_l(x) \mathbf{1}_{A_l}(x)$ vanishes identically on all 1-cells and all 2-cells of $H_{\mathrm{deep}}$ outside $U_{\le T_*(\mu_0)}$, satisfies $r_{\mathrm{deep}}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ everywhere on $\mathbb{F}_2^n \setminus U_{\le T_*(\mu_0)}$, and is supported purely on $H_{\ge e_{\mathrm{sh}}+3} := \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 3\}$ with $\hat{c}_l := c_l - \tilde{c}_l$ constant on each Case-A connected component of $\Gamma_2^{\mathrm{deep}}$.
2. **(Truncated Möbius Recombination Starting at $|S| = 3$ and Shell-Free Layer Slicing):**
   Applying truncated Boolean Möbius replacement (`S2102`, `S2424`, `S2580`) to $r_{\mathrm{deep}}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$ has local cell replacement $\tilde{f}_T \equiv 0$ for **all** $|T| \in \{1, 2\}$, so the Möbius coefficients $\tilde{g}_S$ vanish identically for $|S| \in \{1, 2\}$ and only intersection flats $A_S$ of order **$3 \le |S| \le \mu_0$** ($S \subseteq H_{\ge e_{\mathrm{sh}}+3}$) enter the replaced web. Applying shell-free [[S0052]] (as in [[S2343]](2)) yields for **every** cover $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge e_{\mathrm{sh}}+3}, [3, \mu_0], T_*(\mu_0))\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}}(k)$$
   $$\le \Bigg(|L| + \sum_{j=3}^{\mu_0} \binom{|H_{\ge e_{\mathrm{sh}}+3}|}{j}\Bigg) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}}(k)$$
   (for $e_* = e_{\mathrm{cell}}^*(\mu_0)$, and with $2^{j-1}\binom{|H_{\ge e_{\mathrm{sh}}+3}|}{j}$ for $e_* = e_{\mathrm{acell}}^*(\mu_0)$), eliminating both the $\binom{|H_{\mathrm{deep}}|}{2}$ quadratic term and the $D_{k-1}(n)$ shell term of [[S2405]], [[S2424]], and [[S2580]].

## Description

Combines the spanning-tree pair-web exchange of [[S2343]] with the general-$\mu_0$ truncated Möbius cell/acell replacement of [[S2424]] and [[S2580]]. Because [[S2343]] absorbs all 1-cells and 2-cells onto the original high flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$ with coefficients in $\varpi^{-(e_{\mathrm{sh}}+2)} R$, the residual deep sum $r_{\mathrm{deep}}$ vanishes identically on all cells of multiplicity $\le 2$ off $U_{\le T_*(\mu_0)}$, so its Möbius expansion begins at $|S| = 3$ instead of $|S| = 2$.

## Evidence

Proved in `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md` (Section 5, Theorem 5.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N05.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 2 by Agent 17.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: Thm 5.1(2) closes off $U$, low flats and a cover; that step is S4060. Route 17 never invokes S2345(1) as sealed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Wrong. For $\mu_0\ge3$ the web cannot be confined to $S\subseteq H_{\ge e_{\rm sh}+3}$: pairs there plus a depth-1 piece carry $r_{\rm deep}\ne0$. Explicit example. Inequality not refuted, only unproved. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N05.md; for $\mu_0\ge3$ the web cannot be confined to $H_{\ge e_{sh}+3}$, example E3. S4115 has the web on $H_{deep}$.
