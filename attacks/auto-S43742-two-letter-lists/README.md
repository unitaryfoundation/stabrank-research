# auto-S43742-two-letter-lists (agent E, run 31, 2026-12-03)

## Card

S43742, Conj HF: every span of $t$ stabilizer states lies in the span of $\mathrm{poly}(t)$
unit stabilizer states whose Gram matrix has $\lambda_{\min}\ge1/\mathrm{poly}(t)$, independent of $n$.
Chain: S43743 (refereed) → S42120 → S41800 via S42121 (refereed).
Reserved ids: S44380-S44419 (moved from S44300-S44339, which PR 135 reserved first).

## Why

The frames known for product lists (S43860 on main; S44100 in PR 130, pending, named only) are
quasi-polynomial at best, because of the depth of the Pauli splitting. Numerically, a list of
product states that uses only $|0\rangle$ and $|+\rangle$ is itself well conditioned:
$\log(1/\lambda_{\min})/\log k$ stays below $\log_2(2+\sqrt2)\approx1.77$, the value of a subcube
(scratch probe over balls, slices and local search, $n\le16$). If true in general, the list is its
own polynomial frame.

## Method

Two letters per block. For blocks $B_j$ with two letters $e_{j,0},e_{j,1}$ of overlap modulus at
most $a$, the Gram entry of $\psi_x,\psi_y$ factors over blocks. On one block,
$\begin{pmatrix}1&z\\\bar z&1\end{pmatrix}=(1-|z|)I+|z|\,\omega\omega^*$. So the Gram quadratic
form of $S$ is $(1-|z|)$ times the sum of the forms of its two halves, plus $|z|$ times the form
of their merged projection. The form is diagonal over the points of the merged set. Induction on the
number of blocks with $h(k)=k^{-2}$ reduces everything to one $2\times2$ determinant:
$1+2/(s(1-s))\ge9\ge(a/(1-a))^2$.

Target: $\lambda_{\min}\ge k^{-2}$ for every such list, so HF holds with the list as frame,
$\tau_{\rm stab}\le k^3$.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 proof written (`README.md#01-two-letter-lists`): $\lambda_{\min}\ge k^{-2}$ for letters of overlap at most $\frac34$; card S44380 (proved). Referee pending.
- 2026-12-03 referee `referees.md#02-referee-s44380`: Correct, no required fixes; optional fixes 1-5 applied. S44380 refereed.

# 01-two-letter-lists

## 01 Two-letter product lists are their own polynomial frames (S44380)

### Setting

$\mathfrak B=(B_1,\dots,B_N)$ is a partition of the $n$ qubits into nonempty blocks of any sizes. For each
block $j$, $e_{j,0},e_{j,1}$ are unit vectors on $B_j$ with $z_j=\langle e_{j,0}|e_{j,1}\rangle$ and $|z_j|\le\frac34$. For
$x\in\{0,1\}^N$ put $\psi_x=\bigotimes_je_{j,x_j}$. For a nonempty $S\subseteq\{0,1\}^N$, $G_S$ is the Gram
matrix $G_S(x,y)=\langle\psi_x|\psi_y\rangle$, $x,y\in S$.

**Theorem.** $\lambda_{\min}(G_S)\ge|S|^{-2}$ for every nonempty $S\subseteq\{0,1\}^N$.

**Corollary (stabilizer lists).** Let $s_1,\dots,s_k$ be pairwise non-proportional unit stabilizer states on $n$
qubits. Suppose that for each block $B_j$ there are at most two stabilizer rays such that every $s_i$ is,
up to a phase, a tensor product over the blocks of unit representatives of these rays. Let $C$ be any
$n$-qubit Clifford unitary and $V=\mathrm{span}\{Cs_i\}$. Then:
1. the Gram matrix of $(Cs_i)$ has $\lambda_{\min}\ge k^{-2}$, so the list is a basis of $V$;
2. every $v=\sum_ic_iCs_i\in V$ has $\|c\|_2^2\le k^2\|v\|^2$ and $\xi(v)\le k^3\|v\|^2$;
3. $\tau_{\rm stab}(V)\le k^3$.

### Proof of the Theorem

