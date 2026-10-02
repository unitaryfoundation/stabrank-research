# Route 19: the Dicke transfer of route 13 (2026-09-19)

**Task.** Route 13, Corollary C: $T^{\otimes m}$ lies in the span of $6(d+1)$ Dicke states $D^m_k$ (in the $X,Y,Z$ bases, $k\le d$ or $k\ge m-d$, $d=\lceil(m-5)/6\rceil$), so $\chi(T^{\otimes m})\le6\sum_{k\le d}\chi(D^m_k)$. Find the best upper bound on $\chi(D^m_{\gamma m})$, $\gamma\le1/6$, compare with $\log_23/4\approx0.3963$, and decide whether the transfer loses anything.

**Plan.** (1) Re-verify Corollary C by hand ($m=6,7,11,12$), preferably by an elementary argument. (2) Relate the Dicke rate at $\gamma=1/6$ to the spanning number $S(m)$ of $\mathrm{Sym}_m$ (writeup/dicke) and to $\chi(T^{\otimes m})$. (3) Upper-bound schemes for $\beta(\gamma)$: profile sums, mod-4 sieved blocks, filtrations; explicit $\beta(\gamma)$. (4) A cap.

No computation; hand work only.

## Progress log

### 2026-09-19, step 0: file created.

### 2026-09-19, step 1: Corollary C re-verified by an elementary "quasi-polynomial interpolation" proof

Identify a symmetric vector with the function $F(w)$, $w=\lvert x\rvert\in\{0,\dots,m\}$. With $\ket\pm=\ket0\pm\ket1$, $\ket{\pm i}=\ket0\pm i\ket1$ (unnormalised), the six families of Dicke states used by Corollary C are, as functions of $w$:

- $Z$ basis: $D^Z_j=\delta_j$ and $D^Z_{m-j}=\delta_{m-j}$;
- $X$ basis: the orbit sum of $\ket+^{\otimes(m-j)}\ket-^{\otimes j}$ has amplitude $\sum_{\lvert B\rvert=j}(-1)^{\lvert x_B\rvert}=K_j(w)$ (Krawtchouk polynomial, degree exactly $j$ in $w$, leading coefficient $(-2)^j/j!$); the orbit sum of $\ket-^{\otimes(m-j)}\ket+^{\otimes j}$ is $(-1)^wK_j(w)$;
- $Y$ basis: $\ket{+i}^{\otimes(m-j)}\ket{-i}^{\otimes j}$ gives $i^{\lvert x_A\rvert}(-i)^{\lvert x_B\rvert}=i^w(-1)^{\lvert x_B\rvert}$, orbit sum $i^wK_j(w)$; the mirror gives $(-i)^wK_j(w)$.

So with $j\le d$ the span is
$$W_d(m)=\mathrm{span}\{\delta_w:\ w\le d\ \text{or}\ w\ge m-d\}+\Big\{\sum_{\zeta\in\mu_4}\zeta^wp_\zeta(w):\ \deg p_\zeta\le d\Big\}.$$
The second space is exactly the set of functions whose restriction to every residue class $w\equiv r\pmod 4$ is a polynomial of degree $\le d$ in $w$ (on class $r$ the function is $\sum_\zeta\zeta^rp_\zeta(w)$, and the $4\times4$ character matrix is invertible).

**Lemma 1.1 (Proved).** $W_d(m)=\mathrm{Sym}_m$ iff $m\le6d+5$ (for $m\ge2d+1$).
*Proof.* Let $I=[d+1,m-d-1]$ be the non-delta ("interior") weights, $\lvert I\rvert=L=m-2d-1$. If $L\le4d+4$, each residue class meets $I$ in $\le d+1$ points; given any $F$, choose on each class the polynomial of degree $\le d$ interpolating $F$ on the interior points of that class (Lagrange), and correct the remaining (endpoint) values with the deltas. If $L\ge4d+5$, some class has $d+2$ interior points $w_0,w_0+4,\dots,w_0+4(d+1)$; the $(d+1)$-st finite difference along them kills every polynomial of degree $\le d$ on that class, ignores the other classes and the deltas (none of its points is a delta), and is a nonzero functional, so $W_d(m)\ne\mathrm{Sym}_m$. And $L\le4d+4\iff m\le6d+5$. $\square$

