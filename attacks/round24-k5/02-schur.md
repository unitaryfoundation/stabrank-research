# Round 24, agent 02: the divisible-set / tiling core at $k=5$

**Status (2026-09-29): DONE; see Hand-back.** Main finding: a *closure (absorption) lemma* proves the tiling core outright, at every $k$: 43 Conj 6.5 (disjoint AND overlapping), 41 Conj 4.7 in its strong $CM\,\mathrm{polylog}$ form, and, with a mod-4 refinement, a $K=2$ class theorem with $a=1+o(1)$ ($M=\tilde\Omega(n^k)$, so $n^5/\mathrm{polylog}$ at $k=5$). The coordinate-free Target 4.2 is not needed for the application. Needs a referee.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed round-23 lemma), **Sketch**, **Conjecture**, **Refuted**, **Remark**. Notation as in 49/55/57: $\Lambda=\Lambda_k$ (weight exactly $k$), $N=\binom nk$, $D_k(d)=\binom d{\le k}$, $E_k(X)=\{p\vert_X:\deg p\le k\}$ ($\F_2$-polynomials), $h_X(k)=\dim E_k(X)$, $\mathrm{RM}(r,n)$ the Reed–Muller code viewed as a space of functions $\F_2^n\to\F_2$.

## 0. Verdict

