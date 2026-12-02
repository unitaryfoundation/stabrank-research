# auto-S42940-symmetric-capture

## Card

[[S42940]] (Conjecture CAP_poly: $f^*(d)=\sup_n\sup_W\|P_WT^{\otimes n}\|^2/F^n\le Ad^C$ over $d$-dimensional stabilizer spans $W$). Priority normal, live (in Weights), no attempts recorded. It reaches the goal [[S41800]] through [[S42943]] (CAP_poly implies TE) and [[S41584]]. Agent D, run 19, 2026-12-02. Reserved ids: S43700-S43739 (PR 119 holds S43660-S43699).

## Why this card

CAP_poly concerns $T^{\otimes n}$ itself, not general low-rank vectors, so the symmetries of $T^{\otimes n}$ are available. Every proved bound on $f^*$ so far ([[S2305]], [[S42860]], the merge bound) is vector-blind. Hypothesis (exploratory): symmetrising over the Clifford stabilizer of $T^{\otimes n}$ (qubit permutations and the single-qubit Clifford fixing $|T\rangle$) either gives an exact handle on spans invariant under these symmetries or shows where invariant spans could beat $d^CF^n$.

## Method

1. Exact capture formulas: the $Z$-translate identity $\sum_x\|P_WZ^xT^{\otimes n}\|^2=\dim W$, and, for permutation-invariant $W$, the reduction of the capture to the symmetric subspace, with $\dim W$ read off the Schur-Weyl isotypic decomposition.
2. Orbit spans $W=\mathrm{span}(S_n\cdot s)$ of stabilizer states $s=|a\rangle^{\otimes(n-k)}\otimes\sigma$: compute $\mathrm{cap}_W/F^n$ and $\dim W$, and test whether they can beat SA_T ([[S41673]]) or any power $d^C$.

## Log

- 2026-12-02 claim opened.
- 2026-12-02 Census for $n\le5$: the orbit weight inequality fails at $n=4$ (section 04). Lemma 6 (S43700) and Theorem 7 (S43701, CAP_poly on orbit spans) are proved.
- 2026-12-02 Referee (`referees.md#01-referee-s43700-s43702`): S43700 and S43701 Correct, both now refereed. S43702 Correct with minor fixes: its count needed $w_s>0$, and its figures are numerical. S43702 is deprecated and superseded by S43703. Table columns count only states with $w_s>0$; all values are floating point.

# 01-invariant-spans

## Notation

$F=\cos^2\frac\pi8$, $\theta=\log_2\frac1F$, $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $t_n=|T\rangle^{\otimes n}$. For a subspace $W$, $\mathrm{cap}_W(\psi)=\|P_W\psi\|^2$. A stabilizer span is a span of stabilizer states ([[S0040]]), and $f^*(d)$ is as in [[S42940]]. $\Pi_{\rm sym}$ is the projector onto the symmetric subspace $\mathrm{Sym}^n$; it equals $\frac1{n!}\sum_\pi\pi$, with $\pi$ acting by permuting qubits.

## Lemma 1 (Z-translates)

$\langle T|Z|T\rangle=0$, so $\{Z^xt_n:x\in\mathbb F_2^n\}$ is an orthonormal basis, and for every subspace $W$
$$\sum_{x\in\mathbb F_2^n}\mathrm{cap}_{Z^xW}(t_n)=\dim W.$$
*Proof.* $P_{Z^xW}=Z^xP_WZ^x$, so $\mathrm{cap}_{Z^xW}(t_n)=\|P_WZ^xt_n\|^2$. Summing over an orthonormal basis gives $\mathrm{tr}P_W$. $\square$

$Z^xW$ is a stabilizer span of the same dimension when $W$ is one. So $p_x=\mathrm{cap}_{Z^xW}(t_n)/\dim W$ is a probability distribution on $\mathbb F_2^n$. SA_T ([[S41673]]) says $p_0\le F^n$ for every stabilizer span; CAP_poly says $p_0\le Ad^{C-1}F^n$. For $d=1$ this is [[S4550]].

