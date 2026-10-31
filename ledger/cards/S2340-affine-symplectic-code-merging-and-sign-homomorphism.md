---
id: S2340
slug: affine-symplectic-code-merging-and-sign-homomorphism
title: Affine-symplectic code merging and sign-homomorphism index theorem for stabilizer states
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [stabilizer-codes, code-merging, symplectic-geometry, quadratic-phase, overlap-formula]
uses: [S0001, S2240]
assumes: []
concludes: []
updated: 2026-04-13
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4261
related: [S4261]
statement_sha: 0c4a9e87d1a884bb
---

## Statement

Let $\mathcal{P}_n$ be the $n$-qubit Pauli group modulo $\{\pm 1, \pm i\}$, and for any stabilizer code $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ with signed abelian stabilizer group $H \le \tilde{\mathcal{P}}_n$ ($-I \notin H$) let $G = \{g \in \mathcal{P}_n : \varepsilon(g) g \in H\} \le \mathcal{P}_n$ denote its phase-free isotropic subgroup and $\varepsilon: G \to \{\pm 1\}$ its sign character.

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
   \|P_1 P_2\|_{\mathrm{op}}^2 = |\langle s_1 | s_2 \rangle|^2 = \mathbf{1}_{\langle s_1 | s_2 \rangle \ne 0} \cdot \frac{2^n}{|G_1 \cap G_2|} \cdot 2^{-n} = \mathbf{1}_{\langle s_1 | s_2 \rangle \ne 0} \cdot 2^{-\bigl(\mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}\bigr)}.
   $$

## Proof / Evidence

**Part 1.** Let $g, h \in G_1 \cap G_2$. Because $H_l$ ($l=1,2$) is an abelian group of signed Pauli operators, $g$ and $h$ commute in the full Pauli group $\tilde{\mathcal{P}}_n$: $gh = hg$. In $\tilde{\mathcal{P}}_n$, $(\varepsilon_l(g)g)(\varepsilon_l(h)h) = \varepsilon_l(g)\varepsilon_l(h)(gh) \in H_l$. Since $-I \notin H_l$, the unique sign in $\{\pm 1\}$ multiplying $gh$ to land in $H_l$ is $\varepsilon_l(gh) = \varepsilon_l(g)\varepsilon_l(h)$ (identifying representative elements $g \in G_1 \cap G_2$ with fixed Hermitian lifts in $\tilde{\mathcal{P}}_n$). Taking the product for $l=1,2$ gives
$$
\chi_{12}(gh) = \varepsilon_1(gh)\varepsilon_2(gh) = \varepsilon_1(g)\varepsilon_1(h)\varepsilon_2(g)\varepsilon_2(h) = \chi_{12}(g)\chi_{12}(h).
$$
Thus $\chi_{12}: G_1 \cap G_2 \to \{\pm 1\}$ is a group homomorphism, so $\ker(\chi_{12})$ has index $1$ or $2$ in $G_1 \cap G_2$, and $H_1 \cap H_2 = \{\varepsilon_1(g)g : g \in \ker(\chi_{12})\}$ has cardinality $|H_1 \cap H_2| = |\ker(\chi_{12})|$.

If $\chi_{12}(g) = -1$ for some $g \in G_1 \cap G_2$, then $\varepsilon_1(g)g P_1 = P_1$ and $P_2 \varepsilon_1(g)g = -P_2$, so $P_1 P_2 = P_1 (\varepsilon_1(g)g) P_2 = -P_1 P_2$, hence $P_1 P_2 = 0$. Conversely, choose an $\mathbb{F}_2$-basis $g_1, \dots, g_r$ of $G_1 \cap G_2$, extend to a basis $g_1, \dots, g_r, h_1, \dots, h_s$ of $G_1$, and let $k_1, \dots, k_t \in G_2$ project to a basis of $G_2 / (G_1 \cap G_2)$. Expanding $P_1$ and $P_2$ gives
$$
P_1 P_2 = 2^{-|G_1|-|G_2|} \left(\prod_{j=1}^r (I + \varepsilon_1(g_j)g_j)(I + \varepsilon_2(g_j)g_j)\right) \prod_{u=1}^s (I + \varepsilon_1(h_u)h_u) \prod_{v=1}^t (I + \varepsilon_2(k_v)k_v).
$$
If $\chi_{12} \equiv 1$, then $(I + \varepsilon_1(g_j)g_j)(I + \varepsilon_2(g_j)g_j) = 2(I + \varepsilon_1(g_j)g_j)$, and because $g_1,\dots,g_r,h_1,\dots,h_s,k_1,\dots,k_t$ are $\mathbb{F}_2$-linearly independent in $G_1 + G_2 \le \mathcal{P}_n$, expanding the remaining product yields $2^{r-|G_1|-|G_2|} I + (\text{non-identity Paulis})$, so $\operatorname{Tr}(P_1 P_2) = 2^{n+r-|G_1|-|G_2|} > 0$ and $P_1 P_2 \ne 0$.

