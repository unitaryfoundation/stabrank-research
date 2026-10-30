# Round 35, succ-13-15: proofs for the successor cards

Agent succ-13-15, 2026-10-30. Cards outrank this note.

## S3740

Let $\widetilde U_l\le U_l$ be any complement of $K_l=\ker((Q_l+B)|_{U_l})$, so $\tilde d_l=n-t_{0,l}-t_l(B)$. Put $W:=\widetilde U_1\cap\widetilde U_2$ and $d_{12}=\dim W$. From $\dim(\widetilde U_1+\widetilde U_2)\le n$,
$$\tilde d_1-d_{12}\le n-\tilde d_2=t_{0,2}+t_2(B),\qquad \tilde d_2-d_{12}\le n-\tilde d_1=t_{0,1}+t_1(B).$$
[[S3510]] applies to this $W$ and gives $\mathrm{rk}(M^{(1)}-M^{(2)})\le2(\tilde d_1-d_{12})+2(\tilde d_2-d_{12})+\mathrm{rk}((Q_1-Q_2)|_W)$. Since $W\le U_1\cap U_2$, the form $(Q_1-Q_2)|_W$ is a restriction of $(Q_1-Q_2)|_{U_1\cap U_2}$, so its rank is at most $r_{12}$. $\blacksquare$

