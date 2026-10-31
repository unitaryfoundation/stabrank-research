---
id: S4261
aliases: [S4261]
kind: theorem
title: Affine-symplectic code merging and sign-homomorphism index theorem for stabilizer states, overlap chain corrected
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001]
assumes: []
concludes: []
related: [S2340, S2240, S2522, S2860, S3904]
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round36-referee/referee-N52.md]
referees: [attacks/round36-referee/referee-N117.md]
superseded_by:
tags: [stabilizer-codes, code-merging, symplectic-geometry, quadratic-phase, overlap-formula, successor, round36]
lean:
statement_sha: 9a466376b59964ba
---

## Statement

Let $\mathcal{P}_n$ be the $n$-qubit Pauli group modulo $\{\pm 1, \pm i\}$, with a fixed Hermitian lift of each class, and for any stabilizer code $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ with signed abelian stabilizer group $H \le \tilde{\mathcal{P}}_n$ ($-I \notin H$) let $G = \{g \in \mathcal{P}_n : \varepsilon(g) g \in H\} \le \mathcal{P}_n$ denote its phase-free isotropic subgroup and $\varepsilon: G \to \{\pm 1\}$ its sign function.

1. **(Sign-homomorphism and merged-code dimension for general stabilizer codes)** For any two stabilizer codes $\mathcal{C}_1 = \mathcal{C}(H_1)$ and $\mathcal{C}_2 = \mathcal{C}(H_2)$ with orthogonal projectors $P_1, P_2$ and phase-free groups $G_1, G_2$, the sign ratio
   $$
   \chi_{12}: G_1 \cap G_2 \longrightarrow \{\pm 1\}, \qquad \chi_{12}(g) := \varepsilon_1(g)\varepsilon_2(g),
   $$
   is a group homomorphism with kernel $\ker(\chi_{12}) = \{g \in G_1 \cap G_2 : \varepsilon_1(g) = \varepsilon_2(g)\}$ corresponding bijectively to $H_1 \cap H_2$. Furthermore, $\chi_{12}$ is trivial on $G_1 \cap G_2$ if and only if $P_1 P_2 \ne 0$. Consequently,
   $$
   |H_1 \cap H_2| = |\ker(\chi_{12})| = 2^{-\mathbf{1}_{P_1 P_2 = 0}} |G_1 \cap G_2|,
   $$
   and the merged stabilizer code $\mathcal{C}(H_1 \cap H_2) \supseteq \mathcal{C}_1 + \mathcal{C}_2$ has dimension
   $$
   \dim \mathcal{C}(H_1 \cap H_2) = \frac{2^n}{|H_1 \cap H_2|} = 2^{\mathbf{1}_{P_1 P_2 = 0}} \cdot \frac{2^n}{|G_1 \cap G_2|}.
   $$

2. **(Exact affine-symplectic dictionary for stabilizer states)** Let $|s_l\rangle = 2^{-d_l/2}\sum_{x \in A_l} \tau_l(x)|x\rangle$ ($l \in \{1,2\}$) be normalized $n$-qubit stabilizer states supported on affine flats $A_l = x_l + W_l \subseteq \mathbb{F}_2^n$ ($\dim W_l = d_l$) with quadratic-linear phase functions
   $$
   \tau_l(x) = \omega_l \, i^{\lambda_l(x)} (-1)^{q_l(x)} \qquad (\omega_l \in \mu_4,\ \lambda_l: \mathbb{F}_2^n \to \mathbb{F}_2 \text{ linear},\ q_l: \mathbb{F}_2^n \to \mathbb{F}_2 \text{ quadratic}),
   $$
   and associated total symmetric bilinear forms $\widetilde{B}_{\tau_l}: \mathbb{F}_2^n \times \mathbb{F}_2^n \to \mathbb{F}_2$ defined by
   $$
   \widetilde{B}_{\tau_l}(w, u) := B_{q_l}(w, u) + \lambda_l(w)\lambda_l(u) \pmod{2}, \qquad B_{q_l}(w,u) := q_l(x+w+u) - q_l(x+w) - q_l(x+u) + q_l(x).
   $$
   Then the phase-free stabilizer group $G_l \le \mathcal{P}_n \cong \mathbb{F}_2^n \times \mathbb{F}_2^n$ of $|s_l\rangle$ is the Lagrangian subspace
   $$
   G_l = \bigl\{(a, b) \in W_l \times \mathbb{F}_2^n : b \cdot w = \widetilde{B}_{\tau_l}(a, w) \text{ for all } w \in W_l\bigr\}.
   $$
   Setting $W_{12} := W_1 \cap W_2$ and $r_{12} := \operatorname{rank}_{\mathbb{F}_2}\!\bigl((\widetilde{B}_{\tau_1} - \widetilde{B}_{\tau_2})|_{W_{12} \times W_{12}}\bigr)$, the intersection $G_1 \cap G_2$ has logarithmic index
   $$
   n - \log_2 |G_1 \cap G_2| = \mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}.
   $$
   Therefore, the merged stabilizer code $\mathcal{C}(s_1, s_2) := \mathcal{C}(H_1 \cap H_2)$ has exact dimension
   $$
   \dim \mathcal{C}(s_1, s_2) = 2^{\mathbf{1}_{\langle s_1 | s_2 \rangle = 0} \,+\, \mathrm{codim}_{W_1}(W_{12}) \,+\, \mathrm{codim}_{W_2}(W_{12}) \,+\, r_{12}},
   $$
   and the rank-$1$ projectors $P_l = |s_l\rangle\langle s_l|$ satisfy
   $$
   \|P_1 P_2\|_{\mathrm{op}}^2 = |\langle s_1 | s_2 \rangle|^2 = \mathbf{1}_{\langle s_1 | s_2 \rangle \ne 0} \cdot \frac{|G_1 \cap G_2|}{2^n} = \mathbf{1}_{\langle s_1 | s_2 \rangle \ne 0} \cdot 2^{-\bigl(\mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}\bigr)}.
   $$

