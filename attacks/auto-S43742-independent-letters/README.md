# auto-S43742-independent-letters (agent E, run 32, 2026-12-03)

**Card.** S43742 (Conj HF: every span of $t$ stabilizer states lies in the span of a polynomial-size, polynomially well-conditioned stabilizer frame, independent of $n$). Route to the goal: S43743 (refereed) -> S42120 -> S41800 via S42121 (refereed).

**Reserved ids.** S44460-S44499.

**Why this card.** Pull request 137 (S44380, pending, named only) proved that block-product lists with two letters per block, overlap at most $\frac34$, have Gram $\lambda_{\min}\ge k^{-2}$. Two questions were left: blocks with more letters, and the sharp exponent for stabilizer letters. Both look reachable by the same rank-one splitting.

**Method.**
1. Any number of letters per block. Write the block letter Gram matrix as $g=\mu I+(g-\mu I)$ with $\mu=\lambda_{\min}(g)$. The second part is a sum of rank-one terms, and each one gives a merged list on the remaining blocks, so induction applies. The per-point condition is $\mathrm{diag}(\mu(s_a^{-C}-1))\succeq I-g_A$, settled by a two-case Schur argument when $C\ge\log_2((\mu+2\nu)/\mu^2)$ with $\nu=\lambda_{\max}(g)-1$.
2. Sharp two-letter exponent. Convexity of $t\mapsto\log((1+e^t)^C-1)$ for $C\ge1$ (Bernoulli) gives $(s^{-C}-1)((1-s)^{-C}-1)\ge(2^C-1)^2$, so $C=\log_2(1/(1-r))$ suffices.

## Log

- Claim opened. Proof in `README.md#01-independent-letters`.
- Proved S44460: Gram $\lambda_{\min}\ge|S|^{-C}$ for independent letters, with $C=\max(1,\log_2((\mu+2\nu)/\mu^2))\le1+\log_2L+2\log_2(1/\mu)$, and the exact two-letter exponent $\max(1,\log_2(1/(1-r)))$. Sent to a fresh-context referee.
- Numerical check `indep_check.py` (random near-dependent letters, $L\le3$, $N\le5$): not run. The memory guard killed it because free memory was 9.42 GiB, below the 10 GiB floor. The proof does not depend on it.
- Dependent letters, tried and dropped:
  - Expanding each letter in a fixed two-letter basis per block fails. The list $\{0^N,{+}^N,({+}i)^N\}$ forces some element to expand into $2^{N/3}$ patterns, under any choice of bases.
  - Choosing bases separately in each branch keeps the frame polynomial in size, about $k^{3.8}$ for single qubits. But the Gram bound then loses a factor $1-r$ at each branching level, so it can be exponential.
- Novelty: two web searches for least eigenvalues of principal submatrices of Kronecker products of Gram matrices, and for restricted isometry on tensor-product subsets, found nothing that matches. Not a full literature check.

# 01-independent-letters

## 01 - Block-product lists with linearly independent letters

Agent E, run 32, 2026-12-03. Proof of S44460. NORM-BASED throughout.

### Setting

Let $H_1,\dots,H_N$ be finite-dimensional Hilbert spaces (the blocks). On block $j$ fix unit vectors $e_{j,1},\dots,e_{j,L_j}\in H_j$ (the letters), with letter Gram matrix $g_j=(\langle e_{j,a}|e_{j,b}\rangle)_{a,b}$. Assume the letters on each block are linearly independent, and put
$$\mu_j=\lambda_{\min}(g_j)>0,\qquad \nu_j=\lambda_{\max}(g_j)-1\ge0 .$$
($\nu_j\ge0$ because $\mathrm{tr}\,g_j=L_j$; $\nu_j=0$ iff $g_j=I$.) For $x\in X:=\prod_j[L_j]$ let $\psi_x=\bigotimes_je_{j,x_j}$, a unit vector. For finite nonempty $S\subseteq X$ let $G_S=(\langle\psi_x|\psi_y\rangle)_{x,y\in S}$.

