---
id: S2566
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [dicke, code-merging, sinha-lovitz, 2-cell-kraft, phase-collision, stabilizer-rank]
uses: [S0001, S2241]
related: [S0023, S0622, S2149, S2565, S2567, S4112]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Deep 2-cell phase-collision versus 3-overlap Kraft dichotomy and Sinha-Lovitz code-merging bound"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4112
statement_sha: b6e211d88cfb6ba0
---

## Statement

Let $\Phi = \sum_{l=1}^r \tilde{\phi}_l$ be a rank-$r$ stabilizer decomposition of $\lvert D_k^n \rangle$ with support $U = \Lambda_k$, where each $\tilde{\phi}_l$ has support flat $A_l \subseteq \mathbb{F}_2^n$ and standardized character/quadratic-phase factor $\tau_l: A_l \to \{\pm 1, \pm i\}$ ($\tau_l(x) = i^{L_l(x)} (-1)^{Q_l(x)}$).

1. **(Sinha–Lovitz Code-Merging Criterion on Compatible Flat Pairs):** Let $l_1 \ne l_2$ be two flats with non-empty intersection $A_{12} := A_{l_1} \cap A_{l_2} \ne \emptyset$, and define the relative codimensions
   $$c(l_1, l_2) := \dim A_{l_1} - \dim A_{12} = \mathrm{codim}_{A_{l_1}}(A_{12}), \qquad c(l_2, l_1) := \dim A_{l_2} - \dim A_{12} = \mathrm{codim}_{A_{l_2}}(A_{12}).$$
   If there exists a scalar $\zeta_{12} \in \{\pm 1, \pm i\}$ such that $\bar{\tau}_{l_1}(x) \tau_{l_2}(x) = \zeta_{12}$ for all $x \in A_{12}$, then there exists a subspace $E_{12} \subseteq \mathcal{H}_n = (\mathbb{C}^2)^{\otimes n}$ supported inside the affine span $\mathrm{aff}(A_{l_1} \cup A_{l_2})$ such that
   $$\mathrm{span}\{\tilde{\phi}_{l_1}, \tilde{\phi}_{l_2}\} \subseteq E_{12}, \qquad \dim E_{12} \le 2^{c(l_1, l_2) + c(l_2, l_1)}, \qquad \chi(E_{12}) \le 2^{c(l_1, l_2) + c(l_2, l_1)},$$
   where $\chi(E_{12})$ is the subspace stabilizer rank (Sinha–Lovitz, arXiv:2610.06819v1, Definition 1.1 and Lemma 3.2).

2. **(Deep 2-Cell Phase-Collision vs. 3-Overlap Kraft Dichotomy):** For any $M \ge 3$ and any pair of flats $(l_1, l_2)$ such that $(A_{l_1} \cap A_{l_2} \cap \Lambda_k) \cap U_{\ge M} \ne \emptyset$ (where $U_{\ge M} = \{x \in \Lambda_k : \deg_{\mathcal{A}}(x) \ge M\}$), let $W_{12} := A_{12} \setminus \bigcup_{l \notin \{l_1, l_2\}} A_l$ be the pure 2-cell locus on $A_{12}$. Then at least one of the following three alternatives holds:
   - **(Phase-Compatible Mergeable Pair):** $\bar{\tau}_{l_1} \tau_{l_2}\big|_{A_{12}}$ is constant on $A_{12}$, so $(\tilde{\phi}_{l_1}, \tilde{\phi}_{l_2})$ merges into a code $E_{12}$ of dimension at most $2^{c(l_1, l_2) + c(l_2, l_1)}$ by Part 1; or
   - **(Pure 2-Cell Annihilation):** $W_{12} = \emptyset$, or $W_{12} \ne \emptyset$ and $\tilde{\phi}_{l_1}(x) + \tilde{\phi}_{l_2}(x) = 0$ for all $x \in W_{12}$, which forces an affine hyperplane $H_{12} \subsetneq A_{12}$ ($\mathrm{codim}_{A_{12}}(H_{12}) = 1$) such that $W_{12} \subseteq H_{12}$ and $A_{12} \setminus H_{12} \subseteq \bigcup_{l \notin \{l_1, l_2\}} (A_{12} \cap A_l)$; or
   - **(2-Cell Kraft Third-Flat Cover):** By [[S2260]] and [[S2263]], the remainingflats $\{A_l : l \notin \{l_1, l_2\}\}$ satisfy the Kraft inequality $\sum_{l \notin \{l_1, l_2\}} 2^{-\mathrm{codim}_{A_{12}}(A_{12} \cap A_l)} \ge \frac{1}{8}$, forcing at least one third flat $l_3 \notin \{l_1, l_2\}$ with
     $$\mathrm{codim}_{A_{12}}(A_{l_1} \cap A_{l_2} \cap A_{l_3}) \le \lceil \log_2 r \rceil + 3.$$
   Moreover, if $(A_{12} \cap \Lambda_k) \subseteq U_{\ge M}$ and $A_{12}$ is generated as an affine flat by $A_{12} \cap \Lambda_k$, then $A_{12}$ is covered on $\Lambda_k$ with multiplicity at least $M - 2$ by $\{A_l : l \notin \{l_1, l_2\}\}$.