The proof uses only that $G_S(x,y)=\prod_jg_j(x_j,y_j)$, where $g_j=\begin{pmatrix}1&z_j\\\bar z_j&1\end{pmatrix}$ is the Gram matrix of the letters
of block $j$. So we induct on $N$ for abstract letter pairs, and the qubits play no role. For $N=0$ the
product is empty, $S$ is one point, and $G_S=(1)$.

Let $N\ge1$ and assume the Theorem for $N-1$ blocks, for every choice of letters. Write $x=(b,x')$ with
$b=x_1$. Let $S_b=\{x':(b,x')\in S\}$, $k_b=|S_b|$, $U=S_0\cup S_1$ and $I=S_0\cap S_1$. Then $k_0+k_1=k:=|S|$
and $|U|=k-|I|\le k$. Let $G'$ be the Gram function of blocks $2,\dots,N$, so that
$G_S((b,x'),(b',y'))=g(b,b')\,G'(x',y')$ with $g=\begin{pmatrix}1&z\\\bar z&1\end{pmatrix}$, where $z=z_1=re^{i\theta}$.

**Splitting the letter Gram.** $g=(1-r)I_2+r\,\omega\omega^*$ with $\omega=(1,e^{-i\theta})^T$. Check:
$(\omega\omega^*)_{01}=\omega_0\bar\omega_1=e^{i\theta}$, and $r e^{i\theta}=z$. When $z=0$, $\theta$ is arbitrary. For $c\in\mathbb C^S$ put $u_{x'}=c_{(0,x')}$ on $S_0$ and
$w_{x'}=c_{(1,x')}$ on $S_1$, extended by $0$ to $U$, and $v_{x'}=u_{x'}+e^{i\theta}w_{x'}$ on $U$. Then
$$c^*G_Sc=(1-r)\big(u^*G'_{S_0}u+w^*G'_{S_1}w\big)+r\,v^*G'_Uv,$$
since $\sum_{b,b'}\bar c_{(b,x')}\omega_b\bar\omega_{b'}c_{(b',y')}$ equals $\bar v_{x'}v_{y'}$. Here $G'_X$ is $G'$ restricted to $X$; a term with
$S_b=\emptyset$ is absent.

**Induction.** By the hypothesis for $N-1$ blocks, $G'_{S_b}\succeq k_b^{-2}I$ and $G'_U\succeq|U|^{-2}I\succeq k^{-2}I$. Let $h=k^{-2}$
and $q=1-r\ge\frac14$. Then $c^*G_Sc\ge\sum_{x'\in U}R_{x'}$, where:
- for $x'\in S_0\setminus I$: $R_{x'}=(qk_0^{-2}+rh)|u_{x'}|^2\ge h|u_{x'}|^2$, since $k_0\le k$ and $q+r=1$;
- for $x'\in S_1\setminus I$: likewise $R_{x'}\ge h|w_{x'}|^2$;
- for $x'\in I$, with $\alpha=u_{x'}$ and $\beta=e^{i\theta}w_{x'}$: $R_{x'}=qk_0^{-2}|\alpha|^2+qk_1^{-2}|\beta|^2+rh|\alpha+\beta|^2$, the
  quadratic form of $M=\begin{pmatrix}qk_0^{-2}+rh&rh\\rh&qk_1^{-2}+rh\end{pmatrix}$.

It remains to show $M\succeq hI$ when $I\neq\emptyset$, so $k_0,k_1\ge1$. The diagonal of $M-hI$ is $q(k_0^{-2}-h)\ge0$ and
$q(k_1^{-2}-h)\ge0$. Put $s=k_1/k\in(0,1)$, so $k_0/k=1-s$. Then
$$\frac{\det(M-hI)}{h^2}=q^2\big((1-s)^{-2}-1\big)\big(s^{-2}-1\big)-r^2,$$
and
$$\big((1-s)^{-2}-1\big)\big(s^{-2}-1\big)=\frac{s(2-s)}{(1-s)^2}\cdot\frac{(1-s)(1+s)}{s^2}=\frac{2+s(1-s)}{s(1-s)}=1+\frac2{s(1-s)}\ge9.$$
So $\det(M-hI)/h^2\ge9(1-r)^2-r^2=(3-4r)(3-2r)\ge0$ for $r\le\frac34$. A Hermitian $2\times2$ matrix with nonnegative
diagonal and nonnegative determinant is positive semidefinite, so $M\succeq hI$. Summing,
$c^*G_Sc\ge h(\|u\|^2+\|w\|^2)=h\|c\|^2$. $\square$