**Part 2.** By S2240, for $a \in W_l$ and $x \in A_l$, $\tau_l(x+a)/\tau_l(x)$ has a constant fourth-root-of-unity factor and $(-1)$-exponent $w \mapsto \widetilde{B}_{\tau_l}(a, w)$ for $x = x_l + w$ ($w \in W_l$). Thus $X(a)Z(b)|s_l\rangle$ is proportional to $|s_l\rangle$ if and only if $a \in W_l$ (matching the support $A_l$) and $b \cdot w \equiv \widetilde{B}_{\tau_l}(a, w) \pmod{2}$ for all $w \in W_l$ (making $x \mapsto (-1)^{b\cdot x}\tau_l(x+a)/\tau_l(x)$ constant on $A_l$). This proves the formula for $G_l$.

Intersecting $G_1$ and $G_2$, a pair $(a,b)$ lies in $G_1 \cap G_2$ if and only if $a \in W_1 \cap W_2 = W_{12}$ and the linear form $b \in (\mathbb{F}_2^n)^*$ satisfies
$$
b|_{W_1} = \widetilde{B}_{\tau_1}(a, \cdot)|_{W_1} \quad \text{and} \quad b|_{W_2} = \widetilde{B}_{\tau_2}(a, \cdot)|_{W_2}.
$$
By linear algebra, a linear functional $b \in (\mathbb{F}_2^n)^*$ extending the prescribed functionals on $W_1$ and $W_2$ exists if and only if the two prescribed functionals agree on $W_1 \cap W_2 = W_{12}$, i.e.,
$$
\bigl(\widetilde{B}_{\tau_1}(a, w) - \widetilde{B}_{\tau_2}(a, w)\bigr) = 0 \qquad \forall w \in W_{12}.
$$
The set of such $a \in W_{12}$ is the radical $K_{12} := \ker\bigl((\widetilde{B}_{\tau_1} - \widetilde{B}_{\tau_2})|_{W_{12} \times W_{12}}\bigr)$, which has dimension $\dim W_{12} - r_{12}$. For each $a \in K_{12}$, the extensions $b \in (\mathbb{F}_2^n)^*$ form an affine coset of $(W_1 + W_2)^\perp$, which has dimension $n - \dim(W_1 + W_2) = n - (d_1 + d_2 - \dim W_{12})$. Hence
$$
\log_2 |G_1 \cap G_2| = (\dim W_{12} - r_{12}) + \bigl(n - d_1 - d_2 + \dim W_{12}\bigr) = n - (d_1 - \dim W_{12}) - (d_2 - \dim W_{12}) - r_{12},
$$
which is $n - \mathrm{codim}_{W_1}(W_{12}) - \mathrm{codim}_{W_2}(W_{12}) - r_{12}$. Combining with Part 1 and S2240 gives the exact dimension of $\mathcal{C}(s_1, s_2)$ and the operator-norm identity $\|P_1 P_2\|_{\mathrm{op}}^2 = |\langle s_1|s_2\rangle|^2$.

## Obstructions / Notes

- This theorem provides the exact bridge between the Sinha-Lovitz code-merging framework (`2610.06819v1`, Lemmas 3.1-3.3) and the affine-quadratic phase geometry of S2240.
- Unlike Lemma 3.3 of Sinha-Lovitz (which bounds $\|P_1 P_2\|_{\mathrm{op}}$ from above by $2^{-d/2}$ when a weight-$1$ Pauli separates $H_1$ and $H_2$), Part 2 expresses $\|P_1 P_2\|_{\mathrm{op}}$ and $\dim \mathcal{C}(s_1, s_2)$ exactly in terms of relative affine codimensions and the symplectic defect rank $r_{12}$, regardless of the Pauli weights of the separating generators.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N52.md`, under this card.

## History

- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N52.md`): Wrong. Middle link $\frac{2^n}{\lvert G_1\cap G_2\rvert}2^{-n}$ of the overlap chain is false: $n=1$, $s_1=s_2=\lvert 0\rangle$ gives $1/2\ne 1$; correct is $\lvert G_1\cap G_2\rvert 2^{-n}$. Link not in the route. All other cl
- 2026-10-31 Middle link of the overlap chain is false at $n=1$, $s_1=s_2=|0\rangle$ (referee N52); S4261 corrects that one term; see attacks/round36-referee/Y10-report.md.
