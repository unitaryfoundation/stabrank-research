# Referee T03: S4460-S4464 (line L02)

Date 2026-10-31. Independent referee of `attacks/round39-fullsupport/L02-note.md`, Sections 1-6. I wrote none of these proofs. Pure reading, every number recomputed by hand.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4460 | Correct | yes | Clauses (a)-(f) are standard reproducing-kernel facts, each rechecked. (g): real case by $RM(2,n)$ distance, order-4 case by the split $m=\frac12(m_0+im_1)$, reducing to $m_0^2+m_1^2-m_0\le\frac74$. |
| S4461 | Correct | yes | Arrow Gram matrix, the orthonormal bases of unimodular functions, both Sidon proofs and the test vector norm $2-4^{-L}$ all recomputed. Chains exist for every $s\ge2$, and $s=1$ is trivial. |
| S4462 | Correct | yes | Disjoint classes of density $\ge2^{-3(s-1)}$ by Warning, $G\succeq2^{-3(s-1)}M^*M$, nonzero Gaussian-integer determinant, AM-GM. All constants, including $(s-1)/s^2\ge1/(2s)$ and the case $s=1$, checked. |
| S4463 | Correct | yes | $\mathrm{span}H$ is the functions constant on fibres, and the unitary is a blockwise Fourier transform. A $4\times4$ example with $\theta_2=(-1)^{x_1}$ gave spectrum $\{2,1,1,0\}$ both ways. Degrees give (d). |
| S4464 | Correct | yes | The $u_U$ are orthonormal, the transition is triangular on a down-set, $A\cup B=T$ has $3^{|T|}$ solutions. Clause (3) needs renormalising at $0$ or a layer point, and the span does not change. |

## Notes

**S4460.** (d): $T=\sum_i\overline{e_i(x_0)}e_i$ gives $\langle T,e_k\rangle=e_k(x_0)$ under the convention $\langle f,g\rangle=\mathbb E\bar fg$. (e): $T=2^n\delta_{x_0}$ follows from $\mathbb E|T|^2=2^{-n}|T(x_0)|^2$. (f): $|\langle v_1,v_2\rangle|\le\rho\|v_1\|\|v_2\|$ and $2\|v_1\|\|v_2\|\le\|v_1\|^2+\|v_2\|^2$; $\rho<1$ forces $V_1\cap V_2=0$. (g): $1+\kappa=(2-2\mathrm{Re}\,m)/(1-|m|^2)$ expands correctly. For real $p=(-1)^r$, $r$ is nonconstant, so $r+1$ is a nonzero polynomial of degree $\le2$ and $\Pr[p=1]\ge\frac14$; for $n=1$ the density is $\frac12$. For order 4, $a\equiv\ell+2c$ with $c$ of degree $\le2$, so $p|_{H_0}=(-1)^c$ is real. When $H_0$ is a point, $m_0=1$. Spot check on $p=i^{x_1+x_2+x_3}$: $1+\kappa=\frac{20}7$ at weights $0,3$ and $\frac{12}7$ at weights $1,2$, with mean $2$, matching (b).

**S4461.** (1): for $j<k$, $\bar B_jB_k=(-1)^{x_j}i^{x_{j+1}+\dots+x_{k-1}-x_k}$, so the inner product is $0$. $|\mathbb EB_k|^2=2^{-k}$, $\|v\|^2=1-2^{-L}$, and $1-\sqrt{1-t}\le t$ on $[0,1]$. Rechecked $\alpha+\beta=1$, $\beta-\alpha=i$, $\alpha-\beta=-i$. $L=1,2$ give $0.2929$, $0.1340$. (2): $B_{ab}=1-2\delta_{(a+1,b+1)}$, mean $\frac12$, sum $2$. Residual norm$^2$ is $4^{-L}$. At $L=1$: true $\lambda_{\min}=1-\frac{\sqrt3}2=0.134\le\frac17$, and $V$ is all functions on $\mathbb F_2^2$. Sidon in (2): sums with $k<k'$ are separated by the quadratic part; sums with $k=k'$ by the pair $\{v,v+d\}$ in $\mathbb F_2^2\setminus0$. Sidon in (1) includes $a=b$, since $-2\ne0$ in $\mathbb Z_4$. (3) is a true deduction: any uniform bound $\lambda(s)\le\Lambda(s)$ leaves $n\le\log_2(s/\lambda(s))$ with right side $\ge s-1+\log_2s$, and the witnesses are Sidon.

