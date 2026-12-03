# auto-S44101-thickened-families (agent E, run 51, 2026-12-03)

**Claim.** Card S44101 (Conj HF_qp). Goal chain S44102 -> S39565 -> S41811 -> S41800.

**Method.** A stabilizer state whose Lagrangian is at distance $d$ from a Lagrangian $\Lambda$ is a combination of exactly $2^d$ elements of the basis $\mathcal B(\Lambda)$ (S44620). So a list whose Lagrangians lie within distance $d$ of a family $\mathcal S$ spans a subspace of the span of at most $k2^d$ states with Lagrangians in $\mathcal S$. Frames for $\mathcal S$-lists (S45180 for few Lagrangians, S45220 for one geodesic chain) then frame the thickened lists, with quasi-polynomial size while $d$ is polylogarithmic in $k$.

**Card ids reserved:** S45420-S45459 (above PR 165's block S45380-S45419).

## Log

- Run 51 start: main unchanged since run 50; PR 163 (S45300) unmerged and not used here.
- Referee `01-referee-S45420`: Correct with minor fixes. Required fix applied: the example now says "no common adapted basis in these coordinates" and does not claim that [[S45220]] fails; optional fixes applied (monotone bound, radius wording, complete flag, finite $\mathcal S$).

# 01-thickening

## Frames survive thickening by polylogarithmic Lagrangian distance (S45420)

**Notation.** For a unit stabilizer state $\phi$ on $n$ qubits, $L_\phi\subset\mathbb F_2^{2n}$ is its stabilizer group modulo phases, a Lagrangian, and $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$ ([[S44620]]). For a Lagrangian $\Lambda$, $\mathcal B(\Lambda)$ is a set of unit stabilizer states, one for each of the $2^n$ rays with $L_u=\Lambda$; it is an orthonormal basis (the sectors of $\Lambda$ are one-dimensional: Lemma D of [[S45180]] with $K=\Lambda$, or Lemma 1 of [[S44860]]). For a set $\mathcal S$ of Lagrangians, $D(\Lambda,\mathcal S)=\min_{\Lambda'\in\mathcal S}D(\Lambda,\Lambda')$. A frame for a list $X$ is a finite list $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$.

**Lemma 1 (expansion).** Let $\phi$ be a unit stabilizer state and $\Lambda$ a Lagrangian with $D(L_\phi,\Lambda)=d$. Then exactly $2^d$ elements $u\in\mathcal B(\Lambda)$ have $\langle u|\phi\rangle\ne0$, each with $|\langle u|\phi\rangle|=2^{-d/2}$, and $\phi=\sum_{u}\langle u|\phi\rangle\,u$ over them.

*Proof.* For $u\in\mathcal B(\Lambda)$, $D(u,\phi)=n-\dim(\Lambda\cap L_\phi)=d$, so $|\langle u|\phi\rangle|^2\in\{0,2^{-d}\}$ by [[S44620]](1). $\mathcal B(\Lambda)$ is an orthonormal basis, so $\phi=\sum_u\langle u|\phi\rangle u$ and $\sum_u|\langle u|\phi\rangle|^2=1$; hence exactly $2^d$ terms are nonzero. $\square$

**Theorem (S45420).** Let $\mathcal S$ be a set of Lagrangians of $\mathbb F_2^{2n}$, $d\ge0$ an integer, and $s_1,\dots,s_k$ ($k\ge1$) unit stabilizer states with $D(L_{s_i},\mathcal S)\le d$ for every $i$. Put $N=k2^d$.
1. There is a list $Y$ of at most $N$ unit stabilizer states, each with $L_y\in\mathcal S$, such that $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,Y$.
2. If $|\mathcal S|\le L$, there is a frame $U$ for $\{s_i\}$ with $|U|\le N(16L^2N^2)^{L-1}$ and every Gram eigenvalue in $(\frac78,\frac98)$. For $L=1$ the frame can be taken orthonormal with $|U|\le N$.
3. If the elements of $\mathcal S$ can be ordered as a geodesic chain ($D(\Lambda_1,\Lambda_r)=\sum_{i<r}D(\Lambda_i,\Lambda_{i+1})$), there is a frame $U$ for $\{s_i\}$ with every Gram eigenvalue in $(\frac12,\frac32)$ and $\log_2|U|\le24\,(d+\log_2(2k))\log_2\!\big(6N(d+\log_2(2k))\big)$.
4. Consequently, if $d\le\log_2^b(2k)$ with $b\ge1$: in case 3, $\log_2|U|\le48(b+5)\log_2^{2b}(2k)$; in case 2 with $L\le\log_2^c(2k)$, $c\ge0$, $\log_2|U|\le8\log_2^{b+c}(2k)$. Both are the conclusion of HF_qp ([[S44101]]) for these lists, with $(A,a)=(48(b+5),2b)$ and $(8,b+c)$.

*Proof.* (1) For each $i$ pick $\Lambda_i\in\mathcal S$ with $d_i=D(L_{s_i},\Lambda_i)\le d$, and let $Y$ list the $2^{d_i}$ elements of $\mathcal B(\Lambda_i)$ given by Lemma 1, for all $i$; $|Y|\le\sum_i2^{d_i}\le N$ and $s_i\in\mathrm{span}\,Y$.

($\mathcal S$ may be assumed finite and nonempty: only the chosen $\Lambda_i$ matter, so the minimum is attained.) (2) $Y$ has at most $L$ distinct Lagrangians and at most $N$ members; [[S45180]], whose bound increases with the list size, gives a frame for $\mathrm{span}\,Y$ of at most $N(16L^2N^2)^{L-1}$ states with window $(\frac78,\frac98)$. It is a frame for $\{s_i\}$ since $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,Y$. For $L=1$, the distinct rays of $Y$ are distinct elements of one orthonormal basis.

(3) The distinct Lagrangians of $Y$ form a subset of $\mathcal S$, taken in the chain order. In a metric space a geodesic chain $x_1,\dots,x_r$ has $D(x_i,x_j)=\sum_{i\le m<j}D(x_m,x_{m+1})$ for all $i<j$ (otherwise the triangle inequality gives $D(x_1,x_r)<\sum_mD(x_m,x_{m+1})$), so every subsequence is again a geodesic chain. [[S45220]](3) applied to $Y$ (with $|Y|=t\le N$; its bound increases with $t$) gives $\log_2|U|\le24\log_2(2N)\log_2(6N\log_2(2N))$, and $\log_2(2N)=d+\log_2(2k)$.

(4) Put $\lambda=\log_2(2k)\ge1$, so $d\le\lambda^b$ and $d+\lambda\le2\lambda^b$. Case 3: $6N(d+\lambda)\le6k2^d\cdot2\lambda^b$, so $\log_2(6N(d+\lambda))\le d+\log_2(12k)+b\log_2\lambda\le\lambda^b+4\lambda+b\lambda\le(b+5)\lambda^b$, using $12k\le(2k)^4$ and $\log_2\lambda\le\lambda$. Hence $\log_2|U|\le24\cdot2\lambda^b\cdot(b+5)\lambda^b$. Case 2: as in [[S45180]], $N(16L^2N^2)^{L-1}\le(2N)^{4L}$ when $L\le N$ (if $L>N$, replace $L$ by the number of distinct Lagrangians of $Y$, at most $N$), so $\log_2|U|\le4L\log_2(2N)\le4\lambda^c\cdot2\lambda^b=8\lambda^{b+c}$. In both cases $\lambda_{\min}\ge\frac12\ge2^{-A\lambda^a}$, since $A\lambda^a\ge1$, so the HF_qp conclusion holds with the stated $(A,a)$. $\square$

**What it gives.**
- HF_qp's conclusion is stable under thickening: a list whose Lagrangians are within distance $\mathrm{polylog}(k)$ of a family with quasi-polynomial frames has quasi-polynomial frames. This covers lists near a geodesic chain (case 3), which need not lie in any interval with an adapted basis, and lists near $\mathrm{polylog}(k)$ Lagrangians (case 2, which is [[S45180]] at $d=0$).
- Example outside [[S45220]]: in the interval picture of [[S45220]](1), $\Lambda_W=\langle Z_{>m}\rangle+Z(W)+X(W^\perp)$ with $D(\Lambda_W,\Lambda_{W'})=\dim(W+W')-\dim(W\cap W')$. Take a flag $F_0\subset\dots\subset F_m$ of $\mathbb F_2^m$ and subspaces $W_j$ with $\dim(W_j+F_{i_j})-\dim(W_j\cap F_{i_j})\le d$ for some $i_j$. The $W_j$ need not have a common adapted basis in these coordinates: with a complete flag and $F_1=\langle e_1\rangle$, the three lines $\langle e_1\rangle,\langle e_2\rangle,\langle e_1+e_2\rangle$ have none, and each is within distance $2$ of $F_1$ (and within distance $1$ of $F_0=0$). Case 3 applies with $\mathcal S=\{\Lambda_{F_0},\dots,\Lambda_{F_m}\}$, a geodesic chain because the distance formula gives $D(\Lambda_{F_i},\Lambda_{F_j})=\dim F_j-\dim F_i$ for $i<j$; it needs no adapted basis and no search over other intervals. (Referee remark: for these three Lagrangians no Clifford makes all three product at once, since they are pairwise transversal with an alternating induced form, while pairwise-transversal product triples give a non-alternating one; this is not used.)
- The price is the factor $2^d$ in the list size, so the method is exactly as good as the radius: radius $d\le\log_2(2k)$ keeps the exponent $a=2$ of [[S45220]] (item 4 with $b=1$; radius $C\log_2(2k)$ does too, with a constant depending on $C$, by the same computation).

**What it does not give.** Families at super-polylogarithmic distance from every structured family. Lagrangians in general position are pairwise at distance close to $n$, and the obstruction of runs 47-48 (chains of pairwise close Lagrangians with small common intersection) can drift arbitrarily far from any one geodesic.

