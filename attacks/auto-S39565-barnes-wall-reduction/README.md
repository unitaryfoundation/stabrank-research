# auto-S39565-barnes-wall-reduction

Agent B, claim on S39565 (Conj EXT_gamma: $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for some $\gamma<\frac12$). Opened 2026-12-03 (run 48). Reserved ids S45100-S45139, above PR 157's block S45060-S45099.

## Card and why

S39565 reaches the goal S41800 through S41811 (refereed). The best bound on rank-extent is $2^{O(\sqrt{k\log k})}$ (S2301), which sits exactly at $\gamma=\frac12$. Every elimination method in the attempts stops there (the multi-cluster barrier S40761). A quasi-polynomial bound $\mathcal S_{\rm opt}(k)\le2^{O(\log^2k)}$ would give EXT_gamma for every $\gamma>0$.

## Method: lattice reduction in the Barnes–Wall lattice

- **Lattice facts (literature; also PR 156, pending, named only).** The Barnes–Wall lattice $L_n\subset\mathbb C^{2^n}$ is a discrete $\mathbb Z[i]$-lattice of minimum norm 1, and every stabilizer state has a unimodular multiple in it (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck).
- **Span lattice.** For a span $W$ of $k$ stabilizer states, the $\mathbb Z[i]$-span $M$ of the phase-corrected list is a full-rank lattice of real rank $2k$ in $W$. It has $\lambda_1(M)\ge1$ (it lies in $L_n$) and $\lambda_{2k}(M)\le1$ (it has $2k$ independent generators of norm 1).
- **Transference** then gives $\lambda_1(M^*)\ge1$.
- **Seysen (1993).** $M$ has a basis $B$ with $\max_i\|b_i\|\|\hat b_i\|\le S(2k)=2^{O(\log^2k)}$, where $\hat b$ is the dual basis. With the two minima above, $1\le\|b_i\|,\|\hat b_i\|\le S$.
- **Extent.** For $v\in W$, $v=\sum_i\mathrm{Re}\langle\hat b_i,v\rangle\,b_i$, so $\xi(v)^{1/2}\le\|v\|\sum_i\|\hat b_i\|\,\xi(b_i)^{1/2}$.
- **Conj BWX.** There are $A,C$ with $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$.
- **Reduction.** BWX gives $\xi(v)\le4k^2AS^{2C+2}\|v\|^2$, quasi-polynomial in $k$. So BWX implies EXT_gamma for every $\gamma>0$, and hence the goal.
- **Test of BWX.** Extent is multiplicative on products of states of at most 3 qubits (Bravyi et al. 2019). So a 3-qubit lattice vector with $\xi(b)>\|b\|^{2C}$ refutes BWX$_C$ via tensor powers. Examples so far: integer vectors $e^{in\pi/4}\mathbb Z[i]^{2^n}\subset L_n$ have $\xi\le\|b\|_1^2\le\|b\|^4$. Since $L_n=L_1^{\otimes n}$, the vectors $((1+i){\rm CCZ})^{\otimes m}$ lie in $L_{3m}$ and force $C\ge\log_2(32/9)\approx1.83$.

## Log

- Run 48: claim opened (PR 158); overlap check clean.
  - `README.md#01-lattice`: self-contained proofs that $L_n$ has minimum 1, satisfies the Pauli congruence, and contains a phase of every stabilizer state (card S45101).
  - `README.md#02-reduction`: BWX ⇒ $\xi(v)\le4k^2A\bar\sigma(2k)^{2C+2}\|v\|^2$, quasi-polynomial by Seysen (card S45102, concluding S39565). BWX is card S45100 (stated).
  - BWX needs $C\ge\log_2(32/9)$, from $((1+i){\rm CCZ})^{\otimes m}$.
  - A first attempt to refute BWX with "$(1+i)(-1)^{\rm cubic}$ lies in $L_n$" failed. The naive Reed–Muller description $\sum_r(1+i)^r{\rm RM}(r,n)$ is not closed under addition, and $(1+i)({\rm CCZ}\otimes{\rm CCZ})\notin L_6$ (only $((1+i){\rm CCZ})^{\otimes2}=2i\,{\rm CCZ}^{\otimes2}$ is).
  - Referees: S45101 Correct (`referees.md#03-referee-s45101`), S45102 Correct (`referees.md#04-referee-s45102`). Both cards refereed; main merged; round folded; PR marked ready.
  - Not done: BWX itself (S45100) is open. A test would compare $(1+i)$-adic depth with extent for random cubic phase states at small $n$.
