# 05: the span of the compressed chain has linear extent (proof of S42820)

Notation of S40641: $\ell_1,\dots,\ell_L\in\mathbb F_2^n$, $\psi_0=1$, $\psi_k=\prod_{r\le k}i^{\ell_r(x)}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$,
$\Phi=(1,B_1,\dots,B_L)$, inner product $\langle f|g\rangle=\mathbb E_x\overline{f(x)}g(x)$ (unit-norm phases). Integer sums in
exponents: $\ell_r(x)\in\{0,1\}\subset\mathbb Z$. Put $u_0=1$ and $u_k=\psi_{k-1}(-1)^{\ell_k}$ for $1\le k\le L$; for $0\le j<k$ let
$W_{jk}=(\ell_j,\dots,\ell_{k-1})$ if $j\ge1$, $W_{0k}=(\ell_1,\dots,\ell_{k-1})$, and $A_{jk}=\sum_{\ell\in W_{jk}}\ell\ell^T$ over $\mathbb F_2$.

## Lemma A (span)

If every $\ell_k\ne0$, then $\mathrm{span}\,\Phi\subseteq\mathrm{span}\{u_0,\dots,u_L\}$, and each $u_k$ is a full-support stabilizer state.

Proof. Write $e_k=[\ell_k=0]$, $o_k=[\ell_k=1]$ (functions of $x$). Then $i^{\ell_k}=e_k+io_k$, $(-i)^{\ell_k}=e_k-io_k$,
$(-1)^{\ell_k}=e_k-o_k$ and $1=e_k+o_k$. So $\psi_{k-1}e_k=\frac12(\psi_{k-1}+u_k)$, $\psi_{k-1}o_k=\frac12(\psi_{k-1}-u_k)$, and
$\psi_k=\psi_{k-1}e_k+i\psi_{k-1}o_k$ and $B_k=\psi_{k-1}e_k-i\psi_{k-1}o_k$ both lie in $\mathrm{span}\{\psi_{k-1},u_k\}$. Induction on $k$ from
$\psi_0=u_0$ gives $\psi_k,B_k\in\mathrm{span}\{u_0,\dots,u_k\}$. Each $u_k$ is $i^{Q}$ for the $\mathbb Z_4$-valued quadratic
$Q=\sum_{r<k}\ell_r+2\ell_k$, a full-support phase state, hence a stabilizer state (S0001). $\square$

## Lemma B (overlaps)

For $0\le j<k\le L$: (i) if $\ell_k\notin\mathrm{span}\,W_{jk}$ then $\langle u_j|u_k\rangle=0$; (ii) always $|\langle u_j|u_k\rangle|\le2^{-\mathrm{rk}A_{jk}/2}$.

Proof. $\overline{u_j}u_k=i^{Q(x)}$ with $Q=\sum_{\ell\in W_{jk}}\ell+2\ell_j[j\ge1]+2\ell_k$ (using $\overline{i^{a}}=i^{-a}$, so
$\overline{\psi_{j-1}}\psi_{k-1}=i^{\ell_j+\dots+\ell_{k-1}}$, and $\overline{(-1)^{a}}=(-1)^a$).
(i) $i^{Q}=g(x)\cdot(-1)^{\ell_k(x)}$ where $g$ depends on $x$ only through the values $\ell(x)$, $\ell\in W_{jk}$. If
$\ell_k\notin\mathrm{span}W_{jk}=(W_{jk}^{\perp})^{\perp}$, there is $h$ with $\ell(h)=0$ for all $\ell\in W_{jk}$ and $\ell_k(h)=1$. The substitution
$x\mapsto x+h$ fixes $g$ and flips $(-1)^{\ell_k}$, so $\mathbb E\,i^Q=-\mathbb E\,i^Q=0$.
(ii) For a 0/1-valued linear form, $\ell(x+h)\equiv\ell(x)+\ell(h)+2\ell(x)\ell(h)\pmod4$, and $2\ell$ is additive mod $4$. Hence
$Q(x+h)\equiv Q(x)+Q(h)+2x^TA_{jk}h\pmod4$, and
$$|\textstyle\sum_xi^{Q(x)}|^2=\sum_h\sum_xi^{Q(x+h)-Q(x)}=\sum_hi^{Q(h)}\sum_x(-1)^{x^TA_{jk}h}=2^n\sum_{h\in\ker A_{jk}}i^{Q(h)} .$$
On $\ker A_{jk}$, $Q$ is additive mod 4, so $h\mapsto i^{Q(h)}$ is a character and the last sum is $0$ or $|\ker A_{jk}|$. Thus
$|\mathbb E\,i^Q|^2\le2^{-n}\cdot2^{-n}\cdot2^n2^{n-\mathrm{rk}A_{jk}}=2^{-\mathrm{rk}A_{jk}}$. (This is the Gauss-sum law of S3505.) $\square$

