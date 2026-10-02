# 55 — Schur powers of divisible codes (route 49b Conj 5.5)

Status: DONE (2026-09-28). See Hand-back. §1 done: $k=1$ **Proved** (Delsarte), within factor 2 of the $\mathrm{RM}(1)$-sum value; answers 49b Question 4.3 in the relevant regime. §2: $C^{*k}$ is $2^{\lceil L/k\rceil-1}$-divisible (Proved), giving a weak $k\ge2$ bound.

Notation as in 49b: $Q\subseteq\F_2^d$ is $2^L$-divisible, $\ell=\lvert Q\rvert=c2^L$, $C=C_Q=E_1(Q)$, $E_k(Q)=C^{*k}$, $h_Q(k)=\dim E_k(Q)$, $D_k(m)=\binom m{\le k}$. Code form: $C$ has all weights in $2^e\Z$ with $e=L-1$, so $\ell/2^e=2c$.

## 1. The case $k=1$

**Lemma 1.1 (Delsarte's $s$-distance bound, linear-code form). Proved.** If a binary linear code $C$ of length $\ell$ has at most $s$ distinct nonzero weights, then $\lvert C\rvert\le D_s(\ell)=\sum_{i\le s}\binom\ell i$.

*Proof.* Let $W=\{w_1,\dots,w_s\}$ contain all nonzero weights. For $c\in C$ put $F_c(x)=\prod_{j=1}^s(w_j-\mathrm{dist}(x,c))$ as a real function on $\{0,1\}^\ell$. Since $\mathrm{dist}(x,c)=\sum_i(x_i+c_i-2c_ix_i)$ is affine in $x$, $F_c$ agrees on the cube with a multilinear polynomial of degree $\le s$; these span a space of dimension $D_s(\ell)$. For $c'\in C$, $\mathrm{dist}(c',c)=\mathrm{wt}(c+c')\in W$ if $c'\ne c$, so $F_c(c')=0$, while $F_c(c)=\prod w_j\ne0$. So the $F_c$, $c\in C$, are linearly independent. $\square$

**Theorem 1.2 ($k=1$ case of Conj 5.5). Proved.** Let $C$ be a binary linear code of length $\ell$ with all weights in $2^e\Z$, $2^{e}\le\ell/2$. Then
$$\dim C\ \le\ \log_2D_{\ell/2^e}(\ell)\ \le\ \frac{\ell}{2^e}\,\big(e+\log_2\mathrm e\big)\ \approx\ \frac{\ell}{2^e}(e+1.443).$$
In the notation of 49b ($e=L-1$, $\ell=c2^L$): $\dim C_Q\le2c\,(L+0.443)$, versus $c(L+1)$ for $c$ disjoint $L$-flats. So Conj 5.5 holds at $k=1$ **with constant 2 and no polylog**, and without projectivity or $\mathbf 1\in C$.

*Proof.* Nonzero weights lie in $\{2^e,2\cdot2^e,\dots\}\cap[1,\ell]$, so $s\le\ell/2^e$. Apply Lemma 1.1 and $D_s(\ell)\le(\mathrm e\ell/s)^s$ for $s\le\ell/2$. $\square$

(Using $\mathbf 1\in C$ and the antipodal version, functions $\prod_v((\ell-2\,\mathrm{dist})^2-v^2)$ over the $c$ values $v=\lvert\ell-2w\rvert$, gives the same bound; I found no cheap way to remove the factor 2.)

**Corollary 1.3 (49b Question 4.3). Proved.** A $2^L$-divisible $Q$ of affine dimension $\delta$ has $\lvert Q\rvert\ge2^L(\delta+1)/(2L+0.9)$. In particular if $Q\supseteq\{e_1,\dots,e_n\}$ then $\lvert Q\rvert\ge2^Ln/(2L+1)$.
- This is tight up to the factor 2: $n/(L+1)$ disjoint $L$-flats each holding $L+1$ of the $e_i$.
- **Correction to 49b Q4.3 as stated:** "$\lvert Q\rvert\ge2^Ln/\mathrm{polylog}(n)$" is **Refuted** when $L\gg\mathrm{polylog}(n)$ (the same example gives $\lvert Q\rvert=2^Ln/(L+1)$, e.g. $L=\sqrt n$). The right form is $2^Ln/\Theta(L)$, which is what the tiling needs ($L\approx\log_2\lvert P\rvert=O(\log n)$).
- **Consequence for 49b §4 product constructions. Proved.** A $k=1$ gadget $Q_1\subseteq\F_2^\beta$ containing $\Lambda_1$ has $c_1\ge\beta/(2L_1+1)$. So the product $Q_1^3$ ($L=3L_1$) has $c\ge\beta^3/(2L_1+1)^3$ and $c\,D_3(L)\ge\beta^3\cdot\frac{(3L_1)^3/6}{(2L_1+1)^3}\approx0.56\,\beta^3$, while it holds $\beta^3$ layer points. So **product-of-gadget constructions** (49b §6 item 7) cannot beat the Conj 5.5 value by more than a constant. (As the coordinator notes, the product reduction is one-way: this does **not** prove $k=3$; it only closes that family of constructions.)
- **Small $L$ caveat.** At $L=2$ (even codes, $\ell\in4\Z$) the $\mathrm{RM}(1,2)$-sum value is not optimal: $R_d=\{0,e_1,\dots,e_d,\mathbf 1\}\subseteq\F_2^d$, $d\equiv2\pmod4$, is $4$-divisible (for $\lvert\xi\rvert=w$: $\hat{\mathbf 1}(\xi)=d+1+(-1)^w-2w\in4\Z$) with $\dim C=d+1\approx4c$ vs $3c$. This is 49b's 8-point set for $d=6$. It is within Theorem 1.2's factor 2, and it is the reason Liu's conjecture needs $e\ge2$.

## 2. $k\ge2$: Schur powers inherit divisibility (McEliece-type)

**Lemma 2.1 (divisibility of $E_k(Q)$). Proved.** If $Q$ is $2^L$-divisible, then every $p$ of degree $\le k$ satisfies $\sum_{x\in Q}(-1)^{p(x)}\in2^{\lceil L/k\rceil}\Z$. So the code $E_k(Q)=C_Q^{*k}$ is $2^{\lceil L/k\rceil-1}$-divisible. (For a flat this is McEliece's divisibility of $\mathrm{RM}(k,L)$.)

*Proof.* Write $p=\sum_{i=1}^rm_i$ with $m_i$ distinct monomials of degree $\le k$. On $\{0,1\}^d$, $(-1)^{p}=\prod_i(1-2m_i)=\sum_{I\subseteq[r]}(-2)^{\lvert I\rvert}x^{T_I}$, where $T_I=\bigcup_{i\in I}\mathrm{supp}\,m_i$ and $\lvert T_I\rvert\le k\lvert I\rvert$. Summing over $Q$ gives $\sum_I(-2)^{\lvert I\rvert}u_Q(T_I)$. By 49b Lemma 4.1 (whose proof works for any integer function), $u_Q(T)\in2^{\max(0,L-\lvert T\rvert)}\Z$.
- For $I=\emptyset$ the term is $\lvert Q\rvert\in2^L\Z$.
- For $\lvert I\rvert=s\ge1$ the 2-adic valuation is $\ge s+\max(0,L-ks)$. If $ks\ge L$ this is $\ge s\ge\lceil L/k\rceil$. Otherwise it is $L-(k-1)s>L/k$.

Weights are $(\lvert Q\rvert-\sum(-1)^p)/2$. $\square$

**Corollary 2.2. Proved.** $\dim C^{*k}\le\frac{\ell}{2^{e_k}}(e_k+1.443)$ with $e_k=\lceil L/k\rceil-1$, i.e.
$$\dim C_Q^{*k}\ \le\ 2c\,2^{L-\lceil L/k\rceil}\big(\lceil L/k\rceil+0.443\big)\ =\ c\,2^{(1-1/k)L}\,O(L/k).$$
(Theorem 1.2 applied to the $2^{e_k}$-divisible code $E_k(Q)$, as long as $2^{e_k}\le\ell/2$; otherwise the bound $\ell/2$ from 49b Lemma 5.3 is better.)

This is far from Conj 5.5 ($c\,L^k$), and the loss is structural: Delsarte counts distinct weights, and $\mathrm{RM}(k,L)$ has $\approx2^{L-L/k}$ distinct weights but only $D_k(L)$ dimensions. **Distinct-weight counting is the wrong tool for $k\ge2$.**

**What exponent the programme needs (Proved, bookkeeping).** Suppose one proves $\dim C_Q^{*k}\le c\,2^{\gamma L}\,\mathrm{polylog}$. In the tiling ($2^L\approx2\lvert P\rvert$, $\lvert P\cap\Lambda_k\rvert\approx N=\Theta(n^k)$, $c\le1+s\le M+1$) this gives $M\gtrsim N/\lvert P\rvert^\gamma$. A refutation of 41 Conj 4.7 needs $\lvert P\rvert\lesssim N^2/M$ (49b "relevant regime"). Combining, $M^{1-\gamma}\gtrsim N^{1-2\gamma}$, i.e. $M\gtrsim n^{k(1-2\gamma)/(1-\gamma)}$. Superquadratic needs $k(1-2\gamma)/(1-\gamma)>2$:
- $k=3$: $\gamma<1/4$;
- $k=5$: $\gamma<3/8$.

Corollary 2.2 has $\gamma=1-1/k$ ($2/3$, resp. $4/5$), so it gives nothing for the programme. Conj 5.5 is $\gamma=0$. **Any $\gamma<1/4$ at $k=3$ would already suffice**, which is a much weaker target than Conj 5.5.

## 3. Integer-valued (overlapping) generalisation

Coordinator's note: 43's Conj 6.5 allows overlapping low flats, which gives an integer $g$ with $\hat g\in2^L\Z$ and $g=1$ on $P$. Put $\lVert g\rVert_1=c\,2^L$ and $R=\mathrm{supp}\,g$.

**Proposition 3.1 (nonnegative $g$). Proved.** If $g\ge0$, everything above holds with $Q$ replaced by the multiset with multiplicities $g$:
- the code $C_g$ (column $(1,x)$ repeated $g(x)$ times) has length $\lVert g\rVert_1$ and all weights $(\lVert g\rVert_1\mp\hat g(\xi))/2\in2^{L-1}\Z$;
- $C_g^{*k}$ has the same dimension as $E_k(R)$, since repeated coordinates do not change the rank;
- Theorem 1.2 never used projectivity, and Lemma 2.1 used only $u_g(T)\in2^{L-\lvert T\rvert}\Z$, which holds for integer $g$.

So $\dim E_1(R)\le2c(L+0.443)$ and Corollary 2.2 hold, and Lemma 5.1 gives $\lvert P\cap\Lambda_k\rvert\le\dim E_k(R)$.

**Signed $g$: where it breaks. Proved (obstruction) / Conjecture.**
- The Delsarte argument needs "nonzero codeword implies nonzero weight". With signs, the signed weight $\sum_xg(x)[\xi\cdot x=1]$ can vanish on a nonzero word; for example $g=\mathbf 1_A-\mathbf 1_B$ with $A,B$ disjoint $L$-flats and $\xi$ the form that is $1$ on both. Then $0$ must go into the weight set and $F_c(c)=0$. So Theorem 1.2 does not transfer as is.
- What survives: $g\bmod2=\mathbf 1_{R'}$ with $R'=\{g\text{ odd}\}\supseteq P$, and $u_{R'}(S)\equiv u_g(S)\equiv0\pmod2$ for $\lvert S\rvert<L$. So $\mathbf 1_{R'}\in\mathrm{RM}(d-L,d)$, 49b Lemma 5.3 applies to $R'$, and $\lvert R'\rvert\le\lVert g\rVert_1$.
- Hence the signed version follows from the **parity version of Conj 5.5 (Conjecture):** if $\mathbf 1_R\in\mathrm{RM}(d-L,d)$ and $\lvert R\rvert=c2^L$, then $\dim E_k(R)\le c\,D_k(\log\lvert R\rvert)\,\mathrm{polylog}$.
- Even $k=1$ of the parity version is open to me. The weight bound is fine, but the Delsarte argument needs divisibility of the whole code, which the parity hypothesis does not give. The natural tool would be a structure theorem for low-weight words of $\mathrm{RM}(d-L,d)$ (Kasami–Tokura below $2\cdot2^L$; Kaufman–Lovett–Porat-type results for weight $c\,2^L$, recalled, unverified).

## 4. Tools for $k\ge2$, and one clean reformulation of the target

**Proposition 4.1 (small $c$). Proved.** $\dim C_Q^{*k}\le D_k(\delta)$ with $\delta\le2c(L+0.443)$ (Theorem 1.2). So $\dim C_Q^{*k}\le(2c)^kD_k(L)(1+O(k^2/L))$, and **Conj 5.5 holds whenever $c\le\mathrm{polylog}(\ell)$**. In the tiling this is only $M\gtrsim N^{1/k}/L$: linear, the 49b caveat.

**What the programme actually needs, in terms of $c$ (Proved, bookkeeping).** From Thm 5.4, $\lvert P\cap\Lambda_k\rvert\le h_Q(k)$ with $c\le1+s\le M+1$. So a bound
$$h_Q(k)\le c^{\alpha}\,\mathrm{polylog}(\ell)\qquad\text{for all }2^L\text{-divisible }Q\ \text{with }\ell=\lvert Q\rvert\le\mathrm{poly}(n)$$
gives $M\ge n^{k/\alpha}/\mathrm{polylog}$. This does not even need the "polynomial pocket" regime: pocket size enters only through $\mathrm{polylog}(\ell)$.
- **Superquadratic iff $\alpha<k/2$**: $\alpha<3/2$ at $k=3$, $\alpha<5/2$ at $k=5$.
- Proposition 4.1 has $\alpha=k$, and Conj 5.5 is $\alpha=1$.
- **Target 4.2 (Conjecture, much weaker than 5.5): $h_Q(3)\le c^{3/2-\epsilon}\,\mathrm{polylog}(\ell)$.**
- At $k=2$ this route can never give superquadratic, since $\alpha\ge1>k/2$ (the $\mathrm{RM}(1)$-sums).
- The Schur-product inequalities $h(a+b)\le h(a)h(b)$ do not reach it. Even assuming the $k=2$ case of Conj 5.5 they give only $h(3)\le h(1)h(2)\le c^2$ and $h(5)\le h(2)h(3)\le c^3$.

**Lemma 4.3 (flag recursion). Proved.** Let $1,a_1,\dots,a_\delta$ be a basis of $E_1(Q)$, and put $Q_i=Q\cap\{a_i=1\}$, which is $2^{L-1}$-divisible. Then
$$h_Q(k)\ \le\ h_Q(k-1)+\sum_{i=1}^\delta h_{Q_i}(k-1).$$
*Proof.* $E_k(Q)$ is spanned by products of $\le k$ distinct basis elements. A product containing some $a_i$ lies in $a_iE_{k-1}(Q)$, which is isomorphic to $E_{k-1}(Q_i)$ via restriction to $Q_i$. $\square$

**Proposition 4.4 (shadow bound for Schur powers). Proved.** In any affine coordinates on $\mathrm{aff}(Q)$,
$$h_Q(k)\ \le\ \#\{S:\lvert S\rvert\le k,\ u_Q(S)>0\}\ \le\ \sum_{j\le k}2^{\,j-L}\sum_{q\in Q}\binom{\lvert q\rvert}{j}.$$
If every point has weight $\le w$, then $h_Q(k)\le c\,2^kD_k(w)$.

*Proof.* $E_k(Q)$ is spanned by the monomials $x^S$ with $\lvert S\rvert\le k$, and $x^S\vert_Q=0$ unless $u_Q(S)>0$. By 49b Lemma 4.1, $u_Q(S)>0$ forces $u_Q(S)\ge2^{L-\lvert S\rvert}$. Double count the pairs $S\subseteq\mathrm{supp}\,q$. $\square$

This lifts 49b Cor 4.2.2 from layer points to the whole Schur power. It is also what Lemma 4.3 gives when iterated in a fixed coordinate system.

**Corollary 4.5 (cover + shadow). Proved.** Suppose $Q\subseteq\bigcup_iQ_i$, where each $Q_i$ is $2^{L_i}$-divisible (e.g. $Q_i=Q\cap V_i$ for a flat $V_i$ of codimension $j_i$, with $L_i=L-j_i$), and each $Q_i$ carries its own affine coordinates. Then
$$h_Q(k)\le\sum_i\sum_{j\le k}2^{\,j-L_i}\sum_{q\in Q_i}\binom{\lvert q\rvert_{(i)}}j.$$
So **Conj 5.5 follows from a "sparse decomposition" statement**: every divisible $Q$ is covered by pieces whose total cost is $c\,D_k(L)\,\mathrm{polylog}$. Both 49b Lemma 5.2 (flats, cost $D_k(L)$ each) and Prop 4.4 (one piece, low weight) are special cases.

**Refuted: "low-weight coordinates" (the one-piece version).** Conjecture: every $2^L$-divisible $Q$ has affine coordinates with all weights $\le L\,\mathrm{polylog}$. Counterexample (counting **Sketch**): $Q$ a disjoint union of $c$ random $L$-flats $v_a+U_a$ in $\F_2^\delta$ with $\delta=cL/10$.
- If all points have weight $\le w$, each $U_a$ consists of vectors of weight $\le2w$. Hence $\lvert\mathrm{supp}\,U_a\rvert\le4w$, since the average weight of a subspace is half its support.
- Fix a basis. The probability that a random $L$-subspace lies in some $4w$-dimensional coordinate subspace is $\lesssim\binom\delta{4w}2^{-L(\delta-4w)}$.
- A union bound over the $\le2^{\delta^2}$ bases and the $c=10\delta/L$ independent flats gives exponent $\le\delta^2-10\delta^2+O(\delta w(1+\log\delta/L))+10\delta L<0$ unless $w=\Omega(\delta/(1+\log\delta/L))$.

So typical weights must be $\Omega(\delta)=\Omega(cL/\log)$. Conj 5.5 still holds for this $Q$, by the cover bound. **Moral:** a proof must genuinely mix covering with divisibility counting; neither alone suffices. Covering alone fails on 49b's 8-point set and on $R_d$, where no flat of dimension $\ge2$ lies in $Q$. For $R_d$, though, Prop 4.4 works in the coordinates $\{0,e_1,e_1+e_2,\dots,e_{d-1}+e_d,e_d\}$, where all weights are $\le2$: this is affinely $R_d$, because $d+2$ points of affine dimension $d$ whose unique affine dependency is the whole set are unique up to affine maps.

## 5. Counterexample search: families checked at $k=3$

Each item compares $h_Q(3)=\dim C^{*3}$ with $c\,D_3(L)$. The first two items are general principles; the rest are the families.

**1. Fixed $L$ is irrelevant. Proved.** $h\le\ell=c2^L$, so every family with bounded $L$ has $\alpha=1$. This covers:
- doubly even codes, e.g. the extended Golay code $[24,12,8]$: $L=3$, $c=3$. I recall (unverified) that its Schur square is all of $\F_2^{24}$, so $h(2)=h(3)=24$ versus $c\,D_2(3)=21$ and $c\,D_3(3)=24$;
- QR codes;
- Betsumiya–Munemasa triply even codes ($L=4$).

Only families with $L\to\infty$ and $c=2^{o(L)}$ can matter.

**2. Products with cubes. Proved.** $h_{A\times\F_2^t}(k)=\sum_i\binom ti\,h_A(k-i)$. (On $A\times\F_2^t$ every polynomial is uniquely $\sum_Ty^Tp_T(x)$ with $\deg p_T\le k-\lvert T\rvert$.) Hence if $A$ is $2^{L_A}$-divisible, then $h\le\lvert A\rvert D_k(t)=c\,2^{L_A}D_k(L-L_A)$, which obeys Conj 5.5 whenever $L_A=O(\log L)$. Doubling (Betsumiya–Munemasa style) is exactly $\times\F_2^1$. Products of two nontrivial gadgets multiply $c$, e.g. $Q_8^{\,t}$ has $c=2^t$ and $h(3)\approx(6t)^3/6$: hopeless.

**3. $\mathrm{RM}(r,m)$, $r\ge2$ (Veronese images).** $L=\lceil m/r\rceil$, $c=2^{m-L}$, and $h(3)=D_{3r}(m)=\mathrm{poly}(m)\ll c$. This gives $\alpha\approx0$. The same holds for polynomial images (49b §6.4).

**4. Graphs of Gold / AB maps**, $Q=\{(x,x^3)\}$. Here $L=(m+1)/2$, $c=2^{(m-1)/2}$, $h(3)\le D_6(2m)$. Same verdict as item 3.

**5. Graphs of quadratic maps with all components of rank $\le2t$.** Then $c=2^t$ and $L=m-t$. By the structure of bounded-rank spaces (compression spaces: forms in the ideal of $t$ linear forms, or forms supported on $2t$ variables; recalled, Flanders / Atkinson–Lloyd), $Q$ is either a union of $2^t$ $L$-flats or a product with a cube. **Obeys** (Sketch, relying on the recalled classification; primitive bounded-rank spaces have bounded dimension and only change constants).

**6. Unions of flats, in any position (random, sunflowers, overlapping).** The cover bound gives $h\le(\#\text{flats})\,D_k(\dim)$.
- Disjoint unions have $\#\text{flats}\le c$.
- A sunflower of $2^{L-w}+1$ $L$-flats through a common $w$-flat is divisible with $c=2^{L-w}$ and $\#\text{flats}=c+1$.
- Heavily overlapping unions are either flats or products in every case I tried.

**Obeys.**

**7. Twisted fibrations. Proved (rigidity).** Take $Q=\bigcup_{s\in S}\{s\}\times W_s$ with $W_s$ affine $(L-t)$-flats. Then $Q$ is $2^L$-divisible iff for every $\eta$ the signed base function $g_\eta(s)=[\eta\perp\mathrm{dir}\,W_s](-1)^{\eta\cdot o_s}$ has all Fourier coefficients in $2^t\Z$.
- If $S=\F_2^t$, integrality and $\lvert g_\eta\rvert\le1$ force $g_\eta\in\{0,\pm\chi\}$ (Parseval: $\sum_\xi(\hat g/2^t)^2=2^{-t}\sum g^2\le1$). So all fibres are parallel, $o_s$ is affine mod the direction, and $Q$ is an $L$-flat.
- If $S=R_d$ ($t=2$), the only parity-admissible subsets of $R_d$ are $\emptyset$ and $R_d$. So again all fibres are parallel and $Q$ is a product with a cube.
- If $t=1$, $Q$ is covered by $\lvert S\rvert=2c$ flats of dimension $L-1$.

Twisting gives nothing new over small bases.

**8. Hamming balls and other symmetric or down-closed sets.** $L\le w$ by 49b Cor 4.2.4, so $c\ge D_w(d)/2^w$ and $h(3)\le D_3(d)\ll c^{1.5}$ for $w\ge3$. **Obeys.**

**Necessary shape of a counterexample to Target 4.2 ($h(3)\ge c^{3/2}$). Proved, from the above.** It needs all of the following:
- $L\to\infty$ with $c=2^{o(L)}$;
- affine dimension $\delta\ge c^{1/2}$;
- no cover by $\ll c^{3/2}/L^3$ flats of dimension $O(L)$;
- in every coordinate system, points of average weight $\gtrsim c^{1/2}/L$ (Prop 4.4);
- not a product with a cube of dimension $\ge\log L$;
- not a twisted fibration over a flat.

I could not construct one. As in 49b, it would have to be a genuinely new, "flat-free at scale $L$" divisible set: an analogue of $R_d$ with $L\to\infty$ and $c$ subexponential. Since products of $R_d$ multiply $c$, I know of no such object.

**Literature (recalled, unverified).** (i) Ward's divisibility theorem: a binary code spanned by $g_1,\dots,g_r$ is $2^e$-divisible iff $\mathrm{wt}(g_{i_1}*\dots*g_{i_t})\in2^{e-t+1}\Z$ for all $t\ge1$ and all $i_1<\dots<i_t$; this is the code form of 49b Lemma 4.1. (ii) X. Liu conjectured the maximum dimension of a binary $2^e$-divisible code of length $\ell$ ($e\ge2$) is about $(e+2)\ell/2^{e+1}$, the $\mathrm{RM}(1,e+1)$-sum value, and proved it in small cases. Theorem 1.2 is this up to the factor $2(e+1.44)/(e+2)\to2$. (iii) Betsumiya–Munemasa classified maximal triply even codes up to length 48; the examples are built from $\mathrm{RM}(1,4)$-sums and "doublings" of doubly even codes. (iv) The Delsarte $s$-distance bound itself is classical (Delsarte 1973), recalled; the proof above is self-contained. (v) Honold–Kiermaier–Kurz studied the possible lengths of projective $2^r$-divisible codes, in connection with partial spreads. That work is about lengths, not Schur powers. (vi) I know of no literature on Schur powers of divisible codes as such. The Schur-square literature (Randriambololona; Cascudo–Cramer–Mirandola–Zémor) is about random, cyclic and AG codes. **Please verify (ii) and (vi).**

## Hand-back

**Main results.**
1. **Proved: Theorem 1.2 (the $k=1$ case of Conj 5.5, with constant 2 and no polylog).** A binary $2^e$-divisible code of length $\ell$ has $\dim C\le(\ell/2^e)(e+1.443)$. In 49b terms, $\dim C_Q\le2c(L+0.443)$, versus $c(L+1)$ for $\mathrm{RM}(1,L)$-sums. The proof is Delsarte's $s$-distance polynomial argument, and needs neither projectivity nor $\mathbf 1\in C$.
   - It answers 49b Q4.3 in the needed form: $\lvert Q\rvert\ge2^Ln/(2L+1)$.
   - As literally stated, with $2^Ln/\mathrm{polylog}(n)$, Q4.3 is **Refuted** when $L\gg\mathrm{polylog}$; the right scale is $n/L$.
   - It kills the product-of-gadget constructions (49b §6.7) up to a constant. This is one-way: it does not prove $k=3$.
2. **Proved: Lemma 2.1 (McEliece-type).** $C_Q^{*k}$ is $2^{\lceil L/k\rceil-1}$-divisible, hence $\dim C^{*k}\le c\,2^{(1-1/k)L}O(L)$. This is too weak: distinct-weight counting is the wrong tool for $k\ge2$.
3. **Proved: the exponent the programme needs.**
   - A bound $h_Q(k)\le c^\alpha\,\mathrm{polylog}(\ell)$ gives $M\ge n^{k/\alpha}$. **So superquadratic needs only $\alpha<k/2$: $\alpha<3/2$ at $k=3$ and $\alpha<5/2$ at $k=5$** (Target 4.2), versus $\alpha=1$ for Conj 5.5. Known: $\alpha=k$ (Prop 4.1).
   - Equivalently, in terms of $2^L$: $h\le c\,2^{\gamma L}$ with $\gamma<1/4$ at $k=3$ and $\gamma<3/8$ at $k=5$.
   - $k=2$ can never give superquadratic by this route.
4. **Proved: tools.**
   - Prop 4.1: Conj 5.5 holds whenever $c\le\mathrm{polylog}$.
   - Lemma 4.3: the flag recursion.
   - Prop 4.4: the shadow bound $h_Q(k)\le\sum_{j\le k}2^{j-L}\sum_q\binom{\lvert q\rvert}j$, in any coordinates.
   - Cor 4.5: cover + shadow, which reduces Conj 5.5 to a "sparse decomposition" statement.
5. **Refuted:** "every divisible set has low-weight affine coordinates" (Sketch, counting over random unions of flats). So a proof must mix covering and divisibility counting.
6. **Integer / overlapping version (coordinator's note 1).**
   - **Proved:** for $g\ge0$ with $\hat g\in2^L\Z$, everything above holds with $c=\lVert g\rVert_1/2^L$ (Prop 3.1).
   - For signed $g$, the Delsarte step breaks because a nonzero word can have signed weight $0$. The signed version reduces to a **parity version** ($\mathbf 1_R\in\mathrm{RM}(d-L,d)$ with $R=\{g\text{ odd}\}$), which is open even at $k=1$ (**Conjecture**).
7. **Examples (§5):** no counterexample to Conj 5.5, or even to Target 4.2, was found. Families checked:
   - RM/Veronese images, Gold graphs, bounded-rank quadratic graphs;
   - products with cubes, doublings, and $Q_8^t$;
   - fixed-$L$ codes (Golay, QR, triply even);
   - unions of flats in any position;
   - twisted fibrations, which are rigid over flat and $R_d$ bases;
   - Hamming balls.

   Any counterexample must be a "flat-free at scale $L$" divisible set with $L\to\infty$ and $c=2^{o(L)}$. I know of none.

**Best exponent.** Unchanged: no superquadratic bound. The target is sharpened: Target 4.2 ($h_Q(3)\le c^{3/2-\epsilon}$) suffices and is much weaker than Conj 5.5.

**Next steps.**
- (a) Attack Target 4.2 by combining a cover with Prop 4.4: show every divisible $Q$ splits into pieces that are either near-flats or low-weight in their own coordinates, with total cost $c^{1.5-\epsilon}$.
- (b) Settle the parity version at $k=1$ (needed for the signed/overlapping tilings). A candidate tool is the Kaufman–Lovett–Porat structure of low-weight RM codewords (recalled, unverified).
- (c) A numerics route could search small projective $2^e$-divisible codes, $e=3,4,5$, for large $\dim C^{*3}/c$. The only interesting output would be a family where this ratio grows faster than $D_3(L)$.
- (d) Check Liu's paper against Theorem 1.2.

**Needs from other routes.** A referee for Theorem 1.2, Lemma 2.1 and Prop 4.4 (short proofs), and for the exponent bookkeeping in §2 and §4. A literature check of (ii) and (vi).
