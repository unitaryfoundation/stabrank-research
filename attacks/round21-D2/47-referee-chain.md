# Route 47 (round 21): referee of route 40's plane chain (Entries 8–9) against (W$_5$)

Pure reasoning; hand checks only. Verdicts: **Correct** / **Gap-fixable** (with the fix) / **Wrong**.

Setup (`40-scnc-adversary.md` Entry 8):
- $s_0,\dots,s_{N-1},z_N,z_{N+1}$ is a basis, and $z_k:=z_{k+1}+z_{k+2}+s_k$.
- The planes are $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$, with states $\hat P_k=\tfrac12(\epsilon_0\delta_{z_k}+\epsilon_1\delta_{z_{k+1}}+\epsilon_2\delta_{z_{k+2}}+\epsilon_3\delta_{s_k})$.
- The point states are $\delta_{s_k}$, $\delta_{z_N}$, $\delta_{z_{N+1}}$, so $m=2N+2$.
- Variant (B) uses $\epsilon=(1,1,i,\pm i)$.

## 1. Independence: Correct

**Distinctness.** By downward induction, $z_j=s_j+(\text{seeds }s_i,\ i>j)+(z_N,z_{N+1}\text{ terms})$ with coefficient 1 on $s_j$. So:
- $z_j\ne z_{j'}$ for $j<j'$ (only $z_j$ contains $s_j$);
- $z_j\ne s_i$ ($z_j-s_j=z_{j+1}+z_{j+2}\ne0$);
- $z_N,z_{N+1}$ are basis vectors.

Each $P_k$ has four distinct points with sum $0$, so it is an affine plane.

**The plane phases are stabilizer phases.** With $s_k=z_k+(z_k+z_{k+1})+(z_k+z_{k+2})$, the three second-difference ratios are $\epsilon_0\epsilon_3/(\epsilon_1\epsilon_2)=\pm1$, $\epsilon_0\epsilon_1/(\epsilon_2\epsilon_3)=\mp1$ and $\epsilon_0\epsilon_2/(\epsilon_1\epsilon_3)=\pm1$. All lie in $\{\pm1\}$.

**Rank.** Evaluate at rows $z_0..z_{N-1}$ (then $s_k,z_N,z_{N+1}$) against columns $P_0..P_{N-1}$ (then the points).
- $(z_j,P_k)\ne0$ only for $j\in\{k,k+1,k+2\}$, so the top-left block is lower triangular with diagonal $\tfrac12\epsilon_0\ne0$.
- The point columns vanish on the rows $z_0..z_{N-1}$, and the bottom-right block is $I$.

So the matrix has full column rank.

(For use inside $V_{\rm even}$, apply the linear injection $x\mapsto(x,\lvert x\rvert\bmod2)$. Nothing changes.)

## 2. The near-null vector and the recurrence: Correct, with one rounding correction

**Pointwise values.** At $z_j$ ($2\le j<N$), $z_j$ occupies position 0 of $P_j$, position 1 of $P_{j-1}$ and position 2 of $P_{j-2}$. So
$$v(z_j)=\tfrac12(c_j+c_{j-1}+ic_{j-2})=0\iff c_j=-c_{j-1}-ic_{j-2}.$$
- At $z_1$: $\tfrac12(c_1+c_0)$, which vanishes with $c_1=-c_0$.
- At $z_0$: $\tfrac12c_0$.
- $s_k$, $z_N$, $z_{N+1}$ are cancelled exactly by the point terms (at $s_k$, coefficient $-\tfrac12\epsilon_3c_k$).

So $v=\tfrac12\delta_{z_0}$ and $\lVert v\rVert=\tfrac12$. Since $\lambda_{\min}=\min_a\lVert\sum a_k\hat s_k\rVert^2/\lVert a\rVert^2$, we get $\lambda_{\min}\le\tfrac14/\lvert c_{N-1}\rvert^2$.

**Roots.** $x^2+x+i=0$ gives $x=(-1\pm\sqrt{1-4i})/2$.
- $\lvert1-4i\rvert=\sqrt{17}$ and $\arg=-\arctan4\approx-75.96^\circ$, so $\sqrt{1-4i}\approx1.600-1.250i$.
- The roots are $r_2\approx0.300-0.625i$ ($\lvert r_2\rvert\approx0.693$) and $r_1\approx-1.300+0.625i$ ($\lvert r_1\rvert=\sqrt{2.0806}\approx1.4424$).
- Check: $\lvert r_1r_2\rvert=1$ and the sum is $-1$.

**Growth.** With $c_0=1$, $c_1=-1$, the dominant coefficient is $\alpha=(-1-r_2)/(r_1-r_2)\ne0$, since $r_2\ne-1$. So $\lvert c_{N-1}\rvert\sim\lvert\alpha\rvert1.4424^{N-1}$ and
$$\lambda_{\min}=O(1.4424^{-2N})=O(1.4424^{-m})=O(2^{-0.5285\,m}).$$

**Rounding correction.** The stated "$O(2^{-0.53m})$" is slightly too strong, since $\log_21.4424=0.5285<0.53$. Correct form: $O(2^{-0.528m})$. This is immaterial for every use.

Variant (A) also checks: $\tfrac12(c_j-c_{j-1}-c_{j-2})$ gives Fibonacci, and $\lambda_{\min}\le\tfrac54\varphi^{-2N}$.

## 3. No shared nonzero-$X$ stabilizer, any signs (variant B): Correct

**Direction spaces.** $D_k=\{0,\ z_{k+2}+s_k,\ z_{k+1}+s_k,\ z_{k+1}+z_{k+2}=z_{k+3}+s_{k+1}\}$. In the basis, the nonzero elements have lowest seed $k$, $k$, $k+1$. The one exception is $z_N+z_{N+1}\in D_{N-1}$, which has no seed and is not in $D_{N-2}$.

**Pairs of planes.**
- $\lvert k-l\rvert\ge2$: $D_k\cap D_l=0$.
- $l=k+1$: $D_k\cap D_{k+1}=\{0,u\}$ with $u=z_{k+1}+z_{k+2}$. The other element of $D_{k+1}$ with lowest seed $k+1$ is $z_{k+2}+s_{k+1}\ne u$.

**Sign test on the shared line.** A Pauli $\omega X^uZ^w$ with eigenvalue $\sigma$ on a state $f$ supported on a flat containing $\{z_{k+1},z_{k+2}\}$ satisfies $\sigma=\omega(-1)^{w\cdot z_{k+2}}f(z_{k+2})/f(z_{k+1})$.
- For $\hat P_k$ the ratio is $\epsilon_2/\epsilon_1=i$ (positions 1, 2).
- For $\hat P_{k+1}$ it is $\epsilon_1/\epsilon_0=1$ (positions 0, 1).
- So $\sigma_k/\sigma_{k+1}=i\notin\{\pm1\}$. No common eigen-Pauli with $X$-part $u$ exists, whatever the signs.

(The pair's overlap is $\tfrac14(1-i)$, of modulus $2^{-3/2}$, so it is non-orthogonal and pure-$Z$.)

**Points.** Any Pauli with $X$-part $\ne0$ moves $\delta_p$, and the $X$-part of a stabilizer of a flat state must lie in the flat's direction space.

So $X(\mathcal L_k\cap\mathcal L_l)=0$ for every pair: Lemma 16.2's conclusions hold, R5 never applies, and (W$_5$)'s hypotheses are met with $\lambda_{\min}$ exponentially small. **(W$_5$) is False (route 40 Thm 9.1 confirmed).** Route 23's §17 conditional "(W$_5$) $\Rightarrow\tfrac23n-O(\log n)$" (refereed Correct in route 46) is therefore valid but vacuous.

## 4. Can the chain (or a fattened chain) be a residual of route 23 Thm 13.4?

**4.1 The chain alone: route 40 is right (Proved).** Lemma 13.2(ii) is the $\lambda$-free branch. At scale $a$ it gives $\mu'<\tfrac{4^{-a}}{16}\,2^{2D_a}$, where $D_a$ is the largest dimension in the cluster.
- For a cluster of dimension $\le2$ this is $<4^{-a}\le\tfrac14$ for every $a\ge1$. So no residual exists at any scale $a\ge1$, however small $\lambda_a$ is.
- The slope argument uses the scale $a^\ast\approx0.43\sqrt m-\log_2(2r)\gg1$. There a chain-only cluster is harmless.

**4.2 But the chain kills every hypothesis on $\lambda_{\min}$ of the *whole* cluster (Proved).**
- By Cauchy interlacing, $\lambda_{\min}(G_{\mathcal C})\le\lambda_{\min}(G_{\rm chain})$ whenever $\mathcal C$ contains a chain. Take a decomposition-like family consisting of a plane chain together with one unrelated $\theta_a$-close pair of dimension $\ge a+2$ (e.g. a flat plus a point of it).
- Then both necessary conditions of Thm 13.4, $D_a\ge a+2$ and $\lambda_a<4^{-a-1}$, hold at every scale.
- So Thm 13.4's two conditions no longer separate anything. Route 39's Step 1, which bounds $\mu'$ through $\lambda_{\min}(G_{\mathcal C})$, cannot be rescued by any lower bound on $\lambda_{\min}$ of the whole cluster.
- Route 40's suggestion "(W$_6$): every term of dimension $\ge\delta D$" does not apply to the clusters that actually occur, since they may contain low-dimensional terms. A reduction that strips the low part is needed. That is 4.3.

**4.3 A sufficient (W$_6$) that isolates the low part (Proved sufficiency).** Fix the scale $a$ ($\theta=2^{-a}/(2r)$), assume Lemma 16.2's conclusions (no R1/R5 move), and let $h:=a-\lceil\log_2r\rceil$. Split the cluster $\mathcal C=\mathcal C_{\le h}\sqcup\mathcal C_{>h}$ by dimension. Let $P_{\rm lo}$ project onto $\mathrm{span}\,\mathcal C_{\le h}$, and let
$$\Sigma:=G_{hh}-G_{hl}G_{ll}^{-1}G_{lh}$$
be the Schur complement: the Gram matrix of the vectors $w_j=P_{\rm lo}^\perp\hat s_j$, $j\in\mathcal C_{>h}$.

> **(W$_6$).** $\lambda_{\min}(\Sigma)\ge1/r$.

**Claim.** If $a\ge\log_2r+2$ and (W$_6$) holds, then $\mu'\le\tfrac14$, and Thm 13.1 gives $r\ge\min\big(\tfrac2{225}N_m^2/(N_m+\lvert\gamma\rvert^2),\ N_m/(2e(D_\theta))\big)$.

*Proof.*
1. $\mathrm{span}\,\mathcal C=\mathrm{span}\,\mathcal C_{\le h}\oplus S$ orthogonally, with $S=\mathrm{span}\{w_j\}$. So $\lVert P_{\mathcal C}x\rVert^2=\lVert P_{\rm lo}x\rVert^2+\lVert P_Sx\rVert^2$.
2. *Low part.* Take a far term $k$. If $k$ is orthogonal to all low terms, $P_{\rm lo}\hat s_k=0$. Otherwise it is non-orthogonal, hence pure-$Z$, to some low $j$. Then $2^{-(d_j+d_k)/2}\le2^{-\dim(L_j+L_k)/2}<\theta$, so $2^{-d_k}<2^h\theta^2$. With $\lvert U_{\rm lo}\rvert\le\lvert\mathcal C\rvert2^h$ this gives $\lVert P_{\rm lo}\hat s_k\rVert^2\le\lvert U_{\rm lo}\rvert2^{-d_k}<\lvert\mathcal C\rvert4^h\theta^2$. Summing over $F$: $\mu'_{\rm lo}<\tfrac{r^2}4\,4^h\theta^2=\tfrac{4^{h-a}}{16}\le\tfrac1{16r^2}$.
3. *High part.* $\lVert P_S\hat s_k\rVert^2=b^*\Sigma^{-1}b$ with $b_j=\langle w_j,\hat s_k\rangle=G_{jk}-\langle\hat s_j,P_{\rm lo}\hat s_k\rangle$. So $\lvert b_j\rvert<\theta+\lVert P_{\rm lo}\hat s_k\rVert$ and $\lVert b\rVert^2\le2\lvert\mathcal C\rvert(\theta^2+\lVert P_{\rm lo}\hat s_k\rVert^2)$. Summing:
$$\mu'_S\le\frac{2r(\lvert F\rvert\theta^2+\mu'_{\rm lo})}{\lambda(\Sigma)}\le r\Big(\tfrac{4^{-a}}{2r}+\tfrac1{8r^2}\Big)r=\tfrac{r4^{-a}}2+\tfrac18 .$$
4. For $4^a\ge8r$ the total is $\mu'\le\tfrac1{16r^2}+\tfrac18+\tfrac1{16}<\tfrac14$. Then Thm 13.1 applies verbatim. $\square$