1. **Numerology at $k=5$ (§1).** The coordinate-free route needs $\alpha<5/2$ in $h_Q(5)\le c^\alpha\,\mathrm{polylog}$. The best unconditional exponent is $\alpha(\gamma)=\min\{5,\,1+\tfrac4{5\gamma}\}$ ($c=2^{\gamma L}$), below $5/2$ only for $\gamma>8/15$, whereas the tiling regime has $\gamma\in[\approx1/4,\approx2/5]$, where $\alpha\in[3,4.2]$. Also: with many pockets (41's anchored setting) a *per-pocket* bound needs $\alpha<3/2$, not $5/2$ (Remark 1.6). Audit 01's top-ranked test (partitions of $\F_2^n$ minus a pocket containing most of $\Lambda_5$) is settled by Cor 3.3: $M=\Omega((n/\log n)^5)$. So the coordinate-free route was weaker at $k=5$ than the brief hoped.
2. **The closure lemma (§2, Proved).** If $\mathbf 1_O\perp\mathrm{RM}(D,n)$ and $O=P\sqcup U'$ with $U'\subseteq U$ and $D\ge k+\lceil\log_2\lvert P\rvert\rceil$, then every degree-$\le k$ polynomial vanishing on $U$ vanishes on $P$. Hence $\lvert P\cap\Lambda_k\rvert+\lvert U\cap\Lambda_k\rvert\le h_U(k)$. For a divisible $Q=P\sqcup U$ this says $h_Q(k)=h_U(k)$: **small parts are invisible to Schur powers.**
3. **Tiling core (§3, Proved).** 43 Conj 6.5 holds, in both the disjoint and the overlapping form: $\lvert P\cap\Lambda_k\rvert\le(\#\text{flats of dimension}\le\max(T,\log_2\lvert P\rvert+k))\cdot D_k(\max(T,\lceil\log_2\lvert P\rvert\rceil+k))$. 49 Thm 5.4 lost this because it kept only the *mass* of $Q\setminus P$ and forgot that it is a union of flats; 57's barriers (cone, random rich sets, concatenated codes) are about bounds in terms of mass only and do not apply.
4. **Anchored carving (§4, Proved).** 41 Conj 4.7 (with 46's quantifiers) holds in the strong form $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le M\,D_k(T)$. So 41 Cor 4.8 is unconditional: $K=2$ families need $\tilde\Omega(n^{k/2})$.
5. **$K=2$ class theorem (§5, Proved modulo refereed round-23 lemmas).** With a mod-4 closure (Lemma 5.1), every small-cell point of an unrooted piece is either in a closure set of size $\le2M\,D_{k+1}(T)$ or "silent" (where amplitudes are forced small). Result: **every family in which each point off the low supports lies in at most two high supports needs $M\ge c_k(1-\delta^2)\,n^k/\log^{k+1}n$**, for arbitrary Clifford phases and arbitrary low pieces. This is $a=1+o(1)$; it supersedes Cor 4.8 and extends Cor 46.2 (which needed no low pieces, or a dimension gap).

## 1. Numerology at $k=5$ (task item 1)

Setting (49 Lemma 1.1, Thm 5.4): a tiling $\F_2^n=P\sqcup\bigsqcup_{i\le M}B_i$; $L=\lceil\log_2\lvert P\rvert\rceil+1$; $Q=P\cup(\text{tiles of dim}<L)$ is $2^L$-divisible, $\ell=\lvert Q\rvert=c2^L$ with $c\le1+s_L\le M+1$; and $\lvert P\cap\Lambda_5\rvert\le h_Q(5)$.

**1.1 What exponent is needed (Proved, bookkeeping; 55 §2, §4 at $k=5$).**
- $\alpha$-form: $h_Q(5)\le c^\alpha\,\mathrm{polylog}(\ell)$ gives $M\ge n^{5/\alpha}/\mathrm{polylog}$. Superquadratic iff $\alpha<5/2$. Pocket size enters only through $\mathrm{polylog}(\ell)$.
- $\gamma$-form: $h_Q(5)\le c\,2^{\gamma L}\,\mathrm{polylog}$. In the $\kappa$-relevant regime $\lvert P\rvert\lesssim N^2/M$ this gives $M^{1-\gamma}\gtrsim N^{1-2\gamma}$, i.e. $M\gtrsim n^{5(1-2\gamma)/(1-\gamma)}$. Superquadratic iff $\gamma<3/8$.

**1.2 The tiling regime at $k=5$.** For a single pocket carrying $\ge N/2$ layer points: $2^L\ge\lvert P\rvert\ge N/2\approx n^5/240$. $\kappa$-relevance (43 Prop 6.1: $\kappa\approx\lvert P\cap\Lambda\rvert^2/\lvert P\rvert\gg M\,\mathrm{polylog}$) needs $\lvert P\rvert\lesssim N^2/M$, so $2^L\lesssim n^{8-\epsilon}$. With $c\le M+1\le n^{2+\epsilon}$ we get
$$2^L\in[n^5,n^{8}],\qquad c\le n^{2+\epsilon},\qquad \gamma=\frac{\log_2c}{L}\in\Big[\frac{2+\epsilon}8,\frac{2+\epsilon}5\Big]\approx[0.25,\,0.40].$$
In 41's anchored setting (Thm 4.5) the pockets only satisfy $\lvert P_j\rvert<S=n^{O(k)}$, so every $\gamma\in(0,0.4]$ occurs.

**1.3 The unconditional exponent at $k=5$ (Proved; 57 Prop 5.1 generalised).** 55 Prop 4.1 gives $h_Q(k)\le D_k(2c(L+0.443))\approx(2cL)^k/k!$ ($\alpha=k$). 55 Cor 2.2 gives $h_Q(k)\le2c\,2^{L-\lceil L/k\rceil}(\lceil L/k\rceil+0.443)=c\,2^{(1-1/k)L}O(L)$. With $c=2^{\gamma L}$:
$$\alpha_k(\gamma)=\min\Big\{k,\ 1+\frac{1-1/k}{\gamma}\Big\},\qquad \alpha_5(\gamma)=\min\Big\{5,\ 1+\frac4{5\gamma}\Big\}.$$
$\alpha_k(\gamma)<k/2$ iff $\gamma>\frac{2(k-1)}{k(k-2)}$: $4/3$ at $k=3$ (57's value), **$8/15$ at $k=5$**. On the tiling window $\gamma\in[0.25,0.40]$, $\alpha_5\in[3.0,4.2]$: nothing. (In the $\gamma$-form: Cor 2.2 is $\gamma=4/5$ against the needed $3/8$.)

**1.4 Shape of a counterexample at $k=5$ (Proved; 57 Lemma 1.2 at $k=5$).** A $2^L$-divisible $Q$ with $h_Q(5)\ge c^{5/2}$ (beyond polylog) needs:
- $\gamma\le8/15$, i.e. $2^L\ge c^{15/8}$ (from Cor 2.2: $c\,2^{4L/5}\ge c^{5/2}$);
- affine dimension $\delta\ge(120)^{1/5}c^{1/2}(1-o(1))$ (from $h\le D_5(\delta)$);
- hence $\lvert Q\rvert=2^{(1+\gamma)L}\le\delta^{2(1+\gamma)/\gamma}$ with exponent $2(1+\gamma)/\gamma\ge23/4$: again a set of size polynomial in its affine dimension, so every algebraic set ($\delta=\mathrm{polylog}\lvert Q\rvert$) is useless;
- in every affine coordinate system, $\mathbb E_{q\in Q}\binom{\lvert q\rvert}5\gtrsim c^{3/2}/32$ (55 Prop 4.4), i.e. typical weights $\gtrsim c^{3/10}$.

**1.5 Flag recursion and Schur products at $k=5$ (Proved, one line each).**
- 57 Cor 2.2 at $k=5$: on $\mathrm{Cone}_{q/2}(q)$ every flag bound is $\ge\delta\cdot\tfrac c2D_4(L-1)\approx c^2L^5/96$. So the cap is $\alpha\ge2$, which is **not binding** at $k=5$.
- But the recursion itself only transports exponents: $h_Q(5)\le h_Q(4)+\sum_{i\le\delta}h_{Q_i}(4)$ with $\delta\le2c(L+0.443)$ and $c_i\le2c$ gives $\alpha_5\le1+\alpha_4$. Reaching $\alpha_5<5/2$ this way needs a section bound $\alpha_4<3/2$, which by the same recursion would need $\alpha_3<1/2<\alpha_1=1$. So a flag proof must get $\alpha_4<3/2$ from somewhere else; this is a Target-type statement at $k=4$ that is *stronger* in $\alpha$ than Target 4.2 at $k=3$.
- Schur products: $h(5)\le h(2)h(3)$ gives $\alpha_5\le\alpha_2+\alpha_3$. So **Conj 5.5 at $k=2$ plus Target 4.2 at $k=3$ imply Target 4.2 at $k=5$**; $h(5)\le h(1)h(2)^2$ gives only $\alpha_5\le1+2\alpha_2\ge3$.

**Remark 1.6 (multi-pocket accounting; Proved bookkeeping).** In 41 Thm 4.5 the pockets $P_j$ belong to different anchored pieces. A per-pocket bound $\lvert P_j\cap\Lambda\rvert\le c_j^\alpha\,\mathrm{polylog}$ with $c_j\le1+\deg(j)\le M+1$ gives only $\sum_j\lvert P_j\cap\Lambda\rvert\le M(M+1)^\alpha\,\mathrm{polylog}$ (all degrees can be $\approx M$). So Cor 4.8's conclusion would need $1+\alpha<5/2$, i.e. **$\alpha<3/2$ per pocket at $k=5$**, not $5/2$. A single global divisible object would be needed to use $\alpha<5/2$. (§4 makes this moot: the closure lemma handles all pockets at once.)

**1.7 Where the coordinate-free route stands.** Target 4.2 at $k=5$ remains open as a statement about all divisible sets; I have no counterexample and no proof. The q-ary cone template of 57 §4 at $k=5$ needs $N\lesssim2^{5j/3}s^{O(1)}$, $K\gtrsim N^{1/5}$, $s\gtrsim j/4$ and "quintic genericity"; the mod-2 obstruction of 57 (types $e$ and $q-1-e$ orthogonal) applies verbatim. **The point of §§2–5 is that the application never needs it.**

## 2. The closure lemma (task item 3: use the application structure)

57 next step (c) suggested bounding $\lvert P\cap\Lambda\rvert$ using that $Q=P\sqcup(\text{small tiles})$ with $P$ small. The two facts that 49 Thm 5.4 threw away are: $P$ is tiny compared with the divisibility scale, and $Q\setminus P$ is a **union of flats**. Together they are decisive.

**Definition 2.0 (closure).** For $U\subseteq\F_2^n$ and $k\ge0$ let $\mathrm{cl}_k(U)=\{y\in\F_2^n:\ p\vert_U\equiv0\Rightarrow p(y)=0\ \text{for every }p\text{ with }\deg p\le k\}$. It is the largest set $X\supseteq U$ with $h_X(k)=h_U(k)$.

**Lemma 2.1 (isolation). Proved.** For every finite $Z\subseteq\F_2^n$ and $y\in Z$ there is a product $p_2=\ell_1\cdots\ell_a$ of $a=\lceil\log_2\lvert Z\rvert\rceil$ affine forms with $p_2(y)=1$ and $p_2=0$ on $Z\setminus\{y\}$.
*Proof.* A uniformly random affine form $\ell$ with $\ell(y)=1$ is $\ell(x)=1+\xi\cdot(x+y)$ with $\xi$ uniform; for $z\ne y$, $\xi\cdot(z+y)$ is uniform, so $\ell(z)=0$ with probability $\tfrac12$. Pick $\ell_1,\ell_2,\dots$ greedily, each killing at least half of the surviving points of $Z\setminus\{y\}$. After $a$ steps at most $(\lvert Z\rvert-1)2^{-a}<1$ survive. $\square$

**Lemma 2.2 (closure lemma). Proved.** Let $O\subseteq\F_2^n$ with $\mathbf 1_O\perp\mathrm{RM}(D,n)$ (i.e. $\sum_{x\in O}p(x)=0$ for all $\deg p\le D$; equivalently $\mathbf 1_O\in\mathrm{RM}(n-D-1,n)$). Let $U\subseteq\F_2^n$ be any set and $P=O\setminus U$. If
$$D\ \ge\ k+\lceil\log_2\lvert P\rvert\rceil,$$
then $P\subseteq\mathrm{cl}_k(U)$. Consequently, for every $Y\subseteq\Lambda_k$ with $Y\subseteq\mathrm{cl}_k(U)$ (in particular $Y=(P\cup U)\cap\Lambda_k$),
$$\lvert Y\rvert\ \le\ h_U(k)\ \le\ \sum_{u}D_k(\dim F_u)\qquad\text{whenever }U\subseteq\textstyle\bigcup_uF_u\text{ for flats }F_u.$$
*Proof.* Let $y\in P$ and suppose $p_1$ has $\deg p_1\le k$, $p_1\vert_U=0$, $p_1(y)=1$. Take $p_2$ from Lemma 2.1 with $Z=P$, of degree $a=\lceil\log_2\lvert P\rvert\rceil$. Then $p=p_1p_2$ has degree $\le k+a\le D$, vanishes on $U$ (by $p_1$) and on $P\setminus\{y\}$ (by $p_2$), and $p(y)=1$. Since $O\subseteq U\cup P$, $\sum_{x\in O}p(x)=p(y)=1$, contradicting $\mathbf 1_O\perp\mathrm{RM}(D,n)$. So $y\in\mathrm{cl}_k(U)$.
For the count: restriction $E_k(U\cup Y)\to E_k(U)$ is injective (a polynomial vanishing on $U$ vanishes on $\mathrm{cl}_k(U)\supseteq Y$), so $h_{U\cup Y}(k)=h_U(k)$. And $h_{U\cup Y}(k)\ge h_Y(k)=\lvert Y\rvert$ because for $y,y'\in\Lambda_k$ the monomial $x^{\mathrm{supp}\,y}$ takes the value $[\mathrm{supp}\,y\subseteq\mathrm{supp}\,y']=[y=y']$ (49 Lemma 5.1). The last inequality is the cover bound (49 Lemma 5.2) with $h_F(k)=D_k(\dim F)$. $\square$

**Corollary 2.3 (absorption; coordinate-free form). Proved.** If $Q$ is $2^L$-divisible and $Q=P\sqcup U$ with $\lvert P\rvert\le2^{L-1-k}$, then $h_Q(k)=h_U(k)$. In particular, if $U$ is covered by $s$ flats of dimension $\le d$, then $h_Q(k)\le s\,D_k(d)$, regardless of $c$.
*Proof.* $2^L$-divisible implies $\mathbf 1_Q\perp\mathrm{RM}(L-1,n)$ (49 Lemma 4.1: $\sum_{x\in Q}x^S=u_Q(S)\in2^{L-\lvert S\rvert}\Z$ is even for $\lvert S\rvert\le L-1$). Apply Lemma 2.2 with $O=Q$, $D=L-1\ge k+\log_2\lvert P\rvert$. $\square$

**Sharpness (Proved).** Let $Q=F$ be an $L$-flat and $P\subseteq F$ a subflat of dimension $p$. A nonzero function on $F$ supported on $P$ has degree $\ge L-p$, so $P\subseteq\mathrm{cl}_k(F\setminus P)$ iff $k<L-p$, i.e. iff $\lvert P\rvert\le2^{L-1-k}$. The hypothesis of Cor 2.3 is exactly tight.

*Reading.* The coordinate-free Conj 5.5 / Target 4.2 ask for a bound in terms of the mass $c=\lvert Q\rvert/2^L$ alone. In the application the mass of $Q$ is irrelevant: $Q\setminus P$ is a union of $s\le M$ flats, and the small remainder $P$ is invisible to degree-$k$ polynomials. 57's barriers (the cone, whose sections are all heavy; random $L$-rich sets; concatenated GV+RM codes) are all about mass-only bounds, so none applies to Lemma 2.2. The cone, for instance, is a union of $c+1$ flats, and Cor 2.3 with $P=\emptyset$ is just the cover bound.

## 3. The tiling core: Conj 6.5 is true (disjoint and overlapping)

**Theorem 3.1 (flat-tiling bound; 43 Conj 6.5 in strong form). Proved.** Let $B_1,\dots,B_r$ be flats (any dimensions, any overlaps), $F_1,\dots,F_s$ flats, $U=\bigcup_uF_u$, and $P\subseteq\F_2^n$ disjoint from $U$ and from every $B_i$. Suppose every point of $\F_2^n\setminus(U\cup P)$ lies in an **odd** number of the $B_i$ (e.g. exactly one, for a tiling off $U$). Put $L=\lceil\log_2\lvert P\rvert\rceil+k+1$ and call $B_i$ small if $\dim B_i<L$. Then
$$\lvert P\cap\Lambda_k\rvert+\lvert U\cap\Lambda_k\rvert\ \le\ \sum_uD_k(\dim F_u)+\sum_{B_i\ \mathrm{small}}D_k(\dim B_i)\ \le\ (s+s_L)\,D_k\big(\max(d_U,\ \lceil\log_2\lvert P\rvert\rceil+k)\big),$$
where $d_U=\max_u\dim F_u$ and $s_L$ is the number of small $B_i$.
*Proof.* Let $U^\ast=U\cup\bigcup_{\text{small}}B_i$ and $O=\{x:1+\#\{i\ \text{big}:x\in B_i\}\ \text{odd}\}$, i.e. $\mathbf 1_O=1+\sum_{\text{big}}\mathbf 1_{B_i}$ over $\F_2$. The constant $1$ has degree $0$ and a flat of dimension $\ge L$ has $\F_2$-degree $\le n-L$, so $\mathbf 1_O\in\mathrm{RM}(n-L,n)$, i.e. $\mathbf 1_O\perp\mathrm{RM}(L-1,n)$. Off $U^\ast$ only big $B_i$ cover, so for $x\notin U^\ast$: $x\in O$ iff the number of $B_i$ through $x$ is even iff $x\in P$ (points of $P$ lie in no $B_i$; other points off $U\cup P$ lie in an odd number). Also $P\cap U^\ast=\emptyset$. Hence $O\setminus U^\ast=P$. Lemma 2.2 with $D=L-1=k+\lceil\log_2\lvert P\rvert\rceil$ and the cover of $U^\ast$ by the $F_u$ and the small $B_i$ gives the bound. $\square$

*Remark on the hypothesis.* The proof needs only: $P\cap U^\ast=\emptyset$, and a point off $U^\ast$ is in $P$ iff it is covered by an even number of big $B_i$. Overlaps of the $B_i$ among themselves are allowed as long as the parity is right; overlaps inside $U$ are unrestricted.

**Corollary 3.2 (the two cases of 43 Conj 6.5). Proved.**
1. *Disjoint case (49's setting, $U=\emptyset$):* for any partition $\F_2^n=P\sqcup\bigsqcup_{i\le M}B_i$,
$$\lvert P\cap\Lambda_k\rvert\ \le\ s_L\,D_k(\lceil\log_2\lvert P\rvert\rceil+k)\ \le\ M\,D_k(\log_2\lvert P\rvert+k+1).$$
This is Conj 6.5 with $C=k+1$ and **no polylog factor**, and it charges only tiles of dimension $\le\log_2\lvert P\rvert+k$ (49's "strong form").
2. *Overlapping case (43 Prop 6.2: low flats $L_u$ of dimension $\le T$ overlapping arbitrarily; blue flats of dimension $>T$ pairwise disjoint off $U$):* $\lvert P\cap\Lambda_k\rvert\le(r+s)\,D_k(\max(T,\lceil\log_2\lvert P\rvert\rceil+k))$. When $T\ge\log_2\lvert P\rvert+k$ (as in 41 Thm 4.5, where $T\ge2\log_2S$), all blue flats are big and the bound is $s\,D_k(T)$: **only the low flats are charged.**

This closes referee 54's scope gap: overlaps inside $U$ cost nothing, because the argument works with the parity $\mathbf 1_O$ (the "parity version" of 55 §3), and the parity version is exactly what Lemma 2.2 handles. 55's coordinate-free parity conjecture remains open, but is no longer needed.

**Consistency checks (Proved).**
- $k=1$ (49 Props 2.1, 3.3): $\F_2^n\setminus\Lambda_1$ tiles with $n\lceil\log_2n\rceil+1$ flats; Cor 3.2 gives $n\le s_L\,(\log_2n+3)$, so $s_L\gtrsim n/\log n$. Consistent (tight up to a log, as 49 found).
- Coordinate subcubes (43 Prop 6.4) and PDT tilings (49 Props 3.1–3.2): consistent, with Cor 3.2 the stronger statement for polynomial pockets.
- 49 Cor 1.2(1) ("if every tile has dimension $\ge\log_2\lvert P\rvert$ then $P$ is a flat") is the case $s_L=0$ one level up: with no tile of dimension $<\log_2\lvert P\rvert+k+1$, Cor 3.2 gives $P\cap\Lambda_k=\emptyset$. Indeed if $P$ is a $p$-flat, its complement needs a tile of dimension exactly $p$.
- Single point $P=\{e_S\}$, $\lvert S\rvert=k$, complement tiled by a decision list (tiles of dimensions $n-1,\dots,0$): the tiles of dimension $\le k$ are $k+1$ small tiles, and Cor 3.2 allows $\le(k+1)D_k(k)$ layer points: fine.

**Corollary 3.3 (the exact case $P\supseteq$ most of $\Lambda_5$; 01's first test). Proved.** Let $\F_2^n\setminus P$ be partitioned into $M$ flats, where $\lvert P\rvert\le C\binom n5$ and $\lvert P\cap\Lambda_5\rvert\ge\tfrac12\binom n5$. Then
$$M\ \ge\ s_L\ \ge\ \frac{\binom n5}{2\,D_5(\lceil\log_2(C\binom n5)\rceil+5)}\ =\ \Omega_C\Big(\Big(\frac n{\log_2n}\Big)^5\Big).$$
For $P=\Lambda_5$ exactly: $M\ge\binom n5/D_5(\lceil\log_2\binom n5\rceil+5)\approx(n/(5\log_2n))^5$.
*Proof.* Cor 3.2(1) with $k=5$. $\square$

So the case that audit 01 ranked first is settled, with $\alpha=1$ rather than the needed $5/2-\eta$. In 01's language: in the regime $2^L=\Theta(N)$, $c\in[n,n^{2+\epsilon}]$, the statement "$h_Q(5)\le c\,2^{(3/5-\eta)L}$" is not needed. The quantity that matters is not $c$ but the number $s_L$ of small tiles, and $\lvert P\cap\Lambda_5\rvert\le s_L\,\mathrm{polylog}$. Delsarte's $\gamma'=4/5$ barrier does not apply, because Lemma 2.2 never counts weights.

**What this does to the round-23 chain.** 49 Thm 5.4 reduced Conj 6.5 to Conj 5.5 (Schur powers of divisible codes), and 55/57 reduced the programme's need to Target 4.2 ($\alpha<k/2$). Theorem 3.1 bypasses the whole chain: Conj 6.5 holds with $\alpha=1$ in the natural parameter (the number of small flats), at every $k$, in both the disjoint and overlapping versions. **Target 4.2 and Conj 5.5 become questions of independent interest only.**

## 4. Anchored carving: 41 Conj 4.7 is true (strong $CM$ form)

Setting of 41 §4 with 46's quantifiers: high pieces have dimension $>T$; $U$ is the union of the low supports ($\le M$ flats of dimension $\le T$, so $\lvert\Lambda\cap U\rvert\le M D_k(T)$); every point of $U^c$ lies in $\le2$ high supports; $S$ as in 41 Thm 4.5; cells, private cells $P_j$, traces $W_{jl}$, agreeing/rigid/thin pairs and rooted components as in 41 §4.

**Lemma 4.0 (unrooted pieces have small odd-cover). Proved.** Let $J$ be the set of pieces in unrooted components, and $O_J=\{x:\#\{j\in J:x\in A_j\}\ \text{odd}\}$. Then $O_J\setminus U$ consists of the private cells $P_j$ ($j\in J$) and of the traces $W_{jl}\setminus U$ with $j\in J$, $l\notin J$, and $\lvert O_J\setminus U\rvert\le5M^2S$.
*Proof.* Off $U$ a point is covered by $\le2$ high pieces, so it is in $O_J$ iff exactly one covering piece is in $J$. For $j\in J$, $P_j$ is small ($<S$), else $j$ would be rooted (41 Lemma 3.2(a)). A pair $(j,l)$ with $j\in J$, $l\notin J$ has no large level: one large level would make it agreeing, so $l$ would be in $j$'s component; two would make it rigid, so $j$'s component would be rooted. So $W_{jl}\setminus U$ is a union of $\le4$ small levels, $<4S$ points. Summing over $j\in J$ and $\le M$ partners gives $\le M(S+4MS)$. $\square$

**Theorem 4.1 (41 Conj 4.7, strong form). Proved.** If $T\ge k+\lceil\log_2(5M^2S)\rceil$ (implied by 41 Thm 4.5's $T\ge2\log_2(10M^2S)+1$ once $M^2S\ge2^k$), then
$$\sum_{j\in J}\lvert P_j\cap\Lambda\rvert\ \le\ \lvert(O_J\setminus U)\cap\Lambda\rvert\ \le\ h_U(k)-\lvert U\cap\Lambda\rvert\ \le\ M\,D_k(T).$$
In particular $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le M\,D_k(T)$, which is 41 Conj 4.7 (and a fortiori 46 Conj 4.7$'$).
*Proof.* Each $\mathbf 1_{A_j}$ ($\dim A_j\ge T+1$) has $\F_2$-degree $\le n-T-1$, so $\mathbf 1_{O_J}=\sum_{j\in J}\mathbf 1_{A_j}\in\mathrm{RM}(n-T-1,n)$, i.e. $\mathbf 1_{O_J}\perp\mathrm{RM}(T,n)$. Apply Lemma 2.2 with $O=O_J$, $D=T$, $P=O_J\setminus U$ (Lemma 4.0), and the cover of $U$ by the $\le M$ low flats. Pockets $P_j$ lie in $O_J\setminus U$. $\square$

*Remarks.*
- No phases, no kernel webs, no anchoring and no Gauss-sum divisibility (41 Lemma 4.4) are used: only that unrooted pieces have small odd-cover off $U$. Anchoring (a kernel web nonzero on $U$) is forced by Lemma 2.2 itself: if $O_J\cap U=\emptyset$ then $\lvert O_J\rvert<2^{T+1}$ forces $O_J=\emptyset$ (minimum weight of $\mathrm{RM}(n-T-1,n)$), which is 41 Thm 4.5.1 / 46 Prop 46.1 in parity form.
- 46 §5.2's lexicographic-carving heuristic (pockets of total size $\approx M^2/d$) therefore cannot be completed into an unrooted web unless the low flats pay for it: the pockets lie in $\mathrm{cl}_k(U)$.

**Corollary 4.2 (41 Cor 4.8, now unconditional). Proved.** Every $K=2$ family with $\mathrm{cap}\ge1-\delta^2$ has $2MD_k(T)+M^2D_k(T_2)\ge\tfrac14(1-\delta^2)N-2MD_k(T)$, so $M=\tilde\Omega(n^{k/2})$; **$n^{2.5}/\mathrm{polylog}$ at $k=5$.**
*Proof.* 41 Thm 4.5.2 (refereed Correct after the $\lvert U\rvert$ fix) plus Theorem 4.1 and $\sum\deg\le M^2$. $\square$

Section 5 removes the $M^2D(T_2)$ trace term as well.

## 5. The $K=2$ class at $a=1+o(1)$: mod-$2^r$ closure

The trace term of Cor 4.2 counts layer points in small pair levels. Over $\F_2$ these are invisible, because a pair point has even cover. Working 2-adically over $\Z[i]$ with the kernel webs of 41 Lemma 4.3 sees them.

Let $\mathcal P_k$ be the $\Z$-span of the monomials $x^S$, $\lvert S\rvert\le k$, viewed as functions $\F_2^n\to\Z$ (original coordinates). Let $v$ be the $(1+i)$-adic valuation on $\Z[i]$ ($v(2)=2$).

**Definition 5.0.** For $r\ge1$ and $U\subseteq\F_2^n$ put
$$Y^{(r)}_k(U)=\{y\in\Lambda_k\setminus U:\ \text{every }P\in\mathcal P_k\text{ with }P(U)\subseteq2^r\Z\text{ has }P(y)\text{ even}\}.$$
For $r=1$ this is $(\mathrm{cl}_k(U)\setminus U)\cap\Lambda_k$ (reduce $P$ mod 2), and $Y^{(1)}\subseteq Y^{(2)}\subseteq\dots$

**Lemma 5.1 (size of the $2^r$-closure). Proved.** If $U\subseteq\bigcup_uF_u$ for flats $F_u$ of dimension $t_u$, then
$$\lvert Y^{(r)}_k(U)\rvert\ \le\ \sum_u\sum_{i=0}^{r-1}D_{k+i}(t_u).$$
*Proof.* Put $Y=Y^{(r)}_k(U)$ and let $A$ be the image of $\mathcal P_k$ in $(\Z/2^r)^{U\cup Y}$ ($U\cap Y=\emptyset$), with projections $\pi_U,\pi_Y$.
- $\pi_Y(A)=(\Z/2^r)^Y$: for $y\in Y\subseteq\Lambda_k$, $x^{\mathrm{supp}\,y}$ restricts to $\delta_y$ on $Y$. So $\lvert A\rvert\ge2^{r\lvert Y\rvert}$.
- $A\cap\ker\pi_U$ consists of images of $P$ with $P(U)\subseteq2^r\Z$, which are even on $Y$; so it lies in $(2\Z/2^r)^Y$, of order $2^{(r-1)\lvert Y\rvert}$.
- Hence $2^{r\lvert Y\rvert}\le\lvert\pi_U(A)\rvert\,2^{(r-1)\lvert Y\rvert}$, i.e. $\lvert Y\rvert\le\log_2\lvert\pi_U(A)\rvert$.
- $\pi_U(A)$ embeds (by restriction) into $\prod_u A_u$, $A_u$ the image of $\mathcal P_k$ in $(\Z/2^r)^{F_u}$.

Fix $F=F_u$, $t=\dim F$. Each $x^S\vert_F$ is the indicator of the subflat $F\cap\{x_j=1\ \forall j\in S\}$, of codimension $\le k$ in $F$ (or empty). So $A_u\subseteq\bar Z$, the image mod $2^r$ of the $\Z$-span $Z_k(F)$ of indicators of subflats of codimension $\le k$. Filter $\bar Z_i=\bar Z\cap2^i(\Z/2^r)^F$. The map $\bar Z_i/\bar Z_{i+1}\to\F_2^F$, $2^ig\mapsto g\bmod2$, is injective. Its image lies in $\mathrm{RM}(k+i,t)$: if $f\in Z_k(F)$, $f=2^ig+2^rh$, and $V\subseteq F$ is a subflat of dimension $d\ge k+i+1$, then $\sum_Vf\in2^{d-k}\Z\subseteq2^{i+1}\Z$ (each $\lvert V\cap W\rvert$ is $0$ or $2^{\dim(V\cap W)}$ with $\dim(V\cap W)\ge d-k$), so $\sum_Vg$ is even. Thus $g\bmod2$ is orthogonal to all $(k+i+1)$-flats, which span $\mathrm{RM}(t-k-i-1,t)=\mathrm{RM}(k+i,t)^\perp$. So $\log_2\lvert A_u\rvert\le\sum_{i<r}D_{k+i}(t)$. $\square$

**Lemma 5.2 (2-adic certification). Proved.** Let $H:\F_2^n\to\Z[i]$ with $\hat H(\xi)=\sum_xH(x)(-1)^{\xi\cdot x}\in(1+i)^m\Z[i]$ for all $\xi$. Let $U\subseteq\F_2^n$, $E=\mathrm{supp}\,H\setminus U$, $a=\lceil\log_2\lvert E\rvert\rceil$, and suppose $m\ge2k+2a+2r$. Then every $y\in E\cap\Lambda_k$ with $v(H(y))\le2r-1$ lies in $Y^{(r)}_k(U)$.
*Proof.* Suppose not: some $P_1\in\mathcal P_k$ has $P_1(U)\subseteq2^r\Z$ and $P_1(y)$ odd. Take $p_2$ from Lemma 2.1 (with $Z=E$), a product of $a$ affine $\{0,1\}$-indicators, $p_2(y)=1$, $p_2=0$ on $E\setminus y$. Each $x^Sp_2$ is a product of $\lvert S\rvert+a$ affine indicators, so equals $2^{-\lvert S\rvert-a}\sum\pm(-1)^{\xi\cdot x}$, and $\Sigma:=\sum_xH(x)P_1(x)p_2(x)\in2^{-k-a}(1+i)^m\Z[i]=(1+i)^{m-2k-2a}\Z[i]\subseteq(1+i)^{2r}\Z[i]$. On the other hand $H=0$ off $U\cup E$, and $p_2$ kills $E\setminus y$, so $\Sigma=\sum_{x\in U}H(x)P_1(x)p_2(x)+H(y)P_1(y)$. The first sum lies in $2^r\Z[i]=(1+i)^{2r}\Z[i]$; the second has valuation $v(H(y))\le2r-1$. So $v(\Sigma)\le2r-1$, a contradiction. $\square$

For flat states with $\mu_4$ Clifford phases on flats of dimension $\ge m$, the hypothesis $\hat H\in(1+i)^m\Z[i]$ is 41 Lemma 4.4 (refereed Correct by 46).

**Theorem 5.3 ($K=2$ class theorem, $a=1+o(1)$). Proved, modulo 41 Lemmas 3.2, 4.2, 4.3, 4.4 and Thms 3.1, 3.3 (all refereed Correct by 46).** Let $V$ be spanned by $M$ stabilizer states $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$ with arbitrary $\mu_4$ Clifford phases. Let $T=C_k\log n$ ($C_k$ large), call $\tau_j$ low if $m_j\le T$, and let $U$ be the union of the low supports, or more generally any union of $M_U$ flats of dimension $\le T$ containing all low supports. Suppose **every point of $\F_2^n\setminus U$ lies in at most two high supports.** If $\mathrm{cap}(V;D^n_k)\ge1-\delta^2$, then
$$\max(M,M_U)\ \ge\ \frac{(1-\delta^2)\,N}{30\,D_{k+1}(T)}\ =\ \Omega_k\Big(\frac{(1-\delta^2)\,n^k}{\log^{k+1}n}\Big).$$
With $U$ = the union of the low supports ($M_U\le M$): $M=\Omega((1-\delta^2)n^5/\log^6n)$ at $k=5$.

*Proof.* Write $M$ for $\max(M,M_U)$ below; WLOG $M\le N$. (Only $\lvert\Lambda\cap U\rvert\le M_UD_k(T)$ and the cover of $U$ by $M_U$ flats in Lemma 5.1 see $U$; 41 Lemmas 4.2–4.4 and Thm 3.3 hold for any $U\supseteq$ low supports.) Take $\theta=MD_k(T)/N$ and
$$S=\max\Big(\frac{(2M+2)^2MD_k(n)^2}{D_k(T)},\ \frac{D_k(n)N}{MD_k(T)},\ \frac{4MN^2}{D_k(T)}\Big)=n^{O(k)},$$
and require $T+1\ge2k+2\lceil\log_2(5M^2S)\rceil+4$, which holds for $T=C_k\log n$.
1. *Frame and split.* By (0.1) (routes 37/41), $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sup_{f\in W}\lVert f\rVert_{1,\Lambda\setminus U}/\lVert f\rVert$. Split $\Lambda\setminus U$ as in 41 Thm 3.3 with $R$ = the union of the rooted components; $R$ is strongly $(S,\kappa)$-rooted with $\kappa_j\le2M+2$ (41 Lemma 4.2). The sparse part costs $\sqrt{\theta N}\lVert f\rVert=\sqrt{MD_k(T)}\lVert f\rVert$, and the rooted part costs $\le\sqrt{MD_k(T)}\lVert f\rVert$ by the first term of $S$ (41 Cor 3.4). $\lvert\Lambda\cap U\rvert\le MD_k(T)$.
2. *Where $\Lambda_{\rm un}$ lives.* A cell of size $\ge S$ has layer density $\le D_k(n)/S\le\theta$, so it is sparse. Hence every point $x\in\Lambda_{\rm un}$ lies in a small cell covered by some unrooted piece $j$; let $\mathcal K$ be its component and $H=H_{\mathcal K}=\sum_{i\in\mathcal K}g_i\omega_i\mathbf 1_{A_i}$ its kernel web ($g\in\mu_4^{\mathcal K}$, 41 Lemma 4.3). Off $U$, $H$ vanishes on every large cell, so $E=\mathrm{supp}\,H\setminus U$ lies in the small cells of pieces of $\mathcal K$, and $\lvert E\rvert\le5M^2S$ (41 Lemma 4.3.2). All pieces of $\mathcal K$ are high, so $\hat H\in(1+i)^{T+1}\Z[i]$ (41 Lemma 4.4).
3. *Case $H(x)\ne0$.* At most two pieces cover $x$, so $H(x)\in\{u,\ u(1\pm i),\ 2u\}$ with $u\in\mu_4$, and $v(H(x))\le2\le3$. Lemma 5.2 with $r=2$, $m=T+1$ gives $x\in Y^{(2)}_k(U)$. By Lemma 5.1, $\lvert Y^{(2)}_k(U)\rvert\le\sum_{\text{low}}(D_k(T)+D_{k+1}(T))\le2MD_{k+1}(T)$.
4. *Case $H(x)=0$ ("silent" points).* Then $x$ is covered by exactly two pieces $j,l\in\mathcal K$ (one piece, or a partner outside $\mathcal K$, gives a unit). By 41 Lemma 4.3.1, every representation of every $f\in W$ has $a\vert_{\mathcal K}=a_{j_0}g+e$ with $\lvert e_i\rvert\le M\lVert f\rVert/\sqrt S$. So $f(x)=a_{j_0}H(x)+e_j\omega_j(x)+e_l\omega_l(x)$ and $\lvert f(x)\rvert\le2M\lVert f\rVert/\sqrt S$.
5. *Sum.* $\lVert\mathbf 1_{\Lambda_{\rm un}}f\rVert_1\le\sqrt{\lvert Y^{(2)}_k(U)\rvert}\,\lVert f\rVert+N\cdot2M\lVert f\rVert/\sqrt S\le\big(\sqrt{2MD_{k+1}(T)}+\sqrt{MD_k(T)}\big)\lVert f\rVert$ by the third term of $S$. Altogether $\sqrt{N(1-\delta^2)}\le(4+\sqrt2)\sqrt{MD_{k+1}(T)}$, and $(4+\sqrt2)^2<30$. $\square$

*What is new.* 41's Thm 4.5 charged small pair levels one trace at a time ($\le M^2D(T_2)$), which capped $K=2$ at $n^{k/2}$. Here all of them are certified into **one** set $Y^{(2)}_k(U)$ whose size depends only on the low flats. The certificate for a given point can come from any component's web: the closure set is defined by $U$ alone, so using many webs costs nothing extra.

*Scope.*
- The class contains Cor 46.2 (no low pieces) and its dimension-gapped variant. 43's $\mathcal I_q$ without shields (46 §5.3: the $K=2$ instance) is in it only with $U=\{\lvert x\rvert\le2\}$, i.e. $M_U=\binom n2$ coordinate planes; the theorem is then weaker than trivial for it, and its tiny capture is consistent. The class does not contain $\mathcal I_q$ with shields (multiplicity $\le4$ in 41's frame) or 41 Prop 2.1's family (multiplicity $\Theta(\log n)$ on the layer).
- Low pieces are arbitrary: any dimensions $\le T$, any overlaps, any phases. High pieces: arbitrary Clifford phases, arbitrary overlap graph, no conditioning hypothesis.
- As 46 §P notes, the class is not closed under padding (padding destroys $K=2$), and like every class theorem it does not transfer to $T$.
- At $k=5$ the class bound is $n^5/\log^6n$, far beyond $n^{2+\epsilon}$.

## 6. Tests against the adversary zoo

| Family | Relevant statement | Outcome |
|---|---|---|
| 35 point gadget (high $A$, $U\supseteq A\setminus\{p\}$) | Lemma 2.2 | $p\in\mathrm{cl}_k(U)$ when $\dim A>k$; paid by $h_U(k)$. Covering $A\setminus\{p\}$ by flats of dimension $\le T$ avoiding $p$ needs $\ge2^{\dim A-T}$ of them, so gadgets with $\dim A>T+\log_2M$ cannot occur (parity form of 46 Prop 46.1). Consistent. |
| 35 pair gadget | Lemma 5.2 | web $2\cdot\mathbf 1_{A\cap\{\ell=0\}}$: its off-$U$ point has $v=0$ or $2$: certified into $Y^{(2)}$. Consistent. |
| 43 $\mathcal I_q$ without shields | Thm 5.3 | in the class with $U=\{\lvert x\rvert\le2\}$ ($M_U=\binom n2$); no anchored components (46 §P.4); capture $2^{-\Omega(\sqrt n)}$. Consistent. |
| 46 §5.2 lexicographic carving | Thm 4.1 | pocket layer points lie in $\mathrm{cl}_k(U)$, so the completion into an unrooted web must be paid by $\gtrsim M^2/(d\,D_k(T))$ low flats. Explains why 46 could not complete it. |
| 43 §6.4 parity recursion, block-parity flats | Thm 3.1 | big tiles never charged; consistent with $\ge N/\mathrm{polylog}$ small flats. |
| 49 Prop 3.3 ($k=1$, $n\log n$ tiles) | Cor 3.2 | forces $s_L\gtrsim n/\log n$; tight up to a log. |
| 57 cone, $R_d$, 8-point set, random $L$-rich sets, concatenated codes | Cor 2.3 | not tilings with small pockets; Cor 2.3 with $P=\emptyset$ is the cover bound. The 57 barriers concern mass-only bounds and do not touch Lemma 2.2. |
| Kerdock clusters, $E(6)\le7$ gadget, Haar / double Haar, $\Z_4$ ladder, $n$ hyperplanes, 41 Prop 2.1 | Thm 5.3 | multiplicity $\ge3$: outside the class. Lemma 5.2 still applies to any exact integral web they carry, but near-kernels (Haar doubling) are not exact. |
| Route 25 drifting family | Thm 5.3 | multiplicity $\Theta(\text{window})$: outside the class; 41 §5 roots it privately anyway. |

No family in the zoo contradicts Lemmas 2.2, 5.1, 5.2 or Theorems 3.1, 4.1, 5.3.

## 7. Target 4.2 itself, and beyond $K=2$

**7.1 Target 4.2 at $k=5$ (coordinate-free).** Still **open**; this route found neither a proof nor a counterexample. Cor 2.3 gives one small reduction (**Proved**): Target 4.2 with exponent $\alpha$ follows from "every $2^L$-divisible $Q$ has a subset $U$, covered by $\le c^\alpha/\mathrm{polylog}$ flats of dimension $\mathrm{polylog}(\ell)$, with $\lvert Q\setminus U\rvert\le2^{L-1-k}$". This is the cover strengthening of 57 (next step (b)) with an exceptional set of size $2^{L-1-k}$ allowed. It is not needed for anything in the capture programme after §§3–5.

**7.2 Beyond $K=2$ (Sketch).** Lemmas 5.1–5.2 are not specific to $K=2$. Any exact $\Z[i]$-combination $H$ of high pieces with $\lvert\mathrm{supp}\,H\setminus U\rvert\le2^{(T-2k-2r)/2}$ certifies every off-$U$ point where $v(H)<2r$. All such points, over all webs, lie in the single set $Y^{(r)}_k(U)$, with $\lvert Y^{(r)}_k(U)\rvert\le M\sum_{i<r}D_{k+i}(T)$ (polylog for bounded $r$, quasi-polynomial for $r\approx\log n$).
- So for $K\ge3$ the residual of 41 Cor 3.4 shrinks to layer points of unrooted pieces that are **not** certified by an exact integral web of bounded 2-adic depth.
- Combined with 41's "Beyond $K=2$" sketch (components of rank $r_0$ have integral kernel vectors with entries $\le K^{r_0/2}$, hence valuations $\le r_0\log_2K$ at nonzero points), exact webs of rank $O(1)$ are certified at polylog cost.
- What is left is (i) silent points of higher-dimensional kernels (41 Lemma 4.3.1 is special to one-dimensional kernels), and (ii) near-kernels that are not exact (Haar-type doubling, 41 §4 contrast). These are exactly where 41 said "propagation is not additive".

## Hand-back

**Main results.**
1. **Proved: numerology at $k=5$ (§1).**
   - Needed exponent: $\alpha<5/2$ ($\alpha$-form) or $\gamma<3/8$ ($\gamma$-form).
   - Tiling window: $2^L\in[n^5,n^8]$, $c\le n^{2+\epsilon}$, $\gamma\in[0.25,0.40]$.
   - Unconditional exponent: $\alpha_5(\gamma)=\min\{5,1+4/(5\gamma)\}$, below $5/2$ only for $\gamma>8/15$; so $\alpha\in[3,4.2]$ on the window.
   - Counterexample shape: $\gamma\le8/15$, $\delta\gtrsim c^{1/2}$, $\lvert Q\rvert\le\delta^{23/4+}$, typical weights $\gtrsim c^{3/10}$.
   - Flag recursion gives $\alpha_5\le1+\alpha_4$ (needs $\alpha_4<3/2$). Schur products: Conj 5.5$(k=2)$ + Target$(k=3)$ imply Target$(k=5)$.
   - **Remark 1.6:** per-pocket bounds in 41's multi-pocket setting need $\alpha<3/2$, not $5/2$.
2. **Proved: closure lemma (Lemma 2.2) and absorption (Cor 2.3).** If $\mathbf 1_O\perp\mathrm{RM}(D,n)$ and $P=O\setminus U$ has $D\ge k+\lceil\log_2\lvert P\rvert\rceil$, then $P\subseteq\mathrm{cl}_k(U)$, so $\lvert(P\cup U)\cap\Lambda_k\rvert\le h_U(k)\le\sum_uD_k(\dim F_u)$. For $2^L$-divisible $Q=P\sqcup U$ with $\lvert P\rvert\le2^{L-1-k}$: $h_Q(k)=h_U(k)$; tight.
3. **Proved: 43 Conj 6.5, both the disjoint and the overlapping case (Thm 3.1, Cor 3.2), at every $k$, with no polylog beyond $D_k$.** $\lvert P\cap\Lambda_k\rvert\le s_L\,D_k(\lceil\log_2\lvert P\rvert\rceil+k)$, charging only tiles of dimension $\le\log_2\lvert P\rvert+k$ (plus the low flats in the overlapping case). This closes referee 54's scope gap. **Cor 3.3:** partitions of $\F_2^n\setminus P$ with $P\supseteq\tfrac12\Lambda_5$, $\lvert P\rvert=O(\binom n5)$, need $M=\Omega((n/\log n)^5)$ (audit 01's first test).
4. **Proved: 41 Conj 4.7 in the strong $CM$ form (Thm 4.1).** $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le M\,D_k(T)$, using only the odd-cover set of the unrooted pieces. Hence **41 Cor 4.8 is unconditional**: $K=2$ families need $\tilde\Omega(n^{k/2})$ (Cor 4.2).
5. **Proved modulo refereed round-23 lemmas: the $K=2$ class theorem (Thm 5.3).** Suppose every point outside the low supports lies in $\le2$ high supports (arbitrary Clifford phases, arbitrary low pieces). Then $M\ge(1-\delta^2)N/(30D_{k+1}(T))$, i.e. $a=1+o(1)$.
   - The new tools are the mod-$2^r$ closure $Y^{(r)}_k(U)$, with $\lvert Y^{(r)}_k(U)\rvert\le\sum_u\sum_{i<r}D_{k+i}(t_u)$ (Lemma 5.1), and 2-adic certification by exact $\Z[i]$ webs (Lemma 5.2).
   - Points where the web vanishes ("silent") have amplitude $\le2M\lVert f\rVert/\sqrt S$ by 41 Lemma 4.3.1.
   - Inputs used: 41 Lemmas 3.2, 4.2, 4.3, 4.4 and Thms 3.1, 3.3, all refereed Correct by 46.
6. **Open:** Target 4.2 at $k=5$ (coordinate-free). It is no longer needed; §7.1 gives a small reduction.

**Best exponent at $k=5$.** For the class "multiplicity $\le2$ of high supports off the low supports, arbitrary low pieces and phases": $M=\Omega((1-\delta^2)n^5/\log^6n)$ (Thm 5.3). Without the mod-4 step: $\tilde\Omega(n^{2.5})$ (Cor 4.2). For the tiling instance (43 Prop 6.2 / whole-cube carving): $\tilde\Omega(n^5)$. **No bound for all approximants**, so nothing transfers to $T$ yet.

**What a success here buys (task item 4), precisely.**
- Under 41's original accounting, Conj 4.7$'$ gives $n^{k/2}$ (Cor 4.8). The disjoint case of Conj 6.5 would **not** have sufficed: the anchored pockets sit in overlapping configurations (low flats overlap each other and the traces), and per-pocket bounds need $\alpha<3/2$ (Remark 1.6).
- The closure lemma works with parities, so overlaps are free, and all pockets are handled at once by one closure set.
- The mod-4 refinement also removes the trace term. The superquadratic (indeed $a=1+o(1)$) class is the full $K=2$ class of 41 §4 with arbitrary low pieces. This is strictly larger than Cor 46.2 (which needed no low pieces or a dimension gap) and than Known fact 3.

**Next step.**
1. **Referee** Lemma 2.2 (short), Thm 3.1, Thm 4.1, Lemmas 5.1–5.2, and especially Thm 5.3's use of 41 Lemma 4.3.1 at silent points and of Thm 3.3's last slot.
2. **$K\ge3$:** push the closure beyond $K=2$ (§7.2). Lemmas 5.1–5.2 certify every point where some exact, small-support integral web has bounded 2-adic valuation. The residual is (i) silent points of higher-dimensional kernels, and (ii) inexact near-kernels (Haar-type doubling).
   - A concrete target: $K$-bounded families whose unrooted components have kernel rank $O(1)$.
   - Then: whether ill-conditioned near-kernels can create dense cells at all (41 observed that Haar-type chains have no dense cells).
3. Update 41/43/46/49/55/57's REPORT entries: Conj 4.7, Conj 4.7$'$, Conj 6.5 are Proved (pending referee); Conj 5.5 / Target 4.2 / the parity version are demoted to side questions.

**Needs from other routes.**
- Agent 01 (audit): check §1's numbers and Cor 3.3 against your §3.2/§4.
- Agents 03/04: Lemmas 5.1–5.2 are a general tool. Any integral cancellation structure among high pieces whose off-$U$ support is polynomially small is paid for by the low flats alone, at cost $M\sum_{i<r}D_{k+i}(T)$. This may help with bounded multiplicity at $K\ge3$.
- Agent 05 (straightening): no dependence.
- A referee.