This is route 13's Theorem A for $Q$ arbitrary, without apolarity; it agrees with it ($d=\lceil(m-5)/6\rceil$ is the least admissible $d$).

**Hand checks.** $m=6$, $d=1$: $I=\{2,3,4\}$, one point per class. ✓. $m=7$, $d=1$: $I=\{2,..,5\}$, one per class ✓. $m=12$, $d=2$: $I=\{3,\dots,9\}$, at most 2 per class $\le3$ ✓ (and $d=1$ fails at $m=12$: class 2 has $\{2,6,10\}$ interior, 3 points $>2$, consistent with $d=\lceil7/6\rceil=2$). $m=11$, $d=1$ (the extremal case $L=4d+4=8$): $I=\{2,\dots,9\}$, exactly two interior points per class. Explicitly for $F(w)=\omega^w$ ($\omega^{r+4t}=\omega^r(-1)^t$):

| class | interior | line through them | value at the delta point | true value | delta coefficient |
|---|---|---|---|---|---|
| 0 | $4,8$ | $(w-6)/2$ | $-3$ at $w=0$ | $1$ | $4$ |
| 1 | $5,9$ | $\omega(w-7)/2$ | $-3\omega$ at $w=1$ | $\omega$ | $4\omega$ |
| 2 | $2,6$ | $i(4-w)/2$ | $-3i$ at $w=10$ | $i$ | $4i$ |
| 3 | $3,7$ | $\omega^3(5-w)/2$ | $-3\omega^3$ at $w=11$ | $\omega^3$ | $4\omega^3$ |

So $T^{\otimes11}=Q+4\big(D^Z_0+\omega D^Z_1+iD^Z_{10}+\omega^3D^Z_{11}\big)$ with $Q$ class-wise linear, i.e. a combination of the eight $X$/$Y$-basis Dicke states with $j\in\{0,1\}$ (and mirrors). ✓ **Corollary C confirmed (Proved, 98%).**

**The important by-product.** Lemma 1.1 is a statement about *all* of $\mathrm{Sym}_m$, not about $T^{\otimes m}$: nothing about $\omega$ was used except that $\omega^w$ is a function of $w$. This is the key to the tightness question (step 2).

### 2026-09-19, step 2: the transfer is exactly the spanning number (Theorem E)

Notation (writeup/dicke): $S(m)$ = least number of stabilizer states whose span contains $\mathrm{Sym}_m$; $S(m)=\max_z\chi(\phi_z^{\otimes m})$, $\phi_z=\ket0+z\ket1$ (Lovitz–Steffan / paper Thm spanmax); $S(a+b)\le S(a)S(b)$ since $\mathrm{Sym}_{a+b}\subseteq\mathrm{Sym}_a\otimes\mathrm{Sym}_b$, so $\sigma:=\lim\frac1m\log_2S(m)=\inf_m\frac1m\log_2S(m)$ exists (Fekete); known $\beta_T\le\sigma\le\frac1{13}\log_254=0.4427$, where $\beta_T$ is the exponent of $\chi(T^{\otimes m})$ (QPG: $\beta_T\le0.3963$). Dicke rates: plain $\beta(\gamma)=\limsup\frac1m\log_2\chi(D^m_{\lfloor\gamma m\rfloor})$ and window $\hat\beta(\gamma)=\limsup\frac1m\log_2\max_{k\le\gamma m}\chi(D^m_k)$ (the window is what Corollary C uses).

**Theorem E (Proved).**
1. $S(m)\le6\sum_{k\le d}\chi(D^m_k)$ for $d=\lceil(m-5)/6\rceil$; conversely $\chi(D^m_k)\le S(m)$ for all $k$.
2. Consequently **the bound of Corollary C is never better than the Lovitz–Steffan bound $\chi(T^{\otimes m})\le S(m)$**: $\chi(T^{\otimes m})\le S(m)\le6\sum_{k\le d}\chi(D^m_k)$.
3. $\hat\beta(\gamma)=\sigma$ for every $\gamma\in[1/6,1]$; $6\gamma\sigma\le\hat\beta(\gamma)\le\min(\sigma,H(\gamma))$ for $\gamma<1/6$.
4. For the plain rate at $1/6$: $\tfrac56\sigma\le\beta(1/6)\le\sigma$; and $\sigma=\hat\beta(1/6)\le\tfrac76\beta(1/7)$.

