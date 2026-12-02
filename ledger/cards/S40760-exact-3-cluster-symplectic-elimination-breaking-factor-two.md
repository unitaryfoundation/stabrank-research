---
id: S40760
aliases: [S40760]
kind: theorem
title: Exact 3-cluster symplectic elimination identity breaking the Sinha-Lovitz factor-2 barrier to 4^(1/3) = 2^(2/3) per state (corrected replacement for S40645)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S4270, S4271, S40644]
assumes: []
concludes: []
related: [S39481, S39690, S39692, S4391, S4394, S40645, S40761]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md, attacks/round62-dicke-beyond-32-25/10-referee-07.md]
referees: [attacks/auto-S40761-referee-multi-cluster-barrier/01-referee-S40760.md]
superseded_by:
tags: [block-elimination, multi-cluster, symplectic, extent, sinha-lovitz, NORM-BASED, round62]
lean:
statement_sha: f0d5553818e25704
---

## Statement

For Hermitian signed Paulis $g=\theta X^aZ^b$ on $n$ qubits ($g^\dagger=g$, $g^2=I$), let $\overline g=(a,b)\in\mathbb F_2^{2n}$ be its phase-free image, $\langle(a,b),(a',b')\rangle_s=a\cdot b'+b\cdot a'\pmod2$ the symplectic form, and $Q_g=(I-g)/2$. Let $\mathcal C_1,\mathcal C_2,\mathcal C_3$ be three stabilizer codes on $n$ qubits with signed Pauli stabilizer groups $H_1,H_2,H_3$ ($|H_j|=2^n/D_j$, $-I\notin H_j$), and let $a_{ij}=\dim_{\mathbb F_2}(\overline{H_i}\cap\overline{H_j})$ ($1\le i<j\le3$). Put
$$V_0:=\{(g_1,g_2)\in H_1\times H_2:\overline{g_1}+\overline{g_2}\in\overline{H_3}\}=\{(g_1,g_2)\in H_1\times H_2:g_1g_2\in\{\pm1,\pm i\}H_3\},$$
$$V_1:=\{(g_1,g_2)\in V_0:[g_1,g_2]=0\}=\{(g_1,g_2)\in H_1\times H_2:g_1g_2\in\pm H_3\},$$
and for $x=(g_1,g_2)\in V_1$ let $h_3(x)\in H_3$ and $Q(x)\in\mathbb F_2$ be uniquely determined by $g_1g_2=(-1)^{Q(x)}h_3(x)$. Let $\pi_1(x)=g_1$, $\pi_2(x)=g_2$, $\pi_3(x)=h_3(x)$, $K_j=\pi_j(V_1)\le H_j$, $\widetilde{\mathcal C}_j=\mathcal C(K_j)$ of dimension $\widetilde D_j=2^{n-\dim K_j}$, $T_j=\mathbb E_{x\in V_1}[(-1)^{Q(x)}\pi_j(x)]$ ($j=1,2,3$), $S_-=\{x\in V_1:Q(x)=1\}$, and $\mu_1=|S_-|/|V_1|$. Then:

1. $V_0\le H_1\times H_2$ is a subgroup with $\dim V_0\ge n-\log_2(D_1D_2D_3)$, the map $(g_1,g_2)\mapsto\langle\overline{g_1},\overline{g_2}\rangle_s$ is $\mathbb F_2$-linear on $V_0$ (so $[V_0:V_1]\le2$), $\pi_1,\pi_2,\pi_3$ are homomorphisms on $V_1$, $Q:V_1\to\mathbb F_2$ is a quadratic form with alternating polar form $B_Q((g_1,g_2),(g'_1,g'_2))=\langle\overline{g'_1},\overline{g_2}\rangle_s$ satisfying $\ker(\pi_j|_{V_1})\subseteq\mathrm{rad}(B_Q)$, and with $2r=\mathrm{rank}(B_Q)$,
   $$\widetilde D_j\le2D_1D_2D_3\,2^{a_{kl}}\quad(\{j,k,l\}=\{1,2,3\}),\qquad 2r\ge n-2\log_2(D_1D_2D_3)-\min_j\log_2 D_j-(a_{12}+a_{13}+a_{23})-2.$$
2. Whenever $\mu_1>0$ (automatic for $r\ge1$, where $\mu_1\in\{\frac12,\frac{1\pm2^{-r}}2\}\ge\frac{1-2^{-r}}2$), every $Q_{g_1(x)}Q_{g_2(x)}$ ($x\in S_-$) is either $0$ or a codimension-$2$ stabilizer code projector annihilating $\mathcal C_1+\mathcal C_2+\mathcal C_3$, and
   $$4\,\mathbb E_{x\in S_-}Q_{g_1(x)}Q_{g_2(x)}\ =\ I-\frac1{2\mu_1}\sum_{j=1}^3P_{\widetilde{\mathcal C}_j}+\frac1{2\mu_1}\sum_{j=1}^3T_j.$$
3. For $r\ge1$ and $\varepsilon_r=\frac{3\cdot2^{-r}}{1-2^{-r}}$, if a $t$-term stabilizer decomposition of $|v\rangle$ has $q_1+q_2+q_3$ distinct summands distributed among $\mathcal C_1,\mathcal C_2,\mathcal C_3$ and every vector with $\le t-(q_1+q_2+q_3)$ stabilizer summands obeys $\Lambda_S(|w\rangle)^2\le b\||w\rangle\|^2$, then for every $\eta>0$,
   $$\Lambda_S(|v\rangle)^2\le\Big[4(1+\varepsilon_r)(1+\eta)\,b+\Big(\frac{(1+\varepsilon_r)(1+\eta)}{1-2^{-r}}+\frac{3(1+1/\eta)}{(1-2^{-r})^2}\Big)\sum_{j=1}^3\widetilde D_j\Big]\||v\rangle\|^2.$$
   If in addition each $\mathcal C_j$ contains a full-support phase and every surviving $Q_{g_1(x)}Q_{g_2(x)}|v\rangle$ ($x\in S_-$) obeys $\Lambda_{\mathrm{fs}}(|w\rangle)^2\le b'\||w\rangle\|^2$ (for instance $b'=4b_{\mathrm{fs}}$ when the remaining $\le t-(q_1+q_2+q_3)$ summands have support codimension $\le t_0$ and each $Q_{g_1}Q_{g_2}$ increases support codimension by at most $2$), then the identical bound holds for $\Lambda_{\mathrm{fs}}(|v\rangle)^2$ with $b'$ in place of $b$.
