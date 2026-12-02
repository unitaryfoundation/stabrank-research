# SA_T for product stabilizer spans: the sector method and its limits

Agent A, 2026-12-02. Cards: S42043 (Theorem 2), S42044 (Propositions 3 and 4). Question: [[S41673]].

## 0. Notation

$|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)$, $\kappa=3-2\sqrt2=\tan^2(\pi/8)$, $\xi=1/F=1+\kappa=4-2\sqrt2$.
The six one-qubit stabilizer states split by fidelity $f_a=|\langle T|a\rangle|^2$:
top $\{|+\rangle,|{+i}\rangle\}$ ($f=F$), middle $\{|0\rangle,|1\rangle\}$ ($f=\frac12$), bottom $\{|-\rangle,|{-i}\rangle\}$ ($f=1-F$).
Orthogonal pairs: $\{|+\rangle,|-\rangle\}$, $\{|{+i}\rangle,|{-i}\rangle\}$, $\{|0\rangle,|1\rangle\}$.

A *word* $A=(A_1,\dots,A_m)$ is a product stabilizer state $|A\rangle=\bigotimes_j|A_j\rangle$. For a set $S$ of $R$ distinct words, $W_S=\mathrm{span}\{|A\rangle:A\in S\}$ and $\mathrm{cap}_{W_S}=\|P_{W_S}T^{\otimes m}\|^2$.

## 1. The normalised kernel

Every one-qubit stabilizer state $a$ has $\langle T|a\rangle\ne0$. Put $x_a=a/\langle T|a\rangle$, so $\langle T|x_a\rangle=1$, and
$$k(a,b)=\langle x_a|x_b\rangle=\frac{\langle a|b\rangle}{\langle a|T\rangle\langle T|b\rangle},\qquad k(a,a)=1/f_a .$$
For words, $x_A=\bigotimes_jx_{A_j}$, $\langle T^{\otimes m}|x_A\rangle=1$ and $K(A,B)=\langle x_A|x_B\rangle=\prod_jk(A_j,B_j)$.

**Lemma 1.** If the $|A\rangle$, $A\in S$, are linearly independent, then $\mathrm{cap}_{W_S}=\mathbf 1^{*}K^{-1}\mathbf 1=\sup_{\mu\ne0}|\sum_A\mu_A|^2/\mu^*K\mu$. Hence $\mathrm{cap}_{W_S}\le RF^m$ iff $\mu^*K\mu\ge\xi^m|\sum_A\mu_A|^2/R$ for all $\mu\in\mathbb C^S$, iff $K\succeq(\xi^m/R)J$.

*Proof.* $\mathrm{cap}_W=\max_{y\in W\setminus0}|\langle T^{\otimes m}|y\rangle|^2/\|y\|^2$; write $y=\sum_A\mu_Ax_A$, so $\langle T^{\otimes m}|y\rangle=\sum\mu_A$ and $\|y\|^2=\mu^*K\mu$. The maximum of $|\langle\mathbf 1,\mu\rangle|^2/\mu^*K\mu$ is $\mathbf 1^*K^{-1}\mathbf 1$ (Cauchy-Schwarz in the $K$ inner product). Last equivalence: for $K\succ0$, $\mathbf 1^*K^{-1}\mathbf 1\le t$ iff $K\succeq t^{-1}\mathbf 1\mathbf 1^*$ (Schur complement of $\begin{pmatrix}K&\mathbf 1\\\mathbf 1^*&t\end{pmatrix}$). $\square$

Coordinates (used only to compute $k$). The Clifford $\Gamma=S^\dagger HS^\dagger$ maps $|T\rangle$ to $e^{-i\pi/8}\hat v$, $\hat v=\cos\frac\pi8|0\rangle+\sin\frac\pi8|1\rangle$, and permutes the stabilizer states; $k$ is invariant. With $\hat v^\perp=-\sin\frac\pi8|0\rangle+\cos\frac\pi8|1\rangle$ every $x$ is $\hat v+c\,\hat v^\perp$ up to the global phase of $\Gamma$, so $k(a,b)=1+\bar c_ac_b$, with
$$c\in\{\pm\sqrt\kappa\ (\text{top}),\ \pm i\ (\text{middle}),\ \pm1/\sqrt\kappa\ (\text{bottom})\},$$
the two states of an orthogonal pair having $\bar c_ac_b=-1$, the top pair $\bar c_ac_b=-\kappa$, the bottom pair $\bar c_ac_b=-1/\kappa$. (Check: $1+|c|^2=1/f$ gives $\xi$, $2$, $1+1/\kappa=1/(1-F)$.) The products $\bar c_ac_b$ for a top and a middle letter are $\pm i\sqrt\kappa$, for a middle and a bottom letter $\pm i/\sqrt\kappa$, and for a top and a non-orthogonal bottom letter $+1$.

