# P08 note: extent and QUP constants

Proofs for group P08, round 38. Each section stands alone. New cards S4390-S4394 are in `cards-P08/`.

Notation throughout: $L_t=\log_2(2t)$ for an integer $t\ge1$. $H_2$ is binary entropy in bits. $\mathcal S_{\mathrm{DP}}$ and $\mathcal S_*$ are those of S3420, $\mathcal B_{\mathrm{DP}}$ and $\mathcal B_*$ those of S3421.

## S3424: successor S4390

**Verdict.** The sealed Statement is false only in its numbers: $\beta_{\mathrm{oct}}(c_M^*)\approx0.3016412$ is wrong, the true value is $0.298809$. The sealed values $0.3424968$ and $0.2284469$ are off in the seventh decimal; the true ones are $0.3424969$ and $0.2284467$. Everything else holds. The card's inline proof also has a wrong formula for $f'$, corrected in Step 3.

Write $q=q_{\pi/4}$ and $s=s(p)=\sqrt{p(1-p)/2}$. The value $q(p)=\max(1-p,\frac12+s)$ and the overlap $\binom nkp^k(1-p)^{n-k}$ are S4301(1).

**Step 0, the corner.** For $p\in(0,1/2]$: $1-p\ge\frac12+s$ iff $\frac12-p\ge s$ iff (both sides nonnegative) $(\frac12-p)^2\ge\frac12p(1-p)$ iff $6p^2-6p+1\ge0$ iff $p\le p_M=\frac{3-\sqrt3}6$. So $q=1-p$ on $(0,p_M]$ and $q=\frac12+s$ on $[p_M,\frac12]$. The first branch strictly decreases and the second strictly increases, so $p_M$ is the unique minimizer. Also $q(p_M)=1-p_M=\frac{3+\sqrt3}6$ and $\frac{1-p_M}{p_M}=\frac{(3+\sqrt3)^2}{6}=2+\sqrt3$. At the corner $s_M=\frac12-p_M=\frac1{2\sqrt3}$, and $p_M(1-p_M)=2s_M^2=\frac16$.

**Step 1, the rate.** For fixed $c\in(0,\frac12]$ and $k=\lfloor cn\rfloor$, $\frac1n\log_2\binom nk\to H_2(c)$ and $k/n\to c$, which gives the sealed limit for $R(c,p):=R_{\mathrm{oct}}(c,p)$. Note the identity
$$R(c,p)=-D(c\|p)-\log_2q(p),\qquad D(c\|p)=c\log_2\tfrac cp+(1-c)\log_2\tfrac{1-c}{1-p}\ge0,\tag{1}$$
with $D(c\|p)=0$ iff $c=p$.

**Step 2, left of the corner.** On $(0,p_M]$, $R(c,p)=H_2(c)+c\log_2\frac p{1-p}$, strictly increasing in $p$ since $c>0$.

**Step 3, right of the corner.** On $[p_M,\frac12]$, $s'=\frac{1-2p}{4s}$ and $p(1-p)=2s^2$. Hence
$$(\ln2)\,\partial_pR=\frac{c-p}{p(1-p)}-\frac{1-2p}{2s(1+2s)}=\frac1{p(1-p)}\Bigl(c-p-\frac{s(1-2p)}{1+2s}\Bigr)=\frac{c-f(p)}{p(1-p)},\qquad f(p):=\frac{p+s}{1+2s}.$$
Differentiating, and using $(1-2p)^2=1-8s^2$,
$$f'(p)=\frac{1+2s+(1-2p)s'}{(1+2s)^2}=\frac{1+2s+\frac{1-8s^2}{4s}}{(1+2s)^2}=\frac{1+4s}{4s(1+2s)^2}>0.$$
(The card's inline formula $f'=(1+2s)^{-2}$ is false; only the sign is used.) So $f$ is a strictly increasing bijection $[p_M,\frac12]\to[f(p_M),\frac12]$, with $f(\frac12)=\frac12$. At the corner $p_M+s_M=\frac12$ and $1+2s_M=2(1-p_M)$, so
$$f(p_M)=\frac1{4(1-p_M)}=\frac3{2(3+\sqrt3)}=\frac{3-\sqrt3}4=c_M^*=\tfrac32p_M.$$
Further $f'(p_M)=\frac34$: with $u=2s_M=\frac1{\sqrt3}$, $f'=\frac{1+2u}{2u(1+u)^2}$ and $2u(1+u)^2=2u(\frac43+2u)=\frac43(2u+3u^2)$; since $3u^2=1$ this is $\frac43(1+2u)$.

**Step 4, the maximizer.** If $c\le c_M^*$: on $(p_M,\frac12]$, $f(p)>c_M^*\ge c$, so $\partial_pR<0$. With Step 2, $p_M$ is the unique maximizer. If $c_M^*<c\le\frac12$: $R$ increases on $(0,p_M]$, and on $[p_M,\frac12]$ the sign of $\partial_pR$ is that of $f^{-1}(c)-p$. So $p^*(c)=f^{-1}(c)$ is the unique maximizer. The function $p^*$ is continuous on $(0,\frac12]$, with $p^*(c_M^*)=p_M$.

**Step 5, the closed form.** Let $c\in[c_M^*,\frac12)$ and $p=p^*(c)$. Then $f(p)=c$ is $c-p=(1-2c)s$, so $c>p$. With $z=1-2p$, $\gamma=1-2c>0$: $c-p=\frac{z-\gamma}2$, $s=\sqrt{(1-z^2)/8}$, so $z>\gamma$ and $\sqrt2(z-\gamma)=\gamma\sqrt{1-z^2}$. Squaring, $(2+\gamma^2)z^2-4\gamma z+\gamma^2=0$, with roots $\gamma\frac{2\pm w}{2+\gamma^2}$, $w=\sqrt{2-\gamma^2}$. The smaller root is below $\gamma$, as $2-w<2+\gamma^2$, so $z$ is the larger. Since $(2-w)(2+w)=2+\gamma^2$, $z=\frac\gamma{2-w}$, and $2-\gamma^2=1+4c(1-c)$. This is the sealed formula; at $c=\frac12$ it gives $z=0$, $p=\frac12$. Check at $c_M^*$: $\gamma=\frac{\sqrt3-1}2$, $w=\frac{1+\sqrt3}2$, $2-w=\frac{3-\sqrt3}2$, $z=\frac1{\sqrt3}$, $p=p_M$.