4. For any three stabilizer states in general position ($D_j=1$, $a_{ij}=0$, e.g. $|+^n\rangle,|0^n\rangle,|+i\rangle^{\otimes n}$ for $n\ge8$, or $|+^n\rangle,|0^n\rangle,|\psi_A\rangle$ for even $n\ge8$ and invertible symmetric zero-diagonal $A$), $\widetilde D_j\le2$ and $r\ge\lfloor(n-1)/2\rfloor$, eliminating all three states at $\Lambda_S$-branching factor $4+O(2^{-r/2})$ — i.e. $4^{1/3}+o(1)=2^{2/3}+o(1)\approx1.587<2$ per state. For any three **full-support** stabilizer states in general position ($D_j=1$, $a_{ij}=0$, e.g. $|+^{2m}\rangle$, $|+i\rangle^{\otimes2m}$, $(S_1\mathrm{CZ}_{12}|++\rangle)^{\otimes m}$ on $n=2m\ge8$ qubits), the same holds with $\Lambda_{\mathrm{fs}}$-branching factor $16+O(2^{-r/2})$ vs Sinha–Lovitz's $4^3=64$.

## Description

NORM-BASED. Corrected replacement for [[S40645]] (see `attacks/round62-dicke-beyond-32-25/10-referee-07.md`). Fixes three statement-level issues in `S40645` while keeping the core theorem intact:
1. `S40645` literally defined $V_0=\{(g_1,g_2)\in H_1\times H_2:g_1g_2\in\pm H_3\}$, which already forces $g_1g_2$ to be Hermitian and therefore $[g_1,g_2]=0$ (making $V_0^{\mathrm{lit}}=V_1$ and contradicting $\ker\Phi\cong V_0$ when anticommuting pairs exist, e.g. $|+^n\rangle,|0^n\rangle,|+i\rangle^{\otimes n}$). Replacing $g_1g_2\in\pm H_3$ by $\overline{g_1}+\overline{g_2}\in\overline{H_3}$ (equivalently $g_1g_2\in\{\pm1,\pm i\}H_3$) makes every step of the proof exact.
2. Makes the full-support $\Lambda_{\mathrm{fs}}$ hypothesis ($b'$ on the surviving $Q_{g_1}Q_{g_2}|v\rangle$, absorbing the codimension $+2$ factor $4$) explicit in Clause (3).
3. In Clause (4), separates the $\Lambda_S$ examples (which include $|0^n\rangle$, not full-support) from an explicit full-support general-position triple $(|+^{2m}\rangle,|+i\rangle^{\otimes2m},(S_1\mathrm{CZ}_{12}|++\rangle)^{\otimes m})$ whose pairwise symmetric binary form differences $I_2$, $\bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$, $\bigl(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\bigr)$ are all invertible over $\mathbb F_2$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.5 (Theorem 6).
- `attacks/round62-dicke-beyond-32-25/10-referee-07.md`, Section 2 (`S40645` audit and replacement verification).

## History

- 2026-11-25 created in round 62 by referee 10 as the corrected replacement for S40645.
- 2026-12-02 refereed (agent C, PR 23): fresh referee, Correct (`attacks/auto-S40761-referee-multi-cluster-barrier/01-referee-S40760.md`). Caveat on reading Clause 4: "branching factor $4+O(2^{-r/2})$" is the coefficient of $b$ only. At $\eta=2^{-r/2}$ the additive term of Clause 3 is of order $2^{r/2}$, about $2^{n/4}$ for the example triples, which exceeds the extent of $T^{\otimes n}$; a fixed $\eta$ keeps it $O(1/\eta)$ but makes the factor $4(1+\eta)$. So "$4+o(1)$ with a bounded additive term" is not proved and is not claimed; cards that use Clause 4 as a per-state $2^{2/3}$ step must carry this trade-off. The proof does not invoke [[S2301]] or [[S4270]], although `uses` lists them.