## Lemma 2 (invariant spans)

Let $G$ be a group of unitaries with $gt_n=\lambda(g)t_n$ for a character $\lambda$, and let $W$ be $G$-invariant. Then $P_Wt_n\in W_\lambda=\{w\in W:gw=\lambda(g)w\ \forall g\}$, so $\mathrm{cap}_W(t_n)=\mathrm{cap}_{W_\lambda}(t_n)$. For $G=S_n$, $\lambda=1$ and $W_\lambda=W\cap\mathrm{Sym}^n$.

*Proof.* $P_W$ commutes with each $g$, so $gP_Wt_n=P_Wgt_n=\lambda(g)P_Wt_n$; then $P_Wt_n\in W_\lambda\subseteq W$, and $P_{W_\lambda}t_n=P_Wt_n$. $\square$

## Lemma 3 (dimension of permutation-invariant spans)

By Schur-Weyl duality, $(\mathbb C^2)^{\otimes n}=\bigoplus_{j=0}^{\lfloor n/2\rfloor}S_j\otimes V_j$, where:
- $S_j$ is the Specht module of shape $(n-j,j)$, with $f_j=\dim S_j=\binom nj-\binom n{j-1}$;
- $V_j$ has dimension $n-2j+1$;
- the $S_j$ are pairwise non-isomorphic.

Call $E_j=S_j\otimes V_j$ the type-$j$ component; $E_0=\mathrm{Sym}^n$. A permutation-invariant subspace is $W=\bigoplus_jS_j\otimes M_j$ with $M_j\subseteq V_j$, since the isotypic projections lie in the group algebra and the invariant subspaces of $S_j\otimes V_j$ are the $S_j\otimes M_j$. So
$$\dim W=\sum_jf_j\dim M_j,\qquad W\cap\mathrm{Sym}^n=M_0.$$
Moreover $f_j=\binom nj\frac{n-2j+1}{n-j+1}\ge\binom nj/(n+1)$ for $0\le j\le n/2$.

## Corollary 4 (only near-symmetric invariant spans can matter)

Let $W$ be a permutation-invariant stabilizer span and $C\ge1$. If $W\cap E_j\ne0$ for some $j\le n/2$ with $\binom nj\ge(n+1)F^{-n/C}$, then $\mathrm{cap}_W(t_n)\le F^n(\dim W)^C$.

*Proof.* $\dim W\ge f_j\ge F^{-n/C}$, so $F^n(\dim W)^C\ge1\ge\mathrm{cap}_W(t_n)$. $\square$

Let $h$ be the binary entropy and $\alpha_C\in(0,\frac12)$ the root of $h(\alpha_C)=\theta/C$. For large $n$ the condition holds for every $j\in[\alpha_Cn+O(\log n),\,n/2]$. For example $\alpha_1\approx0.037$, which is the case of SA_T. So CAP_poly with $A=1$ and exponent $C$ can fail on a permutation-invariant span only if $W\subseteq\bigoplus_{j<\alpha_Cn+O(\log n)}E_j$, that is, if every vector of $W$ has total spin at least $n/2-\alpha_Cn-O(\log n)$.

## Lemma 5 (one orbit)

Let $G$ be a finite group of unitaries, $s$ a unit vector, $W=\mathrm{span}(Gs)$, $d=\dim W$, $\Pi_G=\frac1{|G|}\sum_gg$ and $A=\frac1{|G|}\sum_g|gs\rangle\langle gs|$. Then $\mathrm{tr}A=1$, $\mathrm{rank}A=d$, $\Pi_GA\Pi_G=|\Pi_Gs\rangle\langle\Pi_Gs|$ and $W\cap\mathrm{Im}\,\Pi_G=\mathbb C\,\Pi_Gs$. If $\langle s|gs\rangle\ge0$ for every $g$, then $\|\Pi_Gs\|^2\ge1/d$.

