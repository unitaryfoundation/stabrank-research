# auto-S44221-word-lists (agent E, run 34, 2026-12-03)

**Card.** [[S44221]] (Conj WORD_poly): principal submatrices of the Hamming kernel $\mu^{d(u,v)}$, $\mu=2^{-3/2}$, on $N$ points of a cube have $\lambda_{\min}\ge A^{-1}N^{-C}$.

**Ids reserved.** S44660-S44699.

**Why this card.** WORD_poly is the product-word case of IN-SPAN [[S43822]] (reduction [[S44222]]). IN-SPAN feeds HF [[S43742]] and in-span fidelity, the route S43743 → S42120 → S41800 (goal). A refutation of WORD_poly would refute IN-SPAN; a proof removes the one concrete candidate family for a refutation among product words.

**Method.** Induction on the number of coordinates. Split the letter Gram matrix, after rephasing $g=\begin{pmatrix}1&r\\ r&1\end{pmatrix}$, as $(1-r)I+r\,\mathbf 1\mathbf 1^{\mathsf T}$; the rank-one part merges the two slices into one smaller set, and the induction hypothesis applies to all three Gram matrices. The step reduces to a $2\times2$ positivity condition, which at exponent $C=1$ reads $(1-r)^2\ge r^2$, i.e. $r\le\frac12$.

**Pending related work.** Pull request 139 (S44460, pending, named in text only) proves a general block-product theorem containing this case. This round gives a self-contained proof so that the result does not rest on an unmerged card.

## 01-word-lists

**Theorem.** Let $H_1,\dots,H_m$ be Hilbert spaces ($m\ge0$) and $a_j,b_j\in H_j$ unit vectors with $r_j=|\langle a_j|b_j\rangle|\le\frac12$. For $u\in\{0,1\}^m$ put $w_u=\bigotimes_j x_j^{u_j}$ with $x_j^0=a_j$, $x_j^1=b_j$. For every nonempty $W\subseteq\{0,1\}^m$ the Gram matrix $K_W=(\langle w_u|w_v\rangle)_{u,v\in W}$ has $\lambda_{\min}(K_W)\ge1/|W|$.

**Proof.** Induction on $m$. For $m=0$ the set $W$ is the empty word and $K_W=(1)$.

Let $m\ge1$, $g=\begin{pmatrix}1&\rho\\ \bar\rho&1\end{pmatrix}$ with $\rho=\langle a_1|b_1\rangle$, $r=|\rho|$, and $G'=\big(\langle w'_{u'}|w'_{v'}\rangle\big)$ the full Gram matrix of the words on sites $2,\dots,m$. Then $K_W$ is the principal submatrix of $g\otimes G'$ on $W$.
- If $r>0$ put $\theta=\bar\rho/r$ and $z=(1,\theta)^{\mathsf T}$; then $g=(1-r)I+r\,zz^*$. If $r=0$ put $\theta=1$; the same identity holds.

Fix $c\in\mathbb C^W$, let $W_a=\{u':(a,u')\in W\}$, $N_a=|W_a|$, $N=|W|=N_0+N_1$, and define $x,y\in\mathbb C^{\{0,1\}^{m-1}}$ by $x_{u'}=c_{(0,u')}$, $y_{u'}=c_{(1,u')}$ on $W_0$, $W_1$ and $0$ elsewhere. Then $\|c\|^2=\|x\|^2+\|y\|^2$ and
$$c^*K_Wc=(1-r)\big(x^*G'x+y^*G'y\big)+r\,(x+\bar\theta y)^*G'(x+\bar\theta y).$$
The vectors $x$, $y$, $x+\bar\theta y$ are supported on $W_0$, $W_1$, $U=W_0\cup W_1$, and $|U|\le N$. Each quadratic form is a principal submatrix form of $G'$, so the induction hypothesis on sites $2,\dots,m$ gives $x^*G'x\ge\|x\|^2/N_0$ when $N_0\ge1$ (and $x=0$ when $N_0=0$), likewise for $y$, and $(x+\bar\theta y)^*G'(x+\bar\theta y)\ge\|x+\bar\theta y\|^2/|U|\ge\|x+\bar\theta y\|^2/N$.

*One slice empty*, say $N_1=0$: then $y=0$, $N_0=N$, $U=W_0$, and $c^*K_Wc\ge(1-r)\|x\|^2/N+r\|x\|^2/N=\|c\|^2/N$.

*Both slices nonempty.* Put $p=N/N_0$, $q=N/N_1$, so $p,q>1$ and $\frac1p+\frac1q=1$, hence $(p-1)(q-1)=pq-p-q+1=1$. Then
$$N\,c^*K_Wc-\|c\|^2\ \ge\ \sum_{u'\in U}\Big[(1-r)(p-1)|\alpha|^2+(1-r)(q-1)|\beta|^2+r|\alpha+\beta|^2-r|\alpha|^2-r|\beta|^2\Big],$$
with $\alpha=x_{u'}$, $\beta=\bar\theta y_{u'}$ (so $|\beta|=|y_{u'}|$). The bracket is the Hermitian form of $M=\begin{pmatrix}(1-r)(p-1)&r\\ r&(1-r)(q-1)\end{pmatrix}$, whose diagonal is positive and whose determinant is $(1-r)^2(p-1)(q-1)-r^2=1-2r\ge0$. So $M\succeq0$ and $c^*K_Wc\ge\|c\|^2/N$. $\square$

**Remark.** The determinant is exactly $1-2r$, so $\frac12$ is where the exponent-one step stops. For $r>\frac12$ the subcube $\{0,1\}^m$ has $\lambda_{\min}=(1-r)^m=|W|^{-\log_2(1/(1-r))}$, an exponent above $1$.

**Sharpness of exponent one.** For the star $W=\{0,e_1,\dots,e_d\}$ with all $r_j=r>0$ (real overlaps after rephasing), the vector $c_0=1$, $c_{e_i}=-1/(rd)$ has Rayleigh quotient $\frac{1-r^2}{1+r^2d}$ ([[S44220]](4) for $r=2^{-3/2}$). So $\frac1N\le\lambda_{\min}\le\frac{1-r^2}{1+r^2(N-1)}$ for stars, and no exponent below $1$ works for any fixed $r>0$.

**Consequences.**
1. *WORD_poly.* With $a_j=|0^3\rangle$, $b_j=|{+}^3\rangle$, $r_j=2^{-3/2}<\frac12$, $K_W=(2^{-3d(u,v)/2})_{u,v\in W}$ ([[S44220]](4)). So [[S44221]] holds with $A=C=1$, and $C=1$ is optimal.
2. *Stabilizer word lists.* If every $a_j,b_j$ is a stabilizer state on a block of qubits, the $k=|W|$ words are stabilizer states with Gram $\lambda_{\min}\ge1/k$. For $v=\sum_uc_uw_u$: $\xi(v)\le\|c\|_1^2\le k\|c\|^2\le k^2\|v\|^2$ ([[S2301]]), and $V=\mathrm{span}\{w_u\}$ has $\tau_{\rm stab}(V)\le k\cdot k=k^2$ ([[S40887]], with the list itself as basis).

## Log

- 2026-12-03 claim opened.
- 2026-12-03 proof written (section 01); card S44660. S44221 is answered: it is closed as `deprecated` with `superseded_by: S44660` (the builder does not let a conjecture be proved; same convention as S41810).
- 2026-12-03 referee `referees.md#02-referee-s44660`: Correct, no required fixes; optional fixes 1-4 applied. S44660 refereed.
