---
id: S2360
slug: telescoping-pauli-block-elimination-and-greedy-majorization
title: Telescoping Pauli Block Elimination and Greedy Flag Majorization
kind: theorem
status: refereed
priority: high
tags:
  - stabilizer-extent
  - stabilizer-codes
  - telescoping-identity
  - majorization
  - schur-concavity
  - block-elimination
uses:
  - S0001
  - S0047
  - S0303
  - S0543
used_by: []
related:
  - S0045
  - S0052
  - S0314
  - S2361
  - S2362
  - S2363
  - S2365
sources:
  - path: attacks/round31-argon/04-telescoping-block-elimination-dicke.md
    anchor: "#thm-11"
created: 2026-04-19
updated: 2026-04-19
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md]
round: attacks/round31-argon
date: 2026-10-22
referees: [attacks/round35-repair/referee-R01.md]
statement_sha: fa91c0bd9f6a23ef
---

## Statement

Let $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ be an $[n, n-m]$ stabilizer code of dimension $d = 2^{n-m}$ ($1 \le m \le n$) with abelian Pauli stabilizer group $H_{\mathcal{C}} = \langle g_1, \dots, g_m \rangle \cong \mathbb{Z}_2^m$ and orthogonal projector $P_{\mathcal{C}} = 2^{-m}\sum_{g \in H_{\mathcal{C}}} g = \prod_{j=1}^m P_{g_j}$, where $P_g = \frac{1}{2}(I+g)$ and $Q_g = \frac{1}{2}(I-g)$. For any ordered generating tuple (flag) $\mathbf{g} = (g_1, \dots, g_m)$ of $H_{\mathcal{C}}$ and any state $v \in (\mathbb{C}^2)^{\otimes n}$, define the telescoping projectors
$$\Pi_j(\mathbf{g}) := \left(\prod_{i=1}^{j-1} P_{g_i}\right) Q_{g_j} \qquad (1 \le j \le m),$$
with the convention $\prod_{i=1}^0 P_{g_i} = I$. Then:

1. **(Orthogonal Resolution and $0/1$ Coset Partition).** The operators $P_{\mathcal{C}}, \Pi_1(\mathbf{g}), \dots, \Pi_m(\mathbf{g})$ are mutually orthogonal projectors of ranks $d, 2^{n-1}, 2^{n-2}, \dots, 2^{n-m}$ satisfying
   $$P_{\mathcal{C}} + \sum_{j=1}^m \Pi_j(\mathbf{g}) = I, \qquad \|v\|^2 = \|P_{\mathcal{C}}v\|^2 + \sum_{j=1}^m \|\Pi_j(\mathbf{g})v\|^2.$$
   Moreover, if $H_{\mathcal{C}} \le \mathcal{Z}_n = \{Z^u : u \in \mathbb{F}_2^n\}$ is a diagonal Pauli subgroup with affine code flat $A_{\mathcal{C}} = \{x \in \mathbb{F}_2^n : g_i(x) = +1\ \forall i\}$, then each $\Pi_j(\mathbf{g}) = \mathbf{1}_{F_j}$ is the exact $0/1$ indicator projector of the affine $(n-j)$-flat $F_j = \{x \in \mathbb{F}_2^n : g_1(x)=\dots=g_{j-1}(x)=+1,\, g_j(x)=-1\}$, realizing the disjoint affine coset partition $\mathbb{F}_2^n \setminus A_{\mathcal{C}} = \bigsqcup_{j=1}^m F_j$ of `S0543` with zero $2$-adic division cost.

2. **(Sharp Non-Identity Uniform Pauli Average with Target Overlap).** Let $\alpha := \|P_{\mathcal{C}}v\|^2 / \|v\|^2 \in [0,1]$ be the target code fidelity. Averaging over the $2^m - 1$ non-identity elements $g \in H_{\mathcal{C}} \setminus \{I\}$ gives the exact identity
   $$\frac{1}{2^m - 1} \sum_{g \in H_{\mathcal{C}} \setminus \{I\}} \|Q_g v\|^2 = \frac{2^{m-1}}{2^m - 1}\|(I - P_{\mathcal{C}})v\|^2 = \frac{2^{m-1}}{2^m - 1}(1 - \alpha)\|v\|^2.$$
   Consequently, if $\Lambda_S(Q_g v)^2 \le b \|Q_g v\|^2$ holds for all $g \in H_{\mathcal{C}} \setminus \{I\}$, then $\Lambda_S((I - P_{\mathcal{C}})v)^2 \le \left(2 - \frac{1}{2^{m-1}}\right) b (1 - \alpha)\|v\|^2$, and
   $$\Lambda_S(v)^2 \le \left(d\sqrt{\alpha} + \sqrt{\left(2 - 2^{1-m}\right) b (1 - \alpha)}\right)^2 \|v\|^2 \le \left(d^2 + \left(2 - 2^{1-m}\right)b\right)\|v\|^2,$$
   sharpening the factor $2b$ in Lemma 3.4 of Sinha--Lovitz (arXiv:2610.06819v1) to $(2 - 2^{1-m})b$ (which equals $1\cdot b$ at $m=1$).