## 2. The sector theorem (S42043)

Call a set $L$ of one-qubit stabilizer states *sector-admissible* if $|L|=1$, or $L$ is the top pair, or the bottom pair, or an orthogonal pair.

**Theorem 2.** Let $S$ be a set of $R$ words on $m$ qubits such that for every $j$ the set $L_j=\{A_j:A\in S\}$ is sector-admissible. Then
$$\mathrm{cap}_{W_S}(T^{\otimes m})\ \le\ \frac{F^m}{\mathbb E_U\max(R^{-1},|L^U|^{-1})}\ \le\ RF^m,$$
where $U\subseteq[m]$ contains $j$ independently with probability $p_j$, and $|L^U|=\prod_{j\in U}|L_j|$: $p_j=0$ if $|L_j|=1$; $p_j=1$ if $L_j=\{|+\rangle,|-\rangle\}$ or $\{|{+i}\rangle,|{-i}\rangle\}$; $p_j=1-2^{-1/2}$ if $L_j$ is the top pair, the bottom pair or $\{|0\rangle,|1\rangle\}$. In particular SA_T ([[S41673]]) holds for $W_S$, since $R\ge\dim W_S$ and one may drop words until they are independent (the sets $L_j$ only shrink, and a subset of a sector-admissible set is sector-admissible).

**Lemma 2.1 (one qubit).** With $q=\xi(1-p)$, $d=\xi p$ and $p$ as above, $k|_{L}\succeq q\,J+d\,I$ on $L\times L$.

*Proof.* Singleton: $k(a,a)=1/f_a\ge\xi=q$. In the coordinates of §1, $k|_L-qJ-dI$ has diagonal entries $|c_a|^2+1-\xi=|c_a|^2-\kappa\ge0$ and off-diagonal entry $1+\bar c_ac_b-q$.
- Top pair, $q=1-\kappa$: diagonal $0,0$, off-diagonal $1-\kappa-q=0$. The matrix is $0$.
- Bottom pair, $q=1-\kappa$: diagonal $1/\kappa-\kappa$ twice, off-diagonal $1-1/\kappa-(1-\kappa)=-(1/\kappa-\kappa)$: rank one, PSD.
- $\{|0\rangle,|1\rangle\}$, $q=1-\kappa$: diagonal $1-\kappa$ twice, off-diagonal $1-1-q=-(1-\kappa)$: PSD.
- $\{|+\rangle,|-\rangle\}$ or $\{|{+i}\rangle,|{-i}\rangle\}$ (one top, one bottom letter), $q=0$: diagonal $0$ and $1/\kappa-\kappa$, off-diagonal $1-1-0=0$: PSD.
In each case $q=\xi(1-p)$: $\xi-\xi p$ with $\xi p=2\kappa$ for $p=1-2^{-1/2}$ (indeed $2\kappa/\xi=2\kappa F=1-2^{-1/2}$), and $q=0$ for $p=1$. $\square$

*Proof of Theorem 2.* If $A\succeq B\succeq0$ and $C\succeq D\succeq0$ then $A\otimes C\succeq B\otimes D$; principal submatrices preserve $\succeq$. So $K\succeq\big(\bigotimes_j(q_jJ+d_jI)\big)\big|_{S\times S}$. Expand: $\bigotimes_j(q_jJ+d_jI)=\xi^m\,\mathbb E_U\,J_{U^c}\otimes I_U$ with $\Pr[j\in U]=d_j/\xi=p_j$. For a word set $S$, $\mu^*(J_{U^c}\otimes I_U)\mu=\sum_{a\in L^U}|\mu_U(a)|^2$ where $\mu_U(a)=\sum_{A:A_U=a}\mu_A$ is the marginal; it has total $\sum\mu$ and at most $\min(R,|L^U|)$ nonzero entries, so Cauchy-Schwarz gives $\ge|\sum\mu|^2\max(R^{-1},|L^U|^{-1})$. Hence $\mu^*K\mu\ge\xi^m|\sum\mu|^2\,\mathbb E_U\max(R^{-1},|L^U|^{-1})$ and Lemma 1 gives the first bound (if the words are dependent, $K$ is singular and the same inequality bounds $\sup|\sum\mu|^2/\mu^*K\mu$ over $\mu$ with $\sum_A\mu_Ax_A\ne0$, which is still $\mathrm{cap}_{W_S}$). The second bound is $\max\ge R^{-1}$. $\square$