## Lemma C (Gershgorin)

If for every pair $0\le j<k\le L$ either $\langle u_j|u_k\rangle=0$ or $|\langle u_j|u_k\rangle|\le\frac1{4L}$, then the Gram matrix of
$(u_0,\dots,u_L)$ has $\lambda_{\min}\ge\frac34$, and every $v\in\mathrm{span}\,\Phi$ has $\xi(v)\le\frac43(L+1)\|v\|^2$.

Proof. Each row has at most $L$ off-diagonal entries, each of modulus at most $\frac1{4L}$, and diagonal $1$. For $v$ in
the span write $v=\sum_kc_ku_k$ (Lemma A). Then $\|v\|^2\ge\frac34\|c\|_2^2$ and $\Lambda(v)\le\|c\|_1\le\sqrt{L+1}\|c\|_2$, so
$\xi(v)\le(L+1)\|c\|_2^2\le\frac43(L+1)\|v\|^2$. $\square$

## Theorem (S42820)

Let $L\ge2$ and $n\ge9\log_2(2L)+14$. There are linear forms $\ell_1,\dots,\ell_L$ for which $\Phi$ has properties (1)-(3) of
S40641 and, in addition, $\xi(v)\le\frac43(L+1)\|v\|^2$ for every $v\in\mathrm{span}\,\Phi$.

Proof. Take the $\ell_r$ i.i.d. uniform, as in the proof of S40641 (`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`,
Theorem 2). There, the events behind (3) fail with probability at most $\frac14+\frac14$, and the event behind (1) fails with
probability at most $\frac18$. Put $D=\lceil2\log_2(2L)+2\rceil$, so $2^{-D/2}\le\frac1{4L}$ and $L^2D2^{3D-n}<\frac18$ (S40641 proof, display
before "For any"). Let $E$ be the event that, for every pair $0\le j<k\le L$ with window length $w=|W_{jk}|$:
- if $w<D$, the vectors of $W_{jk}$ together with $\ell_k$ are linearly independent;
- if $w\ge D$, $\mathrm{rk}\,A_{jk}\ge D$.

On $E$, Lemma B gives $\langle u_j|u_k\rangle=0$ in the first case and $|\langle u_j|u_k\rangle|\le2^{-D/2}\le\frac1{4L}$ in the second. The
first case also forces every $\ell_k\ne0$ (take $j=k-1\ge1$, or $j=0$ when $k=1$, where $W_{01}=\emptyset$ and the condition is $\ell_1\ne0$).
So Lemmas A and C apply.

The failure probability of $E$ is bounded per pair exactly as in S40641. Fewer than $D+1$ i.i.d. uniform vectors are
dependent with probability at most $D2^{D-n}$. For $w\ge D$, the rank-growth argument of S40641 (it uses only that the window
consists of at least $D$ consecutive i.i.d. uniform vectors) gives $\Pr[\mathrm{rk}A_{jk}<D]\le D2^{3D-n}$. There are at most
$\binom{L+1}2\le L^2$ pairs, so $\Pr[E^c]\le L^2D2^{3D-n}<\frac18$. The total failure probability is at most $\frac14+\frac14+\frac18+\frac18<1$. $\square$

## What it says

At $n=\lceil s^\alpha\rceil$, $\alpha<\frac12$, the list has $s=L+1$ terms, more than $n^2$, which is the rank regime of S42216.
Its Gram matrix is exponentially ill-conditioned, and no Pauli is heavy on it. Yet every vector of its span has
$\xi\le\frac43s$: S42216's conclusion holds with polynomial, not merely $2^{\theta'n}$, extent. So S40641 is a barrier to
list-level leaf tests only. The re-basis $B_k\mapsto u_k$ (the orthogonal partner of $\psi_{k-1}$ in the step's one-qubit
code) removes it. The theorem says nothing about general spans and does not move S41800 or S41810.