3. **(Greedy Flag Majorization and Constant-Overhead Telescoping Bound).** Let $w = (I - P_{\mathcal{C}})v / \|(I - P_{\mathcal{C}})v\|$ (assuming $P_{\mathcal{C}}v \ne v$). Choosing the generators $g_1^*, \dots, g_m^*$ greedily so that each $g_j^* \in H_{\mathcal{C}} \setminus \langle g_1^*, \dots, g_{j-1}^* \rangle$ maximizes $\|\Pi_j(\mathbf{g}^*) w\|^2$, the resulting probability vector $q_j := \|\Pi_j(\mathbf{g}^*) w\|^2$ ($1 \le j \le m$) majorizes the truncated geometric distribution $\bar{q}_j := \frac{2^{m-j}}{2^m - 1}$:
   $$\sum_{j=1}^r q_j \ge \frac{2^m - 2^{m-r}}{2^m - 1} \qquad (1 \le r \le m), \qquad \sum_{j=1}^m q_j = 1.$$
   By Schur concavity of $\Phi(q_1, \dots, q_m) = \sum_{j=1}^m \sqrt{q_j}$ on the probability simplex,
   $$\min_{\mathbf{g}} \sum_{j=1}^m \|\Pi_j(\mathbf{g}) v\| \le \sum_{j=1}^m \|\Pi_j(\mathbf{g}^*) v\| \le C_m \|(I - P_{\mathcal{C}})v\| < (\sqrt{2}+1)\|(I - P_{\mathcal{C}})v\|,$$
   where $C_m := \sum_{j=1}^m \sqrt{\frac{2^{m-j}}{2^m - 1}} = \frac{2^{m/2} - 1}{(\sqrt{2}-1)\sqrt{2^m - 1}}$ satisfies $C_1 = 1$, $C_2 = \frac{\sqrt{2}+1}{\sqrt{3}} \approx 1.3938$, and $\sup_{m \ge 1} C_m = \sqrt{2}+1 \approx 2.4142$. In particular, if $\Lambda_S(\Pi_j(\mathbf{g}^*)v) \le \sqrt{b}\|\Pi_j(\mathbf{g}^*)v\|$ for $1 \le j \le m$, then
   $$\Lambda_S(v) \le \left(\sqrt{d\alpha} + C_m \sqrt{b(1-\alpha)}\right)\|v\| \le \sqrt{d + C_m^2 b}\,\|v\| < \sqrt{d + (3+2\sqrt{2})b}\,\|v\|,$$
   which uses only $m$ orthogonal telescoping branches instead of $2^m-1$ overlapping branches while remaining bounded by an $m$-independent constant.

## Proof

