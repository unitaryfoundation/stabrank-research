---
id: S2280
aliases: [S2280]
kind: theorem
title: "2-adic valuation-tower mod-varpi indicator cascade for lifts of deep two-strand chain vectors"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0662, S0663, S1320, S1540, S1541, S1680, S4254]
assumes: []
concludes: []
related: [S1322, S1546, S2183, S2281, S2282, S2283]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [chain, lossless-lifts, walsh-slices, valuation-cascade, round30]
lean:
statement_sha: 4fb24a74c88173c6
---

## Statement

Let $V = \mathrm{span}_{\mathbb{C}}(\mathcal{B})$ be the span of a non-degenerate two-strand chain ([[S0662]], [[S0663]]) on $\mathbb{F}_2^n = \mathbb{F}_2^m \times \mathbb{F}_2^r$ of length $L \ge 1$ and dimension $M = 4L + 2$, with piece basis $\mathcal{B} = \{u^0, u'^0\} \cup \bigcup_{j=1}^L \{B^{j-1}_1, u'^j_1, B^{j-1}_2, u'^j_2\}$. Let $c = \sum_{l \in \mathcal{B}} x_l r_l \in V \cap \mathbb{Z}[i]^{2^n}$ have depth $e^{\min}(V,c) = 2L + \delta \ge 2L + 1$ ($\delta \in \{1, 2\}$), so that the level-$j$ pieces have $\varpi$-adic valuation $v_j := -\delta - 2(L - j) \le -1$ ([[S1541]]). Let $\tilde{t} = \sum_{l \in \mathcal{B}} (x_l/\sigma_l)\tilde{s}_l \in \{0,1\}^{2^{n+k}}$ be any $k$-ancilla lift in $V$ ([[S1680]]) with respect to a full-support stabilizer functional $\varphi \in \mu_4^{2^k}$, and for $z \in \mathbb{F}_2^k$ let $b_z = \sum_{l \in \mathcal{B}} x_l o_l \in \mathbb{Z}[i]^{2^n}$ be its $z$-Walsh slice with normalised piece slices $o_l = s'_l(\cdot, z) \in (\{0\} \cup \mu_4)^{2^n}$ ([[S2180]]).

1. **(Universal $\bmod\,\varpi$ Support-Indicator Law):** Because $\zeta \equiv 1 \pmod{\varpi}$ for every $\zeta \in \mu_4 = \{\pm 1, \pm i\}$, every slice option $o_l = \mu_{l,z} X^{\alpha_l(z)} Z^{\beta_l(z)} r_l$ reduces modulo $\varpi = 1+i$ to the pure support indicator $o_l \equiv \mathbf{1}_{\mathrm{supp}(o_l)} \pmod{\varpi}$, completely independent of $\mu_{l,z} \in \mu_4$ and $\beta_l(z) \in W_l^*$. Moreover, for $\zeta_1, \zeta_2 \in \mu_4$, $\zeta_1 + \zeta_2 \equiv 0 \pmod{2\mathbb{Z}[i]}$ if and only if $\zeta_2 / \zeta_1 \in \{\pm 1\}$.
2. **(Level-$0$ Lock):** Multiplying $b_z \in \mathbb{Z}[i]^{2^n}$ by $\varpi^{-v_0}$ and reducing modulo $\varpi^2 = 2i$ annihilates all pieces from levels $j \ge 1$ ($v_j \ge v_0 + 2$) and forces $o_{u^0}(x) + o_{u'^0}(x) \equiv 0 \pmod{2\mathbb{Z}[i]}$ for all $x \in \mathbb{F}_2^n$. Thus $\mathrm{supp}(o_{u^0}) = \mathrm{supp}(o_{u'^0}) = A_{0,z}$, where either $A_{0,z} = \emptyset$ or $A_{0,z} = \mathbb{F}_2^m \times \{k_0(z)\}$ for a unique $k_0(z) \in \mathbb{F}_2^r$, and $o_{u'^0}(x)/o_{u^0}(x) = (-1)^{\tilde{q}_{0,z}(x)} \in \{\pm 1\}$ on $A_{0,z}$. This partitions $A_{0,z} = \tilde{Z}_{0,z} \sqcup \tilde{N}_{0,z}$ ($\tilde{Z}_{0,z} = \{\tilde{q}_{0,z}=0\}$, $\tilde{N}_{0,z} = \{\tilde{q}_{0,z}=1\}$) so that $x_{u^0}o_{u^0} + x_{u'^0}o_{u'^0}$ equals the **integral** vector $\gamma o_{u^0}(x)$ ($\gamma = c|_{N_0 \times \{0\}} \in \mathbb{Z}[i]$) on $\tilde{N}_{0,z}$ and has valuation **exactly $v_1 = v_0 + 2$** everywhere on $\tilde{Z}_{0,z}$.
3. **(Inductive Level-$j$ $\bmod\,\varpi$ Support Equation, $1 \le j \le L$):** At each level $j \in \{1, \dots, L\}$ where the sum of pieces from levels $< j$ is integral outside $\tilde{Z}_{j-1, z}$ and has valuation $v_j$ on $\tilde{Z}_{j-1, z}$, multiplying $b_z$ by $\varpi^{-v_j}$ and reducing modulo $\varpi$ kills all integral residuals from levels $< j$ and all shallower pieces from levels $> j$, yielding the exact Boolean indicator identity on all of $\mathbb{F}_2^n$:
   $$\mathbf{1}_{\tilde{Z}_{j-1, z}} \;=\; \bigoplus_{a \in \{1,2\}} \bigl(\mathbf{1}_{\mathrm{supp}(o_{B^{j-1}_a})} \oplus \mathbf{1}_{\mathrm{supp}(o_{u'^j_a})}\bigr) \qquad \text{in } \mathbb{F}_2^{2^n}.$$

## Description

In a general lift in $V$ ([[S1680]]), the non-zero Walsh slices $b_z = \sum_{l \in \mathcal{B}} x_l s'_l(\cdot, z)$ ($z \ne 0$) need not lie in $V$ because the frequency twists $Z^{\beta_l(z)}$ need not be constant on the atoms of $V$. However, `S1680`(2) guarantees $b_z \in \mathbb{Z}[i]^{2^n}$ and $b_z \equiv c \pmod{2\mathbb{Z}[i]^{2^n}}$ unconditionally. Because every fourth root of unity is $\equiv 1 \pmod{\varpi}$ and the valuation profile $v_j = -\delta - 2(L-j)$ of a deep chain vector steps by $\varpi^2 = 2i$ between consecutive levels while the differences $x_{u^0} - x_{u'^0} = \gamma$ and $x_{B^{j-1}_a} - x_{u'^j_a} = e^j_a n^j_a$ are already in $\mathbb{Z}[i]$ ([[S1541]]), reducing $\varpi^{-v_j} b_z$ modulo $\varpi$ and modulo $\varpi^2$ strips away all phases $\mu_{l,z}$ and character twists $\beta_l(z)$ at every level $j = 0, 1, \dots, L$. This converts the 2-adic integrality of $b_z$ into a rigid tower of $\mathbb{F}_2$-linear support equations coupling $\tilde{Z}_{j-1, z}$ to $\mathrm{supp}(o_{B^{j-1}_a})$ and $\mathrm{supp}(o_{u'^j_a})$.

## Evidence

- Proved in `attacks/round30-structure/31-referee26-off-support-lifts.md` (Lemma 2.0 and Theorem 2.1).
- Computationally verified in `scripts/r30_31_check.py` (Tests 4 and 5) on $L=1$ ($n=5, M=6$) and $L=2$ ($n=6, M=10$) two-strand chains.

## History

- 2026-10-14 created in round 30 by route 31.
- 2026-10-31 Reads slices in the sigma normalisation, as a Pauli image of the ray; this is S4254 clause 2. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