**Step 6, the extent bound.** For each $p$, S4301(2) at $k=\lfloor cn\rfloor$ (for $n$ large, $1\le k\le n/2$, so $k_*=k$) gives $\frac1n\log_2\xi(D^n_k)\ge\frac1n\log_2\frac{\binom nkp^k(1-p)^{n-k}}{q(p)^n}$. Letting $n\to\infty$ at $p=p^*(c)$ gives $\beta_{\mathrm{oct}}(c)\le\liminf\frac1n\log_2\xi$.

**Step 7, values.** For $c\le c_M^*$, $\beta(c):=\beta_{\mathrm{oct}}(c)=R(c,p_M)=H_2(c)-c\log_2(2+\sqrt3)$. By (1), $\beta(c)\le-\log_2q(p^*(c))\le-\log_2q(p_M)$, with equality iff $c=p^*(c)=p_M$. Since $p_M<c_M^*$, $p^*(p_M)=p_M$, so the unique global maximum is at $c=p_M$, with value $-\log_2(1-p_M)=\log_2(3-\sqrt3)$. At $c=\frac12$: $\beta=-\log_2(\frac12+\frac1{2\sqrt2})=\log_2(4-2\sqrt2)$. For $c\in(0,\frac12)\setminus\{p_M\}$: $p^*(c)\ne c$, since $p^*=p_M\ne c$ when $c\le c_M^*$, and $p^*<c$ by Step 5 when $c>c_M^*$. Uniqueness of the maximizer gives $\beta(c)>R(c,c)$.

Numerics, with $\ln2=0.693147181$, $\ln(1+\sqrt2)=0.881373587$, $\ln(2+\sqrt3)=1.316957897$: $\log_2(1+\sqrt2)=1.27155330$, so $\log_2(4-2\sqrt2)=\frac32-1.27155330=0.22844670$. $\log_2(3-\sqrt3)=0.34249694$. At $c_M^*$, use $c_M^*/p_M=\frac32$, $(1-c_M^*)/(1-p_M)=\frac{\sqrt3}2$:
$$\beta(c_M^*)=\log_2(3-\sqrt3)-D(c_M^*\|p_M)=0.34249694-\bigl(0.31698730\cdot0.58496250-0.68301270\cdot0.20751875\bigr)=0.29880920.$$

**Step 8, second order.** The reading of "second-order": $\beta$ is $C^1$ on $(0,\frac12]$, while $p^{*\prime}$ and $\beta''$ jump at $c_M^*$. On $[c_M^*,\frac12]$, $p^*=f^{-1}$ is $C^1$ with $p^{*\prime}=1/f'(p^*)$, and $\partial_pR(c,p^*(c))=0$, so the chain rule gives $\beta'=\partial_cR(c,p^*(c))$. On $(0,c_M^*]$, $p^*$ is constant. Hence on all of $(0,\frac12]$,
$$\beta'(c)=\log_2\frac{(1-c)\,p^*(c)}{c\,(1-p^*(c))},$$
which is continuous. Left of $c_M^*$, $p^{*\prime}=0$; right of it, $p^{*\prime}(c_M^{*})=1/f'(p_M)=\frac43$. Differentiating $\beta'$ and using $p_M(1-p_M)=\frac16$: $\beta''(c_M^*{+})-\beta''(c_M^*{-})=\frac{4/3}{p_M(1-p_M)\ln2}=\frac8{\ln2}$. $\square$

Small check: $c=\frac13$ gives $z=0.53278$, $p^*=0.23361$, and $(p^*-p_M)/(c-c_M^*)=1.36$, near $\frac43$; $\beta(\frac13)=0.28650$.

## S4391: closure of the two dynamic programs (new card, used by S3425, S3443, S3444)

**Statement.** For every integer $t\ge1$: $\log_2\mathcal S_{\mathrm{DP}}(t)\le2\sqrt2\sqrt{tL_t}$ and $\log_2\mathcal B_{\mathrm{DP}}(t)\le4\sqrt{tL_t}$. S3420 proved $4$ and S3421 proved $4\sqrt2$, both through the non-adaptive $\mathcal S_*$, $\mathcal B_*$, which fix one $r$ for all steps. The programs themselves choose $r$ afresh at each $t$, and that gains $\sqrt2$.

Unified notation: $(\gamma,\alpha)$ is $(2,2\sqrt2)$ or $(4,4)$, so $\alpha^2=8\log_2\gamma$, $\alpha\le4$. $\mathcal T$ is $\mathcal S_{\mathrm{DP}}$ for $\gamma=2$ and $\mathcal B_{\mathrm{DP}}$ for $\gamma=4$. Both obey $\mathcal T(0)=0$, $\mathcal T(1)=1$ and, for $t\ge2$,
$$\mathcal T(t)=\min\Bigl\{1+\gamma\mathcal T(t-1),\ \min_{2\le r\le t}\max\bigl((2t)^{2r-3},\ \max_{r\le q\le\min(t,2r-2)}((2t)^{2(q-1)}+\gamma\mathcal T(t-q))\bigr)\Bigr\}.$$
Let $\Phi(t)=\alpha\sqrt{tL_t}$, strictly increasing on $t\ge1$, and $x_t=\frac\alpha4\sqrt{t/L_t}$, so $\Phi(t)=4x_tL_t$.

