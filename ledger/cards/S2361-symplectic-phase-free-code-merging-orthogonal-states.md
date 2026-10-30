---
id: S2361
kind: lemma
title: "Symplectic Phase-Free Code Merging for Orthogonal Stabilizer Subspaces"
status: refuted
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0303]
assumes: []
concludes: []
related: [S0314, S0543, S2360, S2363, S0045]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md]
referees: []
tags: [stabilizer-codes, symplectic-geometry, pauli-group, code-merging, orthogonal-stabilizer-states]
superseded_by: S3780
statement_sha: 2e1bce508f789338
---

## Statement

Let $\mathcal{C}_1, \mathcal{C}_2 \subseteq (\mathbb{C}^2)^{\otimes n}$ be two stabilizer codes with stabilizer groups $H_1, H_2 \le \mathcal{P}_n$ and phase-free (unsigned) Pauli projections $G_1 = \pi(H_1), G_2 = \pi(H_2) \le \mathcal{P}_n / \{\pm I, \pm iI\} \cong \mathbb{F}_2^{2n}$, where $\pi(\pm i^{a\cdot u} X^a Z^u) = (a,u)$. For $k \in \{1,2\}$ and $(a,u) \in G_k$, let $\epsilon_k(a,u) \in \{\pm 1\}$ be the unique sign such that $\epsilon_k(a,u) i^{a\cdot u} X^a Z^u \in H_k$. Then:

1. **(Sign-Ratio Homomorphism).** On the phase-free intersection $G_1 \cap G_2 \le \mathbb{F}_2^{2n}$, the sign-ratio map
   $$\delta_{12} : G_1 \cap G_2 \to \{\pm 1\}, \qquad \delta_{12}(a,u) := \epsilon_1(a,u)\epsilon_2(a,u),$$
   is a group homomorphism with kernel $\pi(H_1 \cap H_2)$.

2. **(Index-2 Intersection Bound and Code Merging).** Without any non-orthogonality assumption on $\mathcal{C}_1$ and $\mathcal{C}_2$, the signed stabilizer intersection $H_{12} := H_1 \cap H_2$ satisfies
   $$|H_1 \cap H_2| = |\ker \delta_{12}| = \begin{cases} |G_1 \cap G_2| & \text{if } P_{\mathcal{C}_1} P_{\mathcal{C}_2} \ne 0 \ (\text{equivalently, } \delta_{12} \equiv +1), \\ \frac{1}{2}|G_1 \cap G_2| & \text{if } P_{\mathcal{C}_1} P_{\mathcal{C}_2} = 0 \ (\text{equivalently, } \delta_{12} \not\equiv +1). \end{cases}$$
   Consequently, the smallest stabilizer code $\mathcal{C}_{12}$ containing $\mathcal{C}_1 + \mathcal{C}_2$ has stabilizer group $H_1 \cap H_2$ and dimension
   $$\dim \mathcal{C}_{12} = \frac{2^n}{|H_1 \cap H_2|} \le \frac{2 \cdot 2^n}{|G_1 \cap G_2|},$$
   and when $G_1 + G_2$ is isotropic (for example, when $G_1, G_2 \le \mathcal{Z}_n$ are diagonal), $|G_1 + G_2| \le 2^n$ gives $\dim \mathcal{C}_{12} \le \min\left\{2^n,\ \frac{2 \cdot (\dim \mathcal{C}_1)(\dim \mathcal{C}_2)}{2^n}\right\}$.

3. **(Iterated Merging of $r$ Stabilizer States or Subspaces).** For any $r \ge 2$ stabilizer subspaces $\mathcal{C}_1, \dots, \mathcal{C}_r \subseteq (\mathbb{C}^2)^{\otimes n}$ with phase-free groups $G_1, \dots, G_r \le \mathbb{F}_2^{2n}$, the joint stabilizer intersection $H_{1\cdots r} := \bigcap_{j=1}^r H_j$ satisfies
   $$|H_{1\cdots r}| \ge 2^{-(r-1)} \left|\bigcap_{j=1}^r G_j\right|, \qquad \dim \mathcal{C}_{1\cdots r} \le 2^{r-1} \frac{2^n}{\left|\bigcap_{j=1}^r G_j\right|}.$$
   In particular, when $r$ unit-entry stabilizer states $\phi_j = \tau_j \mathbf{1}_{A_j}$ ($1 \le j \le r$) share the same support direction subspace $V \le \mathbb{F}_2^n$ (meaning $A_j = x_j + V$ are parallel affine translates), their common diagonal stabilizer subgroup $G_Z = \{Z^u : u \in V^\perp\}$ has size $2^{n-\dim V}$ inside $\bigcap_{j=1}^r G_j$, so they lie in a single diagonal stabilizer code $\mathcal{C}$ of dimension $\dim \mathcal{C} \le 2^{\dim V + r - 1}$ with $H_{\mathcal{C}} \le \mathcal{Z}_n$.

## Proof