**S4462.** Rows of an invertible $M$ are not $\mu_4$-proportional for $s\ge2$, so the $C_i$ are disjoint. $b_j\bmod4$ is determined by a bit of degree $\le1$ and a bit of degree $\le2$, also after adding a constant, because the carry has degree $\le2$. Warning in density form $\ge2^{-d}$ is trivial when $d\ge n$. Sanity at $s=2$: $\Lambda(2)=1-2^{-1/2}$ lies between $\frac1{32}$ and $\frac12$.

**S4463.** The worked example: $H=\{1,p\}$ on $\mathbb F_2^2$, $p=1$ only at $00$, $\theta=(1,(-1)^{x_1})$. Blocks $\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ and $\frac32\begin{pmatrix}1&-\frac13\\-\frac13&1\end{pmatrix}$ give $\{1,0\}\cup\{2,1\}$, equal to the direct spectrum of the $4\times4$ $G(S)$. (c) gives $K=4$, and indeed $\delta_{00}=(1+p)/2$. Reading of (c): the max is over $b$ with $\sum b_t\theta_t\not\equiv0$ on $F$; since $x_0\in F$ the numerator vanishes whenever the denominator does, so nothing is lost when the $\theta_t|_F$ are dependent. (d): independence makes $G(H)$ nonsingular, hence all $\nu(y)>0$. Order-2 elements of $W$ are real, order-4 elements give degrees $1$ and $2$. Tightness: $h=i^{x_1+x_2+x_3}$ gives $\nu=(\frac18,\frac38,\frac38,\frac18)$, $\lambda_{\min}=\frac12$, $K=8$. Tower block: $\nu=(\frac14,\frac34)$, $K=4$.

**S4464.** (1) rechecked; $V_i^0$ may be $0$. (2): $Y_i$ need not be coordinate blocks; a direct sum gives independence under the uniform measure. Nonconstancy forces $Y_i\ne0$. $\sigma_i>0$ since $|p_i|=1$ and $p_i$ is nonconstant. The inequality $\le s^2$ is an equality iff $\Delta$ is union-closed, and a nonempty down-set is union-closed iff it equals $2^{D}$ with $D=\bigcup\Delta$. (3): replacing $p_i$ by $p_i/p_i(y)$ only rescales each $\phi_T$, so (2) applies at any $y$; $\bar\pi\delta_0$ and $\bar\pi\mathbf 1_{\Lambda_k}$ lie in the span; S4460(e) and (a) finish. Examples recomputed: star $3s-2$, cube $4^d$, two rank-2 petals at the rare point $1+3+3=7$.

## `uses` corrections

- S4460: S2303 is listed but never invoked, by the proof or any clause; it belongs in `related`, where it already is. Remove it from `uses`.
- S4461, S4462, S4463, S4464: no change. Classical inputs not carded: minimum distance of $RM(2,n)$ (S4460), Warning's second theorem (S4462, S4463).

## Flags

- Cited new cards taken from this batch and themselves checked here: S4460 (by S4461, S4463, S4464), S4461 (by S4462).
- S4463 Description and note Section 3 say $2^{2a+3b}$ "is" the term $2^{2d+\ell'}$ of S2385. Not sealed, but loose: with $D$ the bilinear-form map on $H$, $2d+\ell'=a+2b+d\le2a+3b$, equality iff $\ker D=2H$. Example: $H=\{1,(-1)^{x_1}\}$ has $2d+\ell'=1$, $2a+3b=2$, $K=2$. So S2385 can be sharper than S4463(d).
- S4461 Description, "Improves the exponent $-1.77$ of S1365(i)", compares different settings: S1365 is a basis of the whole space by non-full-support states. Harmless, unsealed.
- Note Sections 4.3, 7, 8, 9 (S4465-S4468) are outside this batch and I did not referee them.