**Arithmetic lemma.** Let $x_t>1$ and $r=\lceil x_t\rceil$. Then $2\le r\le t$. If $\Psi:\{1,\dots,t-1\}\to\mathbb R$ satisfies $\Psi\le2^{\Phi}$, then $(2t)^{2r-3}\le2^{\Phi(t)}$, and for every integer $q$ with $r\le q\le\min(t,2r-2)$, $(2t)^{2(q-1)}+\gamma\Psi(t-q)\le2^{\Phi(t)}$, where for $q=t$ the term $\gamma\Psi(0)$ is omitted.

*Proof.* $r\ge2$ since $x_t>1$. Since $\alpha\le4$, $L_t\ge1$: $x_t\le\sqrt t$, so $r\le\lceil\sqrt t\rceil\le t$. As $x_t\le r<x_t+1$, every exponent of $2t$ is at most $4r-6<4x_t-2$: indeed $2r-3\le4r-6$ and $2(q-1)\le4r-6$. So these powers are below $2^{(4x_t-2)L_t}=2^{\Phi(t)}(2t)^{-2}$.

For $q<t$, $\Psi(t-q)\le2^{\Phi(t-q)}\le2^{\Phi(t-r)}$, as $1\le t-q\le t-r$. Next, since $L_{t-r}\le L_t$,
$$\Phi(t)-\Phi(t-r)\ge\alpha\sqrt{L_t}\,(\sqrt t-\sqrt{t-r}).$$
From $(\sqrt t-\frac r{2\sqrt t})^2\ge t-r$ we get $\sqrt t+\sqrt{t-r}\le2\sqrt t\,(1-\frac r{4t})$, so
$$\sqrt t-\sqrt{t-r}=\frac r{\sqrt t+\sqrt{t-r}}\ge\frac r{2\sqrt t}\Bigl(1+\frac r{4t}\Bigr).$$
As $\sqrt{L_t/t}=\frac\alpha{4x_t}$ and $\frac{\alpha^2}8=\log_2\gamma$, we obtain
$$\Phi(t)-\Phi(t-r)\ge\frac{\alpha^2}8\cdot\frac r{x_t}\Bigl(1+\frac r{4t}\Bigr)\ge\log_2\gamma\,\Bigl(1+\frac r{4t}\Bigr).$$
Thus $\gamma2^{\Phi(t-r)}\le2^{\Phi(t)}\gamma^{-r/(4t)}\le2^{\Phi(t)}2^{-r/(4t)}$, using $\gamma\ge2$. By convexity $2^{-y}\le1-\frac y2$ on $[0,1]$; here $y=\frac r{4t}\le\frac14$. So
$$(2t)^{2(q-1)}+\gamma\Psi(t-q)\le2^{\Phi(t)}\Bigl(\frac1{4t^2}+1-\frac r{8t}\Bigr)\le2^{\Phi(t)},$$
the last step because $rt\ge2$. $\square$

**Proof of the Statement.** Strong induction on $t$. If $x_t\le1$: then $\alpha^2t\le16L_t$, that is $t\log_2\gamma\le2L_t$. From $\mathcal T(t)\le1+\gamma\mathcal T(t-1)$ we get $\mathcal T(t)<\gamma^t$, so $\log_2\mathcal T(t)<t\log_2\gamma$, and $t\log_2\gamma\le\alpha\sqrt{tL_t}$ is equivalent to $t\log_2\gamma\le8L_t$, which holds. If $x_t>1$: then $t\ge2$, since $x_1=\frac\alpha4\le1$. Apply the definition of $\mathcal T(t)$ with $r=\lceil x_t\rceil$ and the lemma with $\Psi=\mathcal T$. $\square$

**Check.** Exact values $\mathcal S_{\mathrm{DP}}(20)=52896=2^{15.7}$ against $2\sqrt2\sqrt{20\cdot5.32}=29.2$. Referee N102's estimate $\log_2\mathcal S_{\mathrm{DP}}(9283)\approx926.7$ lies below $2\sqrt2\sqrt{9283\cdot14.18}=1026$, while $\log_2\mathcal S_*$ is near $4\sqrt{tL_t}=1451$ there: the program does beat $\mathcal S_*$ on this scale. At $t=9$, $\gamma=2$: $x_9=1.04$, $r=2$, $q=2$, and $\mathcal S_{\mathrm{DP}}(9)\le324+2\cdot127=578$.

**Consequences.** By S3420, $\chi(v)\le k$ gives $\xi(v)\le2^{2\sqrt2\sqrt{kL_k}}\|v\|^2$. By S3421(1), $\chi_C(A)\le s$ gives $\Lambda_C(A)^2\le2^{4\sqrt{sL_s}}2^{-n}\|A\|_F^2$. By S3421(2), a combination $g$ of $s$ $\mathbb Z_4$-quadratic phases has $\max|g|^2\le2^{4\sqrt{sL_s}}\mathbb E|g|^2$.

## S3425: successor S4392

**Verdict.** Part 1 is true. Part 2 is false as sealed: its parentheticals $\beta_{\mathrm{oct}}(1/5)\approx0.341963$, $\beta_{\mathrm{oct}}(1/3)\approx0.291009$, $\beta_{\mathrm{oct}}(1/7)\approx0.320832$ are wrong; the true values are $0.341934$, $0.286500$, $0.320249$. Also the lower end $0.228447$ of the sealed range exceeds $\beta_{\mathrm{oct}}(1/2)=0.2284467$ in the last digit. The four rank bounds of the first tier hold (below). The first-crossing minimality and the four crossings of $n$ are left to the script of S3427.

**Clause 1 of S4392.** $r\ge\lceil(n-k_*+1)/2\rceil$ is S2442(1). The chain: S4391 gives $2\sqrt2\sqrt{r\log_2(2r)}\ge\log_2\mathcal S_{\mathrm{DP}}(r)$; S3420 at $k=r$ gives $\log_2\mathcal S_{\mathrm{DP}}(r)\ge\log_2\xi(D^n_k)$, and the sealed links through $\mathcal S_*$ and the constant $4$. S4301(2) gives the last link for each $p$. The maximum exists: the expression is continuous on $(0,\frac12]$ and tends to $0$ as $p\to0$, since $k_*\ge1$.

