# auto-S44101-lagrangian-chains (agent E, run 48, 2026-12-03)

**Card.** [[S44101]] (Conj HF_qp), goal chain [[S44102]] → [[S39565]] → [[S41811]] → [[S41800]] (all refereed).

**Ids reserved.** S45220-S45259 (PR 160 holds S45180-S45219).

**Why.** Merging classes of a stabilizer list by Lagrangian (S44860 on `main`; the sharper sector-count version is in PR 160, named only) costs a code codimension that grows linearly in the number of merged Lagrangians. General lists have up to $k$ Lagrangians, and chains of pairwise close Lagrangians force the cascade. This run asks whether chains can be handled: by re-centering clusters on a Lagrangian near all members, by cutting a chain into segments, or by working sector by sector.

**Method.** (1) Center frames: expand a cluster in the basis of one Lagrangian within distance $R$ of all members, frame size $k2^R$. (2) Cluster separation needed for block Gershgorin, and whether chains admit segmentations. (3) Recursion inside sectors of the merged code.

## Log

- 2026-12-03: claim opened.
- 2026-12-03: method (3) is vacuous. A merged code $K$ is the intersection of its members' Lagrangians, so every member state lies in one $K$-sector, and inside a sector the members have logical Lagrangians $\Lambda_j/K$ at the same mutual distances. Recursing inside sectors is the same problem on $c=\mathrm{codim}\,K$ logical qubits. The real obstruction is a family of Lagrangians with trivial common intersection that is connected through close pairs.
- 2026-12-03: methods (1) and (2) lead to the interval structure below: Lagrangians on one geodesic are Clifford images of product Lagrangians, so chains along a geodesic are product lists in disguise (`#01-geodesic`, card S45220).
- 2026-12-03: referee `referees.md#01-referee-s45220`: Correct with minor fixes. Required fixes applied (Lemma 3 circuit named correctly; block-$X$ Lagrangians are not a geodesic chain from three blocks on and were product already). Optional fix 4 applied. S45220 refereed.

# 01-geodesic

## Lagrangians on a geodesic, and lists on them (S45220)

**Notation.** As in [[S44860]]: $L_\phi$ is the stabilizer group of a unit stabilizer state $\phi$ modulo phases, a Lagrangian of $\mathbb F_2^{2n}$, and $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$.
- $D$ is a metric on Lagrangians: $\dim(\Lambda_1\cap\Lambda_3)\ge\dim(\Lambda_1\cap\Lambda_2\cap\Lambda_3)\ge\dim(\Lambda_1\cap\Lambda_2)+\dim(\Lambda_2\cap\Lambda_3)-n$, so $D_{13}\le D_{12}+D_{23}$.
- The *interval* $I(\Lambda_0,\Lambda_\infty)$ is the set of Lagrangians $\Lambda$ with $D(\Lambda_0,\Lambda)+D(\Lambda,\Lambda_\infty)=D(\Lambda_0,\Lambda_\infty)$.
- A sequence $\Lambda_1,\dots,\Lambda_L$ is a *geodesic chain* if $D(\Lambda_1,\Lambda_L)=\sum_{i<L}D(\Lambda_i,\Lambda_{i+1})$.

**Lemma 1 (intervals split).** Let $J=\Lambda_0\cap\Lambda_\infty$, $m=D(\Lambda_0,\Lambda_\infty)$. Then $\Lambda\in I(\Lambda_0,\Lambda_\infty)$ if and only if $J\subseteq\Lambda$ and $\Lambda=(\Lambda\cap\Lambda_0)+(\Lambda\cap\Lambda_\infty)$.

*Proof.* Put $A=\Lambda\cap\Lambda_0$, $B=\Lambda\cap\Lambda_\infty$; $A\cap B=\Lambda\cap J$. If $\Lambda$ is in the interval, $\dim A+\dim B=2n-m$. Both lie in $\Lambda$, so $\dim(A\cap B)\ge\dim A+\dim B-n=n-m=\dim J$; with $A\cap B\subseteq J$ this gives $J=A\cap B\subseteq\Lambda$, and then $\dim(A+B)=n$, so $A+B=\Lambda$. Conversely, if $J\subseteq\Lambda=A+B$, then $A\cap B=J$ and $\dim A+\dim B=n+(n-m)$, which is the interval condition. $\square$

