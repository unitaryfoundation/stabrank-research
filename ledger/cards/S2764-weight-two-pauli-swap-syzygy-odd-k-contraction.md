---
id: S2764
aliases: [S2764]
kind: theorem
title: "Weight-two Pauli swap-derivative syzygy and odd-k even-swap (k+1)-qubit Dicke contraction"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0041, S2560, S3781, S3782]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2760, S2765, S2766]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N09.md]
tags: [Dicke, pauli-swap, odd-parity-syzygy, dicke-contraction, even-swap-subspace, odd-k]
statement_sha: 4b29a2c5eae5dd0c
---

## Statement

Let $n > k \ge 2$ and let $\mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \sum_{l=1}^M c_l \phi_l$ ($\phi_l = \tau_l \mathbf{1}_{A_l}$) be an exact stabilizer decomposition.

1. **(Exact Odd-Parity Swap Annihilation and Swap-Derivative Syzygy):** For any two distinct coordinates $i \ne j \in [n]$, let $X_i X_j$ be the weight-2 bit-flip Pauli on $\{i, j\}$ and let $H_{ij}^{\mathrm{odd}} := \{x \in \mathbb{F}_2^n : x_i \oplus x_j = 1\}$. Then:
   - For every $x \in H_{ij}^{\mathrm{odd}}$, $|x + e_i + e_j| = |x|$, so
     $$\mathbf{1}_{H_{ij}^{\mathrm{odd}}} (I - X_i X_j) \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = 0 \qquad \text{identically on } \mathbb{F}_2^n,$$
     and restricting to the odd-parity coordinate fibers gives the exact syzygies on $\mathbb{F}_2^{n-2}$:
     $$\langle 1_i 0_j | (I - X_i X_j) \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \sum_{l=1}^M c_l \, \langle 1_i 0_j | (I - X_i X_j) \phi_l = 0, \qquad \langle 0_i 1_j | (I - X_i X_j) \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = 0.$$
   - On the even-parity coordinate fibers $\{x_i = x_j = 0\}$ and $\{x_i = x_j = 1\}$,
     $$\langle 0_i 0_j | (I - X_i X_j) \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = -\langle 1_i 1_j | (I - X_i X_j) \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^{n-2})} - \mathbf{1}_{\Lambda_{k-2}(\mathbb{F}_2^{n-2})},$$
     where by `S2362(1)` each term $\langle 0_i 0_j | (I - X_i X_j)\phi_l = \gamma_l \tilde{\tau}_l \mathbf{1}_{\tilde{A}_l}$ is zero or a single unit-entry stabilizer state on $\mathbb{F}_2^{n-2}$ with $\gamma_l \in \{0, 1, \varpi, 2\} \subseteq R$ ($v_\varpi(c_l\gamma_l) \ge v_\varpi(c_l)$) and $\dim \tilde{A}_l \le \min(\dim A_l, n - 2)$.

2. **(Odd-$k$ Even-Swap $(k+1)$-Qubit Dicke Contraction at $k \in \{3, 5\}$):** Suppose $k \ge 3$ is odd (in particular $k = 3$ with $k + 1 = 4$, or $k = 5$ with $k + 1 = 6$). Then $k + 1$ is even, so for any coordinate subset $C \subseteq [n]$ of size $s = |C| \ge k + 1$, every $(k+1)$-element subset $J \subseteq C$ has indicator vector $\mathbf{1}_J \in \mathrm{Even}(C)$. Furthermore, if $r \ge 1$ pieces $\phi_{l_1}, \dots, \phi_{l_r}$ lie in an $[n, n-\ell]$ stabilizer code $\mathcal{C}$ ($\dim \mathcal{C} = 2^\ell$) and $C \subseteq [n]$ is contained in a single column class of $A_{l_1}$ of size $s \ge \ell + k + 2$ (at $r = 1, \ell = 0$: $s \ge 5$ for $k = 3$ and $s \ge 7$ for $k = 5$), then:
   - The even-swap $X$-projection $V_{X, C}(\mathcal{C}) := \{a \in \mathrm{Even}(C) : \exists u \in \mathbb{F}_2^n,\ \pm i^{a \cdot u} X^a Z^u \in H_{\mathcal{C}}\}$ has dimension
     $$\dim_{\mathbb{F}_2} V_{X, C}(\mathcal{C}) \ge s - 1 - \ell \ge k + 1,$$
     and contains a vector $a \in \mathrm{Even}(C)$ of even Hamming weight $|a| \ge k + 1$.
   - For the corresponding stabilizer $g = \epsilon i^{a \cdot u} X^a Z^u \in H_{\mathcal{C}}$ and any subset $J \subseteq \mathrm{supp}(a) \subseteq C$ of size $|J| = k + 1$, the contraction $\mathcal{E}_{g, J} = \langle 0_J | (I - g)$ satisfies
     $$\langle 0_J | (I - g) \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^{n-k-1})} \qquad \text{identically on } \mathbb{F}_2^{n-k-1},$$
     simultaneously annihilating $\phi_{l_1}, \dots, \phi_{l_r}$ at the cost of $k + 1$ coordinates in $C$ without increasing the 2-adic denominator valuation or support dimension of any surviving piece.

## Description

Combines the weight-2 swap invariance of $\Lambda_k$ on the odd-parity hyperplane $\{x_i \oplus x_j = 1\}$ with the unnormalized Pauli contraction of `S2362`. For odd $k \in \{3, 5\}$, $k + 1 \in \{4, 6\}$ is even, so $(k+1)$-subsets $J \subseteq C$ of a single column class $C$ define even-swap vectors $\mathbf{1}_J \in \mathrm{Even}(C) \subseteq \mathrm{dir}(A_l)$ directly inside the pure-swap subspace, enabling $(k+1)$-qubit exact Dicke contractions supported entirely within a single swap class.

## Evidence

Proved in `attacks/round31-argon/24-swap-pair-subcube-protrusion.md` (Section 5, Theorem 5.1) and verified in `scripts/r31_24_swap_protrusion_check.py`.

## History

- 2026-10-22 created and proved in round 31 by Agent 24.
- 2026-10-30 attacks/round35-repair/W2-A-report.md: route 24 Theorem 5.1 never invokes S2361; (1) needs the $\gamma$ list on a coordinate fibre over the route's ring, (2) needs the contraction identity.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N09.md`): Minor. Both clauses hold. Sealed text cites refuted S2362(1); S3781 gives the per-piece claim with $\varpi=1+i$. The proof's "unique" Pauli is false; a complement of the pure-$Z$ subgroup repairs it. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: S2568 is listed but never invoked (attacks/round36-referee/referee-N09.md).
- 2026-10-30 N09 uses correction: S0001, S0420, S2568 are never invoked; attacks/round36-referee/Z6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