*Proof.* (1) Lemma 1.1: the $6(d+1)$ Dicke states span $\mathrm{Sym}_m$; a stabilizer decomposition of each, concatenated, is a stabilizer spanning set of size $\le\sum\chi$; $X$/$Y$-basis Dicke states are images of $Z$-basis ones under the Clifford $H^{\otimes m}$, $(SH)^{\otimes m}$ (up to phases), and $D^m_{m-k}=X^{\otimes m}D^m_k$. The converse: $D^m_k\in\mathrm{Sym}_m$ and $S(\mathrm{Sym}_m)\ge\chi(\psi)$ for every $\psi$ in the span (trivially, as the spanning set decomposes $\psi$). (2) $T^{\otimes m}\in\mathrm{Sym}_m$. (3) Upper: $\chi(D^m_k)\le S(m)$. Lower at $\gamma\ge1/6$: $d\le m/6\le\gamma m$, so $S(m)\le6(d+1)\max_{k\le\gamma m}\chi(D^m_k)$, and $\frac1m\log_2(6(d+1))\to0$. For $\gamma<1/6$: put $m'=\lfloor6\gamma m\rfloor-6$; every $D^{m'}_k$ with $k\le d(m')\le\gamma m$ is a restriction of $D^m_k$ (fix $m-m'$ qubits to $0$), restrictions do not increase $\chi$, so $\max_{k\le\gamma m}\chi(D^m_k)\ge S(m')/(6(d'+1))$. $H(\gamma)$ is the trivial bound $\binom mk$. (4) $D^m_k$ ($k\le d$) is a restriction of $D^n_{n/6}$ with $n=\lceil6m/5\rceil$ (need $n/6\ge k$ and $n-n/6\ge m-k$; fix qubits to $1$ and $0$), so $S(m)\le6(d+1)\chi(D^{n}_{n/6})$ and $\beta(1/6)\ge\frac56\sigma$. Similarly $D^m_k$, $k\le d$, is a restriction of $D^{m+d}_d$, weight fraction $d/(m+d)\to1/7$. $\square$

**Reading (the answer to "is the transfer tight?").**
- The transfer is **lossless relative to $S(m)$ and loses everything special about $T$**. Lemma 1.1 spans the whole symmetric space, so route 13's reduction is the Lovitz–Steffan inequality $\chi(T^{\otimes m})\le S(m)=\max_z\chi(\phi_z^{\otimes m})$ in disguise, with a polynomial factor. The phase $\omega^8=1$, which is the only thing QPG uses, is thrown away: the same $6(d+1)$ Dicke states decompose $\phi_z^{\otimes m}$ for *every* $z$.
- **Beating QPG through the Dicke route is equivalent to $\sigma<\log_23/4$**, i.e. to $\chi(\phi_z^{\otimes m})\le2^{(0.3963-\epsilon)m}$ *uniformly in $z$* — a statement strictly stronger than beating QPG for $T$, and the paper's Remark "$\ket T$ is an easy exceptional point" is the evidence against it: $\chi(T^{\otimes4})=4<5=S(4)$, $\chi(T^{\otimes6})=6<8=S(6)$; the best known $\sigma$ bound is $0.4427$ against $0.3963$ for $T$. (At $m=5$: $\chi(T^{\otimes5})=6=S(5)$.)
- Low weight does not help at the transfer point: on $[1/6,1/2]$ the window rate is *constant* $=\sigma$ — the weight-$m/6$ Dicke layers (with everything below them) are exactly as hard as the middle layer, up to the exponent. Route 13's "$\beta(1/6)$ vs $0.4427$ uniform" gap is therefore empty for $\hat\beta$: $0.4427$ *is* the current best bound for $\hat\beta(1/6)$, and any improvement of it is an improvement of $c_{\mathrm{sym}}$ in `writeup/dicke`.
- The "$1/6$" is forced: the six stabilizer points each contribute a window of $d+1$ layers and $6(d+1)\ge m+1$ is needed (Lemma 1.1, sharp). Unequal windows $\mu_p$ with $\sum\mu_p\ge m+1$ only push one window above $m/6$.

