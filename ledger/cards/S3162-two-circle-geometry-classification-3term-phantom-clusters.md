---
id: S3162
aliases: [S3162]
kind: lemma
title: Two-circle geometry and exact classification of 3-term phantom clusters on affine flats
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2341, S2342, S2620, S2622, S2681]
assumes: []
concludes: []
related: [S0023, S0351, S0622, S2149]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: []
superseded_by: S3979
tags: [dicke, phantom-cluster, two-circle-geometry, 3-cells, symplectic-isotropy, round31]
statement_sha: 145f8377d965e3b3
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be any non-empty affine flat, let $\tau_1, \tau_2, \tau_3 : A \to \mu_4 = \{\pm 1, \pm i\}$ be three Clifford phases on $A$, and let $c_1, c_2, c_3 \in \mathbb{C} \setminus \{0\}$ be non-zero complex coefficients such that $c_1\tau_1(x) + c_2\tau_2(x) + c_3\tau_3(x) = 0$ for all $x \in A$. Set $\psi_1(x) := \overline{\tau_3(x)}\tau_1(x) \in \mu_4$ and $\psi_2(x) := \overline{\tau_3(x)}\tau_2(x) \in \mu_4$. Then:
1. **(Two-Non-Concentric-Circles Image Restriction):**
   For every $x \in A$, the complex point $z(x) := c_1\psi_1(x)$ lies in the intersection of the two circles $\mathcal{C}_1 = \{z \in \mathbb{C} : |z| = |c_1|\}$ (centered at $0$) and $\mathcal{C}_2 = \{z \in \mathbb{C} : |z + c_3| = |c_2|\}$ (centered at $-c_3 \ne 0$). Because $\mathcal{C}_1$ and $\mathcal{C}_2$ are non-concentric, $|\mathcal{C}_1 \cap \mathcal{C}_2| \le 2$, and since $\psi_2(x) = (-c_3 - c_1\psi_1(x))/c_2$, we have
   $$\big|\operatorname{im}(\psi_1|_A)\big| = \big|\operatorname{im}(\psi_2|_A)\big| \le 2.$$
2. **(Exact Two-Regime Dichotomy and Symplectic Isotropy $r_{ij}(A) = 0$):**
   The local phase rank $\rho_{\{1,2,3\}}(A) = \dim_{\mathbb{C}}\operatorname{span}\{\tau_1|_A, \tau_2|_A, \tau_3|_A\}$ belongs to $\{1, 2\}$, all three pairwise symplectic bilinear ranks vanish identically on $A$ ($r_{12}(A) = r_{13}(A) = r_{23}(A) = 0$), and $\{1, 2, 3\}$ falls into one of two exact regimes:
   - **Regime I ($\rho_{\{1,2,3\}}(A) = 1$, $|\operatorname{im}(\psi_1|_A)| = 1$ — Fully Coherent Triple on $A$):** $\psi_1(x) \equiv \zeta_1 \in \mu_4$ and $\psi_2(x) \equiv \zeta_2 \in \mu_4$ are constant across $100\%$ of $A$, with $c_1\zeta_1 + c_2\zeta_2 + c_3 = 0$ ($r_{\lambda,\mathrm{rel}}(\{1,2,3\}) = 0$).
   - **Regime II ($\rho_{\{1,2,3\}}(A) = 2$, $|\operatorname{im}(\psi_1|_A)| = 2$ — $\delta = 1$ Affine-Hyperplane Split Triple on $A$):** Up to a permutation of $(1, 2, 3)$, $\operatorname{im}(\psi_2|_A) = \{\eta_2, i\eta_2\} \subseteq \mu_4$ is an adjacent pair, $\operatorname{im}(\psi_1|_A) = \{\eta_1, -\eta_1\} \subseteq \mu_4$ is an opposite pair, the coefficients satisfy
     $$c_1 = -\frac{1-i}{2}\bar{\eta}_1\eta_2 c_2 = \varpi^{-1}(-i\bar{\eta}_1\eta_2) c_2, \qquad c_3 = -\frac{1+i}{2}\eta_2 c_2 = \varpi^{-1}(\eta_2) c_2, \qquad \frac{c_1}{c_3} = -i\bar{\eta}_1 \in \mu_4$$
     (so $|c_1| = |c_3| = |c_2|/\sqrt{2}$, and when $c_j \in \mathbb{Q}(i)^\times$, $e_1 = e_3 = e_2 + 1$), and there is an affine-linear form $\ell : A \to \mathbb{F}_2$ ($\deg_{\mathbb{F}_2}\ell = 1$) partitioning $A = H_0 \sqcup H_1$ into two parallel hyperplanes on each of which all three phases are proportional ($\rho_{\{1,2,3\}}(H_0) = \rho_{\{1,2,3\}}(H_1) = 1$, $\psi_1 = \eta_1(-1)^{\ell(x)}$, $\psi_2 = \eta_2 i^{\ell(x)}$).

## Description

Provides a complete geometric classification of 3-term Phantom Clusters $c_1\tau_1 + c_2\tau_2 + c_3\tau_3 \equiv 0$ on an affine flat $A$ over $\mathbb{C}$. Because two non-concentric circles in $\mathbb{C}$ intersect in at most two points, the relative phases $\overline{\tau_3}\tau_1$ and $\overline{\tau_3}\tau_2$ can take at most two values on $A$ and must be purely affine on $A$ ($r_{ij}(A) = 0$), forcing either full coherence ($\rho = 1$) or a $\delta = 1$ hyperplane split ($\rho = 2$).

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 3, Lemma 3.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R18.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Wrong. Classification proved, but the displayed $\varpi^{-1}(\dots)$ forms of $c_1,c_3$ are false for $\varpi=1+i$ (off by the unit $-i$); explicit $A=\mathbb F_2$ example. Rest holds. |
- 2026-10-30 attacks/round35-repair/W2-J-report.md: the two $\varpi^{-1}$ forms in the Regime II display are off by the unit $-i$; S3979 prints the corrected forms.