**Clause 2.** Fix $c\in(0,\frac12]$, $k=\lfloor cn\rfloor$, $r=\chi(D^n_k)$, $\beta=\beta_{\mathrm{oct}}(c)$. Let $E_n$ be the logarithm of the witness at $p=p^*(c)$; by S4390, $E_n=(\beta-o(1))n$. Positivity: by S4390, $\beta\ge R_{\mathrm{oct}}(c,p_M)=H_2(c)-c\log_2(2+\sqrt3)$, and $H_2(c)\ge2c$ on $[0,\frac12]$ by concavity, so $\beta\ge c(2-\log_2(2+\sqrt3))>0$. From clause 1, $8r\log_2(2r)\ge E_n^2$ for large $n$. If $r\ge n^2$ the claim is immediate, as $\beta<1$. If $r<n^2$ then $\log_2(2r)<2\log_2n+1$, so
$$r\ge\frac{(\beta-o(1))^2n^2}{8(2\log_2n+1)}=\frac{\beta^2}{16+o(1)}\cdot\frac{n^2}{\log_2n}.$$
This contains the sealed $\beta^2/(32+o(1))$.

Range. $\beta'$ of S4390 is positive for $c<p_M$ (there $p^*=p_M>c$) and negative for $c\in(p_M,\frac12)$ (there $p^*<c$). So on $[c_0,\frac12]$, $c_0=\sin^2(\pi/8)<p_M$, the minimum is at an end. Since $c_0<p_M$, $q(c_0)=1-c_0=\cos^2(\pi/8)$, so $\beta(c_0)\ge R_{\mathrm{oct}}(c_0,c_0)=-\log_2\cos^2(\pi/8)=\log_2(4-2\sqrt2)=\beta(\frac12)$. Hence $\log_2(4-2\sqrt2)\le\beta\le\log_2(3-\sqrt3)$ on $[c_0,\frac12]$.

**Clause 3, values.** With $\log_2(2+\sqrt3)=1.89996863$: $\beta(\frac15)=0.72192809-0.37999373=0.34193437$. $\beta(\frac17)=H_2(\frac17)-\frac17(1.89996863)=0.59167277-0.27142409=0.32024868$. For $c=\frac13>c_M^*$: $z=\frac{1/3}{2-\sqrt{17}/3}=0.5327829$, $p^*=0.2336086$, $q=\frac12+s=0.7991952$, and $\beta(\frac13)=0.9182958-\frac13(2.0978402)-\frac23(0.3838545)+0.3233869=0.2864996$.

**Clause 4, four rank bounds.** Only upper bounds on $\mathcal S_{\mathrm{DP}}$ are needed. Use $\mathcal S(t)\le1+2\mathcal S(t-1)$ for $t\le9$, giving $\mathcal S(t)\le2^t-1$, and $\mathcal S(t)\le(2t)^2+2\mathcal S(t-2)$ (the term $r=q=2$) for $t\ge10$:

- odd chain, $t=9,11,\dots,27$: $511,\ 1506,\ 3688,\ 8276,\ 17708,\ 36860,\ 75484,\ 153084,\ 308668,\ 620252$;
- even chain, $t=8,10,\dots,40$: $255,\ 910,\ 2396,\ 5576,\ 12176,\ 25648,\ 52896,\ 107728,\ 217760,\ 438224,\ 879584,\ 1762768,\ 3529632,\ 7063888,\ 14132960,\ 28271696,\ 56549792$.

These match N102's $\mathcal S_{\mathrm{DP}}(10)=910$, $\mathcal S_{\mathrm{DP}}(20)=52896$. By S3420, $\chi(v)\le k$ gives $\xi(v)\le\mathcal S_{\mathrm{DP}}(k)$, so a witness above the bound at $t$ forces $\chi>t$.

Witnesses. Let $a_m=(2+\sqrt3)^m+(2-\sqrt3)^m$, so $a_0=2$, $a_1=4$, $a_{m+1}=4a_m-a_{m-1}$, $a_{13}=27246964$, $a_{26}=a_{13}^2-2=742397047217294$, and $(2+\sqrt3)^m<a_m$. S4301(2) gives $\xi(D^n_k)\ge\binom nk/(2+\sqrt3)^{k_*}$.

- $(66,13)$: $\binom{66}{13}=20448884000160$; witness $>20448884000160/27246964>750000>620252$. So $\chi\ge28$.
- $(91,13)$: $\binom{91}{13}=1917283000904460$; witness $>7\cdot10^7>56549792$. So $\chi\ge41$.
- $(79,26)$: $\binom{79}{26}=518912875687916475612$; witness $>698000>620252$. So $\chi\ge28$.
- $(94,47)$: S4301(2) at $p=\frac12$, $q(\frac12)=\cos^2(\pi/8)$, gives $\xi\ge\binom{94}{47}2^{-94}(4-2\sqrt2)^{94}$. The sequence $\binom{2m}m4^{-m}\sqrt{m+\frac12}$ decreases to $\pi^{-1/2}$ (the ratio of consecutive squares is $\frac{(2m+1)(2m+3)}{(2m+2)^2}<1$), so $\binom{94}{47}2^{-94}\ge(47.5\pi)^{-1/2}\ge2^{-3.6108}$. With $94\cdot0.22844669=21.47399$ the witness exceeds $2^{17.86}>2^{17.74}>217760$. So $\chi\ge25$.

The linear bounds there are $27,27,40,24$, which these strictly exceed. $\square$

Not claimed: that $66,79,91,94$ are first crossings, or the four crossings of $n$ at $426,695,504,1246$. These need $\mathcal S_{\mathrm{DP}}$ up to $1246$ and every smaller $n$; they stay script-only in S3427.