*Proof.* $\Pi_Ggs=\Pi_Gs$ gives the third identity, and $\Pi_GW=\mathbb C\Pi_Gs$ gives the fourth, since $W\cap\mathrm{Im}\,\Pi_G=\Pi_G(W\cap\mathrm{Im}\,\Pi_G)\subseteq\Pi_GW$. Next, $\|\Pi_Gs\|^2=\frac1{|G|}\sum_g\langle s|gs\rangle$ and $\mathrm{tr}A^2=\frac1{|G|}\sum_g|\langle s|gs\rangle|^2$. With nonnegative overlaps of modulus at most $1$, $\|\Pi_Gs\|^2\ge\mathrm{tr}A^2\ge(\mathrm{tr}A)^2/\mathrm{rank}A=1/d$. $\square$

For $G=S_n$ and $s$ a stabilizer state with $\Pi_{\rm sym}s\ne0$, Lemmas 2 and 5 give
$$\mathrm{cap}_{W}(t_n)=\frac{|\langle t_n|s\rangle|^2}{\|\Pi_{\rm sym}s\|^2}\le\frac{F^n}{\|\Pi_{\rm sym}s\|^2},$$
so SA_T holds for the orbit span $W$ as soon as $d\,\|\Pi_{\rm sym}s\|^2\ge1$ (*orbit weight inequality*).

# 02-structure

## Lemma 6 (near-symmetric stabilizer states)

For qubits $a\ne b$ let $P_{ab}=\frac14(I-X_aX_b-Y_aY_b-Z_aZ_b)$ be the projector onto the singlet of the pair. Let $s$ be an $n$-qubit stabilizer state with signed stabilizer group $G$, and suppose $s\in\bigoplus_{j\le J}E_j$ with $J\le n/2$. Then:
1. $\sum_{a<b}\langle s|P_{ab}|s\rangle\le J(n+1-J)/2$.
2. Call a pair *triplet* if $\langle s|P_{ab}|s\rangle=0$. At most $N\le2J(n+1-J)$ pairs are not triplet. Every triplet pair has some $\sigma\in\{X,Y,Z\}$ with $+\sigma_a\sigma_b\in G$.
3. If $n\ge6$ and $16J(n+1)/n\le n/2$, there are $\sigma\in\{X,Y,Z\}$ and a set $B$ of qubits with $+\sigma_a\sigma_b\in G$ for all $a,b\in B$, $|B|\ge n-16J(n+1)/n$, and $|R|\le2N/|B|$ for $R=[n]\setminus B$. Hence
$$s=|0_\sigma\rangle^{\otimes B}\otimes\phi_0+|1_\sigma\rangle^{\otimes B}\otimes\phi_1,$$
with $\{|0_\sigma\rangle,|1_\sigma\rangle\}$ the eigenbasis of $\sigma$ and $\phi_0,\phi_1$ vectors on $R$.

*Proof.*

(1) With $S=\frac12\sum_a\vec\sigma_a$ and $\vec S_a\cdot\vec S_b=\frac14-P_{ab}$, we get $S^2=\frac{n(n+2)}4-2\sum_{a<b}P_{ab}$. The component $E_j$ has total spin $\frac n2-j$, so $\sum_{a<b}P_{ab}$ acts on $E_j$ as $j(n+1-j)/2$. This is increasing in $j\le(n+1)/2$.

(2) $\langle\sigma_a\sigma_b\rangle\in\{0,\pm1\}$ for a stabilizer state. Since $(X_aX_b)(Y_aY_b)=-Z_aZ_b$, the sum $\langle XX\rangle+\langle YY\rangle+\langle ZZ\rangle$ lies in $\{0,\pm1,-3\}$: none, one, or all three of the correlators are nonzero, and if all three are nonzero their signs multiply to $-1$. So the pair is triplet iff the sum is $1$. Otherwise $\langle P_{ab}\rangle\ge\frac14$, so $N/4\le J(n+1-J)/2$. A sum of $1$ forces some $\langle\sigma\sigma\rangle=+1$, that is $+\sigma_a\sigma_b\in G$.