At $L_j=$ top pair for all $j$ this is [[S41670]] (in its notation $u_0=|+\rangle$, $u_1=|{+i}\rangle$, and $p=1-\rho$).

## 3. Limits of the sector method (S42044, part 1)

The proof of Theorem 2 (and of S41670) uses one thing per qubit: a minorant $k|_{L_j}\succeq q_jJ+D_j$ with $q_j\ge0$, $D_j$ diagonal $\succeq0$, and $q_j+\min_aD_j(a,a)\ge\xi$ (the weighted form: the Cauchy-Schwarz step then still gives $\xi^m/R$). Call such a minorant a *sector certificate* for $L$.

**Proposition 3.** A set $L$ of one-qubit stabilizer states has a sector certificate iff it is sector-admissible. So the sector method gives nothing for a span with a qubit that carries three or more letters, or one of the ten pairs $\{\text{top},\text{middle}\}$ (4), $\{\text{middle},\text{bottom}\}$ (4), $\{\text{top},\text{bottom}\}$ non-orthogonal ($\{|+\rangle,|{-i}\rangle\}$, $\{|{+i}\rangle,|-\rangle\}$).

*Proof.* "If" is Lemma 2.1 ($D=dI$). "Only if", $|L|\ge2$, coordinates of §1: $k|_L=\mathbf 1\mathbf 1^*+\bar c\,\bar c^{\,*}$ with $\bar c=(\bar c_a)_{a\in L}$, rank $\le2$, and $\mathbf 1,\bar c$ independent (the $c_a$ are distinct).
(a) $q\ge\xi$. Then $k-qJ\succeq0$ forces $k-\xi J=\bar c\,\bar c^{\,*}-\kappa\mathbf 1\mathbf 1^*\succeq0$; a vector $z\perp\bar c$ with $\langle\mathbf 1,z\rangle\ne0$ gives $-\kappa|\langle\mathbf 1,z\rangle|^2<0$. Impossible.
(b) $q<\xi$. Then every $D(a,a)\ge\xi-q>0$, so $qJ+D$ has full rank $|L|$; if $|L|\ge3$ a vector $z\in\ker k|_L$ gives $z^*(k-qJ-D)z<0$. Impossible. So $|L|=2$, $L=\{a,b\}$. If $a$ is top, $k(a,a)=\xi\ge q+D(a,a)$ with equality forced, so the row of $a$ in $k-qJ-D\succeq0$ vanishes: $k(a,b)=1+\bar c_ac_b=q$ is real and $\le\xi$, i.e. $\bar c_ac_b\in[-1,\kappa]$. For $b$ middle $\bar c_ac_b=\pm i\sqrt\kappa$; for $b$ bottom non-orthogonal $\bar c_ac_b=1>\kappa$. Impossible. If $a$ is middle and $b$ bottom: the diagonal entries of $k-qJ-D$ are at most $2-\xi=1-\kappa$ and $\frac1{1-F}-\xi=\frac1\kappa-\kappa$, the off-diagonal is $1-q+\bar c_ac_b$ with $\bar c_ac_b=\pm i/\sqrt\kappa$ imaginary, so its modulus squared is $\ge1/\kappa$, while $(1-\kappa)(\frac1\kappa-\kappa)=\frac1\kappa-1-\kappa+\kappa^2<\frac1\kappa$. Impossible. $\square$

Remark. [[S41670]], Limits, says the method "works for a local basis". Proposition 3 sharpens this: it works for exactly five two-letter local bases (the top pair, the bottom pair, the three orthogonal pairs), not for the other ten.

## 4. Stabilizer phases are necessary (S42044, part 2)

Rotations about the Bloch axis of $T$ fix $T$ and act in the coordinates of §1 by $c\mapsto e^{i\varphi}c$. The one-qubit states of fidelity $F$ with $T$ are the circle $|c|=\sqrt\kappa$; the stabilizer states on it are the top pair, $c=\pm\sqrt\kappa$ (antipodal, $\varphi=\pi$).

