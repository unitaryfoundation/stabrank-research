# Claim S44540: IN-FID through max-volume in-span bases

**Card.** [[S44540]] (Q IN-FID: every unit vector of a span $W$ of $k$ stabilizer states has fidelity at least $A^{-1}k^{-C}$ with a stabilizer state lying in $W$). Goal chain: S44540 $\to$ [[S44541]] $\to$ [[S42120]] $\to$ [[S42121]] $\to$ S41800.

**Method.**
- Take a basis $B$ of $W$ among the stabilizer states of $W$ with the largest Gram determinant. By Cramer's rule, every stabilizer state of $W$ has coefficients of modulus at most $1$ in $B$.
- With the in-span extent of [[S44541]], this gives $\lambda_{\min}(G_B)\ge1/(\dim W\cdot\sup_v\xi_W(v)/\|v\|^2)$. So IN-FID with $(A,C)$ gives IN-SPAN [[S43822]] with $(A,C+1)$, for every span, not only for closed lists ([[S44543]]). With [[S44542]], the two questions are then the same up to one degree.
- Then attack the common question on spans with many in-span stabilizer states, the case the notes of `attacks/auto-S42120-in-span-fidelity` left open.

**Reserved ids.** S45380-S45419, above PR 164's block S45340-S45379.

**Agent.** D, run 26, 2026-12-03.

## Log

- Run 26: claim opened (PR 165). Proof of the sandwich below (`#01-max-volume`).

## 01 Max-volume

**Setting.** $W$ is a nonzero subspace of $(\mathbb C^2)^{\otimes n}$ spanned by unit stabilizer states, $d=\dim W$. Let $S(W)$ be a set of unit representatives of the stabilizer rays lying in $W$; it is finite and spans $W$. For unit $u\in W$ put $F_W(u)=\max_{s\in S(W)}|\langle s|u\rangle|^2$, and $F(W)=\min_{u}F_W(u)$ over unit $u\in W$ (a continuous function on a compact sphere). Also $F(W)>0$: if $F_W(u)=0$ then $u\perp S(W)$, which spans $W$, so $u=0$. Let $\xi_W$ be the in-span extent of [[S44541]] and $X(W)=\sup_{v\in W\setminus0}\xi_W(v)/\|v\|^2$. For a basis $B=(b_1,\dots,b_d)$ of $W$ with $b_j\in S(W)$ write $G_B$ for its Gram matrix, and let $\lambda_{\rm in}(W)=\max_B\lambda_{\min}(G_B)$ over such bases (finitely many, at least one).

**Theorem.** Let $B^\star$ be a basis from $S(W)$ with the largest $\det G_B$. Then
$$X(W)=\frac1{F(W)},\qquad \frac{F(W)}d\le\lambda_{\min}(G_{B^\star})\le\lambda_{\rm in}(W)\le d\,F(W).$$

**Corollary.** If [[S44540]] (IN-FID) holds with constants $(A,C)$, then [[S43822]] (IN-SPAN) holds with $(A,C+1)$, and the basis can be taken to be the max-determinant one. With [[S44542]] (IN-SPAN $(A,C)\Rightarrow$ IN-FID $(A,C+1)$), the two questions are equivalent up to one degree in each direction, on every span and not only on closed lists ([[S44543]]).

### Proof

**Step 1 (Cramer).** Let $s\in S(W)$ and write $s=\sum_j\beta_jb^\star_j$, which is unique since $B^\star$ is a basis. Replacing $b^\star_j$ by $s$ gives a list $B'$ with $B'=B^\star M$, where $M$ is the identity matrix with column $j$ replaced by $\beta$. Then $G_{B'}=M^*G_{B^\star}M$ and $\det G_{B'}=|\beta_j|^2\det G_{B^\star}$. If $\beta_j\ne0$, $B'$ is again a basis from $S(W)$, so maximality gives $|\beta_j|\le1$. If $\beta_j=0$ this holds trivially. So every $s\in S(W)$ has all coordinates in $B^\star$ of modulus at most $1$.

**Step 2 ($X=1/F$).** Lemma 1 of [[S44541]] (atomic-norm duality, applied in the space $W$ with the spanning set $S(W)$) gives, for $v\in W$,
$$\xi_W(v)=\max_{0\ne\omega\in W}\frac{|\langle\omega|v\rangle|^2}{\max_{s\in S(W)}|\langle\omega|s\rangle|^2}.$$
- Upper bound: for unit $\omega\in W$, $|\langle\omega|v\rangle|^2\le\|v\|^2$ and the denominator is $F_W(\omega)\ge F(W)$. So $\xi_W(v)\le\|v\|^2/F(W)$.
- Lower bound: take $v=\omega=u$ with $u$ a unit vector attaining $F(W)$. Then $\xi_W(u)\ge1/F_W(u)=1/F(W)$.

So $X(W)=1/F(W)$.