## Proof

**Part 1:** Fix $x_0 \in A_{12}$. After translating by $x_0$, $A_{12}$ is a linear subspace of $A_{l_1}$ of codimension $c_1 = c(l_1, l_2)$ and of $A_{l_2}$ of codimension $c_2 = c(l_2, l_1)$. Choose linear complements $W_1 \subseteq \mathrm{dir}(A_{l_1})$ ($\dim W_1 = c_1$) and $W_2 \subseteq \mathrm{dir}(A_{l_2})$ ($\dim W_2 = c_2$) so that $A_{l_1} = A_{12} \oplus W_1$ and $A_{l_2} = A_{12} \oplus W_2$. By [[S0065]], $\tilde{\phi}_{l_1}$ is stabilized by a commuting Pauli group $S_1$ of rank $n$, and restricting to the subgroup $S_{12}^{(1)} \subseteq S_1$ of Pauli operators acting as $I/Z$ on $W_1$ and preserving the phase $\tau_{l_1}|_{A_{12}}$ gives an isotropic stabilizer group of rank $n - c_1$. Similarly, $A_{l_2}$ yields a stabilizer group $S_{12}^{(2)}$ of rank $n - c_2$ whose elements restrict to the same phase characters on $A_{12}$ up to the global constant $\zeta_{12}$ because $\bar{\tau}_{l_1} \tau_{l_2}|_{A_{12}} \equiv \zeta_{12}$. Taking the intersection $S_{12} := S_{12}^{(1)} \cap S_{12}^{(2)}$ inside the $n$-qubit Pauli group mod phases (or directly applying Sinha–Lovitz arXiv:2610.06819v1 Lemma 3.2 to the two stabilizer code projectors $P_1 = |\tilde{\phi}_{l_1}\rangle\langle\tilde{\phi}_{l_1}|$ and $P_2 = |\tilde{\phi}_{l_2}\rangle\langle\tilde{\phi}_{l_2}|$) produces a stabilizer code $E_{12}$ of dimension at most $2^{c_1 + c_2}$ containing both $\tilde{\phi}_{l_1}$ and $\tilde{\phi}_{l_2}$.

**Part 2:** On the pure 2-cell locus $W_{12} \subseteq A_{12} \setminus \Lambda_k$ (note that on $A_{12} \cap \Lambda_k \cap U_{\ge M}$, every point has degree $\ge M \ge 3$, so $W_{12} \cap \Lambda_k \cap U_{\ge M} = \emptyset$), only $\tilde{\phi}_{l_1}$ and $\tilde{\phi}_{l_2}$ are non-zero, so $\Phi(x) = 0 \implies \tilde{\phi}_{l_1}(x) + \tilde{\phi}_{l_2}(x) = 0$ for all $x \in W_{12}$. This requires $|\tilde{\phi}_{l_1}(x)| = |\tilde{\phi}_{l_2}(x)|$ and $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = -1$ on $W_{12}$. By [[S0425]] and [[S2260]], on the affine flat $A_{12}$, the locus $Z_{-1} := \{x \in A_{12} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = -1\}$ is either:
- all of $A_{12}$ (giving the Phase-Compatible Mergeable Pair of Part 1 with $\zeta_{12} = -1$);
- an affine hyperplane $H_{12} \subsetneq A_{12}$ of codimension 1 (so $W_{12} \subseteq H_{12}$ and $A_{12} \setminus H_{12} \subseteq \bigcup_{l \notin \{l_1, l_2\}} (A_{12} \cap A_l)$); or
- a union of affine flats of codimension $\ge 2$ in $A_{12}$ (or empty), in which case [[S2260]] and [[S2263]] give $\sum_{l \notin \{l_1, l_2\}} 2^{-\mathrm{codim}_{A_{12}}(A_{12} \cap A_l)} \ge 1 - \frac{7}{8} = \frac{1}{8}$. Since there are at most $r - 2 < r$ flats $l \notin \{l_1, l_2\}$, the maximum summand is at least $\frac{1}{8r}$, so there exists $l_3 \notin \{l_1, l_2\}$ with $2^{-\mathrm{codim}_{A_{12}}(A_{123})} \ge \frac{1}{8r}$, i.e., $\mathrm{codim}_{A_{12}}(A_{123}) \le \lceil \log_2 r \rceil + 3$. $\blacksquare$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N04.md`, under this card.

## History

- 2026-10-30 attacks/round35-repair/W3-D-report.md: the statement and proof never invoke S2150; edge dropped so its demotion does not reach this card.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Wrong. Part 2 drops the route's deep hypothesis. At $n=9,k=4$ a mixed 2-cell with coefficients $\frac12$ fails all three alternatives, Kraft sum $\frac1{16}$. Part 1 holds. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N04.md; Part 2 drops the deep hypothesis, example $n=9$, $k=4$. S4112 adds $W_{12}\cap\Lambda_k=\emptyset$ and keeps Part 1 and the Moreover clause.