## S3440: successor S4393

**Verdict.** Three sealed phrases are false. (a) "coset of $(\ker(D_\ell|_{U_j})\cap U_j)^\perp$". Example: $n=2$, $\phi_1=|{+}{+}\rangle$, $\phi_\ell=CZ|{+}{+}\rangle$, $B_1=0$, $D=B_\ell=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $U=\langle e_1\rangle$, $g_1(e_1)=X_1$, $\Pi=\frac{I+X_1}2$. Then $\Pi\phi_\ell=\frac1{\sqrt2}|{+}\rangle|0\rangle$ has support $\{x_2=0\}$. Reading $\ker(D|_U)$ as $\ker D\cap U=0$ gives $\mathbb F_2^2$; reading it as the radical $\langle e_1\rangle$ gives $\langle e_2\rangle$, whose cosets are $\{x_1=\text{const}\}$. Both fail. The right space is $(D\,\mathrm{rad})^\perp=\langle e_1\rangle$. (b) "alternating": at $n=1$, $\phi_1=|+\rangle$, $\phi_\ell=|{+i}\rangle$, $D=(1)$, $u^TDu=1$. (c) "symplectic hyperbolic plane": for $D=\begin{pmatrix}0&1\\1&1\end{pmatrix}$, $u_i=e_1$, $u_j=e_2$ the plane has $u_j^TDu_j=1$. The codimension identity and clause 1 are true, including for non-alternating $D$.

Setting of S4270: amplitudes $2^{-n/2}i^{a_j}$ (a global phase is immaterial), $D=B_\ell-B_1$, $R=a_\ell-a_1$, $\zeta_u=\zeta_{\ell,u}=i^{R(u)-R(0)}$. For $U\le\mathbb F_2^n$ put $\mathrm{Rad}(U)=\{u\in U:u^TDw=0\ \forall w\in U\}$, $K(U)=\ker D\cap U\subseteq\mathrm{Rad}(U)$, $T(U)=D\,\mathrm{Rad}(U)$, $t(U)=\dim T(U)$. By rank-nullity $t(U)=\dim\mathrm{Rad}(U)-\dim K(U)$, and $\dim\mathrm{Rad}(U)=\dim U-\mathrm{rk}(D|_{U\times U})$ for any bilinear form.