**Remark 1 (the complement in the review's counterexample).** At $n=2$, $Q_1=\mathrm{diag}(1,0)$, $Q_2=0$, $B=\mathrm{diag}(0,1)$: $Q_1+B=I$, so $M^{(1)}=I$. The radical of $Q_2+B$ is $\langle e_1\rangle$. With $\widetilde U_2=\langle e_1+e_2\rangle$ one gets $M^{(2)}=J$ (all ones) and $M^{(1)}-M^{(2)}=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ of rank 2, which is the review's "rank $2>1$". With $\widetilde U_2=\langle e_2\rangle$ one gets $M^{(2)}=\mathrm{diag}(0,1)$ and rank 1. So S3511 fails only because S3507 leaves the complement free and its Statement does not restrict it. That is a real failure: the complement is chosen once per piece, and it enters the decomposition.

**Remark 2 (one pair, equal directions).** If $U_1=U_2=U$, complements can be chosen for that one pair with $\mathrm{rk}(M^{(1)}-M^{(2)})\le r_{12}$. Put $R_l=(Q_l+B)|_U$, $E=R_1-R_2$. Quotienting by $K_1\cap K_2\le\ker E$ reduces to $K_1\cap K_2=0$. Then $\ker E\cap K_l=0$, because $x\in\ker E\cap K_1$ gives $R_2x=R_1x=0$. Choose $\widetilde U_l\supseteq\ker E$. For $u\in\ker E$ take $a$ extending the form $R_1u=R_2u$; then $M^{(1)}a=u=M^{(2)}a$, so $M^{(1)}-M^{(2)}$ vanishes on a space of codimension $\mathrm{rk}\,E$ in $U^*$. This has no use for $M$ pieces, since a piece has one complement and the choice above depends on the pair, so it gets no card.

## S3741

Let $f=a_2-a_1$ and $N=M_1-M_2$. Then $f(x\oplus y)-f(x)-f(y)+f(0)\equiv2x^TNy\pmod4$. Let $R=\ker N$, $\dim R=n-r$. On $R$, $h(y):=f(y)-f(0)$ is additive into $\mathbb Z_4$, and $2h(y)=h(y\oplus y)=h(0)=0$, so $i^{h}$ is a $\pm1$ character of $R$. Summing $i^{f}$ over a coset $z\oplus R$ gives $i^{f(z)}\sum_{y\in R}i^{h(y)}$, since the cross term vanishes on $R$.

If the character is nontrivial the whole sum is 0. Otherwise the sum is $2^{n-r}G$ with $G=\sum_{z\in\mathbb F_2^n/R}i^{f(z)}$, and
$$|G|^2=\sum_{w,u}i^{f(w\oplus u)-f(w)}=\sum_u i^{f(u)-f(0)}\sum_{w}(-1)^{w^TNu}=2^r,$$
because $N$ is nondegenerate on the quotient, so only $u=0$ survives. Hence the modulus is $2^{n-r}2^{r/2}=2^{n-r/2}$; dividing by $2^n$ gives $2^{-r/2}$. $\blacksquare$

## S3742

Notation of `writeup/qup2.tex` Section 2: $R_j=a_j-a_1$, $D_a$ is the form of $\frac14(a\cdot R)$, $\rho(a)=\mathrm{rk}\,D_a$, $\Lambda=\{a:\rho(a)=0\}\supseteq2\mathbb Z_4^{s-1}$, and $D_{a+b}=D_a+D_b$. Let $r=\mathrm{rk}(B_{j_1}-B_{j_2})$, $r\ne 0$. Take $a\in\mathbb Z_4^{s-1}$ with $D_a=B_{j_1}-B_{j_2}$: $a=e_{j_1}+e_{j_2}$, or $a=e_{j}$ if one of the indices is 1. For $b\in2\mathbb Z_4^{s-1}$ we get $D_{a+b}=D_a$, so the $2^{s-1}$ elements of $a+2\mathbb Z_4^{s-1}$ all have $\rho=r\ne0$ and lie outside $\Lambda$. Thus $\Sigma\ge2^{s-1-r/2}$. For integer $r\le2s-1$ this is at least $2^{-1/2}>1/2$. $\blacksquare$

## S3743

Let $M=\chi(D^n_k)$. If $M\ge B+1$ we are done. Otherwise take a rank-attaining decomposition in the setting of [[S2880]], with phases absorbed as in [[S2342]](1); it has $M\le B$ pieces, so the hypothesis applies, and [[S2880]](3) gives
$$\binom nk\le|L|\,D_k(T_*)+h_{\Delta_3(H_{\mathrm{deep}})}(k)\le M\,D_k(T_*)+(1-\delta)\binom nk.$$
Hence $M\ge\delta\binom nk/D_k(T_*)$. $\blacksquare$

At $k=5$, $B=n^2$, $e_{\mathrm{sh}}=0$ the minimum is $n^2+1$ for large $n$, since $D_5(T_*)=O((\log n)^5)$ by [[S3220]](1). That is all a cap of $n^2$ can give.

## S3744

Write $N:=\binom{n'}k=|\mathcal Q\cap\Lambda_k|$. Note $\alpha<1$, because $3\delta_0\le3/4$ and $M\ge1$.

*Free-cone count.* Let $y\in\mathcal C$. Since $\Delta\subseteq\mathrm{Ov}_3(\mathcal F)$, at least three $l\in\mathcal F$ have $y\in A_l$. For each of them $\mathrm{supp}(y)\subseteq C_0(A_l)$, so clearing the coordinates of $y$ inside $A_l$ gives $0\in A_l$; also $\mathrm{supp}(y)\subseteq S$ because $y\in\mathcal Q$. So $y$ is one of the $\binom{|S\cap C_0(A_l)|}k$ weight-$k$ points supported in $S\cap C_0(A_l)$. Double counting and hypothesis 2 give
$$3|\mathcal C|\le\sum_{l\in\mathcal F,\ 0\in A_l}\binom{|S\cap C_0(A_l)|}k\le M\binom{\lfloor\alpha n'\rfloor}k\le M\alpha^kN=3\delta_0N.$$
The last step uses $\lfloor\alpha m\rfloor-i\le\alpha(m-i)$ for $0\le i<k$, when all these factors are positive; otherwise the binomial is 0.

*Slicing.* By [[S2883]](2) with $F=\mathcal Q$, $N\le|L(\mathcal Q)|D_k(T_*)+h_\Delta(k)$. Subadditivity of $h$ and $h_E(k)\le|E|$ (used the same way in the proof of [[S2889]](1)) give $h_\Delta(k)\le|\mathcal C|+|\mathcal N|+h_{\Delta\setminus\Lambda_k}(k)$. With hypothesis 3,
$$N\le|L(\mathcal Q)|D_k(T_*)+\delta_0N+(1-2\delta_0)N,$$
so $|L(\mathcal Q)|D_k(T_*)\ge\delta_0N$, and $|L(\mathcal Q)|\le M$.

*Size of $N$.* Since $n'\ge k$ (as $n'>T_*\ge k$) and $n'\ge\alpha^Rn$,
$$\frac{\binom{n'}k}{\binom nk}=\prod_{i<k}\frac{n'-i}{n-i}\ge\Big(\frac{n'}n\Big)^k\prod_{i<k}\Big(1-\frac i{n'}\Big)\ge\alpha^{Rk}\Big(1-\frac{k^2}{n'}\Big),$$
and $\alpha^{Rk}=(3\delta_0/M)^R$. $\blacksquare$

Nothing here uses [[S3182]] or [[S3184]]; the count above is the Regime I double count of route 45, with $t=1$, $\mu=3$.

## S3746

Let $(k,R,\delta_0)$ be as in [[S3745]] and suppose $M=\chi(D^n_k)\le n^{2.1}$ for some large $n$. [[S3745]] gives a decomposition and a subcube, and [[S3744]] gives $M^{R+1}D_k(T_*)\ge\delta_0(3\delta_0)^R\binom nk(1-k^2/n')$. Since $n'>T_*\ge\log_2\binom nk\to\infty$, the last factor is at least $1/2$ for large $n$, and $D_k(T_*)\le C_k(\log n)^k$ by [[S3220]](1). So $M\ge c_{k,\delta_0}(n/\log n)^{k/(R+1)}$, with $k/(R+1)=5/2$ or $7/3$. This exceeds $n^{2.1}$ for large $n$, a contradiction. So $\chi(D^n_k)>n^{2.1}$ for all large $n$, which is [[S0622]] with $\epsilon=0.1$, and [[S0623]] gives [[S0023]]. $\blacksquare$

## Why the sealed S3552 could not be repaired in place

With the sealed $n_r\gtrsim n/M^{1/(k-2)}$ and layer $k-r$, the slicing bound $M\gtrsim\binom{n_r}{k-r}/\mathrm{polylog}$ solves to $M\gtrsim n^{(k-r)(k-2)/(2k-2-r)}$ up to logs.

| $k$ | $r=0$ | $r=1$ | $r=2$ | $r=3$ | $r=4$ |
|---|---|---|---|---|---|
| 5 | 15/8 | 12/7 | 3/2 | | |
| 7 | 35/12 | 30/11 | 5/2 | 20/9 | 15/8 |

Only $k=7$, $r\le3$ passes 2.1. The sealed proof's "$r=0$, $n_0=n$" escape is not the terminal subcube of S3551.

## The unit-modulus clause of S3546

With $\varpi=1+i$ and $z=x+iy$: $|{-1}+\varpi^3z|^2=1+4(x+y)+8(x^2+y^2)$. So $|{-1}+\varpi^3z|=1$ iff $2|z|^2+\mathrm{Re}((1-i)z)=0$, a circle through 0, not the line $\mathrm{Re}\,z=0$. At $z=it$ this is the review's $1+4t+8t^2$. No card uses this, so it gets no successor.