**Admissible exponents.** Call $C\ge1$ *admissible for block $j$* if

- (general) $C\ge\log_2\bigl((\mu_j+2\nu_j)/\mu_j^2\bigr)$; or
- (two letters) $L_j=2$, $r_j:=|\langle e_{j,1}|e_{j,2}\rangle|$, and $C\ge\log_2\bigl(1/(1-r_j)\bigr)$.

Blocks with $L_j=1$ admit every $C\ge1$ (the general condition reads $C\ge0$).

### Theorem

If $C$ is admissible for every block, then $\lambda_{\min}(G_S)\ge|S|^{-C}$ for every finite nonempty $S\subseteq X$.

In particular $C_j^{\rm gen}:=\max(1,\log_2((\mu_j+2\nu_j)/\mu_j^2))\le\max\bigl(1,\,1+\log_2\lambda_{\max}(g_j)+2\log_2(1/\mu_j)\bigr)\le 1+\log_2L_j+2\log_2(1/\mu_j)$, using $\mu_j+2\nu_j\le2(1+\nu_j)$ (as $\mu_j\le1$, the eigenvalues of $g_j$ averaging $1$) and $\lambda_{\max}\le\mathrm{tr}\,g_j=L_j$.

### Step 1: the splitting identity

Split off block 1. Write $x=(a,x')$ with $a\in[L_1]$ and $x'\in X'=\prod_{j\ge2}[L_j]$, and $\psi_x=e_{1,a}\otimes\psi'_{x'}$. For $S\subseteq X$ let $S_a=\{x':(a,x')\in S\}$ (the slices), $U=\bigcup_aS_a\subseteq X'$, and for $x'\in U$ let $A(x')=\{a:(a,x')\in S\}$. Then $|S|=\sum_a|S_a|$ and $\max_a|S_a|\le|U|\le|S|$.

Take $c\in\mathbb C^S$ and extend it by zero to $[L_1]\times U$. Put $v_a=\sum_{x'\in S_a}c_{a,x'}\psi'_{x'}$, so $v:=\sum_{x\in S}c_x\psi_x=\sum_ae_{1,a}\otimes v_a$ and
$$\|v\|^2=\sum_{a,b}(g_1)_{ab}\langle v_a|v_b\rangle .$$
(Here $(g_1)_{ab}=\langle e_{1,a}|e_{1,b}\rangle$ and $\langle v_a|v_b\rangle$ is antilinear in $v_a$.) Write $\mu=\mu_1$ and $R=g_1-\mu I\succeq0$, with spectral decomposition $R=\sum_t\rho_t\,\omega_t\omega_t^*$, $\rho_t\ge0$, $\omega_t\in\mathbb C^{L_1}$. Then $\sum_{a,b}\omega_{t,a}\overline{\omega_{t,b}}\langle v_a|v_b\rangle=\|\sum_b\overline{\omega_{t,b}}\,v_b\|^2$, so
$$\|v\|^2=\mu\sum_a\|v_a\|^2+\sum_t\rho_t\Bigl\|\sum_{x'\in U}\bigl(\omega_t^*c_{\cdot,x'}\bigr)\psi'_{x'}\Bigr\|^2,\tag{1}$$
where $c_{\cdot,x'}\in\mathbb C^{L_1}$ is the column $(c_{a,x'})_a$, zero outside $A(x')$, and $\omega_t^*c_{\cdot,x'}=\sum_b\overline{\omega_{t,b}}c_{b,x'}$.

Each term of the second sum is the squared norm of a combination of the list $(\psi'_{x'})_{x'\in U}$ on the blocks $2,\dots,N$: the merged list.

### Step 2: induction on the number of blocks

Induction on $N$. For $N=0$, $X$ is one point, $G_S=(1)$ and $1\ge1^{-C}$. Let $N\ge1$ and assume the theorem for lists on the blocks $2,\dots,N$ (the same $C$ is admissible for them). Only letters $a$ with $S_a\ne\emptyset$ occur below (every $a\in A(x')$ has $x'\in S_a$), so $|S_a|^{-C}$ is always defined. By the hypothesis applied to $S_a$ and to $U$:
$$\|v_a\|^2\ge|S_a|^{-C}\|c_{a,\cdot}\|^2,\qquad \Bigl\|\sum_{x'\in U}(\omega_t^*c_{\cdot,x'})\psi'_{x'}\Bigr\|^2\ge|U|^{-C}\sum_{x'\in U}|\omega_t^*c_{\cdot,x'}|^2 .$$
Summing the second over $t$ with weights $\rho_t$ gives $|U|^{-C}\sum_{x'}c_{\cdot,x'}^*Rc_{\cdot,x'}$. Since $c_{\cdot,x'}$ vanishes outside $A=A(x')$, $c_{\cdot,x'}^*Rc_{\cdot,x'}=c_A^*R_Ac_A$ with $R_A=g_{1,A}-\mu I\succeq0$, the principal submatrix on $A$. By (1),
$$\|v\|^2\ \ge\ \sum_{x'\in U}c_A^*\Bigl[\mu\,\mathrm{diag}\bigl(|S_a|^{-C}\bigr)_{a\in A}+|U|^{-C}R_A\Bigr]c_A .$$
As $|U|\le|S|$ and $R_A\succeq0$, $|U|^{-C}R_A\succeq|S|^{-C}R_A$. Put $s_a=|S_a|/|S|\in(0,1]$, so $\sum_{a\in A}s_a\le\sum_as_a=1$. Multiplying by $|S|^C$, it suffices to prove the **point condition** for block 1:
$$(\mathrm P)\qquad \mu\,\mathrm{diag}(s_a^{-C})_{a\in A}+g_{1,A}-\mu I\ \succeq\ I\qquad\text{for all nonempty }A\subseteq[L_1],\ s\in(0,1]^A,\ \textstyle\sum_{a\in A}s_a\le1 .$$
Then $\|v\|^2\ge|S|^{-C}\sum_{x'}\|c_A\|^2=|S|^{-C}\|c\|^2$, which is the claim. Since $g_{1,A}$ has unit diagonal, (P) says
$$D\succeq E,\qquad D=\mathrm{diag}(d_a)_{a\in A},\ d_a=\mu(s_a^{-C}-1)\ge0,\qquad E=I-g_{1,A},$$
where $E$ is Hermitian with zero diagonal and $E\preceq(1-\mu)I$, because $\lambda_{\min}(g_{1,A})\ge\lambda_{\min}(g_1)=\mu$ by interlacing.

### Step 3: the point condition, general exponent

**Lemma 1.** If $C\ge1$ and $C\ge\log_2(K/\mu)$ with $K=1+2\nu/\mu$, $\nu=\nu_1$, then (P) holds.

*Proof.* If $\nu=0$ then $g_1=I$, $E=0$ and $D\succeq0$. Let $\nu>0$, so $K>1$; the hypothesis gives $\mu2^C\ge K$.

*Case 1: $s_a\le\frac12$ for all $a\in A$.* Then $d_a\ge\mu(2^C-1)\ge K-\mu\ge1-\mu$, so $D\succeq(1-\mu)I\succeq E$.

*Case 2: some $a_*\in A$ has $s_{a_*}>\frac12$.* It is unique. Put $\sigma=1-s_{a_*}<\frac12$; every other $b\in A$ has $s_b\le\sum_{b\ne a_*}s_b\le\sigma$. If $A=\{a_*\}$, (P) is $d_{a_*}\ge0$. Otherwise write, with $A'=A\setminus\{a_*\}$,
$$D-E=\begin{pmatrix}d_*&-e^*\\-e&D'-E'\end{pmatrix},\qquad e=(E_{b,a_*})_{b\in A'}=-(g_1)_{b,a_*}.$$
Bounds:
- $\|e\|^2\le\sum_{b\ne a_*}|(g_1)_{b,a_*}|^2=(g_1^2)_{a_*a_*}-1\le\lambda_{\max}(g_1)(g_1)_{a_*a_*}-1=\nu$, since $g_1^2\preceq\lambda_{\max}(g_1)g_1$.
- $D'\succeq\mu(\sigma^{-C}-1)I$ and $E'\preceq(1-\mu)I$ (a principal submatrix of $E$), so $D'-E'\succeq(\mu\sigma^{-C}-1)I$. As $\sigma<\frac12$, $\mu\sigma^{-C}>\mu2^C\ge K>1$, hence $D'-E'\succeq(1-1/K)\mu\sigma^{-C}I\succ0$.
- $d_*=\mu((1-\sigma)^{-C}-1)\ge\mu C\sigma$, since $(1-\sigma)^{-C}=e^{-C\ln(1-\sigma)}\ge1-C\ln(1-\sigma)\ge1+C\sigma$.

By the Schur complement, $D-E\succeq0$ iff $d_*\ge e^*(D'-E')^{-1}e$, and $e^*(D'-E')^{-1}e\le\nu\sigma^C/((1-1/K)\mu)$. So it suffices that $\mu C\sigma\ge\nu\sigma^C/((1-1/K)\mu)$, i.e. $\mu^2C(1-1/K)\ge\nu\sigma^{C-1}$. Since $C\ge1$ and $\sigma<\frac12$, $\sigma^{C-1}\le2^{1-C}\le2\mu/K$. So it suffices that $\mu^2C(K-1)/K\ge2\nu\mu/K$, i.e. $\mu C(K-1)\ge2\nu$. With $K-1=2\nu/\mu$ this reads $C\ge1$. $\square$

$\log_2(K/\mu)=\log_2((\mu+2\nu)/\mu^2)$, which is the general admissibility condition.

### Step 4: the point condition, two letters

Let $L_1=2$, $z=\langle e_{1,1}|e_{1,2}\rangle$, $r=|z|<1$ (the letters are independent). Then $\mu=1-r$.

**Lemma 2.** For $C\ge1$ and $s\in(0,1)$,
$$\Phi_C(s):=\bigl(s^{-C}-1\bigr)\bigl((1-s)^{-C}-1\bigr)\ \ge\ (2^C-1)^2 .$$
*Proof.* Put $x=(1-s)/s\in(0,\infty)$, so $s^{-1}=1+x$ and $(1-s)^{-1}=1+1/x$; with $x=e^t$, $t\in\mathbb R$, $\log\Phi_C=A(t)+A(-t)$ where $A(t)=\log\bigl((1+e^t)^C-1\bigr)$. It suffices that $A$ is convex, for then $A(t)+A(-t)\ge2A(0)=2\log(2^C-1)$. Put $\sigma=e^t/(1+e^t)$ and $F=(1+e^t)^C$, so $F'=C\sigma F$, $\sigma'=\sigma(1-\sigma)$, $A'=C\sigma F/(F-1)$ and
$$A''=\frac{C\sigma F}{(F-1)^2}\Bigl[(1-\sigma)(F-1)-C\sigma\Bigr].$$
The bracket is $\ge0$ iff $F-1\ge C\sigma/(1-\sigma)=Ce^t$, i.e. $(1+e^t)^C\ge1+Ce^t$, which is Bernoulli's inequality for $C\ge1$. $\square$

**Lemma 3.** If $C\ge1$ and $C\ge\log_2(1/(1-r))$, then (P) holds for block 1.

*Proof.* For $|A|=1$, (P) is $d_a\ge0$. For $A=\{1,2\}$, $E=\begin{pmatrix}0&-z\\-\bar z&0\end{pmatrix}$ and $D-E\succeq0$ iff $d_1d_2\ge r^2$ (both $d_a\ge0$). Each $d_a$ decreases in $s_a$, so the worst case under $s_1+s_2\le1$ is $s_2=1-s_1$, where $d_1d_2=(1-r)^2\Phi_C(s_1)\ge(1-r)^2(2^C-1)^2$ by Lemma 2. Now $2^C-1\ge r/(1-r)$: if $r\ge\frac12$ this is $2^C\ge1/(1-r)$, the hypothesis; if $r<\frac12$ then $r/(1-r)<1\le2^C-1$. $\square$

Steps 1-4 prove the Theorem, since the point condition (P) for block 1 holds whenever $C$ is admissible for block 1 (Lemma 1 or Lemma 3), and any block can be split off first. $\blacksquare$

### Step 5: sharpness

- Two letters: for the subcube $S=\{1,2\}^m$ on $m$ blocks with $|z_j|=r$, $G_S=g^{\otimes m}$ has $\lambda_{\min}=(1-r)^m=|S|^{-\log_2(1/(1-r))}$. So for $r\ge\frac12$ the exponent $\max(1,\log_2(1/(1-r)))$ is exact.
- $L$ letters: $S=[L]^m$ gives $\lambda_{\min}=\mu^m=|S|^{-\log_L(1/\mu)}$, so for fixed $L$ the exponent must grow like $\log(1/\mu)$. The general exponent $1+\log_2L+2\log_2(1/\mu)$ has this order.

### Step 6: stabilizer lists

Let $s_1,\dots,s_k$ be pairwise non-proportional unit stabilizer states on $n$ qubits and $[n]=B_1\sqcup\dots\sqcup B_N$ a partition into blocks. Suppose each $s_i=\theta_i\bigotimes_jf_{j,i}$ with $|\theta_i|=1$ and $f_{j,i}$ a unit stabilizer state on $B_j$, and that on each block the distinct rays among $\{f_{j,i}\}_i$ are linearly independent. Choose one unit representative $e_{j,a}$ per ray, and identify $\bigotimes_j(\mathbb C^2)^{\otimes B_j}$ with $(\mathbb C^2)^{\otimes n}$ by the qubit permutation, a unitary that preserves Gram matrices. Then $s_i=\theta'_i\psi_{x(i)}$ with $|\theta'_i|=1$, the points $x(i)$ are distinct (the $s_i$ are non-proportional), and the Gram matrix of $(s_i)$ is $\Theta^*G_S\Theta$ with $\Theta$ diagonal unitary, so it has the same spectrum as $G_S$. A Clifford unitary $F$ preserves Gram matrices. Hence, with $C$ admissible for every block:
- $\lambda_{\min}\bigl(\langle Fs_i|Fs_j\rangle\bigr)\ge k^{-C}$, so every $v=\sum_ic_iFs_i$ has $\|c\|_2^2\le k^C\|v\|^2$;
- $\xi(v)\le(\sum_i|c_i|)^2\le k\|c\|_2^2\le k^{1+C}\|v\|^2$, since the $Fs_i$ are stabilizer states and $\xi=\Lambda_S^2$ with $\Lambda_S$ the least $\ell_1$ norm of a stabilizer decomposition ([[S2301]]);
- $\tau_{\rm stab}(V)\le k^{1+C}$ for $V=\mathrm{span}\{Fs_i\}$, taking $W=V$ and $P=(Fs_i)$ in the definition of [[S40887]] ($P$ is a basis of $V$ because $\lambda_{\min}>0$).

Two values of $C$:
- **Two rays per block.** Distinct stabilizer rays overlap by at most $2^{-1/2}$, so $C=\log_2\frac1{1-2^{-1/2}}=\log_2(2+\sqrt2)\approx1.7716$ is admissible; this is exact by Step 5 (the subcube with rays $|0\rangle,|{+}\rangle$ on each qubit).
- **Blocks of at most $b$ qubits.** There are finitely many stabilizer states on at most $b$ qubits, hence finitely many linearly independent sets of rays, each with $\mu>0$; phases of representatives do not change $\mu,\nu$. So $C_b:=\max C^{\rm gen}$ over these sets is a finite constant depending only on $b$, and $\lambda_{\min}\ge k^{-C_b}$, $\tau_{\rm stab}\le k^{1+C_b}$, for every $n$.