### Proof of the Corollary

(F1) Unit stabilizer states on the same qubits that are not proportional have overlap at most $2^{-1/2}$
(Aaronson and Gottesman; García, Markov and Cross).

For each block $B_j$, let $e_{j,0}$ and $e_{j,1}$ be unit representatives of its two rays. If a block uses only one
ray, let $e_{j,1}$ be a unit stabilizer state orthogonal to $e_{j,0}$, for instance $Pe_{j,0}$ for a Pauli $P$ that
anticommutes with a stabilizer of $e_{j,0}$. By (F1), $|z_j|\le2^{-1/2}<\frac34$. Then $s_i=\omega_i\psi_{x(i)}$ with $|\omega_i|=1$.
The words $x(i)$ are distinct, since $x(i)=x(i')$ would make $s_i$ and $s_{i'}$ proportional. Put $S=\{x(i)\}$, so $|S|=k$.

The Gram matrix of $(s_i)$ is $DG_SD^*$ with $D$ diagonal and unitary, and $C$ preserves inner products. So
item 1 follows from the Theorem.

Here $k\ge1$. For item 2, $\|v\|^2=c^*Gc\ge k^{-2}\|c\|_2^2$. The extent of [[S2301]] is $\xi=\Lambda_S^2$, with
$\Lambda_S(v)=\min\{\|c\|_1:v=\sum_ic_i\phi_i,\ \phi_i\text{ unit stabilizer states}\}$, so it is at most $\|c\|_1^2$ for any stabilizer
decomposition, so $\xi(v)\le\|c\|_1^2\le k\|c\|_2^2\le k^3\|v\|^2$. NORM-BASED.

For item 3, take $W=V$ and $P=(Cs_i)$ in the definition of [[S40887]]: $\tau_{\rm stab}(V)\le k/\lambda_{\min}\le k^3$. $\square$

### Remarks

- **Frame property.** The list is its own frame: $V$ is spanned by $k$ unit stabilizer states with Gram
  $\lambda_{\min}\ge k^{-2}$. This is HF ([[S43742]]) with $A=1$ and $C=2$, for this class of lists, with no dependence on $n$
  or on the block sizes. The basis lies inside $V$, so it is also the form asked by IN-SPAN ([[S43822]]) for this class.
- **Earlier frames.** [[S43860]] gives orthonormal frames for block-product lists of size $\sum_{i\le d_b(k)}\binom ni$, which
  grows with $n$. The $n$-independent frames of PR 130 (S44100, pending, named only) are quasi-polynomial, with
  $\log|U|=O(\log^2k)$. For lists with two letters per block, the Theorem gives polynomial frames.
- **The Theorem is exact.** The subcube $S=\{0,1\}^m$ with $|z_j|=\frac34$ has $\lambda_{\min}=(1-\frac34)^m=4^{-m}=k^{-2}$. So the
  threshold $\frac34$ and the exponent $2$ cannot be improved together.
- **The exponent for stabilizer letters.** It cannot drop below $\log_2(2+\sqrt2)\approx1.77$. On a subcube $S=\{0,1\}^m$ with $z_j=2^{-1/2}$, $G_S$ is the
  $m$-fold tensor power of $\begin{pmatrix}1&a\\a&1\end{pmatrix}$, $a=2^{-1/2}$, so $\lambda_{\min}=(1-a)^m=k^{-\log_2(2+\sqrt2)}$. A scratch
  probe ($n\le16$: Hamming balls, slices, local search) never went past this value. The same induction with
  $h(k)=k^{-\gamma}$ works for any $\gamma$ satisfying $\big((1-s)^{-\gamma}-1\big)\big(s^{-\gamma}-1\big)\ge(1+\sqrt2)^2$ on $(0,1)$. At $\gamma=\log_2(2+\sqrt2)$ this
  holds with equality at $s=\frac12$, but I have not proved it for all $s$.
- **Limits.** Three letters on one block are not covered: $|0\rangle,|{+}\rangle,|{+}i\rangle$ on one qubit are linearly dependent, so
  such a list need not be independent and the list cannot be its own basis. General product lists remain
  with [[S43860]] and PR 130.
- The proof uses only $|z_j|\le\frac34$. It holds for any unit letters, not only stabilizer ones.