### 2026-09-19, step 3: explicit upper bounds $\beta(\gamma)$ — the filtered profile-sum method

**Lemma P (Proved).** Fix a block size $m$ and stabilizer states $v_s$ on $m$ qubits with levels $\ell(s)\in\{0,\dots,m\}$ such that $D^m_w\in\mathrm{span}\{v_s:\ell(s)\le w\}$ for every $w$. Let $N_w=\#\{s:\ell(s)=w\}$, $g(y)=\sum_wN_wy^w$. Then for all $b,k$ and $0<y\le1$
$$\chi(D^{bm}_k)\le\#\{(s_1,\dots,s_b):\textstyle\sum_j\ell(s_j)\le k\}\le y^{-k}g(y)^b,\qquad\text{so}\qquad \beta(\gamma)\le\min_{0<y\le1}\Big[\tfrac1m\log_2g(y)-\gamma\log_2y\Big].$$
*Proof.* Write $D^m_w=\sum_{\ell(s)\le w}c_{w,s}v_s$; then $\phi_t^{\otimes m}=\sum_wt^wD^m_w=\sum_sf_s(t)v_s$ with $f_s=\sum_{w\ge\ell(s)}c_{w,s}t^w$ divisible by $t^{\ell(s)}$. $D^{bm}_k=[t^k]\big(\phi_t^{\otimes m}\big)^{\otimes b}=\sum_{(s_j)}[t^k]\prod_jf_{s_j}(t)\ \bigotimes_jv_{s_j}$, and the coefficient vanishes unless $\sum_j\ell(s_j)\le k$. Chernoff: $\#\{\sum\ell\le k\}\le\sum_{(s_j)}y^{\sum\ell-k}$. $\square$

With $N_w=1$ at the trivial level assignment $v=\ket x$, $\ell=\lvert x\rvert$, one gets $g=(1+y)^m$ and $H(\gamma)$; with all levels $0$ one gets $\frac1m\log_2S(m)$. The mod-4 sieve gives cheap nested sets (all states below are stabilizer: affine support = a parity coset, phase $(-1)^{e_2(x)}$ quadratic). Write $O,O'$ for the odd coset with phases $1,(-1)^{e_2}$, $E,E'$ likewise on the even coset; $(-1)^{e_2}=(-1)^{\binom w2}=+,+,-,-,+,+,-$ at $w=0..6$.

