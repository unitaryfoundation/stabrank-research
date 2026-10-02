# Route 34: the odd-flat hitting number $h(n,K)$

Agent log, 2026-09-26 (routes 19/30 agent). Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

**Definition.** A flat $F\subseteq\mathbb F_2^n$ is *odd* if $\lvert F\cap\Lambda_2\rvert$ is odd. A pair $(A,\kappa)$ ($A$ a flat) *resolves* $F$ if $A\cap F\ne\emptyset$ and $\dim(A\cap F)\le\kappa$. $h(n,K)$ is the least $r$ such that some $(A_l,\kappa_l)_{l\le r}$ with all $\kappa_l\le K$ resolves every odd flat.

By route 19 Lemma 2.1(i), every decomposition of $D^n_2$ with depths $\le K$ has $r\ge h(n,K)$.

## Plan
1. Basic facts: monotonicity, trivial bounds, the link to route 31's $P(n)$.
2. One-edge flats. These are the natural hard instances: a reformulation, per-term "resolution mass", and tests on the sieve tilings and the $120/19$ tile.
3. The fractional version is $\Theta(n)$ (upper bound proved). So every averaging / LP-type lower bound is capped at $3.5n$.
4. Integral structure: scales, per-scale covering, the pair-covering lemma, and the adversaries (absorb / avoid). Where a super-linear bound would have to come from.
5. Summary.

## 1. Basic facts