So route 39's Thm 6.1 (reset argument, with R5) goes through with (W$_6$) in place of (W) or (W$_5$), at the same scale $a^\ast$ and with the same coverage constant.

**4.4 Content and plausibility of (W$_6$).**
- *The high block is automatically well-conditioned (Proved).* For $j\ne j'$ in $\mathcal C_{>h}$, non-orthogonal pairs are pure-$Z$ with overlap $\le2^{-h/2}$. So Gershgorin gives $\lambda_{\min}(G_{hh})\ge1-r2^{-h/2}\ge\tfrac12$ once $h\ge2\log_2(2r)$, i.e. $a\ge3\log_2r+O(1)$, which holds at $a^\ast$.
- *Hence (W$_6$) is exactly a no-leakage statement:* it holds if $\lVert G_{hl}G_{ll}^{-1}G_{lh}\rVert\le\tfrac12-\tfrac1r$. That is, ill-conditioned low-dimensional subfamilies (chains) must not nearly reproduce the projections of the high terms. This is **not proved**.
- *Fattened chains do not refute it cheaply (Sketch).* The natural leakage adversary replaces $P_k$ by $d$-flats with $d>h$ through $z_k,z_{k+1},z_{k+2}$, and cancels their $2^d-3$ private points by low point terms. After projecting those off, $\Sigma$ restricted to these flats is about $2^{-(d-2)}\times$ the plane-chain Gram, which is exponentially ill-conditioned. But it uses $\ge N(2^d-3)>2^h\approx2^{0.43\sqrt m}/r$ point terms, far more than $r\le m$. Cheaper leakage would need a low family of $\le m$ terms whose span nearly contains $P_{\rm lo}$-images of many $d$-flats with $d>h$. Low terms of dimension $\le h$ have total support $\le m2^h$, and a single $d$-flat has $2^d>2^h$ points. So each high term has at most a fraction $\le m2^{h-d}$ of its mass available to the low span. That caps leakage at high dimensions $d\ge h+\log_2m+1$, but not in the band $d\in(h,h+\log_2m]$. **The band is the open part.**
- *Comparison with route 23 Part VI.* At the time of writing `23-hybrid.md` ends at Part IV (§18), so there is no Part VI to compare with. My (W$_6$) differs from route 40's suggestion in two ways:
  - it conditions on the Schur complement (projection off the low span), not on terms' dimensions alone;
  - its threshold is **polynomial** ($1/r$), not $2^{-D}\mathrm{poly}$.

  Any (W$_6$) that route 23 formulates must at least handle interlacing (4.2): a hypothesis on $\lambda_{\min}$ of a family that may contain chains is false.