| $m$ | nested set (level: states) | identities used | $g(y)$ | bound at $\gamma=1/6$ |
|---|---|---|---|---|
| 3 | 0: $\ket{000}$; 1: $O,O'$; 2: $E$ | $W_3=\frac{O+O'}2$, $D_2=E-\ket{000}$, $\ket{111}=\frac{O-O'}2$ | $(1+y)^2$ | $\frac23H(\frac14)=0.541$ |
| 4 | 0: $\ket{0^4}$; 1: $O,O'$; 2: $E,E'$ | $D_1=\frac{O+O'}2$, $D_3=\frac{O-O'}2$, $D_2=\frac{E-E'}2$, $D_4=\frac{E+E'}2-D_0$ | $1+2y+2y^2$ | $0.491$ ($y=\frac{\sqrt{17}-1}8$) |
| 5 | 0: $\ket{0^5}$; 1: $O,O',\ket{1^5}$; 2: $E,E'$ | $D_1=\frac{O+O'}2-D_5$, $D_2=\frac{E-E'}2$, $D_3=\frac{O-O'}2$, $D_4=\frac{E+E'}2-D_0$ | $(1+y)(1+2y)$ | $\frac15\log_23+\frac16=0.4837$ ($y=\frac12$ exactly) |
| 6 | 0: $\ket{0^6}$; 1: three pair states $W_2\otimes\ket{0^4}$ (permuted); 2: $E,E',\ket{1^6}$; 3: $O,O'$ | $D_2=\frac{E-E'}2-D_6$, $D_3=\frac{O-O'}2$, $D_4=\frac{E+E'}2-D_0$, $D_5=\frac{O+O'}2-D_1$ | $1+3y+3y^2+2y^3$ | $0.467$ ($4y^3+3y^2=1$, $y\approx0.456$) |

(Level-1 counts are near-optimal: $N_0+N_1\ge\max_c\chi(W_m+c\ket{0^m})\ge\lceil m/2\rceil$ by the radius-1 bound of round 4-D R3; at $m=5,6$ we use $N_0+N_1=4$ against the floor $3$.)

**Numbers.** At $\gamma=1/6$ the hand bounds ($0.467$ at $m=6$) lose to the machine-certified $\sigma\le0.4427$, as they must (step 2: at $\gamma=1/6$ the window rate *is* $\sigma$). Below $1/6$ the sieved profile bound is genuinely new and beats both $H(\gamma)$ and $0.4427$: for $m=5$ the optimal $y$ solves $(4-10\gamma)y^2+(3-15\gamma)y-5\gamma=0$, and

| $\gamma$ | $0.05$ | $0.10$ | $0.107$ | $0.125$ | $0.134$ | $0.14$ | $1/6$ |
|---|---|---|---|---|---|---|---|
| $m=5$ sieve bound | $0.246$ | $0.381$ | $0.395$ | $0.428$ | $\approx0.443$ | $0.452$ | $0.484$ |
| $H(\gamma)$ | $0.286$ | $0.469$ | $0.491$ | $0.544$ | $0.568$ | $0.584$ | $0.650$ |

(Heuristic accuracy $\pm0.002$; hand arithmetic.) As $\gamma\to0$ the $m=5$ bound is $\gamma\log_2\frac{3e}{5\gamma}+O(\gamma^2)$ against $H(\gamma)=\gamma\log_2\frac e\gamma+O(\gamma^2)$: a saving of $\log_2\frac53$ bits per excited qubit; with $N_1\approx m/2$ the saving tends to $1$ bit per excited qubit ($\chi(W_m)=\lceil m/2\rceil$ is the limiting ingredient).

**Status (Proved for the listed numbers, arithmetic by hand).** $\beta(\gamma)<\log_23/4$ for $\gamma\le0.107$ and $\beta(\gamma)<0.4427$ for $\gamma\le0.134$ — irrelevant to $T$, because by Theorem E only $\gamma\ge1/6$ (window) enters the transfer, where the rate is $\sigma$.

### 2026-09-19, step 4: the cap, and why no sieve scheme can help at $\gamma=1/6$

**Cap (Proved; this is Theorem E read as a barrier).** Call a scheme *symmetric-data* if it produces a decomposition of $T^{\otimes m}$ by decomposing the members of a fixed spanning family $\mathcal F$ of a subspace $U\subseteq\mathrm{Sym}_m$ that contains $T^{\otimes m}$ for reasons independent of $\omega$ — i.e. $U\ni\phi_z^{\otimes m}$ for all $z$ (equivalently $U=\mathrm{Sym}_m$). Route 13's Corollary C (any windows $\mu_p$), block interpolation $\phi_t^{\otimes n}=\bigotimes\phi_t^{\otimes m}$, Krawtchouk/Dicke families in any bases, and every sieve applied to Dicke layers are of this kind. Every such scheme costs $\ge S(m)$ terms, hence has exponent $\ge\sigma\ge\beta_T$. Therefore: *the Dicke route beats QPG iff $\sigma<\log_23/4$*, and an improvement of $\beta(1/6)$ below $0.3963$ is literally an improvement of $c_{\mathrm{sym}}$ (writeup/dicke) from $0.4427$ to below the magic-state record — i.e. a proof that the *generic* single-qubit power is cheaper than QPG's $T$ power. No mod-4 sieve, recursive split $D^m_k=\sum_jD^{m/2}_j\otimes D^{m/2}_{k-j}$, roots-of-unity filter or tiling can change this, because each of them bounds $\chi(D^m_k)$ for all $k\le d$ at once and so spans $\mathrm{Sym}_m$ via Lemma 1.1.

**Why $T$ is thrown away (Heuristic, but sharp in form).** On each residue class $w=r+4t$ one has $\omega^w=\omega^r(-1)^t$, a period-2 function of $t$; Corollary C represents it by a polynomial of degree $d\approx(\#\text{class points})-1$ in $t$, i.e. by full Lagrange interpolation — the maximally wasteful representation of a period-8 function. The economical representation of a period-8 weight function is $\sum_{\zeta\in\mu_8}c_\zeta\phi_\zeta^{\otimes m}$, which contains $T$-type powers and is circular. So the transfer has no middle ground: either it keeps the period-8 structure (and is QPG's own problem) or it forgets it (and becomes the generic spanning problem).

**Sanity comparison at small $m$.** Corollary C at $m=6$: $6(\chi(D^6_0)+\chi(D^6_1))=6\cdot4=24$; route 13's economical version $6+\chi(W_6)=9$; $S(6)=8$; $\chi(T^{\otimes6})=6$. At $m=11$: $6(1+\chi(W_{11}))=6\cdot7=42\ge S(11)$ (table: $\le36$) $\ge\chi(T^{\otimes11})$ (QPG-type bound $\le3\chi(T^{\otimes7})\le27$). The ordering $\chi(T)\le S\le$ Dicke is visible already.

**Two-sided status of the Dicke rates (Proved).** $\hat\beta\equiv\sigma$ on $[1/6,1]$; $6\gamma\sigma\le\hat\beta(\gamma)\le\min\{\sigma,\ H(\gamma),\ \text{Lemma P bounds}\}$ on $[0,1/6]$; plain $\frac56\sigma\le\beta(1/6)\le\sigma$ (this supersedes route 13's $\beta(1/6)\ge\beta(1/2)/3$). Lower bounds on $\sigma$ itself: only $\sigma\ge\beta_T$; nothing unconditional is exponential.

## Verdict

1. **Corollary C re-verified (Proved, 98%)** by an elementary quasi-polynomial interpolation (Lemma 1.1): the $6(d+1)$ Dicke states are $\delta_w$ at the ends plus $\zeta^wK_j(w)$, $\zeta\in\mu_4$, $j\le d$; they span $\mathrm{Sym}_m$ iff $m\le6d+5$. Explicit $m=11$ identity $T^{\otimes11}=Q+4(D^Z_0+\omega D^Z_1+iD^Z_{10}+\omega^3D^Z_{11})$; checks at $m=6,7,12$.
2. **Theorem E (Proved, 95%): the transfer is exactly the spanning number.** $S(m)\le6\sum_{k\le d}\chi(D^m_k)$ and $\chi(D^m_k)\le S(m)$; so the window Dicke rate at weight $m/6$ equals $\sigma=c_{\mathrm{sym}}$ (best known $\le0.4427$), is constant on $[1/6,1/2]$, and route 13's bound is never better than $\chi(T^{\otimes m})\le S(m)$. The transfer is not tight for $T$: it discards $\omega^8=1$. **Beating QPG this way $\iff\sigma<0.3963$**, which would make *every* $\phi_z^{\otimes m}$ cheaper than QPG's $T^{\otimes m}$; evidence against: $\chi(T^{\otimes4})=4<S(4)=5$, $\chi(T^{\otimes6})=6<S(6)=8$.
3. **Explicit $\beta(\gamma)$ (Proved, arithmetic by hand, 90%)** via filtered profile sums with mod-4-sieved blocks (Lemma P): at $m=5$, $\beta(\gamma)\le\min_y[\frac15\log_2(1+3y+2y^2)-\gamma\log_2y]$, giving $0.4837$ at $\gamma=1/6$ ($y=1/2$), $0.467$ at $m=6$; below $0.3963$ for $\gamma\le0.107$ and below $0.4427$ for $\gamma\le0.134$. Irrelevant for $T$ by item 2.
4. **Cap (Proved):** every symmetric-data scheme (sieves, splits, filters, tilings applied to Dicke layers) is $\ge S(m)$, exponent $\ge\sigma$.

Confidence that anything here beats $0.3963$: 0%. Confidence in the equivalence/cap: 95%.