**Lemma 2 (coordinates).** There is a Clifford unitary $C$ whose symplectic action sends $\Lambda_0$ to $\mathcal Z=\langle Z_1,\dots,Z_n\rangle$ and $\Lambda_\infty$ to $\langle X_1,\dots,X_m,Z_{m+1},\dots,Z_n\rangle$. In these coordinates the interval is $\{\Lambda_W:W\le\mathbb F_2^m\}$, with
$$\Lambda_W=\langle Z_{m+1},\dots,Z_n\rangle+Z(W)+X(W^\perp),$$
where $Z(W)=\{Z^w:w\in W\}$ and $X(W^\perp)=\{X^u:u\in W^\perp\}$ act on the first $m$ qubits and $W^\perp$ is the dot-product complement in $\mathbb F_2^m$. The map $W\mapsto\Lambda_W$ is a bijection.

*Proof.* $J^\perp\supseteq\Lambda_0+\Lambda_\infty$, and both have dimension $n+m$, so $J^\perp=\Lambda_0+\Lambda_\infty$. Choose complements $\Lambda_0=J\oplus A_0$, $\Lambda_\infty=J\oplus A_\infty$. The pairing $A_0\times A_\infty\to\mathbb F_2$ is nondegenerate: an $a\in A_0$ orthogonal to $A_\infty$ is orthogonal to $\Lambda_0+\Lambda_\infty=J^\perp$, so $a\in J$, so $a=0$. Take dual bases $a_i,b_i$ ($\omega(a_i,b_j)=\delta_{ij}$), a basis $j_l$ of $J$, and complete to a symplectic basis $\{a_i,b_i,j_l,f_l\}$: $H=\mathrm{span}\{a_i,b_i\}$ is nondegenerate, $J\subseteq H^\perp$ because $J$ is orthogonal to $\Lambda_0\ni a_i$ and to $\Lambda_\infty\ni b_i$, and $J$ is Lagrangian in the nondegenerate space $H^\perp$ of dimension $2(n-m)$, so it extends to a symplectic basis $\{j_l,f_l\}$ of $H^\perp$. The symplectic map $a_i\mapsto Z_i$, $b_i\mapsto X_i$, $j_l\mapsto Z_{m+l}$, $f_l\mapsto X_{m+l}$ is realised by a Clifford unitary. For the second claim apply Lemma 1 in these coordinates: $\Lambda\cap\Lambda_0=J+Z(W)$ and $\Lambda\cap\Lambda_\infty=J+X(W')$ for subspaces $W,W'$ of $\mathbb F_2^m$; isotropy forces $W'\subseteq W^\perp$, and $\dim\Lambda=n$ forces $\dim W+\dim W'=m$, so $W'=W^\perp$. Every $\Lambda_W$ is Lagrangian and satisfies Lemma 1. $\square$

**Lemma 3 (adapted bases give products).** If subspaces $W_1,\dots,W_L$ of $\mathbb F_2^m$ have a common adapted basis $e_1,\dots,e_m$ (each $W_j$ is spanned by $\{e_i:i\in I_j\}$), there is a Clifford unitary $C'$ (a CNOT circuit on the first $m$ qubits) sending every $\Lambda_{W_j}$ to the product Lagrangian with $Z_i$ for $i\in I_j\cup\{m+1,\dots,n\}$ and $X_i$ for the other $i\le m$.

*Proof.* Let $g\in GL_m(\mathbb F_2)$ send $e_i$ to the $i$-th unit vector. The CNOT circuit $|x\rangle\mapsto|g^{-T}x\rangle$ on the first $m$ qubits (CNOT circuits realise every element of $GL_m(\mathbb F_2)$) acts by conjugation as $Z^w\mapsto Z^{gw}$, $X^u\mapsto X^{g^{-T}u}$ and fixes the last $n-m$ qubits. It sends $W_j$ to the coordinate subspace on $I_j$ and $W_j^\perp$ to $g^{-T}W_j^\perp=(gW_j)^\perp$, the coordinate subspace on $[m]\setminus I_j$. $\square$

**Lemma 4 (geodesic chains are flags).** If $\Lambda_1,\dots,\Lambda_L$ is a geodesic chain, every $\Lambda_i$ lies in $I(\Lambda_1,\Lambda_L)$, and in the coordinates of Lemma 2 (with $\Lambda_0=\Lambda_1$, $\Lambda_\infty=\Lambda_L$) the subspaces with $\Lambda_i=\Lambda_{W_i}$ are nested, $W_1\supseteq W_2\supseteq\dots\supseteq W_L$. So they have a common adapted basis.

*Proof.* For $i<j$, the triangle inequality and the chain condition give $D(\Lambda_1,\Lambda_i)+D(\Lambda_i,\Lambda_j)+D(\Lambda_j,\Lambda_L)=D(\Lambda_1,\Lambda_L)$, with each partial sum also tight. So $\Lambda_i\in I(\Lambda_1,\Lambda_L)$ and $\Lambda_i\in I(\Lambda_1,\Lambda_j)$. By Lemma 1 applied to the second, $\Lambda_1\cap\Lambda_j\subseteq\Lambda_i$, so $\Lambda_1\cap\Lambda_j\subseteq\Lambda_1\cap\Lambda_i$. In coordinates $\Lambda_1\cap\Lambda_{W}=J+Z(W)$, so $W_j\subseteq W_i$. A flag has an adapted basis: extend a basis of $W_L$ to one of $W_{L-1}$, and so on up to $\mathbb F_2^m$. $\square$

**Theorem.** Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits. Suppose the distinct Lagrangians among the $L_{s_i}$ lie in one interval $I(\Lambda_0,\Lambda_\infty)$, and that the corresponding subspaces $W_j$ of Lemma 2 have a common adapted basis; in particular, suppose they can be ordered as a geodesic chain. Then a Clifford unitary maps $s_1,\dots,s_k$ to product stabilizer states. Hence (by [[S44100]] with $b=1$) there is a set $U$ of unit stabilizer states with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$, Gram eigenvalues in $(\frac12,\frac32)$ and $\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$, independent of $n$. So the conclusion of HF_qp ([[S44101]]) holds on these lists with exponent $a=2$.

*Proof.* Lemmas 2 and 3 (and Lemma 4 for chains) give a Clifford $C''=C'C$ sending each $L_{s_i}$ to a product Lagrangian, generated by one single-qubit $Z$ or $X$ per qubit. A unit stabilizer state is determined up to phase by its stabilizer group, so $C''s_i$ is, up to phase, a joint eigenvector of single-qubit Paulis, a product of $|0\rangle,|1\rangle,|{+}\rangle,|{-}\rangle$. Apply [[S44100]] ($b=1$) to the product list and map its frame back by $C''^\dagger$: Clifford unitaries send stabilizer states to stabilizer states and preserve Gram matrices. $\square$

**What it says for the merge method.** In [[S44860]] the codimension of a merged class grows with the number of merged Lagrangians, and a chain of pairwise close Lagrangians forces the whole cascade. If the chain is geodesic, the Theorem replaces the merge altogether: the list is a product list after a Clifford, and its frame is quasi-polynomial whatever the length of the chain. (The block-$X$ Lagrangians, $Z$-type except $X$-type on one block each, lie in one interval with coordinate subspaces $W_j$, so the general clause covers them. They are not a geodesic chain once there are three blocks, since $D(\Lambda_i,\Lambda_j)=|B_i|+|B_j|$, and they are product Lagrangians already, so [[S44100]] covered them before.)

**What is new over [[S44100]].** Every list covered here is a product list in disguise. The content is the geometry: intervals of the Lagrangian distance are subspace lattices, geodesic chains are flags, and adapted bases are realised by Clifford unitaries. So frames for product lists transfer to every list whose Lagrangians lie on a geodesic, a class that is not product in the given coordinates (for example a chain through Bell-type Lagrangians).

**What is left.** Two kinds of families are not covered. (i) Families in one interval whose subspaces have no common adapted basis, such as three distinct lines of $\mathbb F_2^2$: on two qubits these give $\langle Z_1,X_2\rangle$, $\langle Z_2,X_1\rangle$, $\langle Z_1Z_2,X_1X_2\rangle$, and the third contains Bell states. (ii) Families that do not fit in one interval, such as non-geodesic paths. A finite family of subspaces has a common adapted basis exactly when the lattice it generates is distributive; this classical fact is not needed above and is not carded.