**Prop 1.1 (Proved).**
- (a) Without loss of generality every $\kappa_l=K$, since resolving is monotone in $\kappa$. And $h(n,K)$ is non-increasing in $K$.
- (b) $h(n,K)\le\binom n2$: the points $\{p\}$, $p\in\Lambda_2$, with $\kappa=0$ work, because every odd flat contains an edge.
- (c) $h(n,K)\le\chi_{\le K}(D^n_2)$, the least rank of a decomposition with depths $\le K$. So $h(n,2)\le\tfrac{19}{120}\binom n2+o(n^2)$ (the $120/19$ tile has depths $0,2$), and $h(n,0)\le1+P(n)$ (route 31's partition decomposition $\mathbf 1_V-\sum_F\mathbf 1_F$ is integral).
- (d) $h(n,K)\ge\binom{n-\mu}2-\mu(n-1)$ whenever the configuration has $\mu=\sum_l\min(\kappa_l+1,\dim A_l)$ and no junk-like terms. In particular $h(n,K)\ge\min\big((2-\sqrt3)n/(K+1),\ cn^2/2^K\big)-o(n)$: route 19, Thm 5.1, which only used 2.1(i).
- (e) Odd flats of dimension $\le K$ are all resolved by the single pair $(\mathbb F_2^n,K)$. Only odd flats of dimension $\ge K+1$ matter.

*Proof of (d), small-term branch.* Junk-like terms (dimension $\le K$) have $\le2^K$ points, and each odd coset needs one of them. So there are at least $\#\text{odd cosets}/2^K$ of them. $\square$

**Remark (route 31).** $P(n)$ is the cancellation-free partition problem. $h(n,0)$ is *weaker*: it only asks that every odd flat meets some support in exactly one point. By (c), a super-linear lower bound for $h(n,0)$ implies one for $P(n)$, and a linear upper bound for $P(n)$ would give one for $h(n,0)$. Route 31 has $P(n)\ge n-O(\log n)$ and conjectures $\Theta(n^2)$.

### 1.1 Robust form requested by route 35 (Prop 8.1 there)

Route 35 needs lower bounds for $h(n,K;\mathcal B)$: only odd flats **avoiding** a few "deep" supports $B_1,\dots,B_t$ ($\dim B_j\le n-2$) must be resolved.

**Prop 1.2 (Proved): the robust form fails as stated for $t\ge3$.** Take $B_j=\{x_j=0\}\cap V$ for $j=1,2,3$ ($\dim n-2$).
- An edge avoiding all three must have $x_1=x_2=x_3=1$, which is impossible. So no odd flat avoids them, and $h(n,K;\{B_1,B_2,B_3\})=0$.
- With $t=2$ the only surviving edge is $e_1+e_2$, so $h\le1$ (one point).
- With $t=1$ the surviving edges form a star at vertex 1, and the odd-coset argument still gives a linear bound (Prop 1.3).

**Prop 1.3 (robust linear bound; Proved for $t=1$, Sketch for general $t$).** Let $E'$ be the set of edges avoiding $\bigcup_jB_j$, and let $G'$ be the graph formed by $E'$. Apply route 19's odd-coset theorem inside a coset $c+W$, with $W=\bigcap H_j$ and $H_j\supseteq\mathrm{dir}B_j$ a hyperplane, chosen with $c$ on the side of each $H_j$ away from $B_j$. Lemma 5.2 of route 19 generalises to $\#\text{odd cosets}\ge\nu_I-u\,\Delta(G')$: take the independent set $I$ as there, where $\nu_I$ counts the edges of $G'$ inside $I$ and $\Delta$ is the maximum degree. The result is $h(n,K;\mathcal B)\ge c\,m'/((K+1)\Delta')$-type bounds, i.e. linear in the number of vertices of $G'$ that keep a large degree.
- For the star ($t=1$): $\#\text{odd cosets}\ge(n-1)-2u$, so $h\ge(n-1)/(2(K+1))-O(1)$.

**So the robust form is exactly as strong as what the deep supports leave of $\Lambda_2$.** Deep terms of dimension $n-2$ can delete all edges with three flats. Route 35's inequality is useful only if deep supports provably leave $\Omega(n^2)$ edges, e.g. if they are few *and* of dimension $\le n-3$ in general position. Here route 18 Thm 2.1 on full-support terms is the right tool, as route 35 says. Since the bound itself is only linear (below), this matters only if §4's question has a positive answer.

## 2. One-edge flats

For an edge $p$ and a set $Y\supseteq p$, put $G_{p,Y}=\{x:\ p\subseteq\mathrm{supp}\,x\subseteq Y\}=p+\mathbb F_2^{Y\setminus p}$. It contains exactly one edge, $p$, so it is odd.

**Lemma 2.1 (Proved).** $(A,\kappa)$ resolves $G_{p,Y}$ iff $A_Y:=A\cap\mathbb F_2^Y$ contains a point $x\supseteq p$ and $\dim\big(A_Y\cap\{x_p=11\}\big)\le\kappa$. Moreover, if $A_Y\ni x$ with $x\supseteq p$, then $\dim(A\cap G_{p,Y})=\dim(\mathrm{dir}A\cap\mathbb F_2^{Y\setminus p})$.
*Proof.* $A\cap G_{p,Y}=A_Y\cap\{x_p=11\}$. Its direction is $\mathrm{dir}A\cap\{v:\mathrm{supp}\,v\subseteq Y,\ v_p=0\}$. $\square$

So a term helps at $(p,Y)$ only if its trace on the coordinate subspace $\mathbb F_2^Y$ is small and contains a point covering the pair $p$. Two extremes:
- **A point $x$ of weight $w$** resolves $(p,Y)$ iff $p\subseteq x\subseteq Y$.
- **A generic flat of dimension $a$** (a coset of a random code) has trace dimension $\approx\max(0,a-(n-\lvert Y\rvert))$, and is nonempty roughly when $\lvert Y\rvert\ge n-a$. Its trace points have weight about $\lvert Y\rvert/2$ and cover about $1/4$ of the pairs of $Y$. So it resolves a **constant fraction** of the one-edge flats with $\lvert Y\rvert\in[n-a,n-a+K]$, and almost none elsewhere.

**Resolution mass.** For random $Y$ (each coordinate independently with probability $\tfrac12$, conditioned on $p\subseteq Y$), let $f_A(p)=P_Y[(A,K)\text{ resolves }G_{p,Y}]$ and $M(A)=\sum_pf_A(p)$. In any resolving configuration, $\sum_lM(A_l)\ge\binom n2$.

**Tests (hand checks, $K=2$).**
- *Sieve term on $V_S$, $\lvert S\rvert=6$* (efficiency-6 tile, $120/19$ tile). For $p\subseteq S$, $V_S\cap G_{p,Y}$ consists of the even vectors on $S\cap Y$ containing $p$, of dimension $\lvert S\cap Y\rvert-3$. This is $\le2$ unless $S\subseteq Y$ (probability $1/16$). For $p\not\subseteq S$ the intersection is empty. So $M(V_S)=15\cdot\tfrac{15}{16}\approx14.06$.
- *Junk point $1_S$:* it resolves $(p,Y)$ iff $p\subseteq S\subseteq Y$, so $M=15/16$. In the tilings it resolves **exactly the instances the sieve misses** ($S\subseteq Y$). The resolution mechanism of real decompositions is thus visible: sieve for $\lvert S\cap Y\rvert\le5$, junk for $S\subseteq Y$.
- *$120/19$ tile:* 16 sieve terms give mass $16\times14.06=225\ge120$. The three junk terms resolve the $8\times15$ instances with $B_a\subseteq Y$ (probability $1/16$ each, total mass $7.5$). This is consistent: route 19's lemma guarantees resolution for any real decomposition, and these numbers show how.
- *The maximum of $M$ over $V_S$-type terms:* $\binom s2P(\mathrm{Bin}(s-2,\tfrac12)\le3)$ is $14.1,17.1,18.4,18,16.3$ for $s=6..10$. **$M$ is bounded over all flats of this type, but not over all flats** (next).

**Prop 2.2 (Sketch): the mass count is weak.** A coset of a generic code of dimension $a=n/2$ has $M(A)\approx\binom n2\cdot\tfrac14\cdot P(\lvert Y\rvert\in[n-a,n-a+K])\approx c_Kn^{3/2}$. So the Bernoulli-$Y$ mass count gives only $r\gtrsim\sqrt n$. With $\lvert Y\rvert$ uniform over scales instead, generic flats have mass $O(K)\binom n2/n$, which is the linear bound again (§3).

## 3. The fractional hitting number is $\Theta(n)$

Let $h^\ast(n,K)$ be the LP relaxation: the least total weight $\sum_Aw_A$ such that every odd flat $F$ has $\sum_{A\text{ resolves }F}w_A\ge1$.

**Theorem 3.1 (Proved).** $h^\ast(n,K)\le1+3.47\,(n-K)$.
*Proof.*
- Odd flats of dimension $\le K$ are handled by $(\mathbb F_2^n,K)$ with weight 1.
- For $D\in[K+1,n]$, put weight $1/c_0$, $c_0=\prod_{j\ge1}(1-2^{-j})\approx0.2888$, spread uniformly over all flats of dimension $a=n-D+K$.
- Fix an odd flat $F$ of dimension $D$ and let $A$ be a uniformly random $a$-flat. Then $\dim(\mathrm{dir}A\cap\mathrm{dir}F)\ge a+D-n=K$. Equality holds iff $\mathrm{dir}A+\mathrm{dir}F=\mathbb F_2^n$, which for a uniform $a$-subspace has probability $\prod_{i=0}^{n-D-1}(1-2^{i-a})\ge c_0$ (each factor has $a-i\ge K+1\ge1$).
- When it holds, $A\cap F\ne\emptyset$ (the translation difference lies in $\mathrm{dir}A+\mathrm{dir}F$) and $\dim(A\cap F)=K$. So $F$ receives weight $\ge1$ from dimension $a$ alone.
- Total weight $\le1+(n-K)/c_0$. $\square$

**Corollary 3.2 (barrier; Proved by LP duality).** Suppose a lower-bound argument for $h(n,K)$ has the averaging form: a probability measure $\nu$ on odd flats with $\sup_A\nu\{F:(A,K)\text{ resolves }F\}\le\varepsilon$, concluding $h\ge1/\varepsilon$. Then it proves at most $h^\ast\le3.47n+1$. This covers mass counting (§2), random instance families, and entropy / double counting. **A super-linear lower bound for $h$ must be genuinely integral** (a covering / no-common-transversal phenomenon). The integrality gap would have to be $\omega(1)$.

**What the LP optimum looks like.** One uniformly random flat per dimension already resolves every odd flat with probability $\ge0.29$. So the integral question is whether $O(1)$ well-chosen flats per dimension can resolve *every* odd flat of the matching dimension, rather than a constant fraction of them.

## 4. Integral structure

**4.1 Scales.** A term of dimension $a$ can resolve an odd $D$-flat only if $a+D-n\le K$, i.e. $D\le n-a+K$. It resolves a constant fraction of the odd $D$-flats only for $D\in[n-a,n-a+K]$. For smaller $D$ it meets a random $D$-flat with probability about $2^{a+D-n}$. Scales are thus "almost private" to dimensions, except for **small** terms: points and low-dimensional flats resolve every flat they meet, at every scale.

**4.2 A per-$Y$ covering lemma: False as first formulated.** I first claimed that the terms resolving the one-edge flats inside a fixed $Y$ number at least $\Omega(\log y)/2^{K+2}$, via an intersecting-family count. This is wrong. The single point $1_Y$ (or any small flat whose trace on $\mathbb F_2^Y$ is $\{1_Y\}$) lies in every $G_{p,Y}$ with $p\subseteq Y$, so **one term resolves all pairs of $Y$**. The correct per-$Y$ statement is trivial (at least 1 term). The difficulty is entirely in serving all $Y$ at once: a point $x$ serves $(p,Y)$ only when $x\subseteq Y$, and big flats serve $Y$ only when their traces on $\mathbb F_2^Y$ are small, nonempty and contain points covering $p$.

**4.3 Adversaries (Sketch; all capped at linear).** To show a configuration fails, one builds an odd $F=p+U$. For each term there are three moves:
- **absorb** it, putting a $(K+1)$-subspace of its direction into $U$: cost $K+1$ dimensions of $U$;
- **avoid** it, putting $U$ inside a hyperplane $H\supseteq\mathrm{dir}A$ and choosing $p$'s class mod $H$ off $A$'s class. $k$ terms of dimension $a$ share one codimension-$s$ subspace $H$ when $ka\le n-s$, and are avoided simultaneously when $2^s>k$. Cost: about $(a/n)\log_2(n/a)$ codimensions per term;
- **dodge** small terms (dimension $\le K$) by choosing among the odd cosets.

The total budget is $n$ dimensions. So the adversary wins against every configuration with fewer than about $n/\max_A\text{cost}(A)$ terms. Terms of dimension $\Theta(n)$ cost $\Theta(1)$ to absorb or avoid, so **the adversary is capped at $\Theta(n)$**. The odd-coset theorem is the absorb-only case.

Real decompositions defeat the adversary differently: the sieve directions $\mathrm{Even}(S)$ contain only weight-2/4 vectors. Absorbing any 3-subspace of $\mathrm{Even}(S\setminus p)$ **forces** $U$ to contain the junk direction, which merges edges in cosets and kills odd cosets (§2: the junk point resolves exactly the rest).

**4.4 Upper bounds.** A random family with $m$ flats per dimension resolves a fixed odd $D$-flat with probability $\ge1-0.72^m$. A union bound over the $\le2^{n(D+1)}$ odd $D$-flats needs $m=\Theta(nD)$, i.e. $O(n^3)$ in total, worse than the trivial $\binom n2$. **No integral configuration of size $o(n^2)$ is known.** The obstruction to the union bound is the same "every odd flat, not most" issue as in 3.2.

**4.5 The sharpest open sub-question.** Restrict to one-edge flats at one scale, $\lvert Y\rvert=y=n/2$.

> $c(n,y)$ := the least number of flats $A_l$ (any dimensions, $\kappa=K$) such that for every $y$-set $Y$ and every pair $p\subseteq Y$, some $A_l\cap\mathbb F_2^Y\cap\{x_p=11\}$ is nonempty of dimension $\le K$.

What is known about it:
- By the scale analysis (4.1), flats of dimension $\notin[n-y-O(\log n),\,n-y+K]$ contribute little at scale $y$. Points and tiny flats serve $(p,Y)$ only if they lie inside $\mathbb F_2^Y$, and a weight-$w$ point is inside a random $y$-set with probability $\approx2^{-w}$.
- So if $c(n,y)=\Omega(n^{\epsilon})$ for $\Theta(n/\log n)$ well-separated scales, **and** the serving flats at different scales are essentially distinct, then $h(n,K)=\Omega(n^{1+\epsilon}/\log n)$.
- The fractional value of $c(n,y)$ is $O(1)$ (one random code of dimension $n-y$ serves a constant fraction), and the adversaries of 4.3 give only $\Omega(1)$.
- Random families need $\Theta(n)$ (union bound over $\binom ny$ sets $Y$).

**$c(n,n/2)\in[\Omega(1),O(n)]$ is the crux. I could not narrow it.** It is a covering-code problem for binary codes: we need codes whose shortenings on *every* half-set are small but nonempty and whose short vectors cover every pair. Binary codes are far from MDS, so no single code works (Prop 4.6). Whether $O(1)$ or $O(\log n)$ codes can jointly work is exactly the question.

**Prop 4.6 (Sketch; the last estimate is not proved for $K\ge2$).** No single flat $A$ serves all of scale $y=n/2$ when $K$ is small.
*Proof.* Let $A=t+C$ with $\dim C=k$.
- Serving every $Y$ needs $C\cap\mathbb F_2^{Y\setminus p}$ of dimension $\le K$ for all $Y$. So every $(y-2)$-set supports at most a $K$-dimensional subcode, i.e. the $(K+1)$-th generalised Hamming weight satisfies $d_{K+1}(C)\ge y-1$.
- It also needs $A_Y\ne\emptyset$ for all $Y$. So no dual codeword $c$ with $\langle c,t\rangle=1$ is supported in any $(n-y)$-set.
- The dual codewords with $\langle c,t\rangle=1$ form the nonzero coset of the index-2 subspace $\langle t\rangle^\perp\cap C^\perp$ of $C^\perp$ (nonempty unless $t\in C$, i.e. $A=C\ni0$; then $A_Y\ni0$, but $0\not\supseteq p$ and the covering fails for $y<n$). Its minimum weight $\le$ the Singleton-type bound $n-\dim C^\perp+1\cdot2=k+2$. So $k\ge n-y-2$.
- Then generalised Singleton gives only $d_{K+1}(C)\le n-k+K+1\le y+K+3$, which is no contradiction. A contradiction needs a binary bound $d_{K+1}(C)<y-1$ at rate $k/n\ge1-y/n$.
  - For $K=0$ this is MRRW: $d_1\le0.19n<n/2-1$ at rate $\tfrac12$. **Proved for $K=0$.**
  - For $K\ge1$ the crude bound $d_{K+1}\le(K+1)\,d_1$ (from $K+1$ low-weight words) gives $<n/2$ only for $K=1$ ($2\times0.19n$). For $K=2$ it is open at this level of estimate.

## Summary

**Verdict: $h(n,K)$ is not decided. Bounds: $\Omega(n/K)\le h(n,K)\le\tfrac{19}{120}\binom n2$ ($K\ge2$). The fractional version is $\Theta(n)$, so a super-linear bound can only come from integrality.**

**Proved.**
- 1.1: $h(n,K)\le\binom n2$ (edge points). $h\le\chi_{\le K}(D^n_2)$, so $h(n,2)\le\tfrac{19}{120}\binom n2+o(n^2)$ and $h(n,0)\le1+P(n)$ (route 31). And $h(n,K)\ge\min((2-\sqrt3)n/(K+1),cn^2/2^K)$ (route 19 odd cosets).
- 1.2, **robust form (route 35): false as stated.** Three deep supports $\{x_j=0\}\cap V$ ($j=1,2,3$, dimension $n-2$) leave no odd flat at all, and two leave one edge. The robust bound is only as strong as what the deep supports leave of $\Lambda_2$: linear for one deep support (star, $h\ge(n-1)/(2(K+1))$). General $t$ is Sketch.
- 2.1: one-edge flats $G_{p,Y}=\{p\subseteq x\subseteq Y\}$ are resolved iff the trace $A\cap\mathbb F_2^Y$ is small and covers $p$.
- **Tests:** sieve terms resolve exactly the instances with $S\not\subseteq Y$, and the junk point exactly those with $S\subseteq Y$ ($M=14.06$ and $15/16$). Both the efficiency-6 tile and the $120/19$ tile resolve all one-edge instances, as they must.
- 3.1–3.2: $h^\ast(n,K)\le3.47n+1$ (random flats, one weight class per dimension). **LP barrier:** every averaging / mass / random-instance lower bound is $\le3.47n$.
- 4.2: a per-$Y$ covering lemma I first wrote down is **False** (the point $1_Y$ covers all pairs).

**Sketch.** The absorb/avoid/dodge adversaries are all capped at $\Theta(n)$. Real decompositions defeat them by forcing junk directions into $U$. Random integral constructions need $O(n^3)$. No $o(n^2)$ configuration is known. Prop 4.6: no single flat serves a whole scale (proved for $K=0$ via MRRW).

**The crux (§4.5).** The per-scale covering number $c(n,n/2)$ is the least number of flats resolving every one-edge flat $G_{p,Y}$ with $\lvert Y\rvert=n/2$.
- Its fractional value is $O(1)$; the known integral range is $[\Omega(1),O(n)]$.
- If $c(n,y)\ge n^{\epsilon}$ on $\Theta(n/\log n)$ separated scales, then $h(n,K)$ is super-linear, and so (with route 35's depth reduction, or the hypothesis that some optimal decomposition has depth $\le2$) is $\chi(D^n_2)$.
- If $c=O(1)$ uniformly, with scale-private flats, then $h=O(n)$ and this lever is dead.

**Next step (done in Part 2 below, not decided):** decide $c(n,n/2)$ for $K=0$. This is a clean binary-coding question: find a family of cosets of codes whose shortenings on every half-set $Y$ are a single point, with the union of those points covering all pairs of $Y$. Try MRRW/LP duality against $O(1)$ codes, or a concatenated/recursive construction for $O(\log n)$.

---

# Part 2: the per-scale covering number $c(n,y)$

Notation: $W=[n]\setminus(Y\setminus p)$ is the fixed-coordinate set of $G_{p,Y}$, so $G_{p,Y}=\{x:\ x_W=1_p\}$, $\lvert W\rvert=n-y+2=:k$. Put $R=W^c$ (the free coordinates, $\lvert R\rvert=y-2$). A flat is $A=t+C$.

## 5. $K=0$: reduction to information-set covers

**Lemma 5.1 (Proved).** $(A,0)$ resolves $G_{p,Y}$ iff
- (i) $C\cap\mathbb F_2^R=0$, i.e. no nonzero codeword is supported in $R$; and
- (ii) $1_p\in\mathrm{proj}_W(A)$.

Condition (i) forces $\dim C\le k$. If $\dim C=k$, then (i) says $W$ is an **information set** of $C$, and then $\mathrm{proj}_W(A)=\mathbb F_2^W$, so (ii) holds for *every* $p\subseteq W$. If $\dim C=k-j$, the flat serves only the patterns in a codimension-$j$ affine subspace of $\mathbb F_2^W$.
*Proof.* $A\cap G_{p,Y}$ is the solution set of $x_W=1_p$ on $A$. It is a single point iff the fibre direction $C\cap\ker(\mathrm{proj}_W)=C\cap\mathbb F_2^R$ is trivial and the fibre is nonempty. $\square$

**Definition.** $I(n,k)$ is the least number of binary $[n,k]$ codes such that every $k$-subset of $[n]$ is an information set of at least one of them. Dually, it is the least number of maps $h_l:[n]\to\mathbb F_2^{n-k}$ (parity-check columns) such that every $(n-k)$-set is mapped to a basis by some $h_l$. This is an "information-set cover", the covering analogue of PD-sets in permutation decoding.

**Prop 5.2 (Proved).** $c(n,y)\le I(n,n-y+2)$ for $K=0$: take $A_l=C_l$ (any translate). Conversely every resolving family at scale $y$ in which all flats have dimension $k$ is an information-set cover. Lower-dimensional flats can help only on a fraction $\le2^{-j}$ of the patterns each.

**Prop 5.3 (bounds on $I(n,k)$; Proved).**
- (a) **Random:** a uniform $[n,k]$ code has a fixed $k$-set as information set with probability $\ge c_0\approx0.2888$. The union bound gives $I(n,k)\le\lceil\log_2\binom nk/\log_2(1/(1-c_0))\rceil\approx2.03\log_2\binom nk$, so $I(n,n/2)\le2.03n+O(1)$.
- (b) **Pair separation:** every pair lies in some $(n-k)$-set, which must be independent under some $h_l$. So the $h_l$ separate every pair into distinct nonzero values, and $I(n,k)\ge\log_{2^{n-k}-1}n$. This is exact up to rounding for $n-k=2$: $I(n,n-2)=\lceil\log_3n\rceil$, via base-3 digits, since the three nonzero vectors of $\mathbb F_2^2$ are pairwise independent. For $k=n/2$ it gives nothing.
- (c) **MRRW greedy (the LP-type bound):** for $k=n/2+2$, any two codes have a common non-information $k$-set, so $I(n,n/2+2)\ge3$. We need $T$, $\lvert T\rvert=k$, containing a nonzero word of each dual $C_l^\perp$ (rate $\approx\tfrac12$).
  - Take a word of $C_1^\perp$ of weight $\le\delta_{\rm LP}(\tfrac12)n\approx0.19n$.
  - Puncture $C_2^\perp$ on its support: the code has length $0.81n$ and rate $\ge0.38$, so it has a word of weight $\le\delta_{\rm LP}(0.38)\cdot0.81n\approx0.19n$ outside.
  - Total $0.38n\le n/2+2$.
  - A third step would need $\delta_{\rm LP}(0.19)\cdot0.62n\approx0.19n\le0.12n$, which fails. **So the LP/MRRW method gives $I\ge3$ and no more.**
- (d) **Entropy (Fredman–Komlós type):** for maps into $q=2^{s}-1$ values with $s=n-k$, the bound is $\approx\log n/s$. Nothing for $s=\Theta(n)$.

**5.4 Construction attempts for $O(\log n)$ (none succeeded).**
- *Direct sums* $C_L\oplus C_R$ over a split $[n]=L\sqcup R$: $W$ is an information set iff both halves are, with prescribed dimensions $\lvert W\cap L\rvert$. The recursion $I(n,k)\le\sum_aI(n/2,a)I(n/2,k-a)$ blows up.
- *Field models* $h_a(i)=\alpha_a^{\,i}\in\mathrm{GF}(2^s)$, with $\mu_a$ the minimal polynomials: $W$ is bad for $a$ iff the $s$-dimensional space of $0/1$ polynomials supported on $W$ meets the $s$-dimensional space of multiples of $\mu_a$ of degree $<2s$. That happens for a fixed $a$ with probability $\approx0.71$, and I see no structure making the bad events for different $\mu_a$ exclusive.
- *Binary images of RS codes* are MDS only for symbol-aligned sets $W$, while our $W$ are arbitrary bit sets.

**So for $K=0$: $3\le I(n,n/2+2)\le2.03n+O(1)$ and $2\le c(n,n/2)\le I(n,n/2+2)$. Undecided.** Every lower-bound technique I know (LP/MRRW greedy, entropy/Fredman–Komlós, the fraction of information sets, pair separation) gives $O(1)$ in the linear regime $n-k=\Theta(n)$. Pair separation gives $\Theta(\log n)$ only when $n-k=O(1)$.

## 6. $K=2$

**Lemma 6.1 (Proved).** $(A,2)$ resolves $G_{p,Y}$ iff $\dim(C\cap\mathbb F_2^R)\le2$ and $1_p\in\mathrm{proj}_W(A)$. So flats of dimension $\le k+2$ are relevant, and a $(k+j)$-dimensional code ($j\le2$) serves $W$ completely iff $\mathrm{rank}_W(C)=k$. This is a "near-information-set" cover. A uniform code of dimension $k+2$ has full rank on a fixed $k$-set with probability $\prod_{i\ge3}(1-2^{-i})\approx0.77$, so the random bound becomes $\approx(1/\log_2(1/0.23))\log_2\binom nk\approx0.47n$.

**Prop 6.2 (Proved; upgrades Prop 4.6 to all bounded $K$).** No single flat serves all of scale $y=n/2$ for bounded $K$.
*Proof.*
- Serving every $p\subseteq W$ means $\mathrm{proj}_W(A)\ni1_p$ for all pairs $p\subseteq W$. The affine span of these is $\mathrm{Even}(W)$ (for $\lvert W\rvert\ge3$). So $\mathrm{rank}_W(C)\ge k-1$ for every $k$-set $W$.
- Hence $C^\perp$ has no 2-dimensional subcode supported inside any $k$-set, i.e. $d_2(C^\perp)>k\approx n/2$.
- Also $\dim C=\mathrm{rank}_W(C)+\dim(C\cap\mathbb F_2^R)\le k+K$, so $C^\perp$ has rate $\ge\tfrac12-O(K/n)$.
- The two-step MRRW greedy of 5.3(c) gives $d_2(C^\perp)\le0.38n+O(K)<n/2$. Contradiction. $\square$

So $c(n,n/2)\ge2$ for every bounded $K$, and the MRRW greedy again stops after a constant number of codes. **For $K=2$ the same picture holds: $c(n,n/2)\in[2,\,0.47n+O(1)]$, undecided.**

## 7. Consequences, stated precisely

- **Unconditional (Proved):** $h(n,2)\ge(2-\sqrt3)n/3-o(n)\approx0.089n$. Every decomposition of $D^n_2$ with all depths $\le2$ has rank $\ge h(n,2)$. This is weaker than the known $\lceil(n-1)/2\rceil$.
- **Conditional upgrade (Sketch).** Suppose that for every $y\in[n/3,2n/3]$, every family resolving all one-edge flats at scale $y$ contains at least $g(n)$ flats of dimension in the window $[n-y-C\log n,\ n-y+4]$ ("scale-private" robustness). Then $h(n,2)\ge g(n)\cdot n/(3C\log n)$, because disjoint windows need disjoint flats.
  - With $g=n^{\epsilon}$: $h(n,2)=\Omega(n^{1+\epsilon}/\log n)$. Then $\chi(D^n_2)$ is super-linear **provided** some optimal decomposition has depth $\le2$ (route 35's D$_\exists(2)$), or via route 35's Prop 8.1 with deep supports that leave $\Omega(n^2)$ edges (cf. Prop 1.2).
  - With $g=O(1)$, which is all that is proved (Prop 6.2 gives $g\ge2$ for the whole family, not per window): nothing beyond linear.
- **What would kill the lever:** an explicit family of $O(1)$ (or $O(\log n)$) near-information-set covers per scale, *plus* handling all odd flats that are not one-edge flats. The first part alone does not give $h=O(n)$.
- **Status:** the lever is neither dead nor alive. It now rests on a clean coding question with no stabilizer content, **Question IC**: is $I(n,n/2)$ (the information-set cover number of binary codes at rate $\tfrac12$) bounded, logarithmic, or linear? And the same for its near-information-set variant with defect $\le2$.

## Summary 2

**Decided:** nothing about the order of $c(n,n/2)$. **Reduced:**
- **$K=0$ reduction (Lemma 5.1, Prop 5.2; Proved).** Resolution of one-edge flats at scale $y$ is exactly the information-set condition. So $c(n,y)\le I(n,n-y+2)$, where $I(n,k)$ is the least number of binary $[n,k]$ codes such that every $k$-set is an information set of one (a covering analogue of PD-sets).
- **Bounds on $I$ (Prop 5.3; Proved):**
  - random: $I(n,n/2)\le2.03n$;
  - pair separation: $I(n,n-2)=\lceil\log_3n\rceil$ exactly, so $\Theta(\log n)$ growth is real at codimension $O(1)$;
  - LP/MRRW greedy: $I(n,n/2+2)\ge3$ and no more;
  - entropy: $\log n/(n-k)$, which is nothing at rate $\tfrac12$.
- **$K=2$ (Lemma 6.1, Prop 6.2; Proved).** Near-information-set covers with defect $\le2$. The random bound is $\approx0.47n$. No single flat serves a scale, by MRRW applied to $d_2$ of the dual (this also upgrades Prop 4.6 to all bounded $K$).
- **Construction attempts** for $O(\log n)$ (direct sums, field/Vandermonde models, RS binary images) all fail for arbitrary bit-sets.

**Consequences (precise, §7).** Unconditionally $h(n,2)\ge0.089n$ (weaker than $\lceil(n-1)/2\rceil$). Super-linear $h(n,2)$, and hence super-linear $\chi(D^n_2)$ under D$_\exists(2)$, would follow from a scale-private lower bound $g(n)=n^{\epsilon}$ on near-information-set covers. The lever stands or falls with **Question IC**: is the information-set cover number of rate-$\tfrac12$ binary codes $O(1)$, $\Theta(\log n)$ or $\Theta(n)$?

**Assessment.** All available lower-bound techniques give $O(1)$ in the linear-codimension regime. The only growth mechanism I found (pair separation) needs codimension $O(1)$, where scales are no longer private. I lean (low confidence) towards $I(n,n/2)=O(\log n)$, which would make this lever at best $n\log n$-type. **Next step:** literature on PD-sets, information-set decoding covers and "covering $k$-sets by bases of binary matroids" (route L-type search), before investing more hand effort.

---

# Part 3: literature search on Question IC

WebSearch/WebFetch only. Most full texts were paywalled (403). Labels: **Verified** (read the statement myself), **Snippet** (only from a search-result abstract or snippet), **Unverified**.

## 8. Reformulations used for searching

- **Plücker form.** Code $C_l$ (generator $G_l$, $k\times n$) gives a Plücker vector $p_l\in\mathbb F_2^{\binom{[n]}k}$ with $p_l(T)=\det G_l[:,T]$. By Cauchy–Binet over $\mathbb F_2$, $p_l(T)=\det(G_l\,\mathrm{diag}(1_T)\,G_l^{\mathsf T})$. Question IC asks for the fewest binary matroids of rank $k$ on $[n]$ whose **bases jointly cover all $k$-subsets**. Equivalently, the Boolean OR of their Plücker vectors is the all-ones vector.
- **Complement form.** $T$ is an information set of $C$ iff $C\oplus\mathbb F_2^{[n]\setminus T}=\mathbb F_2^n$. So IC is the **coordinate-restricted** case of "every $(n-k)$-subspace $W$ has a complement among the $C_l$", with $W$ restricted to coordinate subspaces.

## 9. What exists

1. **Clark–Shekhtman, covering by complements of subspaces.**
   - W. E. Clark, B. Shekhtman, *Covering by complements of subspaces*, Linear and Multilinear Algebra 40(1) (1995) 1–13 (Snippet). It defines $\gamma(k,n,F)$ as the least number of $k$-subspaces such that every $(n-k)$-subspace $W$ is complementary to one of them, and gives upper/lower bounds and a few exact values (Snippet; values not seen).
   - Part II, Proc. AMS 125(1) (1997) (Snippet): over an algebraically closed field the answer is reported as $k(n-k)$ (or $k(n-k)+1$; snippet truncated, **Unverified**). The natural argument is that each "bad" set is a hypersurface in the Grassmannian of dimension $k(n-k)$.
   - **Relevance.** This is IC with **all** $W$ instead of coordinate $W$, so $\gamma(k,n,\mathbb F_2)\ge I(n,k)$. The full version is quadratic over algebraically closed fields, and at least linear over $\mathbb F_2$ (one vector from each $U_i$ builds a bad $W$ while $t\le n-k$). The coordinate restriction removes exactly this mechanism, since coordinate subspaces cannot pick one vector from each code. **No transfer of the lower bound.**
2. **PD-sets (permutation decoding).** Gordon–Schönheim bound: a PD-set for a $t$-error-correcting systematic code with redundancy $r$ has size $\ge\lceil\frac nr\lceil\frac{n-1}{r-1}\cdots\lceil\frac{n-t+1}{r-t+1}\rceil\cdots\rceil\rceil\rceil$ (Snippet, from Key et al.'s papers on partial permutation decoding; standard).
   - This is IC for **permuted copies of one code with a fixed information set**. At $t=r=n-k$ it forces about $\binom nk$ permutations.
   - IC allows *every* information set of each code, so the Gordon bound does not apply. Its size ($\binom nk$ versus our $\le2n$) shows how much the "any information set" freedom buys.
3. **Linear perfect hash families.** S. Blackburn, P. Wild, *Optimal linear perfect hash families*, J. Combin. Theory Ser. A 83 (1998) 233–250 (Snippet). Linear functionals on $\mathbb F_q^d$ with every $t$-set mapped injectively by one; optimal size $d(t-1)$.
   - IC replaces injectivity by linear independence of $s=n-k$ columns into $\mathbb F_2^s$.
   - Our pair-separation bound $I(n,n-2)=\lceil\log_3n\rceil$ is the $t=2$ analogue of this family of results. Nothing for $s=\Theta(n)$.
4. **Stopping redundancy / single-exclusion numbers.** Schwartz–Vardy (IEEE Trans. IT 2006); Han–Siegel–Vardy (arXiv cs/0511056); *Single-exclusion number and the stopping redundancy of MDS codes*, arXiv:0712.2857 (Snippet).
   - These are "for every small subset some parity row behaves well" problems, with Turán-number lower bounds (large, since the *fractional* versions are already large).
   - In IC the fractional version is $O(1)$ (Prop 5.3(a)), so the Turán mechanism has nothing to act on.
5. **Base covering / matroid union** (Edmonds' covering theorem and its extensions). These cover the *ground set* by bases, not all $k$-subsets. **Nothing found on covering $\binom{[n]}k$ by bases of few binary matroids.**
6. **Information-set decoding** (Prange, Lee–Brickell, Stern, Canteaut–Chabaud 1998) uses random information sets of a *single* code. Covering designs there cover error patterns for one matroid. Not IC.

## 10. Conclusion on the lever

- **IC is not in the literature in the form we need** (to the extent the search could see). The nearest problem (Clark–Shekhtman) is the all-$W$ version, which has a linear/quadratic lower-bound mechanism that the coordinate restriction destroys. PD-set bounds are for a fixed information set. Linear PHF bounds need bounded $t=n-k$.
- **Known bounds on IC stand as in Part 2:** $3\le I(n,n/2+2)\le2.03n$, with no super-constant lower-bound technique available in the linear regime.
- **For $h(n,2)$:** the lever needs (a) $I$ super-constant in the linear regime (open, no literature tool), and (b) the scale-private robustness of §7 (open, not addressed by any literature). **I cannot conclude that it gives super-linear $h(n,2)$.** Even the best case, $I=\Theta(n)$ with robustness, would give $h(n,2)=\Omega(n^2/\log n)$. That would be a dramatic statement, a near-quadratic lower bound for all depth-$\le2$ decompositions, and it should be treated with suspicion until (b) is checked.
- **Revised assessment.** The lever is undecided but *not dead*. Deciding IC at rate $\tfrac12$ is a clean, publishable-size coding question independent of stabilizer theory. The Plücker-form reformulation ("cover $\binom{[n]}{n/2}$ by bases of few binary matroids") is the version to hand to a combinatorialist.

## Summary 3

- **Search result:** Question IC ("fewest binary $[n,k]$ codes such that every $k$-set is an information set of one"; equivalently, cover $\binom{[n]}k$ by bases of few binary matroids) was **not found in the literature**. Related results:
  - Clark–Shekhtman, *Covering by complements of subspaces* (LAMA 40 (1995) 1–13; II, Proc. AMS 125 (1997); exact values Unverified). This is the all-subspace version, quadratic over algebraically closed fields; its mechanism does not survive restriction to coordinate subspaces.
  - Gordon–Schönheim bound for PD-sets (Snippet): the fixed-information-set special case, which does not apply.
  - Blackburn–Wild linear perfect hash families (JCTA 83 (1998) 233–250): the injective analogue for bounded $t$; it matches our $\lceil\log_3n\rceil$ at codimension 2.
  - Stopping redundancy (Schwartz–Vardy; arXiv:0712.2857): Turán-type lower bounds that rely on large fractional versions, which IC lacks.
- **New formulation (Proved):** $p_l(T)=\det(G_l\,\mathrm{diag}(1_T)G_l^{\mathsf T})$, so IC asks for Plücker vectors of binary codes whose OR is all-ones.
- **Verdict:** the lever can give super-linear $h(n,2)$ only if (a) IC is super-constant at rate $\tfrac12$ and (b) the §7 scale-privacy holds. Neither is known, and no literature tool addresses either. **Undecided; not dead.** Best current unconditional bound remains $h(n,2)\ge0.089n$.
- **Recommendation:** park route 34. If pursued, pose IC in Plücker/matroid form to a combinatorics specialist, and first test (b) on the known tilings, where it should fail, since points serve all scales.