## Description

Successor of S2340. One term of the last display is corrected, and the preamble fixes Hermitian lifts and says sign function for sign character. What was wrong (`attacks/round36-referee/referee-N52.md`): the middle link read $\frac{2^n}{|G_1 \cap G_2|} 2^{-n}$. At $n = 1$, $s_1 = s_2 = |0\rangle$ one has $W_l = 0$ and $|G_1 \cap G_2| = 2$, so the link gives $\frac12$ while the overlap is $1$. The link is not in the route. The true link is $\mathbf{1}_{\langle s_1 | s_2 \rangle \ne 0} |G_1 \cap G_2| 2^{-n}$. When the overlap is non-zero, this equals $1/\dim\mathcal{C}(s_1, s_2)$ (route Theorem 1.1(2)). The outer members of the chain, read by every user, are unchanged.

The word: $\varepsilon$ is a sign function, not a character. With fixed Hermitian lifts, $XX \cdot ZZ = -YY$ for $H = \langle XX, ZZ\rangle$. The cocycle squares away in $\chi_{12}$, so the homomorphism claim stands. It is $\tilde{g}_2 = \chi_{12}(g)\tilde{g}_1$ for the unique lifts $\tilde{g}_l \in H_l$.

Proof: route 03 Theorem 1.1(1),(2). The trace identity $\operatorname{Tr}(P_1 P_2) = \frac{2^n}{|H_1||H_2|}\sum_{g \in G_1 \cap G_2} \chi_{12}(g)$ gives Part 1. Part 2 comes from $\lambda(x+a) = \lambda(x) + \lambda(a) - 2\lambda(x)\lambda(a)$ and the polar form of $q$; the count of $G_1 \cap G_2$ also holds for disjoint flats. For rank-$1$ projectors, $\operatorname{Tr}(P_1 P_2) = |\langle s_1 | s_2 \rangle|^2 = \|P_1 P_2\|_{\mathrm{op}}^2$, and the trace identity with $|H_1| = |H_2| = 2^n$ gives the chain.

`uses`: S2240 removed: the root cites it for $\tau_l(x+a)/\tau_l(x)$, which it does not contain, and the route never needs it.

## Evidence

- `attacks/round31-argon/03-dicke-code-merging-multiplicity.md`, Section 1, Theorem 1.1.
- `attacks/round36-referee/referee-N52.md`, section 2 and the notes on S2340: the counterexample and the check of the rest on $|0\rangle, |1\rangle$; $|0\rangle, |+\rangle$; $|+\rangle, |{+i}\rangle$.

## History

- 2026-10-31 created in round 36 by agent Y10 as the successor of S2340 (`attacks/round36-referee/Y10-report.md`).
- 2026-10-31 Created in round 36 by agent Y10 as the successor of S2340; see attacks/round36-referee/Y10-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N117.md`): Correct. Trace identity gives Part 1; $G_l$, the index, the dimension and the corrected chain re-derived and tested on six small pairs, disjoint flats included. |
