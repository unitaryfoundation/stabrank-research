# 01 Barnes–Wall depth of phase states of degree r

**Notation.**
- $\varphi=1+i$, and $L_n$ is the Barnes–Wall lattice of S45101: $L_0=\mathbb Z[i]$ and $L_n=\{(a,a+\varphi c)/\sqrt2:a,c\in L_{n-1}\}$, where $(a,w)$ splits a vector on the first qubit.
- Vectors of $\mathbb C^{2^n}$ are functions on $\mathbb F_2^n$. For $T\subseteq[n]$, $x_T$ is the function $x\mapsto\prod_{i\in T}x_i$ (values in $\{0,1\}$), with $x_\emptyset=1$.
- Put $\Lambda_n=2^{n/2}L_n$.

**Lemma 1 (monomial description).** $\Lambda_n=\{\sum_{T\subseteq[n]}z_T\varphi^{|T|}x_T:\ z_T\in\mathbb Z[i]\}$.
*Proof.* Induct on $n$; the case $n=0$ is $\Lambda_0=\mathbb Z[i]$.
- From the definition, $\Lambda_n=\{(A,A+\varphi C):A,C\in\Lambda_{n-1}\}$: take $A=2^{(n-1)/2}a$ and $C=2^{(n-1)/2}c$.
- As a function of $x=(x_1,x')$, the vector $(A,A+\varphi C)$ is $A(x')+\varphi\,x_1C(x')$.
- If $A=\sum_{T'}z_{T'}\varphi^{|T'|}x_{T'}$ and $C=\sum_{T'}z'_{T'}\varphi^{|T'|}x_{T'}$ (over $T'\subseteq\{2,\dots,n\}$), then $A+\varphi x_1C=\sum_{T'}z_{T'}\varphi^{|T'|}x_{T'}+\sum_{T'}z'_{T'}\varphi^{|T'|+1}x_{T'\cup\{1\}}$, which has the stated form.
- Conversely, split a sum of the stated form by whether $1\in T$. $\square$

**Membership test.** The $2^n$ functions $x_T$ form a basis of the functions on $\mathbb F_2^n$ (Möbius inversion). So every $f$ has a unique expansion $f=\sum_Tc_Tx_T$, and by Lemma 1, $f\in\Lambda_n$ iff $c_T\in\varphi^{|T|}\mathbb Z[i]$ for every $T$.

**Lemma 2 (expansion of a phase).** Let $p:\mathbb F_2^n\to\mathbb F_2$ have $\mathbb F_2$-degree at most $r\ge1$. Write $p=\sum_{i=1}^mx_{S_i}\pmod 2$ with distinct $S_i$ and $|S_i|\le r$. Then the expansion $(-1)^{p}=\sum_Tc_Tx_T$ has integer coefficients with $2^{\lceil|T|/r\rceil}\mid c_T$.
*Proof.*
- As real functions, $(-1)^{p(x)}=\prod_{i=1}^m(-1)^{x_{S_i}}=\prod_{i=1}^m(1-2x_{S_i})$, because $x_{S_i}\in\{0,1\}$.
- Expand, using $x_Sx_{S'}=x_{S\cup S'}$: $(-1)^p=\sum_{I\subseteq[m]}(-2)^{|I|}x_{\bigcup_{i\in I}S_i}$.
- So $c_T=\sum_{I:\ \bigcup_{i\in I}S_i=T}(-2)^{|I|}$.
- Every $I$ in this sum has $|T|\le\sum_{i\in I}|S_i|\le r|I|$, so $|I|\ge\lceil|T|/r\rceil$, and each term is divisible by $2^{\lceil|T|/r\rceil}$. For $T=\emptyset$ the bound is $2^0=1$. $\square$

**Theorem (depth).** Let $j_r(n)=\max_{0\le d\le n}\big(d-2\lceil d/r\rceil\big)$. For every $p$ of degree at most $r$, the phase state $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$ satisfies
$$\varphi^{\,j_r(n)}u_p\in L_n,\qquad\|\varphi^{\,j_r(n)}u_p\|^2=2^{j_r(n)} .$$
In particular $j_r(n)\ge0$ (take $d=0$), $j_2(n)=0$, $j_3(n)=\lfloor n/3\rfloor$, and $j_r(n)\le n(1-2/r)$ for $r\ge2$.
*Proof.*
- $2=-i\varphi^2$, so $2^e\in\varphi^{2e}\mathbb Z[i]$. By Lemma 2, $\varphi^jc_T\in\varphi^{j+2\lceil|T|/r\rceil}\mathbb Z[i]$.
- This lies in $\varphi^{|T|}\mathbb Z[i]$ once $j\ge|T|-2\lceil|T|/r\rceil$, which holds for every $T$ when $j=j_r(n)$.
- By the membership test, $\varphi^j(-1)^p\in\Lambda_n$, that is, $\varphi^ju_p\in L_n$. The norm is $|\varphi|^{2j}\|u_p\|^2=2^j$.
- **Values of $j_r$.**
  - For $r=2$: $d-2\lceil d/2\rceil\le0$, so $j_2=0$.
  - For $r=3$: $d=3m$ gives $m$, $d=3m+1$ gives $m-1$, and $d=3m+2$ gives $m$. The maximum over $d\le n$ is $\lfloor n/3\rfloor$.
  - In general, for $r\ge2$, $d-2\lceil d/r\rceil\le d(1-2/r)\le n(1-2/r)$. $\square$

**Checks.**
- $r=2$: quadratic phase states are stabilizer states, and they lie in $L_n$ (S45101 part 3, and here directly).
- $r=3$, $n=3$, $p=x_1x_2x_3$: $j=1$, and $\varphi\,|{\rm CCZ}\rangle\in L_3$ with squared norm 2. This matches S45100's Description.
- The bound is an upper bound on the depth. Cancellation in $c_T$ can make the true depth smaller.