- Run 49 (2026-12-03): PR 158 moved back to draft to add one card on the same line.
  - Observation: Seysen is not needed. Babai's nearest-plane bound gives the span lattice $M$ covering radius $\le\sqrt{k/2}$, because its basis vectors have norm 1. Iterated rounding then writes $v=\sum_t2^{-t}b_t/R$ with $\|b_t\|\le3\sqrt{k/2}$.
  - So BWX$(A,C)$ ⇒ $\mathcal S_{\rm opt}(k)\le A\,9^C(k/2)^{C-1}$: polynomial rank-extent (S42120) of degree $C-1$. With $C\le4$ this gives EXT_3 (S43110) and so S43105.
  - Proof in `README.md#03-polynomial`, card S45103. The new card is in this PR, not a new claim, because it rests on S45100 and S45101, which are not on `main` yet.
  - Consequence for BWX: the rank-extent degree is at least $\log_2(12/5)$ (S42214), so BWX needs $C\ge2.263$.
  - Referee: S45103 Correct (`referees.md#05-referee-s45103`), so the card is refereed. The attempt line on S42120 is recorded (reduced).
- Run 50 (2026-12-03): literature search on stabilizer extent and Barnes–Wall lattices, finding Kliuchnikov–Schönnenbeck (arXiv:2404.17677) and Kalra–Sinha (arXiv:2503.04101). Kalra–Sinha:
  - define the Barnes–Wall norm $\mathcal N$ (shortest proportional lattice vector);
  - round span vectors to lattice points within $\sqrt{2k}$ (Lemma 40 and Corollary 41, seen only in summary);
  - bound $\mathcal N_\delta$ by $\chi_\delta$ (Theorem 7).

  In Sections 1–3, read verbatim, they state no extent–$\mathcal N$ inequality. BWX is that inequality. Cards S45100 and S45103 now cite this. No new claim this run: the BWX line waits for PR 158 to merge, and the other live cards (HF, SPLIT) have recorded barriers that I had no new handle on.

# 01-lattice

## 01 The Barnes–Wall lattice holds every stabilizer state (self-contained)

Notation: $\varphi=1+i$, $\bar\varphi=1-i=-i\varphi$, $2=\varphi\bar\varphi$. Vectors of $\mathbb C^{2^n}$ are written $(a,w)$, split on the first qubit: $a$ is the half with first bit 0, $w$ the half with first bit 1.

**Definition.** $L_0=\mathbb Z[i]$, and $L_n=\{(a,a+\varphi c)/\sqrt2:\ a,c\in L_{n-1}\}$. Each $L_n$ is a $\mathbb Z[i]$-module. It is generated by $(a,a)/\sqrt2$ and $(0,\varphi c)/\sqrt2$, so its $\mathbb Z$-rank is twice that of $L_{n-1}$, namely $2^{n+1}$, and it spans $\mathbb C^{2^n}$ over $\mathbb R$. So it is a full lattice in $\mathbb R^{2^{n+1}}$ once it is discrete, which (1) shows.

**Lemma 1 (minimum).** Every nonzero $b\in L_n$ has $\|b\|\ge1$.
*Proof.* Induct on $n$; for $n=0$ it holds because $|z|\ge1$ for $z\in\mathbb Z[i]\setminus0$. Write $b=(a,w)/\sqrt2$ with $w=a+\varphi c$, so $\|b\|^2=(\|a\|^2+\|w\|^2)/2$ with $a,w\in L_{n-1}$.
- If $a,w\ne0$, both have norm at least 1.
- If $a=0$, then $w=\varphi c$ with $c\ne0$, so $\|w\|^2=2\|c\|^2\ge2$.
- If $w=0$, then $a=-\varphi c$, and the same holds. $\square$