(3) *Colours.* Let $C_{ab}=\{\sigma:+\sigma_a\sigma_b\in G\}$, nonempty on triplet pairs. If $b$ has triplet pairs with $c\ne c'$, then for $\sigma\in C_{bc}$ and $\tau\in C_{bc'}$ the operators $\sigma_b\sigma_c$ and $\tau_b\tau_{c'}$ commute, which forces $\sigma=\tau$. So such a $b$ has a single colour $\kappa_b$, and $C_{bc}=\{\kappa_b\}$ on all its triplet pairs.

*A large class.* Let $D_b$ be the number of non-triplet pairs at $b$, so that $\sum_bD_b=2N$, and let $H=\{b:D_b\le n/4\}$. Then $|[n]\setminus H|\le8N/n\le16J(n+1)/n$, and each $b\in H$ has at least $\frac34n-1\ge2$ triplet partners. Two points $b,b'\in H$ have at least $2(\frac34n-2)-(n-2)\ge1$ common triplet partners $c\notin\{b,b'\}$, and $c$ is coloured. So $\kappa_b=\kappa_c=\kappa_{b'}=:\sigma$ and $\sigma_b\sigma_{b'}=(\sigma_b\sigma_c)(\sigma_c\sigma_{b'})\in G$ with sign $+$. Let $B=H\cup\{a:+\sigma_a\sigma_h\in G\text{ for some }h\in H\}$. Chaining through $H$ in the same way gives $+\sigma_a\sigma_{a'}\in G$ for all $a,a'\in B$.

*The rest.* Let $b\notin B$ and $a\in B$, and suppose $+\tau_a\tau_b\in G$. Since $|B|\ge2$, there is $a'\in B\setminus\{a\}$, and $+\sigma_a\sigma_{a'}\in G$ (note $b\notin B$, so $a'\ne b$). Commutation at $a$ forces $\tau=\sigma$, and then $b\in B$, a contradiction. So every pair $(a,b)$ with $a\in B$ and $b\notin B$ is non-triplet. Hence $D_b\ge|B|$ for $b\in R$, and $|R|\,|B|\le2N$.

*The form.* $s$ is fixed by every $\sigma_a\sigma_{a'}$ with $a,a'\in B$, so in the $\sigma$-basis all bits on $B$ are equal. $\square$

For $J=0$ and $n\ge6$ this gives $N=0$, so $R=\emptyset$: $s=\alpha|0_\sigma\rangle^{\otimes n}+\beta|1_\sigma\rangle^{\otimes n}$. These are the symmetric stabilizer states: products and GHZ states in one Pauli basis, $18$ rays for $n\ge3$, in line with the earlier census of symmetric stabilizer states (round 15).

# 03-orbit-spans

## Theorem 7 (CAP_poly for permutation-orbit spans)

Let $s$ be an $n$-qubit stabilizer state, $W=\mathrm{span}\{\pi s:\pi\in S_n\}$ and $d=\dim W$. Then
$$\mathrm{cap}_W(t_n)\le2^{24}\,d^9F^n.$$

*Proof.* Let $J$ be the largest $j$ with $P_{E_j}s\ne0$, where $P_{E_j}$ is the isotypic projector. $P_{E_j}$ lies in the group algebra, so $P_{E_J}s\in W\cap E_J$. That is a nonzero invariant subspace of $E_J$, which contains a copy of $S_J$. Hence $d\ge f_J\ge\binom nJ/(n+1)$ by Lemma 3. Since $t_n$ is symmetric, Lemmas 2 and 5 give $P_Wt_n\in W\cap\mathrm{Sym}^n=\mathbb C\,\Pi_{\rm sym}s$.

*Small $n$.* If $n<64$, then $\mathrm{cap}\le1\le F^{-64}F^n<2^{15}F^n$.

*Case A: $n\ge64$ and $J>n/64$.* Put $j_0=\lceil n/64\rceil\le n/32$. Then
$$d\ge\binom n{j_0}/(n+1)\ge(n/j_0)^{j_0}/(n+1)\ge2^{5n/64}/(n+1).$$
So $\log_2(F^nd^9)\ge(45/64-\theta)n-9\log_2(n+1)$. This is increasing for $n\ge64$, and at $n=64$ it is $>-24$. Hence $\mathrm{cap}\le1\le2^{24}F^nd^9$.

*Case B: $n\ge64$ and $J\le n/64$.* Then $16J(n+1)/n\le n/2$, so Lemma 6 applies. It gives $|B|\ge n-(n+1)/4\ge n/2$, and with $N\le2J(n+1)$,
$$r:=|R|\le\frac{4J(n+1)}{(3n-1)/4}\le8J\le\frac n8.$$
In the $\sigma$-basis every basis string in the support of $s$ has Hamming weight at most $r$ or at least $n-r$. Permutations preserve Hamming weight, so $\Pi_{\rm sym}s$ lies in the span of the Dicke states $D^\sigma_w$ (the normalised uniform sums of $\sigma$-basis strings of weight $w$) with $w\in S:=[0,r]\cup[n-r,n]$. These are orthonormal. By Cauchy-Schwarz,
$$\mathrm{cap}_W(t_n)\le\sum_{w\in S}|\langle D^\sigma_w|t_n\rangle|^2=\sum_{w\in S}\binom nw p^{n-w}(1-p)^w,\qquad p=|\langle0_\sigma|T\rangle|^2\in\{\tfrac12,F,1-F\}.$$
Each factor $p$ and $1-p$ is at most $F$, so each term is at most $\binom nwF^n$. The set $S$ has at most $2(r+1)$ elements and $r\le n/2$, so
$$\mathrm{cap}\le2(r+1)\binom nrF^n.$$
- *If $J=0$*, then $r=0$, $d\ge1$ and $\mathrm{cap}\le2F^n$.
- *If $J\ge1$*, then $\binom nr\le\binom n{8J}\le(en/8J)^{8J}\le(n/J)^{8J}\le\binom nJ^8$. Also $\binom nJ\le2f_J\le2d$, since $(n-2J+1)/(n-J+1)\ge\frac12$ for $J\le n/64$. And $d\ge\frac12\binom nJ\ge n/2$, so $n+1\le3d$. So
$$\mathrm{cap}\le2(n+1)\,2^8d^8F^n\le1536\,d^9F^n.$$
$\square$

So on orbit spans the capture exponent is at most $9$ (no attempt to optimise). For general spans this says nothing: a $d$-dimensional stabilizer span is not permutation-invariant, and its symmetrisation can have dimension up to $n!\,d$.

# 04-census

`orbit_weight.py 5` streams every $n$-qubit stabilizer state for $n\le5$ and computes $w=\|\Pi_{\rm sym}s\|^2$, $d=\dim\mathrm{span}(S_n s)$ (numerical rank, tolerance $10^{-7}$) and $\mathrm{cap}_W(t_n)/(F^nd)$:

| $n$ | states | $\min d\,w$ | states with $d\,w<1$ | $\max\mathrm{cap}/(F^nd)$ |
|---|---|---|---|---|
| 1 | 6 | 1 | 0 | 1 |
| 2 | 60 | 1 | 0 | 1 |
| 3 | 1080 | 1 | 0 | 1 |
| 4 | 36720 | 0.875 | 864 (printed minimisers have $d=7$) | 1 |
| 5 | 2423520 | 1 | 0 | 1 |

So the orbit weight inequality $d\|\Pi_{\rm sym}s\|^2\ge1$ of section 01 is **false** ($n=4$, $d=7$, value $0.875$), and the nonnegative-overlap hypothesis of Lemma 5 cannot be dropped. SA_T itself holds on every orbit span for $n\le5$, which is no news: [[S41819]] covers $n\le6$. Run: `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 attacks/auto-S42940-symmetric-capture/orbit_weight.py 5`, peak memory 0.16 GiB.
