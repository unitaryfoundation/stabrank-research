# Agent 57: Target 4.2 (Schur-power dimension of divisible sets)

Status: DONE (2026-09-28). Target 4.2 is neither proved nor refuted. Three new barriers are Proved, including a new divisible family (§2) that caps every flag/section argument at $\alpha\ge2$. The remaining construction template is reduced to a question on $q$-ary divisible codes (§4). See Hand-back.

Notation as in 55: $Q\subseteq\F_2^n$ is $2^L$-divisible, $\ell=\lvert Q\rvert=c2^L$, $\delta$ = affine dimension, $h_Q(k)=\dim E_k(Q)$, $D_k(m)=\binom m{\le k}$. Target 4.2: $h_Q(k)\le c^{\alpha}\,\mathrm{polylog}(\ell)$ with $\alpha<k/2$.

## 1. Reformulations and the numerology of a counterexample

**Lemma 1.1 (dual form). Proved.** $h_Q(k)=\lvert Q\rvert-\sigma_k(Q)$, where $\sigma_k(Q)=\dim\{G\subseteq Q:\ \mathbf 1_G\in\mathrm{RM}(n-k-1,n)\}$ (the codewords of $\mathrm{RM}(k,n)^\perp$ supported inside $Q$). Consequently, for $2^L$-divisible $Q$ and $k\le L-1-k$,
$$h_Q(k)\ \le\ \sigma_{L-1-k}(Q)=\dim\{G\subseteq Q:\ u_G(S)\ \text{even for all}\ \lvert S\rvert\le L-1-k\},$$
with equality for an $L$-flat (both sides equal $D_k(L)$).

*Proof.* $E_k(Q)^\perp$ inside $\F_2^Q$ is $\{G:\sum_{q\in G}p(q)=0\ \forall\deg p\le k\}=\{G:\mathbf 1_G\in\mathrm{RM}(k,n)^\perp\}$, and $\mathrm{RM}(k,n)^\perp=\mathrm{RM}(n-k-1,n)$. For the inequality: $E_k(Q)\perp E_{L-1-k}(Q)$ (49 Lemma 5.3), so $E_k(Q)\subseteq E_{L-1-k}(Q)^\perp$, which is the space in the display. For an $L$-flat, $\mathrm{RM}(n-L+k,n)$ words inside the flat are $\mathrm{RM}(k,L)$. $\square$

So Target 4.2 at $k=3$ is implied by: *a $2^L$-divisible set of size $c2^L$ contains at most $c^{3/2-\epsilon}$ independent subsets that are $\mathrm{RM}(n-L+3,n)$-codewords* (words of weight between $2^{L-3}$ and $8c\cdot2^{L-3}$). Low-weight structure theorems for high-order RM codes at weight $O(c)\cdot d_{\min}$ with $c$ polynomial are not available (Kaufman–Lovett–Porat is for fixed order; recalled), so this does not by itself prove anything.

**Lemma 1.2 (where a counterexample can live). Proved.** Write $c=2^{\gamma L}$. A counterexample to Target 4.2 at $k=3$ ($h_Q(3)\ge c^{3/2}$, beyond polylog) needs:
- $\gamma\le4/3$, by 55 Cor 2.2 ($h_Q(3)\le c\,2^{2L/3}O(L)$);
- $\delta\ge c^{1/2}=2^{\gamma L/2}$, by $h\le D_3(\delta)$;
- hence $\lvert Q\rvert=2^{(1+\gamma)L}\le\delta^{2(1+\gamma)/\gamma}$: $Q$ is a set of size **polynomial in its affine dimension**, i.e. a sparse, spread-out configuration, not an algebraic variety in few variables. Every "algebraic" divisible set (zero sets and images of low-degree maps on $m$ variables, determinantal sets, quadrics, RM/Veronese images) has $\delta=\mathrm{poly}(\log\lvert Q\rvert)$ and so $h=\mathrm{polylog}$.
- Point-level form: a $2^L$-divisible $Q$ with $h_Q(3)\ge\lvert Q\rvert/\mathrm{polylog}$ exists only for bounded $L$ (Cor 2.2 gives $h_Q(3)/\lvert Q\rvert\le O(L)2^{-L/3}$). So configurations like $R_d$ ("every function is cubic") cannot be scaled up.