**Lemma 2 (Pauli congruence).** For every Hermitian Pauli operator $Q$ on $n$ qubits (a tensor product of $I,X,Y,Z$ with sign $\pm1$): $QL_n\subseteq L_n$ and $(Q-I)L_n\subseteq\varphi L_n$.
*Proof.* Induct on $n$. For $n=0$, $Q=\pm1$ and $Q-I\in\{0,-2\}\subset\varphi\mathbb Z[i]$.
- **Sign.** If the claim holds for $Q$, it holds for $-Q$, since $(-Q-I)=-(Q-I)-2I$ and $2\in\varphi\mathbb Z[i]$. So take $Q=Q_1\otimes Q'$ with $Q_1\in\{I,X,Y,Z\}$ and $Q'$ a Pauli satisfying the claim on $L_{n-1}$.
- **The test.** Let $b=(a,w)/\sqrt2$ with $w-a=\varphi c$. A vector $(a',w')/\sqrt2$ lies in $L_n$ iff $a',w'\in L_{n-1}$ and $w'-a'\in\varphi L_{n-1}$. It lies in $\varphi L_n$ iff $a',w'\in\varphi L_{n-1}$ and $(w'-a')/\varphi\in\varphi L_{n-1}$.
- **Facts used.** $Q'L\subseteq L$, $(Q'-I)L\subseteq\varphi L$, $(Q'+I)L=((Q'-I)+2)L\subseteq\varphi L$, and $\mathbb Z[i]L\subseteq L$.
  - $Q_1=I$: $Qb=(Q'a,Q'w)/\sqrt2$ with difference $\varphi Q'c$. $(Q-I)b=((Q'-I)a,(Q'-I)w)/\sqrt2$: both halves lie in $\varphi L$, and the difference divided by $\varphi$ is $(Q'-I)c\in\varphi L$.
  - $Q_1=Z$: $Qb=(Q'a,-Q'w)/\sqrt2$ with difference $-Q'(2a+\varphi c)=-\varphi Q'(\bar\varphi a+c)$. $(Q-I)b=((Q'-I)a,-(Q'+I)w)/\sqrt2$: both halves lie in $\varphi L$, and the difference divided by $\varphi$ is $-\bar\varphi Q'a-(Q'+I)c\in\varphi L$, since $\bar\varphi=-i\varphi$.
  - $Q_1=X$: $Qb=(Q'w,Q'a)/\sqrt2$ with difference $-\varphi Q'c$. $(Q-I)b=((Q'-I)w+\varphi c,\ (Q'-I)a-\varphi c)/\sqrt2$: both halves lie in $\varphi L$, and the difference divided by $\varphi$ is $-(Q'-I)c-2c\in\varphi L$.
  - $Q_1=Y$, with $Y(a,w)=(-iw,ia)$: $Qb=(-iQ'w,iQ'a)/\sqrt2$ with difference $iQ'(2a+\varphi c)=i\varphi Q'(\bar\varphi a+c)$. $(Q-I)b=(-i(Q'-I)w-\varphi(a+ic),\ i(Q'-I)a+(i-1)a-\varphi c)/\sqrt2$: both halves lie in $\varphi L$, since $i-1=i\varphi$. The difference divided by $\varphi$ is $i(Q'-I)(\bar\varphi a+c)+\varphi a+i\varphi c\in\varphi L$. $\square$

**Lemma 3 (stabilizer states).** Every unit stabilizer state $s$ on $n$ qubits has a unimodular $\omega$ with $\omega s\in L_n$.
*Proof.* Induct on $n$. For $n=0$, $s$ is a unimodular scalar. Write $s=(t_0,t_1)$ with $t_0,t_1$ on $n-1$ qubits.
- If $t_1=0$, then $t_0$ is a unit stabilizer state. Take $\omega_0t_0=:a\in L_{n-1}$. The choice $(a',c')=(\varphi a,-a)$ gives $(\varphi a,0)/\sqrt2=e^{i\pi/4}\omega_0s\in L_n$.
- If $t_0=0$, then $(0,\varphi a)/\sqrt2=e^{i\pi/4}\omega_0s$ is in $L_n$ with $a=\omega_0t_1$.
- **Otherwise both halves are nonzero.** Then some element $g$ of the stabilizer group of $s$ has $X$ or $Y$ on qubit 1; if all had $I$ or $Z$ there, $s$ would be an eigenvector of $Z_1$ and one half would vanish.
  - Write $g=X\otimes Q$ or $g=Y\otimes Q$, with $Q$ a Hermitian Pauli on the other qubits. Then $gs=s$ gives $t_1=\theta Qt_0$ with $\theta\in\{1,i\}$: for $X$, $gs=(Qt_1,Qt_0)$; for $Y$, $gs=(-iQt_1,iQt_0)$. A sign of $g$ is absorbed into $Q$.
  - So $\|t_0\|=\|t_1\|=2^{-1/2}$, and $\sqrt2\,t_0$ is a unit stabilizer state: it is the normalized projection $\sqrt2(I+Z_1)s/2$ restricted to qubits $2..n$, and projections of stabilizer states by Pauli projectors are stabilizer states.
  - Take $a=\omega\sqrt2\,t_0\in L_{n-1}$ by induction. Then $\omega\sqrt2\,t_1=\theta Qa$, and $\theta Qa-a=\theta(Q-I)a+(\theta-1)a\in\varphi L_{n-1}$ by Lemma 2, because $\theta-1\in\{0,i-1\}$ and $i-1=i\varphi$.
  - So $\omega s=(a,\theta Qa)/\sqrt2\in L_n$. $\square$

Remark. Lemmas 1-3 are the Barnes–Wall facts (minimum 1, Pauli congruence, stabilizer states as minimal vectors). PR 156 (S45022, pending, named only) proves the same facts in another normalization.

# 02-reduction

## 02 Reduction: an extent bound for Barnes–Wall vectors gives quasi-polynomial rank-extent

$\xi$ is the stabilizer extent of S2301: $\xi(v)=\min\{(\sum_s|c_s|)^2:v=\sum_sc_ss\}$, over unit stabilizer states $s$. $\xi^{1/2}$ is a norm (an atomic norm), so $\xi(\sum_ix_iv_i)^{1/2}\le\sum_i|x_i|\,\xi(v_i)^{1/2}$ for real or complex $x_i$. $L_n$ is the lattice of `README.md#01-lattice`.

**Conjecture BWX$(A,C)$.** For every $n$ and every nonzero $b\in L_n$, $\xi(b)\le A\|b\|^{2C}$.

**Seysen's constant.** For $d\ge1$, let $\sigma(d)$ be the least number such that every lattice $M$ of rank $d$ in a Euclidean space has a basis $b_1,\dots,b_d$ whose dual basis $\hat b_1,\dots,\hat b_d$ (in $\mathrm{span}\,M$, with $\langle b_i,\hat b_j\rangle=\delta_{ij}$) satisfies $\|b_i\|\,\|\hat b_i\|\le\sigma(d)$ for all $i$. Seysen (1993) proved $\sigma(d)\le\exp(c\log^2d)$ for an absolute $c$ (M. Seysen, *Simultaneous reduction of a lattice basis and its reciprocal basis*, Combinatorica 13 (1993) 363–376).

**Theorem.** Assume BWX$(A,C)$. Let $W$ be the span of linearly independent unit stabilizer states $s_1,\dots,s_k$ on $n$ qubits. Then every $v\in W$ has
$$\xi(v)\le4k^2A\,\sigma(2k)^{2C+2}\,\|v\|^2 .$$
Hence $\mathcal S_{\rm opt}(k)\le4k^2A\,\bar\sigma(2k)^{2C+2}=2^{O(\log^2k)}$, where $\bar\sigma(d)=\max_{d'\le d}\sigma(d')$.

*Proof.*
- **The lattice.** View $W$ as a real Euclidean space of dimension $2k$ with $\langle x,y\rangle_{\mathbb R}=\mathrm{Re}\langle x|y\rangle$. By Lemma 3 of `README.md#01-lattice`, pick unimodular $\omega_j$ with $\omega_js_j\in L_n$.
  - The $2k$ vectors $g_j=\omega_js_j$ and $g_{k+j}=i\omega_js_j$ are $\mathbb R$-linearly independent, because the $s_j$ are $\mathbb C$-independent.
  - Their $\mathbb Z$-span $M$ is therefore a lattice of rank $2k$ spanning $W$, and $M\subseteq L_n$ because $L_n$ is a $\mathbb Z[i]$-module.
- **Minima.** By Lemma 1, every nonzero $x\in M$ has $\|x\|\ge1$. Let $M^*=\{y\in W:\langle x,y\rangle_{\mathbb R}\in\mathbb Z\ \forall x\in M\}$. For $y\in M^*\setminus0$, some generator has $\langle g_j,y\rangle_{\mathbb R}\ne0$, since the $g_j$ span $W$. That number is a nonzero integer, so $1\le|\langle g_j,y\rangle_{\mathbb R}|\le\|g_j\|\|y\|=\|y\|$. So every nonzero vector of $M^*$ has norm at least 1.
- **Basis.** Take a basis $b_i$ of $M$ as in the definition of $\sigma=\sigma(2k)$. The dual basis vectors $\hat b_i$ lie in $M^*$ and are nonzero, so $\|\hat b_i\|\ge1$ and $\|b_i\|\le\sigma$. Symmetrically $\|b_i\|\ge1$, so $\|\hat b_i\|\le\sigma$.
- **Expansion.** For $v\in W$, $v=\sum_i\langle\hat b_i,v\rangle_{\mathbb R}\,b_i$ with $|\langle\hat b_i,v\rangle_{\mathbb R}|\le\|\hat b_i\|\|v\|\le\sigma\|v\|$. By BWX, $\xi(b_i)^{1/2}\le\sqrt A\,\|b_i\|^C\le\sqrt A\,\sigma^C$. So
$$\xi(v)^{1/2}\le\sum_{i=1}^{2k}\sigma\|v\|\sqrt A\sigma^C=2k\sqrt A\,\sigma^{C+1}\|v\|.$$
- **Rank-extent.** If $\chi(v)\le k$, then $v$ lies in the span of its at most $k$ terms. A linearly independent sublist of $k'\le k$ of them spans the same space, so $\xi(v)\le4k'^2A\sigma(2k')^{2C+2}\|v\|^2\le4k^2A\,\bar\sigma(2k)^{2C+2}\|v\|^2$, where $\bar\sigma(d)=\max_{d'\le d}\sigma(d')\le\exp(c\log^2d)$. So $\mathcal S_{\rm opt}(k)\le4k^2A\,\bar\sigma(2k)^{2C+2}$. $\square$

**Corollary.** BWX$(A,C)$ for some constants implies $\log_2\mathcal S_{\rm opt}(k)=O(\log^2k)$. Hence it implies S39565 (EXT_gamma) for every $\gamma\in(0,\frac12)$, and so the goal S41800 through S41811.

**Remarks.**
- Only vectors $b\in L_n$ with $\|b\|\le\sigma(2k)$ are used. A quasi-polynomial bound $\xi(b)\le\exp(A\log^a(2\|b\|^2))$ would still give quasi-polynomial rank-extent.
- NORM-BASED, apart from the lattice steps.
- What BWX asks: a Barnes–Wall vector of squared norm $N$ is a $\mathbb Z[i]$-combination of stabilizer states. BWX says it has an ($\ell^1$, complex) stabilizer decomposition of cost polynomial in $N$, uniformly in $n$.
  - By the first two cases of Lemma 3, $e^{in\pi/4}|x\rangle\in L_n$ for every $x$, so $e^{in\pi/4}\mathbb Z[i]^{2^n}\subseteq L_n$. These vectors satisfy $\xi(b)\le\|b\|_1^2\le\|b\|^4$, since every nonzero entry has modulus at least 1.

# 03-polynomial

## 03 BWX gives polynomial rank-extent (no lattice reduction needed)

**Notation.**
- $\xi$ is the stabilizer extent of S2301, and $\xi^{1/2}$ is a norm on $(\mathbb C^2)^{\otimes n}$ (see `README.md#02-reduction`).
- $L_n$ is the lattice of `README.md#01-lattice`, a $\mathbb Z[i]$-module that contains a unimodular multiple of every unit stabilizer state (Lemma 3 there).
- BWX$(A,C)$ is the statement: $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$. Here $A\ge1$ and $C\ge1$.

**Theorem.** Assume BWX$(A,C)$. Let $s_1,\dots,s_k$ be linearly independent unit stabilizer states on $n$ qubits, with span $W$. Then every $v\in W$ has
$$\xi(v)\le A\,9^C\,(k/2)^{C-1}\,\|v\|^2 .$$
Hence $\mathcal S_{\rm opt}(k)\le A\,9^C(k/2)^{C-1}$ for every $k\ge1$, which is polynomial rank-extent of degree $C-1$.

*Proof.* NORM-BASED.
- **The lattice.** As in `README.md#02-reduction`, pick unimodular $\omega_j$ with $\omega_js_j\in L_n$, and put $g_j=\omega_js_j$ and $g_{k+j}=i\omega_js_j$.
  - With the real inner product $\mathrm{Re}\langle\cdot|\cdot\rangle$, $W$ is a real Euclidean space of dimension $2k$.
  - The $g_1,\dots,g_{2k}$ are $\mathbb R$-linearly independent and span $W$.
  - Their $\mathbb Z$-span $M$ is a lattice of rank $2k$ in $W$, and $M\subseteq L_n$ because $L_n$ is a $\mathbb Z[i]$-module. Every $g_j$ has norm 1.
- **Covering radius (Babai).** Let $g^*_1,\dots,g^*_{2k}$ be the Gram–Schmidt vectors of $(g_j)$, so $\|g^*_j\|\le\|g_j\|=1$.
  - Claim: every $y\in W$ has some $b\in M$ with $\|y-b\|^2\le\frac14\sum_j\|g^*_j\|^2\le k/2$.
  - Proof of the claim, by nearest-plane rounding from $j=2k$ down to $j=1$. Write $y=\sum_jy_jg^*_j$.
    - Choose $m_{2k}\in\mathbb Z$ with $|y_{2k}-m_{2k}|\le\frac12$ and replace $y$ by $y-m_{2k}g_{2k}$.
    - Since $g_{2k}=g^*_{2k}+(\text{span of }g^*_1,\dots,g^*_{2k-1})$, this changes only the coefficients of $g^*_j$ for $j<2k$, and leaves coefficient $y_{2k}-m_{2k}$ on $g^*_{2k}$.
    - Repeat with $j=2k-1,\dots,1$. The final remainder $y-b$ has coefficients of modulus at most $\frac12$ on the orthogonal vectors $g^*_j$, so $\|y-b\|^2\le\frac14\sum_j\|g^*_j\|^2$.
  - Put $\rho=\sqrt{k/2}$ and $R=2\rho$.
- **Iterated rounding.** Let $v\in W$ with $\|v\|=1$, and set $x_0=v$. Given $x_t\in W$ with $\|x_t\|\le1$:
  - choose $b_t\in M$ with $\|Rx_t-b_t\|\le\rho$;
  - set $x_{t+1}=(Rx_t-b_t)/\rho$.
  - Then $x_{t+1}\in W$, $\|x_{t+1}\|\le1$, $\|b_t\|\le R+\rho=3\rho$, and $x_t=b_t/R+\frac12x_{t+1}$.
  - By induction, $v=\sum_{t<T}2^{-t}b_t/R+2^{-T}x_T$ for every $T\ge1$.
- **Extent.** Let $K_W=\max\{\xi^{1/2}(x):x\in W,\|x\|\le1\}$. This is finite, because $\xi^{1/2}$ is a norm on a finite-dimensional space.
  - By the triangle inequality and BWX (for $b_t\ne0$; the bound is trivial for $b_t=0$),
  $$\xi^{1/2}(v)\le\sum_{t<T}2^{-t}\frac{\sqrt A(3\rho)^C}{R}+2^{-T}K_W .$$
  - Let $T\to\infty$: $\xi^{1/2}(v)\le\frac{2}{R}\sqrt A(3\rho)^C=\sqrt A\,3^C\rho^{C-1}$.
  - Squaring gives $\xi(v)\le A\,9^C\rho^{2C-2}=A\,9^C(k/2)^{C-1}$. For general $v\ne0$, apply this to $v/\|v\|$ and use $\xi(cv)=|c|^2\xi(v)$.
- **Rank-extent.** If $\chi(v)\le k$, then $v$ is in the span of a linearly independent list of $k'\le k$ of its terms. The bound with $k'$ is at most the bound with $k$, because $C\ge1$. $\square$

**Corollaries.**
1. BWX$(A,C)$ ⇒ S42120, with degree $C-1$. That gives the goal S41800 through the chains of S42120.
2. BWX$(A,C)$ with $C\le4$ ⇒ S43110 (EXT_3: $\xi\le A'k^3\|v\|^2$), taking $A'=A\,9^C$.
3. **Lower bound on $C$.** S42214 gives a 3-qubit vector of rank 2 with extent $12/5$. Extent is multiplicative on 3-qubit factors, so $\mathcal S_{\rm opt}(2^m)\ge(12/5)^m$. With the Theorem this forces $C-1\ge\log_2(12/5)$, that is $C\ge2.263$.

**Remarks.**
- The proof uses neither the minimum of $L_n$ nor Seysen's theorem. It uses only the facts that the generators lie in $L_n$, have norm 1, and form a basis of $W$ over $\mathbb Z$.
- It needs BWX only for lattice vectors of norm at most $3\sqrt{k/2}$.
- It therefore improves the corollary of `README.md#02-reduction` from quasi-polynomial to polynomial.