1. Since $g_1, \dots, g_m \in H_{\mathcal{C}}$ commute and satisfy $g_j^2 = I$, the operators $P_{g_j} = \frac{1}{2}(I+g_j)$ and $Q_{g_j} = I - P_{g_j} = \frac{1}{2}(I-g_j)$ are commuting orthogonal projectors. Thus each $\Pi_j(\mathbf{g}) = (\prod_{i<j} P_{g_i})Q_{g_j}$ is an orthogonal projector. For $1 \le j < k \le m$, the factor $Q_{g_j}$ in $\Pi_j(\mathbf{g})$ and the factor $P_{g_j}$ in $\Pi_k(\mathbf{g})$ satisfy $Q_{g_j}P_{g_j} = 0$, so $\Pi_j(\mathbf{g})\Pi_k(\mathbf{g}) = 0$, and similarly $P_{\mathcal{C}}\Pi_j(\mathbf{g}) = 0$. By induction on $m$,
   $$P_{\mathcal{C}} + \sum_{j=1}^m \Pi_j(\mathbf{g}) = \left(\prod_{i=1}^{m-1} P_{g_i}\right)(P_{g_m} + Q_{g_m}) + \sum_{j=1}^{m-1}\Pi_j(\mathbf{g}) = \prod_{i=1}^{m-1} P_{g_i} + \sum_{j=1}^{m-1}\Pi_j(\mathbf{g}) = \dots = I.$$
   Pythagoras' theorem gives $\|v\|^2 = \|P_{\mathcal{C}}v\|^2 + \sum_{j=1}^m \|\Pi_j(\mathbf{g})v\|^2$. Since $g_1, \dots, g_j$ are independent Pauli generators, they diagonalize simultaneously to $\pm 1$ on $2^j$ equidimensional joint eigenspaces of dimension $2^{n-j}$, so $\operatorname{rank}(\Pi_j(\mathbf{g})) = 2^{n-j}$. When $H_{\mathcal{C}} \le \mathcal{Z}_n$, each $g_i$ acts on the computational basis as $(-1)^{u_i \cdot x + c_i}$, so $P_{g_i} = \mathbf{1}_{\{g_i(x)=+1\}}$ and $Q_{g_i} = \mathbf{1}_{\{g_i(x)=-1\}}$ are diagonal $0/1$ matrices without any factors of $1/2$.

2. Because $I - P_{\mathcal{C}} = \frac{1}{2^m}\sum_{g \in H_{\mathcal{C}}\setminus\{I\}} (I - g) = \frac{1}{2^{m-1}}\sum_{g \in H_{\mathcal{C}}\setminus\{I\}} Q_g$ and $Q_g(I - P_{\mathcal{C}}) = Q_g$ for every $g \in H_{\mathcal{C}}$, we have
   $$\sum_{g \in H_{\mathcal{C}}\setminus\{I\}} \|Q_g v\|^2 = \sum_{g \in H_{\mathcal{C}}\setminus\{I\}} \langle v, Q_g(I - P_{\mathcal{C}})v\rangle = 2^{m-1}\langle v, (I - P_{\mathcal{C}})^2 v\rangle = 2^{m-1}\|(I - P_{\mathcal{C}})v\|^2.$$
   Dividing by $2^m - 1$ gives the average identity. By convexity and 1-homogeneity of $\Lambda_S$,
   $$\Lambda_S((I - P_{\mathcal{C}})v) \le \frac{1}{2^{m-1}}\sum_{g \in H_{\mathcal{C}}\setminus\{I\}} \Lambda_S(Q_g v) \le \frac{\sqrt{b}}{2^{m-1}}\sum_{g \in H_{\mathcal{C}}\setminus\{I\}} \|Q_g v\| \le \frac{\sqrt{b(2^m-1)}}{2^{m-1}}\left(\sum_{g \in H_{\mathcal{C}}\setminus\{I\}} \|Q_g v\|^2\right)^{1/2} = \sqrt{\left(2 - 2^{1-m}\right)b(1-\alpha)}\,\|v\|.$$
   Since $\Lambda_S(P_{\mathcal{C}}v) \le d\|P_{\mathcal{C}}v\|$ (`S0303`) and $\|P_{\mathcal{C}}v\| = \sqrt{\alpha}\|v\|$, the triangle inequality $\Lambda_S(v) \le \Lambda_S(P_{\mathcal{C}}v) + \Lambda_S((I-P_{\mathcal{C}})v)$ and Cauchy--Schwarz yield the claimed bound.