## 2. The cone over a normal rational curve (new family; kills the flag strategies)

**Construction.** Let $q=2^s$, $2\le K\le q+1$, and let $m(\alpha)=(1,\alpha,\dots,\alpha^{K-1})$ for $\alpha\in\F_q$, $m(\infty)=(0,\dots,0,1)$. Put $U_\alpha=\F_q\,m(\alpha)$ (an $\F_2$-subspace of dimension $s$) and
$$\mathrm{Cone}_K(q)=\bigcup_{\alpha\in\F_q\cup\{\infty\}}U_\alpha\ \subseteq\ \F_q^K\cong\F_2^{sK}.$$

**Proposition 2.1. Proved.** $Q=\mathrm{Cone}_K(q)$ satisfies:
1. $\lvert Q\rvert=q^2$ and $Q$ is $2^s$-divisible. So $L=s$ and $c=q=2^L$ ($\gamma=1$).
2. $\delta=sK$; with $K=q/2$ this is $\delta=cL/2$, within a factor 4 of Theorem 1.2 (55).
3. **Every** nonempty proper affine hyperplane section has $\lvert Q\cap H\rvert\ge\min\{(q+2-K)q/2,\ q(q-1)/2\}$; for $K\le q/2+1$ this is $\ge\lvert Q\rvert/4$.
4. $h_Q(k)\le(q+1)D_k(s)=(c+1)D_k(L)$ for every $k$ (cover by the $q+1$ flats $U_\alpha$). So Conj 5.5 holds for it.

*Proof.* Any two of the $q+1$ curve points are $\F_q$-independent ($K\ge2$), so the $U_\alpha$ meet pairwise only in $0$ and $\lvert Q\rvert=(q+1)(q-1)+1=q^2$. As integer functions, $\mathbf 1_Q=\sum_\alpha\mathbf 1_{U_\alpha}-q\,\delta_0$. For $\xi\in(\F_2^{sK})^*$, $\hat{\mathbf 1}_{U_\alpha}(\xi)=2^s[\xi\perp U_\alpha]$ and $\hat\delta_0=1$, so $\hat{\mathbf 1}_Q(\xi)=2^s\big(\#\{\alpha:\xi\perp U_\alpha\}-1\big)\in2^s\Z$. This gives 1. The curve spans $\F_q^K$ (Vandermonde), so $\delta=sK$. For 3: write $\xi(x)=\mathrm{Tr}\langle\lambda,x\rangle$ with $\lambda\in\F_q^K\setminus0$. Then $\xi\perp U_\alpha$ iff $\langle\lambda,m(\alpha)\rangle=0$, i.e. $\alpha$ is a root of $f_\lambda(X)=\sum_j\lambda_jX^j$ (with $\infty$ a root iff $\lambda_{K-1}=0$). A nonzero polynomial of degree $\le K-1$ has at most $K-1$ projective roots. On each $U_\alpha$ with $\xi\not\perp U_\alpha$, $\xi=1$ on exactly $2^{s-1}$ points. So $\lvert Q\cap\{\xi=1\}\rvert\ge(q+2-K)2^{s-1}$, and $\lvert Q\cap\{\xi=0\}\rvert=q^2-\lvert Q\cap\{\xi=1\}\rvert\ge q^2-(q+1)q/2$. $\square$

(It is a genuine set, not a multiset. It is the RS-concatenated code with simplex inner code, made affine by the choice $N=q+1$ of block count, which is what makes $N-1\equiv0\pmod{2^s}$.)

**Corollary 2.2 (flag recursion is capped at $\alpha=2$). Proved.** Let $B_{k-1}(m,L')$ be *any* valid bound, i.e. $h_R(k-1)\le B_{k-1}(\lvert R\rvert/2^{L'},L')$ for every $2^{L'}$-divisible set $R$. Then the flag recursion (55 Lemma 4.3)
$$h_Q(k)\le h_Q(k-1)+\sum_{i=1}^\delta B_{k-1}\big(\lvert Q_i\rvert/2^{L-1},L-1\big)$$
evaluated on $\mathrm{Cone}_{q/2}(q)$, for **every** choice of basis, is $\ge\delta\cdot\frac c2D_{k-1}(L-1)\approx\frac{c^2L^k}{4(k-1)!}$, while the truth is $\le(c+1)D_k(L)$.

