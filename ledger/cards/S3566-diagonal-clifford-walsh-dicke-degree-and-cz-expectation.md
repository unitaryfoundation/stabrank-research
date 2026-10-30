---
id: S3566
aliases: [S3566]
kind: proposition
title: "Exact degree-k multilinear expansion of diagonal-Clifford Walsh Dicke transform and pure-CZ expectation dichotomy"
status: deprecated
superseded_by: S3501
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2320, S2321, S2322, S2323, S2324]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S1481, S1485, S2107, S3567, S0001, S0004]
proofs: [attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md]
referees: []
tags: [diagonal-clifford, walsh-hadamard, dicke, multilinear-degree, pure-cz, alternating-matrices, round32, krypton]
statement_sha: 5f03204108e32d71
---

## Statement

For each symmetric matrix $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ (including $B \in \mathrm{Alt}_n(\mathbb{F}_2) = \{B \in \mathrm{Sym}_n(\mathbb{F}_2) : B_{j,j} = 0 \ \forall j\}$), let $D_B |x\rangle = i^{q_B(x)} |x\rangle$ where $q_B(x) = \sum_{j=1}^n B_{j,j} x_j + 2\sum_{1 \le j < \ell \le n} B_{j,\ell} x_j x_\ell \pmod 4$. For $1 \le k \le n$, define the unnormalized diagonal-Clifford Walsh transform of the Dicke state $|D_k^n\rangle = \binom{n}{k}^{-1/2} \sum_{x \in \Lambda_k} |x\rangle$:
$$F_{B,k}(z) := 2^{n/2}\binom{n}{k}^{1/2}\langle z | H^{\otimes n}D_B | D_k^n\rangle = \bigl(H_u^{\otimes n} D_B \mathbf{1}_{\Lambda_k}\bigr)(z) = \sum_{x \in \Lambda_k} (-1)^{z \cdot x} i^{q_B(x)} \qquad (z \in \{0, 1\}^n).$$
Then:

1. **(Exact Degree-$k$ Multilinear Expansion over $\mathbb{Z}[i]$ and Unit-Modulus Top Monomials):**
   For every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, $F_{B,k}(z)$ expands uniquely on $\{0, 1\}^n$ as a multilinear polynomial of exact degree $k$ over $\mathbb{Z}[i]$:
   $$F_{B,k}(z) = \sum_{|S| \le k} (-2)^{|S|} C_{B,S} \prod_{j \in S} z_j, \qquad C_{B,S} := \sum_{\substack{x \in \Lambda_k \\ \operatorname{supp}(x) \supseteq S}} i^{q_B(x)} \in \mathbb{Z}[i],$$
   where all coefficients with $|S| > k$ vanish identically, and for every $k$-element subset $S \in \binom{[n]}{k}$ ($|S| = k$), the unique $x \in \Lambda_k$ with $\operatorname{supp}(x) \supseteq S$ is $x = \mathbf{1}_S$, giving
   $$C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4 = \{\pm 1, \pm i\}, \qquad a_S(F_{B,k}) = (-2)^k i^{q_B(\mathbf{1}_S)} \ne 0, \qquad \deg_{\mathbb{Z}[i]}(F_{B,k}) = k$$
   (with $C_{B,S} = (-1)^{\sum_{j < \ell \in S} B_{j,\ell}} \in \{\pm 1\}$ whenever $B \in \mathrm{Alt}_n(\mathbb{F}_2)$).

2. **(Pure-$CZ$ vs $\mathrm{Sym}_n(\mathbb{F}_2)$ Full-Support Expectation Dichotomy on Stabilizer States):**
   For any normalized $n$-qubit stabilizer state $|s\rangle$ with phase-free Lagrangian subgroup $S_0 \le \overline{\mathcal{P}}_n$ ($|S_0| = 2^n$) and initial support codimension $t_0 = \operatorname{codim}(\operatorname{supp}(|s\rangle))$ ($2^{t_0} = |S_0 \cap \mathcal{Z}_n|$), isotropy of $S_0$ makes $\chi_{\mathrm{diag}}([a, b]) := a \cdot b \pmod 2$ an $\mathbb{F}_2$-linear character on $S_0$ vanishing on $S_0 \cap \mathcal{Z}_n$. While $\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}[2^{t(H^{\otimes n}D_B|s\rangle)}] = 2 - 2^{t_0 - n} < 2$ holds for all $|s\rangle$ ([[S2322]]), restricting to pure-$CZ$ circuits $B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$ obeys the exact dichotomy:
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n}D_B|s\rangle)}\big] = 1 + 2^{1-n}\bigl|\{[a, b] \in S_0 \setminus \mathcal{Z}_n : a \cdot b = 0\}\bigr| = \begin{cases} 3 - 2^{t_0 + 1 - n} & \text{if } \chi_{\mathrm{diag}} \equiv 0 \text{ on } S_0 \text{ (Type I)}, \\ 2 - 2^{t_0 + 1 - n} & \text{if } \chi_{\mathrm{diag}} \not\equiv 0 \text{ on } S_0 \text{ (Type II)}. \end{cases}$$

## Description

Specializes the multilinear Walsh-modulated valuation identity [[S2323]](3) to the weight-$k$ Dicke indicator $\mathbf{1}_{\Lambda_k}$, proving that $F_{B,k}(z)$ has exact multilinear degree $k$ over $\mathbb{Z}[i]$ with unit-modulus normalized top coefficients $C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4$ for all $|S| = k$ and all $B \in \mathrm{Sym}_n(\mathbb{F}_2)$. Also establishes the exact two-case expectation dichotomy for pure-$CZ$ circuits $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ via the $\mathbb{F}_2$-linear character $\chi_{\mathrm{diag}}([a, b]) = a \cdot b \pmod 2$ on the Lagrangian stabilizer subgroup $S_0$.

## Evidence

Proved in `attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md`, Section 4.1 (Proposition 4.1), and verified numerically in [[S3567]].

## History

- 2026-10-26 created in round 32 by agent 16.
- 2026-10-29 deprecated as a duplicate of S3501 (and S3502) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Minor: correct but duplicates S3501+S3502 (same round)