3. Let $w_0 := w = (I - P_{\mathcal{C}})w$, so $\|w_0\|^2 = 1$ and $P_{\mathcal{C}}w_0 = 0$. At step $j \in \{1, \dots, m\}$, let $H_{j-1} := \langle g_1^*, \dots, g_{j-1}^* \rangle \cong \mathbb{Z}_2^{j-1}$ and $w_{j-1} := (\prod_{i=1}^{j-1} P_{g_i^*}) w_0$. Then $w_{j-1}$ is fixed by $H_{j-1}$, and the quotient group $\widetilde{H}_j := H_{\mathcal{C}} / H_{j-1} \cong \mathbb{Z}_2^{m-j+1}$ acts cleanly on the $H_{j-1}$-fixed subspace with projector $P_{\widetilde{H}_j} w_{j-1} = P_{\mathcal{C}} w_0 = 0$. Applying part (2) to the group $\widetilde{H}_j$ of rank $m - j + 1$ acting on $w_{j-1}$ with $\tilde{\alpha} = 0$, the average of $\|Q_g w_{j-1}\|^2 = \|\Pi_j(g_1^*, \dots, g_{j-1}^*, g)w_0\|^2$ over the $2^{m-j+1} - 1$ non-trivial cosets $g H_{j-1} \in \widetilde{H}_j \setminus \{H_{j-1}\}$ equals $\frac{2^{m-j}}{2^{m-j+1}-1}\|w_{j-1}\|^2$. By the greedy choice of $g_j^*$,
   $$q_j = \|Q_{g_j^*} w_{j-1}\|^2 \ge \frac{2^{m-j}}{2^{m-j+1}-1}\|w_{j-1}\|^2,$$
   and hence the residual norm $R_j := \|w_j\|^2 = \|w_{j-1}\|^2 - q_j = 1 - \sum_{i=1}^j q_i$ satisfies
   $$R_j \le \left(1 - \frac{2^{m-j}}{2^{m-j+1}-1}\right) R_{j-1} = \frac{2^{m-j}-1}{2^{m-j+1}-1} R_{j-1}.$$
   Telescoping this product from $j=1$ to $r$ with $R_0 = 1$ yields $R_r \le \frac{2^{m-r}-1}{2^m - 1}$, so $\sum_{i=1}^r q_i = 1 - R_r \ge \frac{2^m - 2^{m-r}}{2^m - 1} = \sum_{i=1}^r \bar{q}_i$ for all $1 \le r \le m$, with equality at $r = m$. Even without sorting $q$ in non-increasing order, for any non-increasing sequence $c_1 \ge c_2 \ge \dots \ge c_m \ge 0$, summation by parts gives $\sum_{j=1}^m c_j(q_j - \bar{q}_j) = \sum_{r=1}^{m-1}(c_r - c_{r+1})\sum_{i=1}^r (q_i - \bar{q}_i) \ge 0$. Applying the concavity inequality $\sqrt{q_j} \le \sqrt{\bar{q}_j} + \frac{1}{2\sqrt{\bar{q}_j}}(q_j - \bar{q}_j)$ with the strictly decreasing coefficients $c_j := \frac{1}{2\sqrt{\bar{q}_j}}$ gives
   $$\sum_{j=1}^m \sqrt{q_j} \le \sum_{j=1}^m \sqrt{\bar{q}_j} - \sum_{j=1}^m c_j(q_j - \bar{q}_j) \le \sum_{j=1}^m \sqrt{\bar{q}_j} = C_m.$$
   Finally, if $\Lambda_S(P_{\mathcal{C}}v) \le \sqrt{d}\|P_{\mathcal{C}}v\|$ (which holds whenever $\mathcal{C}$ is spanned by $d$ mutually orthogonal stabilizer states) and $\Lambda_S(\Pi_j(\mathbf{g}^*)v) \le \sqrt{b}\|\Pi_j(\mathbf{g}^*)v\|$, then $\Lambda_S(v) \le \sqrt{d}\|P_{\mathcal{C}}v\| + \sqrt{b}\sum_{j=1}^m \|\Pi_j(\mathbf{g}^*)v\| \le (\sqrt{d\alpha} + C_m\sqrt{b(1-\alpha)})\|v\| \le \sqrt{d + C_m^2 b}\,\|v\|$ by Cauchy--Schwarz on $(\sqrt{d}, C_m\sqrt{b}) \cdot (\sqrt{\alpha}, \sqrt{1-\alpha})$.

## Notes

- Part (3) explains why telescoping Pauli block elimination avoids the exponential $2^m - 1$ branch blowup of uniform Pauli averaging while paying at most a universal constant factor $C_m^2 < 3 + 2\sqrt{2} \approx 5.8284$ in the squared extent recurrence (and $C_1^2 = 1$, $C_2^2 = \frac{3+2\sqrt{2}}{3} \approx 1.9428$ for small codimensions).
- Part (1) establishes the exact bridge between Sinha--Lovitz code projection and the disjoint affine coset tree of `S0543`: when $H_{\mathcal{C}} \le \mathcal{Z}_n$, the telescoping projectors $\Pi_j(\mathbf{g})$ are $0/1$ flat indicators with zero $2$-adic denominator growth.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Minor. Route proof correct. Code extent bound is S2300(1), not the mis-cited S0303; card's inline Part 3 has two cancelling sign slips; S0543 attribution stale. |