*Proof.* Validity forces $B_{k-1}(m,L')\ge mD_{k-1}(L')$ at integers $m$ (disjoint union of $m$ $L'$-flats). Each $Q_i$ is a nonempty proper hyperplane section, so $\lvert Q_i\rvert/2^{L-1}\ge(q^2/4)/2^{s-1}=c/2$ by Prop 2.1(3). $\square$

So **ideas (1)+(2) of the brief cannot reach Target 4.2**: the flag recursion, fed with the best possible mass-based bound for the sections (even the exact truth for sets of that mass), gives at best $\alpha=2>3/2$; fed with Theorem 1.2 at the bottom it gives $\alpha=k$ (Prop 4.1). The projection variant ($h_Q(k)\le h_{\pi_vQ}(k)+h_{Q\cap\{a=1\}}(k-1)$ for $a(v)=1$, Proved by writing $p=r+as$ with $r,s$ free of the coordinate $a$) has the same defect. The same family also **refutes** the natural lemmas "every divisible code has a nonempty hyperplane section of mass $\le c^{\beta}$, $\beta<1$" and "has a basis of low-weight words" (all words have weight $\ge\ell/4$), which is what a flag proof would need.

(Answer to the brief's question in idea (2): yes, trivially. If $Q$ is $2^M$-divisible then $\hat{\mathbf 1}_{Q\cap\{a=1\}}(\xi)=\tfrac12(\hat{\mathbf 1}_Q(\xi)\mp\hat{\mathbf 1}_Q(\xi+a))\in2^{M-1}\Z$. So the flag recursion does carry divisibility down; the problem is the mass, as above.)

What the cone does show: $h_Q(1)$ can be $\Theta(cL)$ while every section is heavy, and the only thing controlling $h_Q(3)$ is the **cover** by $c+1$ flats. Any proof of Target 4.2 must find that cover (or an equivalent algebraic certificate), because no restriction/section statistic sees it.

## 3. Three more barriers (what a proof must use)

**Proposition 3.1 (local richness is not enough). Proved (Chernoff + union bound).** Call $Q$ *$L$-rich* if every affine flat $V$ of codimension $j\le L$ that meets $Q$ has $\lvert Q\cap V\rvert\ge2^{L-j}$. Every $2^L$-divisible set is $L$-rich (49 Lemma 1.1(b)). But there are $L$-rich sets with $\lvert Q\rvert=c2^L$ and $h_Q(3)\ge c^3/(10^3L^3)$, i.e. $\alpha=3$: Target 4.2, and even any $\alpha<3$, fails for $L$-rich sets.

*Proof.* Take $4L(L+\log_2c+2)\le c\le2^{L/2}$, $\delta=\lfloor c/(4L)\rfloor$ (so $\lvert Q\rvert\le2^{\delta-1}$), and let $Q$ be a uniformly random subset of $\F_2^\delta$ of size $c2^L$.
- Richness. For a fixed point $q$ and a fixed flat $V\ni q$ of codimension $j\le L$, $\lvert(Q\setminus q)\cap V\rvert$ is hypergeometric with mean $\approx c2^{L-j}$, so by the Chernoff bound (valid for the hypergeometric) it is $<2^{L-j}$ with probability $\le\exp(-c2^{L-j}/4)$ once $c\ge4$. There are $\le2^\delta\cdot2^{j(\delta+1)}$ pairs $(q,V)$. The union bound $\sum_{j\le L}2^{(j+1)(\delta+1)}e^{-c2^{L-j}/4}$ is dominated by $j=L$, where it is $2^{(L+1)(\delta+1)}e^{-c/4}\le e^{0.18c+O(L)-0.25c}\to0$.
- Cubic rank. A nonzero cubic $p$ has $\ge2^{\delta-3}$ ones, so $Q$ avoids $\mathrm{supp}\,p$ with probability $\le(7/8)^{\lvert Q\rvert}$. By the union bound over $2^{D_3(\delta)}$ cubics, no nonzero cubic vanishes on $Q$ w.h.p., because $\lvert Q\rvert=c2^L\ge c^3\ge6D_3(\delta)$ for $c\le2^{L/2}$.

So w.h.p. $Q$ is $L$-rich and $h_Q(3)=D_3(\delta)\ge(c/4L)^3/7$. $\square$

*Moral.* The consequences of divisibility "at a point" (every flat through $q$ is populated) allow random sets. A proof must use the **exact congruences** $\lvert Q\cap V\rvert\in2^{L-j}\Z$ globally, as Delsarte does at $k=1$.

**Proposition 3.2 (Delsarte on $E_k$ is capped at Cor 2.2 of 55). Proved.** Any bound on $h_Q(k)$ that uses only the length $\ell$, the divisibility $2^{e}$ ($e=\lceil L/k\rceil-1$, Lemma 2.1 of 55) and the minimum distance of the code $E_k(Q)$ cannot beat $c\,2^{(1-1/k)L}\,\Omega(1)$.
- Minimum distance first. **Proved:** $E_k(Q)$ has minimum distance $\ge2^{L-k}$. For $p$ of degree $\le k$ and $R=Q\cap\{p=1\}\ne\emptyset$: for every monomial $m$ of degree $<L-k$, $\sum_{x\in R}m(x)=\sum_{x\in Q}(pm)(x)\equiv0\pmod2$ (degree $<L$, 49 Lemma 4.1). So $\mathbf 1_R\in\mathrm{RM}(n-L+k,n)$, whose minimum weight is $2^{L-k}$.
- Now the competitor: concatenate an outer code over $\F_{2^{e+1}}$ of length $N_o=\ell/2^{e+1}$, relative distance $2^{-k-1}$ and rate $\ge1-H_{2^{e+1}}(2^{-k-1})\ge1/2$ (Gilbert–Varshamov) with the inner code $\mathrm{RM}(1,e+1)$ (all nonzero weights $2^e$). All weights are $2^e\cdot$(outer weight): divisible by $2^e$, minimum distance $\ge2^e\cdot2^{-k-1}N_o=\ell2^{-k-2}\ge2^{L-k}$ when $c\ge4$, and dimension $\ge\frac12N_o(e+1)=\Theta(c\,2^{L-L/k}L/k)$.

So distinct-weight counting (idea (3) of the brief), even with the minimum distance, is capped at $\gamma=1-1/k$ in 55's bookkeeping. A proof must use that $E_k(Q)$ is a **Schur power** (or the geometry of $Q$). The "$k$-fold moment" variant (Delsarte on the family $X_k=\{\mathbf 1_{Q\cap V}:\mathrm{codim}\,V\le k\}$, whose pairwise distances lie in $2^{L-2k+1}\Z$) bounds $\log\lvert X_k\rvert=\Theta(\delta)$ and reproduces Theorem 1.2 with a worse constant; it says nothing about $h_Q(k)$.

**Remark 3.3 (Hilbert-function bookkeeping is not enough). Sketch.** With standard monomials for a degree-compatible order, $h_Q(k)=\#\{S\in\mathcal S:\lvert S\rvert\le k\}$ for a down-set $\mathcal S$ with $\lvert\mathcal S\rvert=\lvert Q\rvert$. Lemma 1.1 says $h_Q(k)\le\#\{S\in\mathcal S:\lvert S\rvert\ge L-k\}$. Feeding in all of: duality at every pair $(a,b)$, Theorem 1.2 applied to every $E_j(Q)$, and Kruskal–Katona, I find down-sets with $h(3)\ge c^{3/2}$ whenever $\gamma=\log_2c/L$ is small (the extremal down-set is "all $\le3$-sets of a $c^{1/2}$-set, plus the shadow of $\binom{[L+\log c]}{L-3}$"; the binding constraint is $(1+u)H(u/(1+u))=1.5\gamma$ versus $u>\gamma$, which fails only for $\gamma\gtrsim0.35$). This agrees with 49's remark that Hilbert-function growth alone cannot give the result.

## 4. Counterexample search: the $q$-ary cone template

Lemma 1.2 says a counterexample is a sparse, spread-out union of pieces. The cone of §2 is the natural template for "many small flats in general position".

**Proposition 4.1 (divisibility of $q$-ary cones). Proved.** Let $q=2^s$, let $M\subseteq\mathrm{PG}(K-1,q)$ be a set of $N$ points, and let $Q=\bigcup_{m\in M}\F_qm\subseteq\F_2^{sK}$ (fibres of $\F_2$-dimension $s$ meeting only in $0$). Let $L=s+j$ with $j\le s$. Then $Q$ is $2^L$-divisible iff
- $N=1+qt$ with $t\equiv1\pmod{2^j}$, and
- $\lvert M\cap H\rvert\equiv t\pmod{2^j}$ for every hyperplane $H$; equivalently, all weights of the $q$-ary projective code with columns $M$ are divisible by $2^j$.

Then $c=(1+(q-1)t)/2^j\approx N2^{-j}$. (For the multiset $\sum_m\mathbf 1_{\F_qm}$, the condition is just: all $q$-ary weights and $N$ divisible by $2^j$.)

*Proof.* As in Prop 2.1: $\hat{\mathbf 1}_Q(\xi)=q\,\lvert M\cap H_\lambda\rvert-(N-1)$ for $\xi=\mathrm{Tr}\langle\lambda,\cdot\rangle\ne0$, and $\hat{\mathbf 1}_Q(0)=(q-1)N+1$. The second condition mod $2^{s+j}$ forces $N\equiv1\pmod q$, and then $1+(q-1)t\equiv0\pmod{2^j}$, i.e. $t\equiv1$ since $q\equiv0\pmod{2^j}$. The first gives $\lvert M\cap H\rvert\equiv t\pmod{2^j}$. The weight is $N-\lvert M\cap H\rvert\equiv1+qt-t\equiv0$. $\square$

**What a counterexample of this type needs (Sketch, heuristic counting).** On $\F_qm$, an $\F_2$-cubic restricts to $y\mapsto\sum_{\mathrm{wt}_2(e)\le3}\mathrm{Tr}(A_e(m)y^e)$, where $A_e$ runs over the Frobenius-twisted forms of type $e$ (dimension $\approx K^{\mathrm{wt}(e)}$ over $\F_q$). So
$$h_Q(3)\approx\sum_{\mathrm{wt}_2(e)\le3}\mathrm{rank}\big(A\mapsto(A(m))_{m\in M}\big)\le N\,D_3(s),$$
with near-equality iff $M$ imposes independent conditions on each type ("cubically generic", needs $K^3\gtrsim N$). Target 4.2 fails iff this is $\ge c^{3/2}\approx N^{3/2}2^{-3j/2}$, i.e. roughly iff
$$N\lesssim2^{3j}s^6,\qquad K\gtrsim N^{1/3},\qquad M\ \text{cubically generic}.$$
Also 55 Cor 2.2 applied to $Q$ gives $h_Q(3)\le N2^{-j/3}2^{2s/3}O(L)$, so one needs $s\gtrsim j/2$: the fibre dimension must be a constant fraction of $L$ (bounded $s$, e.g. Hermitian self-orthogonal $\F_4$-codes, which are plentiful but only 2-divisible, is useless).

**The obstruction I can see (Proved, mod-2 part).** 49 Lemma 5.3 ($E_a(Q)\perp E_b(Q)$ for $a+b\le L-1$), applied to $\F_2$-polynomials that restrict to $\mathrm{Tr}(F(m)y^{q-1})$, gives: $\sum_{m\in M}F(m)=0$ in $\F_q$ for **every** twisted form $F$ of type $q-1$ (weight $s\le L-1$), i.e. for $F=\prod_{u<s}\ell_u^{2^u}$ with arbitrary linear forms $\ell_u$. For $q=4$ this is exactly Hermitian self-orthogonality. In particular, the evaluation spaces of type $e$ and type $q-1-e$ on $M$ are orthogonal. So when $\mathrm{wt}(e)=3$, cubic genericity (rank $\approx N$ on type $e$) forces $M$ to be very degenerate for the complementary type, of weight $s-3$, whose form space has dimension $\approx K^{s-3}\gg N$. A generic point set cannot do both. Every example I know that does both (lines and partial line spreads, affine planes $\mathrm{AG}(2,q)$, subgeometries $\mathrm{PG}(K-1,2)$ and $\mathrm{RM}$-codeword subsets of them, ovoids, hyperovals, Kerdock/bent/quadric cones) is either a union of $\F_q$-subspaces (then $Q$ is a union of $L$-flats, cover bound) or lives in $K=O(1)$ or $K=\mathrm{polylog}$ dimensions (then $h=\mathrm{polylog}$). The binary-point subgeometry case tensors: $Q=\F_q\otimes M$ gives $h_Q(3)\le D_3(s)h_M(3)$ and reduces to the same question for $M$.

**Question 4.2 (the precise open case).** Does there exist, for $j\to\infty$ and $s\ge j/2$, a projective $q$-ary code ($q=2^s$) of length $N\le2^{3j}$ and dimension $K\ge N^{1/3}$, all of whose weights are divisible by $2^j$, whose point set is cubically generic? (For $j=s$ these are the $q$-divisible point sets of Honold–Kiermaier–Kurz, recalled; the known classifications of small ones are sums of lines plus sporadic examples.) A yes refutes Target 4.2 at $k=3$. A no, with proof, proves Target 4.2 for the cone class.

## 5. What is proved about $\alpha$

**Proposition 5.1 (current unconditional exponent). Proved** (55 Prop 4.1 and Cor 2.2 combined). With $c=2^{\gamma L}$, $h_Q(3)\le c^{\alpha(\gamma)}\mathrm{poly}(L)$ where $\alpha(\gamma)=\min\{3,\ 1+\tfrac2{3\gamma}\}$. This is below $3/2$ only for $\gamma>4/3$, where the Target is trivial. In the tiling regime ($2^L\in[n^3,n^4]$, $c\le n^{2+\epsilon}$, so $\gamma\in[\approx1/4,\approx2/3]$) it gives $\alpha\ge2$, i.e. only linear $M$. No improvement was found.

**Proposition 5.2 (Target under a low-weight basis). Proved.** If $E_1(Q)$ has a basis $1,a_1,\dots,a_\delta$ with $\lvert Q\cap\{a_i=1\}\rvert\le w2^{L-1}$ for all $i$, then $h_Q(3)\le2(1+\delta)\,D_2(2w(L+1))\le8c\,w^2L^3(1+o(1))$. So Target 4.2 holds at $k=3$ whenever $w\le c^{1/4-\epsilon}$.

*Proof.* Flag recursion (55 Lemma 4.3) twice: $h_Q(3)\le h_Q(2)+\sum_ih_{Q_i}(2)$ and $h_Q(2)\le h_Q(1)+\sum_ih_{Q_i}(1)$. Use $h_{Q_i}(r)\le D_r(\delta_i)$ with $\delta_i\le2w(L+0.443)$ (Theorem 1.2 for the $2^{L-1}$-divisible $Q_i$, of mass $\le w$ in units of $2^{L-1}$), and $\delta\le2c(L+0.443)$. $\square$

By §2, this hypothesis can fail badly ($w\approx c/2$ for the cone) while the Target holds. So Prop 5.2 is only a sufficient condition.

**Other families checked, all obey (Proved or immediate):** Kerdock-set spreads $\{(x,Ax)\}$ (not divisible as sets; as multisets they are $\delta=2m$, so $h=\mathrm{poly}(m)$); bent/quadric supports and polynomial images ($\delta=O(\log\lvert Q\rvert)$); $\mathrm{Cone}_K(q)$ ($c+1$ flats); twisted fibrations with linear or polynomial dependence of the fibre on the base (these are polynomial images, $h\le D_{3(r+1)}(s+L)$ while $c\ge2^{(r-1)L}$).

## Hand-back

**Verdict.** Target 4.2 is **open**. I found no counterexample, and I found no $\alpha<3$ that holds uniformly. The best exponent is unchanged: $\alpha(\gamma)=\min\{3,1+2/(3\gamma)\}$ (Prop 5.1), which gives only linear $M$ in the tiling regime. The main output is a set of proved barriers, which show that the Target is a structure theorem in disguise.

**Main results.**
1. **Proved, Prop 2.1: a new divisible family, the cone over a normal rational curve.** It is $\mathrm{Cone}_K(q)=\bigcup_{\alpha\in\mathrm{PG}(1,q)}\F_q(1,\alpha,\dots,\alpha^{K-1})\subseteq\F_2^{sK}$, $q=2^s$.
   - It is a genuine $2^L$-divisible set with $L=s$, $c=2^L$, and $\delta=cL/2$ (within a factor 4 of Theorem 1.2).
   - Every nonempty proper hyperplane section holds $\ge\lvert Q\rvert/4$.
   - Yet $h_Q(k)\le(c+1)D_k(L)$, by the cover.
2. **Proved, Cor 2.2: the flag recursion is capped at $\alpha\ge2$.** This holds even when it is fed the exact optimal bound for the sections. So ideas (1) and (2) of the brief cannot reach $\alpha<3/2$. The cone also refutes "some hyperplane section is light" and "low-weight basis".
   - Idea (2)'s sub-question has answer yes, trivially: restrictions of $2^M$-divisible sets are $2^{M-1}$-divisible.
3. **Proved, Prop 3.1: local richness is insufficient.** Random sets satisfy every "flat through a point" consequence of divisibility and have $h_Q(3)\approx(c/4L)^3/7$. A proof must use the exact global congruences.
4. **Proved, Prop 3.2: Delsarte on $E_k(Q)$ is capped at 55 Cor 2.2.** This includes the minimum distance, which I show is $\ge2^{L-k}$. The cap comes from concatenated codes (GV outer code, $\mathrm{RM}(1,e+1)$ inner code). So idea (3), distinct weights or moments, cannot work without using the Schur-power structure.
5. **Proved, Lemma 1.1 (dual form):** $h_Q(k)\le\sigma_{L-1-k}(Q)$, the number of independent $\mathrm{RM}(n-L+k+1,n)$-codewords inside $Q$, with equality for flats.
6. **Proved, Lemma 1.2 (numerology of a counterexample).** It needs $\gamma\le4/3$, $\delta\ge c^{1/2}$, and $\lvert Q\rvert\le\mathrm{poly}(\delta)$. So all algebraic sets (varieties, polynomial images, bent, Kerdock, quadrics) are useless, since they have $\delta=\mathrm{polylog}$.
7. **Proved, Prop 4.1 plus the mod-2 obstruction; Sketch for the counting.** $q$-ary cones $\bigcup_{m\in M}\F_qm$ are $2^{s+j}$-divisible iff the $q$-ary code of $M$ is $2^j$-divisible (plus arithmetic conditions on $N$). This reduces the only remaining construction template to **Question 4.2**: are there projective $q$-ary $2^j$-divisible codes ($s\ge j/2$) of length $N\le2^{3j}$ and dimension $K\ge N^{1/3}$ that are cubically generic?
   - Divisibility forces $\sum_{m\in M}F(m)=0$ for all type-$(q-1)$ twisted forms (Hermitian self-orthogonality when $q=4$).
   - So the type-$e$ and type-$(q-1-e)$ evaluation spaces on $M$ are orthogonal. This is the tension that should kill the template.
8. **Proved, Prop 5.2:** the Target holds whenever $E_1(Q)$ has a basis of sections of mass $\le c^{1/4-\epsilon}$.

**Labels summary.**
- Proved: Lemmas 1.1, 1.2; Props 2.1, 3.1, 3.2, 4.1, 5.1, 5.2; Cor 2.2; the mod-2 obstruction in §4.
- Sketch: Remark 3.3; the cubic-rank count in §4.
- Conjecture (implicit): Target 4.2 itself. Its natural strengthening is "every $2^L$-divisible $Q$ is covered by flats of total cubic cost $c^{3/2-\epsilon}\mathrm{polylog}$". It holds on every known family, and on the cone it is the *only* mechanism that works.
- Refuted: the low-weight-section and low-weight-basis lemmas (by the cone), and the sufficiency of richness (Prop 3.1).

**Next steps.**
- (a) Settle Question 4.2. This is a finite-geometry question about $q$-divisible point sets (Honold–Kiermaier–Kurz, Kurz) and may already be in that literature. Please check. A yes is a counterexample to Target 4.2 at $k=3$.
- (b) Try to prove a **structure theorem**: a $2^L$-divisible set is covered by flats of dimension $\mathrm{poly}(L)$ with total cubic cost $c^{1+o(1)}$. Prop 3.1 shows it must use exact congruences, and §2 shows it must find non-disjoint covers (the $c+1$ flats of the cone share a point).
- (c) For the programme, consider bounding the layer count $\lvert Q\cap\Lambda_3\rvert$ directly, using the application structure $Q=P\sqcup(\text{small flat tiles})$ with $\lvert P\rvert<2^L$, instead of the coordinate-free $h_Q(3)$. That class is much narrower than all divisible sets.

**Needs from other routes.** A referee for Prop 2.1 / Cor 2.2 (short) and Prop 3.1 (constants). A literature check on $q^r$-divisible point sets for Question 4.2.