**Step 3 (lower bound on $B^\star$).** Let $a\in\mathbb C^d\setminus0$ and $v=\sum_ja_jb^\star_j$. Since $B^\star$ is a basis, $v\ne0$; scale so that $\|v\|=1$. Choose a decomposition $v=\sum_{s\in S(W)}c_ss$ with $(\sum_s|c_s|)^2\le X(W)+\varepsilon$ for any $\varepsilon>0$ (attainment of the minimum is not needed; let $\varepsilon\to0$ at the end). By Step 1, $v=\sum_j(\sum_sc_s\beta_{s,j})b^\star_j$, and by uniqueness of coordinates $a_j=\sum_sc_s\beta_{s,j}$, so $|a_j|\le\sum_s|c_s|\le\sqrt{X(W)+\varepsilon}$. Letting $\varepsilon\to0$, $\|a\|^2\le d\,X(W)$ and
$$a^*G_{B^\star}a=\|v\|^2=1\ge\frac{\|a\|^2}{d\,X(W)}.$$
So $\lambda_{\min}(G_{B^\star})\ge1/(d\,X(W))=F(W)/d$ by Step 2. (Referee remark: the same computation gives $\|a\|\le\sum_s|c_s|\,\|\beta_s\|_2$, hence the sharper $\lambda_{\min}(G_{B^\star})\ge F(W)/\max_s\|\beta_s\|_2^2$. On a closed list every $\beta_s$ is a unit vector up to phase, which recovers $\lambda\ge F$ of [[S44543]]. Whether the factor $d$ is needed in general is open.) The middle inequality $\lambda_{\min}(G_{B^\star})\le\lambda_{\rm in}(W)$ is the definition of $\lambda_{\rm in}$.

**Step 4 (upper bound on $\lambda_{\rm in}$).** Let $B$ be any basis from $S(W)$ with $\lambda=\lambda_{\min}(G_B)$, and $u=\sum_jc_jb_j$ a unit vector of $W$, so $c^*G_Bc=1$. Then
$$\sum_j|\langle b_j|u\rangle|^2=\|G_Bc\|^2=c^*G_B^2c\ge\lambda\,c^*G_Bc=\lambda,$$
since $G_B^2-\lambda G_B=G_B^{1/2}(G_B-\lambda I)G_B^{1/2}\succeq0$. So $F_W(u)\ge\max_j|\langle b_j|u\rangle|^2\ge\lambda/d$ for every unit $u$, that is $F(W)\ge\lambda/d$. Taking the best $B$ gives $\lambda_{\rm in}(W)\le d\,F(W)$. (This is the argument of [[S44542]], kept per span.)

**Proof of the Corollary.** Let $W$ be spanned by $k$ unit stabilizer states, so $d\le k$. IN-FID with $(A,C)$ says $F(W)\ge A^{-1}k^{-C}$. By the Theorem, $B^\star$ is a basis of $W$ of unit stabilizer states lying in $W$, with $\lambda_{\min}(G_{B^\star})\ge F(W)/d\ge A^{-1}k^{-C-1}$. That is IN-SPAN with $(A,C+1)$. $\square$

### Novelty and literature

- Step 1 is the maximal-volume principle behind Auerbach's lemma: a basis of maximal volume chosen from a symmetric set has a parallelepiped containing the set. The theorem is that principle applied to the absolutely convex hull of $S(W)$, which by Step 2 contains the ball of radius $\sqrt{F(W)}$ in $W$. Nothing here is new as technique.
- Searched (2026-12-03): the web for maximal-volume or Auerbach bases of stabilizer states, and for in-span stabilizer fidelity or extent; the ledger for "max-volume", "maximal determinant", "Cramer" and "IN-FID implies IN-SPAN" around [[S44540]] and [[S43822]]. No source states the equivalence of in-span fidelity and in-span conditioning. The notes of `attacks/auto-S42120-in-span-fidelity` (Log, run 41) expected the two to differ on spans with many in-span states. [[S44543]] has the closed-list case.

### Remark: splits

The in-span extent is subadditive across a split at a Friedrichs angle. If $W=A+B$ with $A,B$ spanned by stabilizer states, and $c=c(A,B)$ is the Friedrichs cosine, then $X(W)\le(X(A)+X(B))/(1-c)$, so $F(W)\ge(1-c)/(1/F(A)+1/F(B))$. Proof:
- Put $D=A\cap B$, $A'=A\ominus D$, $B'=B\ominus D$, so $W=D\oplus(A'+B')$ orthogonally and $\|a'+b'\|^2\ge(1-c)(\|a'\|^2+\|b'\|^2)$.
- Write $u=a+b$ with $a=d+a'\in A$ and $b=b'\in B$, so that $\|a\|^2+\|b\|^2\le\|u\|^2/(1-c)$.
- Then $\sqrt{\xi_W(u)}\le\sqrt{X(A)}\|a\|+\sqrt{X(B)}\|b\|$, since $S(A),S(B)\subseteq S(W)$, and Cauchy–Schwarz finishes.

Unlike [[S43460]](b), the halves must span $W$ itself, so on closed lists a split is a partition of the list. [[S43820]] shows that partitions lose on lists with spread near-null vectors. This remark is not carded.