**Proposition 4.** Let $u,u'$ be one-qubit states with $f_u=f_{u'}=F$, at angle $\varphi\in(0,\pi)\cup(\pi,2\pi)$ about the $T$ axis. Then for some $m$ the 2-dimensional span $W_m=\mathrm{span}(u^{\otimes m},u'^{\otimes m})$ has $\mathrm{cap}_{W_m}(T^{\otimes m})>2F^m$. For $\varphi=\pi/2$ (so $u$ may be a top stabilizer state and $u'$ its quarter turn about the $T$ axis, a non-stabilizer state) the ratio $\mathrm{cap}_{W_m}/(2F^m)$ is below $1$ for $m\le7$, exceeds $1$ for every $8\le m\le27$ (and again for every larger $m$ with $\cos(m\arctan\kappa)<0$), and is $1.1184$ at $m=13$, the largest value for $m\le30$. Tensor powers $W_{13}^{\otimes t}$ have $\mathrm{cap}>1.118^t\,2^tF^{13t}$. For $\varphi=\pi$ the ratio is $<1$ for every $m$.

*Proof.* $k(u,u')=\gamma=1+\kappa e^{i\varphi}$, $k(u,u)=k(u',u')=\xi$. By Lemma 1 (valid for any letters with nonzero overlap with $T$), with $g=(\gamma/\xi)^m$,
$$\frac{\mathrm{cap}_{W_m}}{2F^m}=\frac{\xi^m\,\mathbf 1^*K^{-1}\mathbf 1}{2}=\frac{1-\mathrm{Re}\,g}{1-|g|^2},$$
which exceeds $1$ iff $|g|^2>\mathrm{Re}\,g$, in particular whenever $\mathrm{Re}\,g<0$. For $\varphi\notin\{0,\pi\}$, $|\gamma|<1+\kappa=\xi$ and $\theta=\arg\gamma\in(-\frac\pi2,\frac\pi2)\setminus\{0\}$ ($\mathrm{Re}\,\gamma=1+\kappa\cos\varphi>0$, $\mathrm{Im}\,\gamma=\kappa\sin\varphi\ne0$). The points $m|\theta|$, $m=1,2,\dots$, advance by less than $\pi/2$, so one of them lies in $(\frac\pi2,\frac{3\pi}2)$; there $\mathrm{Re}\,g<0<|g|^2$. For $\varphi=\pi/2$: $|\gamma/\xi|^2=(1+\kappa^2)/(1+\kappa)^2=6\kappa/8\kappa=3/4$ and $\theta=\arctan\kappa$; the values are tabulated by `check_pairs.py`. Capture is multiplicative under tensor products of subspaces and targets. For $\varphi=\pi$, $g=((1-\kappa)/\xi)^m\in(0,1)$ and the ratio is $1/(1+g)<1$. $\square$

So no proof of SA_T can use only the fidelity $F$ of each letter and the product structure: the dictionary $\{u,u'\}^{\otimes m}$ has letters of exactly the stabilizer fidelity and violates SA. The phases of stabilizer overlaps (here: that the only fidelity-$F$ stabilizer letters are antipodal) must enter. This complements [[S41673]] item 5 (a different target) and [[S41819]] (all 2-dimensional stabilizer spans satisfy SA_T).

## 5. Numerics (heuristic, not part of any proof)

`product_search.py` anneals over sets of $R$ product stabilizer words with all six letters allowed (letter names there are in the coordinates of §1). Random starts, $T_0=0.05$, 20000 steps, 4 restarts, seed 7, at $(m,R)\in\{(8,4),(8,6),(10,4),(10,8),(12,6),(12,12),(14,8),(14,20),(16,12),(16,32)\}$; top-letter starts, $T_0=0.005$, seed 11, at $\{(7,3),(8,3),(8,4),(9,4),(10,5),(12,6),(12,10),(14,8),(14,16)\}$. Largest ratio $\mathrm{cap}/(RF^m)$ found: $0.768$ (at $(10,4)$); every set found with ratio above $0.6$ uses top letters only (covered by [[S41670]]), and the random-start runs at large $R$ ended far below (ratio $0.01$ to $0.45$), so they are weak evidence. No evidence against SA_T for general product spans; the mixed cases (three letters at a qubit, or a pair excluded by Proposition 3) stay open.