## Verdict

| item | verdict |
|---|---|
| (1) Independence | **Correct** (triangular incidence; distinctness via lowest-seed bookkeeping; plane phases valid) |
| (2) Near-null vector, recurrence $c_j=-c_{j-1}-ic_{j-2}$ | **Correct**. Roots $\lvert r_1\rvert\approx1.4424$, $\lvert r_2\rvert\approx0.693$, dominant coefficient nonzero. Minor: $\lambda_{\min}=O(2^{-0.528m})$, not $O(2^{-0.53m})$ ($\log_21.4424=0.5285$) |
| (3) No pair shares a nonzero-$X$ stabilizer, any signs | **Correct**. $D_k\cap D_l=0$ for $\lvert k-l\rvert\ge2$, $D_k\cap D_{k+1}=\langle u\rangle$ with sign ratio $i$. **(W$_5$) is False** |
| (4) Chain as a Thm 13.4 residual | Route 40 **Correct** for the chain alone: the $\lambda$-free branch gives $\mu'<4^{-a}\le\tfrac14$ for $a\ge1$. **But** by interlacing, chain $\sqcup$ one high-dimensional close pair satisfies both necessary conditions of Thm 13.4 at every scale. So no hypothesis on $\lambda_{\min}$ of whole clusters can work, and route 40's (W$_6$) suggestion is insufficient as phrased |
| Minimal (W$_6$) | Proved sufficient: $\lambda_{\min}$ of the Schur complement of the terms of dimension $>a-\log_2r$ (projected off the low span) is $\ge1/r$. With it, route 39's reset argument plus R5 gives $\chi(D^n_2)\ge\tfrac23n-O(\log n)$. The high block alone is automatically well-conditioned, so (W$_6$) is a no-leakage statement from low chains. It is open only in a dimension band of width $\log_2m$ above $h$. Fattened chains violate it only at cost $\gg m$ terms (Sketch) |