1. For each $k \in \{1,2\}$, $H_k$ is an abelian subgroup of $\mathcal{P}_n$ not containing $-I$. Thus $G_k = \pi(H_k)$ is an isotropic subspace of $\mathbb{F}_2^{2n}$. For any two elements $(a,u), (a',u') \in G_1 \cap G_2$, they commute in $\mathcal{P}_n$, so the product of their canonical unsigned Pauli representatives $U(a,u) := i^{a\cdot u} X^a Z^u$ and $U(a',u') := i^{a'\cdot u'} X^{a'} Z^{u'}$ satisfies
   $$U(a,u) U(a',u') = (-1)^{\beta((a,u),(a',u'))} U(a+a', u+u'),$$
   where the sign factor $(-1)^{\beta((a,u),(a',u'))} \in \{\pm 1\}$ depends only on $(a,u)$ and $(a',u')$ and is independent of $k \in \{1,2\}$. Because $H_k$ is closed under multiplication and contains a unique signed lift $\epsilon_k(a,u) U(a,u)$ above each $(a,u) \in G_k$, we have
   $$\epsilon_k(a+a', u+u') = (-1)^{\beta((a,u),(a',u'))} \epsilon_k(a,u) \epsilon_k(a',u') \qquad (k \in \{1,2\}).$$
   Multiplying the two equations for $k=1$ and $k=2$ cancels the universal coboundary factor $(-1)^{2\beta} = +1$, giving $\delta_{12}(a+a', u+u') = \delta_{12}(a,u)\delta_{12}(a',u')$. By definition, $(a,u) \in \ker\delta_{12}$ if and only if $\epsilon_1(a,u) = \epsilon_2(a,u)$, which is equivalent to $\epsilon_1(a,u)U(a,u) \in H_1 \cap H_2$.

2. Since $\delta_{12} : G_1 \cap G_2 \to \{\pm 1\}$ is a homomorphism into a group of order $2$, its kernel $\pi(H_1 \cap H_2)$ has index $1$ or $2$ in $G_1 \cap G_2$. It has index $1$ if and only if $\delta_{12} \equiv +1$, i.e., $H_1$ and $H_2$ assign identical signs to all common phase-free Paulis $(a,u) \in G_1 \cap G_2$, which by standard Pauli projector expansion is equivalent to $P_{\mathcal{C}_1} P_{\mathcal{C}_2} \ne 0$. When $P_{\mathcal{C}_1} P_{\mathcal{C}_2} = 0$, there is at least one $(a,u) \in G_1 \cap G_2$ with $\delta_{12}(a,u) = -1$, and $[\,G_1 \cap G_2 : \ker\delta_{12}\,] = 2$. Finally, when $G_1 + G_2$ is isotropic (such as when $G_1, G_2 \le \mathcal{Z}_n$), $|G_1 + G_2| \le 2^n$, so $|G_1 \cap G_2| = \frac{|G_1|\cdot|G_2|}{|G_1 + G_2|} \ge \frac{|G_1|\cdot|G_2|}{2^n} = \frac{2^n}{\dim\mathcal{C}_1 \cdot \dim\mathcal{C}_2}$.

3. For $r \ge 2$ codes, the map $\Delta : \bigcap_{j=1}^r G_j \to \{\pm 1\}^{r-1}$ defined by $\Delta(a,u) = (\delta_{12}(a,u), \delta_{13}(a,u), \dots, \delta_{1r}(a,u))$ is a group homomorphism with kernel $\pi(\bigcap_{j=1}^r H_j)$, so $[\,\bigcap_{j=1}^r G_j : \pi(\bigcap_{j=1}^r H_j)\,] = |\operatorname{im}\Delta| \le 2^{r-1}$. For parallel affine flats $A_j = x_j + V$, every $u \in V^\perp$ satisfies $(-1)^{u\cdot x} = (-1)^{u\cdot x_j}$ for all $x \in A_j$, so $\pm Z^u \in H_j$ for all $1 \le j \le r$, giving $\{0\} \times V^\perp \le \bigcap_{j=1}^r G_j$.

## Notes

- Lemma 3.2 of Sinha--Lovitz (arXiv:2610.06819v1) requires $P_{\mathcal{C}_1} P_{\mathcal{C}_2} \ne 0$ to conclude that $-I \notin \langle H_1, H_2 \rangle$. In exact stabilizer decompositions of Dicke states (`S0543`, `S2244`), many stabilizer atoms have disjoint affine supports $A_{l_1} \cap A_{l_2} = \emptyset$ and hence $P_{\phi_{l_1}} P_{\phi_{l_2}} = 0$. Part (2) shows that orthogonal codes still merge cleanly on their phase-free intersection at the cost of a single factor of $2$ in code dimension.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R01.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Wrong. Isotropic bound $2d_1d_2/2^n$ false: $n=2$, $\mathcal C_1=\mathcal C_2=\mathbb C\vert00\rangle$ gives $1\le1/2$. True bound $2d_1d_2$. Other clauses hold. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: isotropic bound $2d_1d_2/2^n$ is an arithmetic slip, S3780 has $2d_1d_2$; Part 3 has no dependent and no successor; counterexample for Evidence is in attacks/round35-repair/referee-R01.md.