**Projectors.** $u\mapsto g_1(u)$ is an injective homomorphism into $H_{\phi_1}$: the product $g_1(u)g_1(u')$ lies in $H_{\phi_1}$ with $X$-part $u\oplus u'$, and the element with given $X$-part is unique. So $H_U$ is abelian, $-I\notin H_U$, and its joint eigenspaces are the images of $\Pi_\varepsilon=2^{-j}\sum_{u\in U}\varepsilon(u)g_1(u)$, $\varepsilon$ a $\pm1$ character of $U$, $j=\dim U$. Each has rank $2^{n-j}$, since $g_1(u)$ is traceless for $u\ne0$. The branch projector of S2360 for a basis $u_1,\dots,u_j$ is $\Pi_\varepsilon$ with $\varepsilon(u_i)=1$ for $i<j$, $\varepsilon(u_j)=-1$.

**Clause 1 of S4393.** Subtracting the defining identities of $a_\ell,a_1$ gives $R(u\oplus w)\equiv R(u)+R(w)-R(0)+2u^TDw$ mod $4$, hence
$$\zeta_{u\oplus w}=\zeta_u\zeta_w(-1)^{u^TDw}.\tag{2}$$
By S4270(1), $\langle x|\Pi_\varepsilon\phi_\ell\rangle=\langle x|\phi_\ell\rangle\,2^{-j}S(x)$ with $S(x)=\sum_{u\in U}h(u)(-1)^{x\cdot Du}$, $h=\varepsilon\zeta$. By (2), $h(u\oplus w)=h(u)h(w)(-1)^{u^TDw}$. Substituting $u\mapsto u\oplus w$ in $|S(x)|^2=\sum_{u,w}h(u)\overline{h(w)}(-1)^{x\cdot D(u\oplus w)}$ gives
$$|S(x)|^2=\sum_{u\in U}h(u)(-1)^{x\cdot Du}\sum_{w\in U}(-1)^{u^TDw}=2^j\sum_{u\in\mathrm{Rad}(U)}h(u)(-1)^{x\cdot Du}.$$
On $\mathrm{Rad}(U)$, $h$ is multiplicative by (2), and $h(u)^2=\zeta_u^2=(-1)^{u^TDu}=1$ by S4270(1). So $u\mapsto h(u)(-1)^{x\cdot Du}$ is a $\pm1$ character of $\mathrm{Rad}(U)$, and $|S(x)|^2$ is $2^j|\mathrm{Rad}(U)|$ if it is trivial, $0$ otherwise.

If $h\ne1$ somewhere on $K(U)$, then the character is nontrivial for all $x$, and $\Pi_\varepsilon\phi_\ell=0$. If $h\equiv1$ on $K(U)$, then $h=(-1)^{\lambda\circ D}$ on $\mathrm{Rad}(U)$ for a linear $\lambda:T(U)\to\mathbb F_2$, and the support is $A=\{x:x\cdot y=\lambda(y)\ \forall y\in T(U)\}$. This is a nonempty coset of $T(U)^\perp$, of codimension $t(U)$. Summing $|\langle x|\Pi\phi_\ell\rangle|^2=2^{-n-j}|\mathrm{Rad}(U)|$ over $A$ gives $\|\Pi_\varepsilon\phi_\ell\|^2=2^{\dim K(U)-j}$. In the example of (a): $t=1$, norm$^2$ $\frac12$, as computed there.

$\Pi_\varepsilon\phi_\ell$ is a scalar multiple of a stabilizer state: $\Pi_\varepsilon$ is a product of $\frac12(I\pm g_1(u_i))$, and each such factor sends a stabilizer state $\psi$ to $0$ or to a scaled stabilizer state. If the Pauli commutes with $H_\psi$ it lies in $\pm H_\psi$ and $\psi$ is an eigenvector; otherwise the index-$2$ centralizer in $H_\psi$ together with $\pm$ the Pauli is a stabilizer group of the image (S2301's Description; S4270 is the one-step case).

**Clause 2.** $t(U)\le\dim\mathrm{Rad}(U)\le j$. For $u\in\mathrm{Rad}(U)$, $w\in U$: $w\cdot Du=0$, so $T(U)\subseteq U^\perp$ and $t(U)\le n-j$. On $\mathrm{im}D$ the form $\langle Da,Db\rangle=a^TDb$ is well defined and nondegenerate, of dimension $\rho=\mathrm{rk}D$. $T(U)$ is totally isotropic for it, so $T\subseteq T^\perp$ and $2\dim T\le\dim T+\dim T^\perp=\rho$.

**Clause 3, healing.** (i) Let $U=U'\oplus\langle y\rangle$ and $r\in\mathrm{Rad}(U')$ with $r^TDy=1$. If $w=w'+\epsilon y\in\mathrm{Rad}(U)$ with $w'\in U'$, pairing with $r$ gives $\epsilon=0$. So $\mathrm{Rad}(U)=\{w\in\mathrm{Rad}(U'):w^TDy=0\}$, of dimension one less, and $K(U)=K(U')$ as $K(U)\subseteq\mathrm{Rad}(U)\subseteq U'$. Thus $t(U)=t(U')-1$. (ii) Let $U''\le U$, $u\in\mathrm{Rad}(U'')\setminus\ker D$, $y\in U$, $u^TDy=1$. If $Du=Dw$ with $w\in\mathrm{Rad}(U)$ then $1=u^TDy=w^TDy=0$; so $Du\notin T(U)$, while $Du\in T(U'')$. A functional $x\cdot v$ is constant on a coset of $W^\perp$ iff $v\in W$. So $x\cdot Du$ is constant on the support for $U''$ and not for $U$. (iii) The Gram matrix of $(u,y)$ is $\begin{pmatrix}0&1\\1&a\end{pmatrix}$, $a=y^TDy$: nondegenerate, and alternating iff $a=0$. Example of (a) with $U'=\langle e_1\rangle$, $y=e_2$: $t$ falls from $1$ to $0$ and $\|\Pi\phi_\ell\|^2=\frac14=2^{0-2}$. $\square$

S3785 gives the support flat in the form "$S_{l,U}\tau_j=\varpi^{2k-r}\phi$" for the trivial $\varepsilon$; the proof above is independent and also covers every $\varepsilon$ and clauses 2, 3.

## S3443: successor S4394

**Verdict.** (1) is S3420, verbatim in the bound; "constant 6" misquotes S2301, whose constant for $\xi$ is $12$. (2) is true, and needs no regime hypothesis (Theorem A below). (3) has a hypothesis no card defines: "anti-commutation graph" occurs only on this card, and S2523 bounds $\xi$ of a tree cluster by a support union, not the dimension of a code, so it supplies no base bound for block elimination. Yet all three constants hold without it: $4$ and $4\sqrt{\log_2(\sqrt2+1)}>4$ by Theorem A, and $2\sqrt2$ on Regime I/II runs by Theorem B. Note that $4,\ 2\sqrt2,\ 4\sqrt{\log_2(1+\sqrt2)}$ are exactly $2\sqrt{2\log_2\gamma}$ at the branching factors $\gamma=4,\ 2,\ 3+2\sqrt2$: they are what adaptive $r$ gives with the pair bound $(2t)^{2(q-1)}$. Since the sealed hypothesis is meaningless I propose outcome B, with the precise theorems as S4394.

**Reading of norms.** With $|v_g\rangle=\sum_xg(x)|x\rangle$ and $\|g\|_2^2=\sum_x|g(x)|^2$, or with $|v_g\rangle=2^{-n/2}\sum_xg(x)|x\rangle$ and $\|g\|_2^2=\mathbb E_x|g(x)|^2$, one has $\|v_g\|=\|g\|_2$ and $\|g\|_\infty\le\Lambda_{\mathrm{fs}}(v_g)$: every full-support state has $|\langle x|\psi\rangle|=2^{-n/2}$. The mixed reading makes the sealed bound false ($g=1$), so it is excluded.

**Ingredients.** $t(\psi)$ is the support codimension and $\Lambda_{\mathrm{fs}}$ is as in S4271. All are the content of S4271's proof (route 05 Properties 2 to 4), and each is short.

- (F1) $\Lambda_{\mathrm{fs}}(\psi)^2\le2^{t(\psi)}$. This is S4271(2) at $s=1$.
- (F2) If $g$ is a Hermitian Pauli and $Q_g\psi\ne0$, then $Q_g\psi/\|Q_g\psi\|$ is a stabilizer state of codimension at most $t(\psi)+1$. If $g$ commutes with $H_\psi$, then $Q_g\psi=\psi$. Otherwise the new phase-free group is $G^0\sqcup\bar gG^0$ with $G^0\le G_\psi$ of index $2$, and its intersection with $\mathcal Z_n$ has size at most $2|G_\psi\cap\mathcal Z_n|$.
- (F3) If a stabilizer code $\mathcal C$ of dimension $d$ contains a stabilizer state $\psi$ with $t(\psi)\le t_0$, then $\Lambda_{\mathrm{fs}}(w)^2\le2^{t_0}d\|w\|^2$ for $w\in\mathcal C$. Indeed $H_{\mathcal C}\le H_\psi$ has index $d$; the $d$ characters of $H_\psi$ trivial on $H_{\mathcal C}$ are realised by Paulis $P$, and the $P\psi$ are an orthonormal basis of $\mathcal C$ with $t(P\psi)=t(\psi)$. Apply (F1) and Cauchy-Schwarz.
- (F4) Clustering, as in S3420's proof. Let $\phi_1,\dots,\phi_t$ be stabilizer states, $2\le r\le t$, $\eta=(2t)^{-1}$. Start from the singletons. While no cluster has size $\ge r$ and two cluster codes have $\|P_aP_b\|_{\mathrm{op}}\ge\eta$, merge them by S2300(2). By induction a cluster of size $q$ lies in a code of dimension at most $(2t)^{2(q-1)}$. The run ends either at a first cluster of size $q\in[r,\min(t,2r-2)]$ (a *stop*), or with all clusters of size $\le r-1$ and all $\|P_aP_b\|_{\mathrm{op}}<\eta$ (*terminal*).

**Block step.** Let $v=\sum_jc_j\phi_j$, let $\mathcal C$ be a code of dimension at most $D$ containing $\phi_j$, $j\in I$, with one of them of codimension $\le t_0$, and let $H$ be its stabilizer group, $P=\mathbb E_{g\in H}g$, $Q_g=\frac{I-g}2$. Suppose $\Lambda_{\mathrm{fs}}(Q_gv)^2\le\kappa\|Q_gv\|^2$ for all $g\in H$. As $I-P=2\mathbb E_gQ_g$ and $\mathbb E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$, Jensen gives $\Lambda_{\mathrm{fs}}((I-P)v)\le\sqrt{2\kappa}\|(I-P)v\|$. With (F3) on $Pv$ and Cauchy-Schwarz,
$$\Lambda_{\mathrm{fs}}(v)^2\le(2^{t_0}D+2\kappa)\|v\|^2.\tag{3}$$

**Terminal step.** In the terminal case with all codimensions $\le t_0$, let $v_a$ be the sum over cluster $a$, $h\le t$ clusters. Then $|\langle v_a,v_b\rangle|\le\eta\|v_a\|\|v_b\|$, so $\|v\|^2\ge(1-(h-1)\eta)\sum_a\|v_a\|^2\ge\frac12\sum_a\|v_a\|^2$. With (F3), $d_a\le(2t)^{2(r-2)}$ and Cauchy-Schwarz,
$$\Lambda_{\mathrm{fs}}(v)^2\le2^{t_0}\Bigl(\sum_ad_a\Bigr)\Bigl(\sum_a\|v_a\|^2\Bigr)\le2^{t_0}\,t\,(2t)^{2(r-2)}\cdot2\|v\|^2=2^{t_0}(2t)^{2r-3}\|v\|^2.\tag{4}$$

**Theorem A.** For $s\ge0$, $t_0\ge0$ and any $s$ stabilizer states of codimension $\le t_0$ with any coefficients, $\Lambda_{\mathrm{fs}}(v)^2\le2^{t_0}\mathcal B_{\mathrm{DP}}(s)\|v\|^2$. By S4391, $\Lambda_{\mathrm{fs}}(v)^2\le2^{t_0}2^{4\sqrt{sL_s}}\|v\|^2$ for $s\ge1$.

*Proof.* Induction on $s$, for all $t_0$ together. $s=0$ is empty; $s=1$ is (F1). Let $s\ge2$; we show each option in the definition of $\mathcal B_{\mathrm{DP}}(s)$ is valid. Take a stop with cluster $I$ of size $q$, or the single-state option $I=\{1\}$, $q=1$, $D=1$, $\mathcal C=\mathbb C\phi_1$. For $g\in H$ and $j\in I$, $Q_g\phi_j=0$. By (F2), $Q_gv$ is a combination of at most $s-q$ stabilizer states of codimension $\le t_0+1$; pad with zero coefficients to exactly $s-q$. The induction hypothesis gives $\kappa=2^{t_0+1}\mathcal B_{\mathrm{DP}}(s-q)$, and (3) gives $2^{t_0}(D+4\mathcal B_{\mathrm{DP}}(s-q))$. The terminal case is (4). $\square$

At $t_0=0$ this is S3443(2), for every decomposition; and it strengthens S3442's $4\sqrt2$ to $4$. S3443's bullets 1 and 2 of (3) follow, as $4\sqrt{\log_2(1+\sqrt2)}=4.51>4$.

**Theorem B (Regime I/II runs).** Put $x_t=\sqrt{t/(2L_t)}$, which exceeds $1$ for $t\ge9$, and $r_t=\lceil x_t\rceil$. Define classes $\mathcal E_t$ of lists $(c_j,\phi_j)_{j\le t}$ of full-support states. For $t\le8$, $\mathcal E_t$ is all lists. For $t\ge9$, a list is in $\mathcal E_t$ if a run of (F4) with $r=r_t$ is terminal, or stops at a cluster $I$ of size $q$ in a code $\mathcal C$ such that for each $g\in H_{\mathcal C}$: every $\phi_\ell$, $\ell\notin I$, is in Regime I or II of S4270 for $g$, and the list of $Q_gv$ obtained from S4270(2), padded to length $t-q$, is in $\mathcal E_{t-q}$. Then every list in $\mathcal E_t$ has $\Lambda_{\mathrm{fs}}(v)^2\le2^{2\sqrt2\sqrt{tL_t}}\|v\|^2$.

*Proof.* Let $\Phi(t)=2\sqrt2\sqrt{tL_t}$. For $1\le t\le8$, S4271(2) gives $\frac{4^t-1}3<2^{2t}$, and $2t\le\Phi(t)$ since $t\le2L_t$ on this range. For $t=0$ the sum is empty. Let $t\ge9$. A terminal run gives $(2t)^{2r_t-3}\le2^{\Phi(t)}$ by (4) and the arithmetic lemma of S4391 with $\gamma=2$. At a stop: each $g\in H_{\mathcal C}$ is $g_i(u)$ for $i\in I$, since $H_{\mathcal C}\le H_{\phi_i}$. In Regimes I and II, $Q_g\phi_\ell$ is $0$, $\phi_\ell$, or a scalar times a full-support state, by S4270(2). So $\kappa=2^{\Phi(t-q)}$ by induction, and (3) at $t_0=0$ gives $(2t)^{2(q-1)}+2\cdot2^{\Phi(t-q)}$, which is at most $2^{\Phi(t)}$ by the same lemma with $\Psi=2^\Phi$. $\square$

Reading: "trajectory encounters only support-preserving transitions" is taken tree-wide at the stop sizes $r_t$, as referee N79 reads S2383. A run with other stop sizes, or a first-step-only hypothesis, gives no bound by this proof. That is why bullet 3 of (3) appears here only as Theorem B.

## S3444: outcome A

**Definitions.** $\mathrm{fs}(\psi)$ is the least number of full-support stabilizer states with $\psi$ in their span, $\mathrm{fs}^{\mathrm{real}}$ the same with real phases (S2303(3)). Since every full-support state is a global phase times $2^{-n/2}i^{a}$ with $a$ a $\mathbb Z_4$-quadratic phase (S2303(2)), a function $g$ with $\mathrm{fs}(v_g)=s$ is a linear combination of $s$ $\mathbb Z_4$-quadratic phases.

**Part 1.** Read $\|g\|_2^2=\mathbb E_x|g|^2$. S3421(2) gives $\max|g|^2\le\mathcal B_{\mathrm{DP}}(s)\mathbb E|g|^2\le2^{4\sqrt{2s\log_2(2s)}}\mathbb E|g|^2$, and $4\sqrt{2sL_s}=4\sqrt2\sqrt{sL_s}$. If instead $\|g\|_2^2=\sum_x|g|^2$, then the left side is at most $1$ and the claim is trivial. The second display is the logarithm of the first.

**Part 2.** Let $s=\mathrm{fs}(|0^n\rangle)$ and $g=\mathbf 1[x=0^n]$. Then $\max|g|^2=1$, $\mathbb E|g|^2=2^{-n}$, and S3421(2) gives $2^n\le\mathcal B_{\mathrm{DP}}(s)$. By S4391, $n\le4\sqrt{sL_s}$, that is $sL_s\ge n^2/16$. (Part 1's exponent gives only $sL_s\ge n^2/32$, which reaches $1/64$.) If $s\ge2n^2$, then $s\ge\frac{n^2}{32\log_2(2n)}$ as $\log_2(2n)\ge1$. If $s<2n^2$, then $L_s=\log_2(2s)<\log_2(4n^2)=2\log_2(2n)$, so $s\ge\frac{n^2}{16L_s}>\frac{n^2}{32\log_2(2n)}$. The real rank obeys $\mathrm{fs}^{\mathrm{real}}\ge\mathrm{fs}$ by S2303(3), and equals $R_2(\mathrm{AND}_n)$ there. The linear terms are S2385: $\mathrm{fs}\ge\frac n3+1$, $\mathrm{fs}^{\mathrm{real}}\ge\frac n2+1$, and integrality gives the ceilings. $\square$

Checks. $n=1$: $\mathrm{fs}=2=\lceil\frac13\rceil+1$. $n=2$: $(1-(-1)^{x_1x_2})/2=\mathbf 1[x=11]$ gives $\mathrm{fs}(|0^2\rangle)=2$. The coefficient comparison: $288/32=9$ against S2303(3).

Slips in the sealed prose, none in an inequality. "Applying Part 1" is not the route: Part 1 alone gives $1/64$, and S4391 is needed. The linear bounds are in S2385, not in S2322, S2324. "The asymptotic $1/64$ bound of S2384 and S2385" is in S3421(2); S2385 has $1/144$ and S2384 has none.

## S3519: outcome B, no new card

**Clause 1.** The number of support flats $L=1$ and $t=0$ are immediate, and S4202(1) gives heredity. The rest fails as text. $D_{\mathrm{fs}}$ is defined on no card, and S0420 contains no bound $\min(m^L,(L+1)m\log_2m)$. Read as the clearing depth of the fixed relation without independence, the bound is false. Take $n=5$, $k=1$, $B=0$, $M=\chi(W_5)=3$ (S0030), so $2M-1=5$. On $\mathbb F_2^3$, $\sum_{j\le3}(-1)^{z_j}=2(-1)^{e_2(z)}+(-1)^{e_1(z)}$ (check on weights $0,1,2,3$: $3,1,-1,-3$), so
$$F_{0,1}=2(-1)^{e_2(z_1,z_2,z_3)}+(-1)^{z_1+z_2+z_3}+(-1)^{z_4}+(-1)^{z_5}.$$
With $\psi=(-1)^{z_4}$, $\ell=z_4\oplus z_5$: $\;2\psi i^{[\ell]}=(1+i)\psi+(1-i)\psi(-1)^{\ell}$. Adding $\lambda$ times this relation for $\lambda=\varpi^{-N}$ gives five full-support terms, $M'=5\le2M-1$, with coefficient $2\lambda$ of valuation $2-N$. So the depth is at least $N-2$, unbounded, against $5\log_25<12$. The true core is S4202: clause 2 for $a_{\max}$ on every subflat, with the S2107 clause; clause 3 for independent terms.

**Clause 2.** True, and held piecewise by live cards: $\Delta_S=(-2)^k\Pi_S^{(-)}$ is S3504; the value $(-2)^ki^{q_B(\mathbf 1_S)}$ at $z=0$ with $v_\varpi=2k$ is S3502(2); the donor valuation is S3506(2); the cancellation is S3515(2); the unit value on $\{0\}\times\mathbb F_2^{\bar S}$ is S3504(2); covering is S3518(1). Shift-annihilation on all of $\mathbb F_2^n$ is immediate from S3504(2), since the value there does not depend on $z_{\bar S}$; S3518(2) states it on $\{0\}^S\times\mathbb F_2^{\bar S}$. The head's $M'\le3M-1$ is S4284(3).
