# Route 26: junk accounting towards $\lvert E\rvert\le C\,r$

Pure reasoning, no computation, no Bash. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. (Route 22's file `22-efficiency.md` does not exist yet; I used route 4's `04-constructions.md` Entries 3, 10, 11 instead.)

Setting: $\mathbf 1_E=\sum_{l\le r}t_l$, $t_l=c_l\omega_l\mathbf 1_{A_l}$, with $E\subseteq\Lambda_2$ and terms inside $V_n$. $N:=V_n\setminus E$ is the set of non-edges (the potential junk). $m_l:=\lvert c_l\rvert$ is the modulus of term $l$, and $\mathrm{cov}(x):=\#\{l:x\in A_l\}$.

## Plan
1. Exact bookkeeping valid for every decomposition: coverage multiplicities, linked moduli, reduction to $\mathbb Q(i)$ coefficients.
2. Clusters and a cluster inequality (edges vs. junk). What holds, with proofs, and where constants blow up.
3. The cancellation inequality: why the naive form is false and why every correct form is self-similar (the junk problem is the original problem on a higher weight layer).
4. The unimodular layer, where junk accounting becomes $\mathbb F_2$-linear, and what it gives.
5. What would close the argument; summary.

## 1. Exact bookkeeping (all Proved)

**1.1 ($\mathbb Q(i)$ coefficients).** Let $\phi:\mathbb C\to\mathbb Q(i)$ be a $\mathbb Q(i)$-linear functional on $\mathrm{span}_{\mathbb Q(i)}\{1,c_1,\dots,c_r\}$ with $\phi(1)=1$. Since the $\omega_l$ take values in $\mathbb Z[i]$ and $\mathbf 1_E$ in $\{0,1\}$, applying $\phi$ pointwise gives $\mathbf 1_E=\sum_l\phi(c_l)\omega_l\mathbf 1_{A_l}$, with at most $r$ nonzero terms. So WLOG $c_l\in\mathbb Q(i)$ (this is route 6's observation). All moduli are then algebraic, but they need not be powers of $\sqrt2$.

**1.2 (coverage).**
- Every edge has $\mathrm{cov}\ge1$.
- Every non-edge in $\bigcup A_l$ has $\mathrm{cov}\ge2$, since a single term never vanishes on its support.
- A point with $\mathrm{cov}(x)=1$ is an edge, and the covering term satisfies $t_l(x)=1$. Hence $m_l=1$ and $c_l\omega_l$ takes values in $U=\{\pm1,\pm i\}$ on all of $A_l$ ("unit term").

**1.3 (linked moduli).** If $\mathrm{cov}(x)=2$ with terms $a,b$:
- if $x$ is a non-edge, then $t_a(x)=-t_b(x)$, so $m_a=m_b$, and the phase ratio is fixed at $x$;
- if $x$ is an edge, $t_a(x)+t_b(x)=1$.

Call $a,b$ **linked** if they share a non-edge of coverage 2. Linked terms have equal moduli. So the **link graph** on terms has components of constant modulus.

**1.4 (the unit layer is $\mathbb F_2$-linear).** For unit terms, values lie in $U$, and a sum of $k$ elements of $U$ is $\equiv k\pmod{1+i}$ in $\mathbb Z[i]$ (each unit is $\equiv1$). So at a point covered only by unit terms, the value is $0$ or $1$ only if: $0$ requires $k$ even, and $1$ requires $k$ odd. **On the region covered only by unit terms, $E$ is exactly the odd-coverage set** (`16-d8.md` Lemma 8.1, restated).

**1.5 (the half layer).** For a term of modulus $\tfrac12$ with $U$-phases, $2t$ is a unit. At a point covered by unit terms $U_x$ and half terms $H_x$ only:
$$2\cdot\mathbf 1_E(x)=2\sum_{U_x}t+\sum_{H_x}2t .$$
The first sum is $\equiv0\pmod2$, and $\sum_{H_x}2t\equiv\lvert H_x\rvert\pmod{1+i}$. Hence $\lvert H_x\rvert$ is even. More precisely, the half terms with real values and those with imaginary values are each even in number (compare mod $2$: $\{\pm1\}\equiv1$, $\{\pm i\}\equiv i$). So **half-modulus supports cover evenly every point that is covered only by unit and half terms** (`16-d8.md` Lemma 8.2). The statement is only about such points: a point that also carries a term of another modulus is unconstrained.

These are the only exact constraints I found that hold for all decompositions. Everything else below depends on the moduli.

## 2. Clusters and the cluster inequality

**Definitions.** A **cluster** is a class of terms with the same support flat $A_K$, $\lvert K\rvert$ its size. $f_K:=\sum_{l\in K}t_l$ is the cluster function on $A_K$, and $T_K:=\{f_K\ne0\}$ its nonzero set. Write
- $e_K:=\lvert T_K\cap E\rvert$ for the cluster's edges;
- $j_K:=\lvert T_K\setminus E\rvert$ for its **residual junk**, i.e. junk after internal cancellation;
- $J_{\rm res}:=\sum_Kj_K$.

Since $\sum_Kf_K=\mathbf 1_E$, every edge lies in some $T_K$, so $\lvert E\rvert\le\sum_Ke_K$. Every residual-junk point lies in at least two sets $T_K$.

**Lemma 2.1 (zero sets of two-term clusters; Proved).** Let $f=c_1\omega_1+c_2\omega_2$ on a $d$-flat $A$, where the $\omega_i$ are stabilizer phases ($U$-valued) and $f\not\equiv0$. Then $T=\{f\ne0\}$ is either
- (i) a level set of a quadratic on $A$ (possibly all of $A$), or
- (ii) a set with $A\setminus H\subseteq T$ for an affine hyperplane $H$ of $A$, so $\lvert T\rvert\ge2^{d-1}$, with $\lvert T\rvert=2^{d-1}$ only if $T=A\setminus H$ is a $(d-1)$-flat.

*Proof.* $f(x)=0$ iff $\rho(x)=u$, where $\rho:=\omega_1/\omega_2$ and $u:=-c_2/c_1$. Stabilizer phases on a fixed flat form a group under multiplication (the standard $i^{\ell}(-1)^q$ form is closed under products and conjugates), so $\rho=i^{\ell}(-1)^{q}$.
- If $\lvert u\rvert\ne1$, then $T=A$, which is case (i).
- Let $\lambda:=\ell\bmod2$, an affine $\mathbb F_2$-function. On $\{\lambda=0\}$, $\rho\in\{\pm1\}$; on $\{\lambda=1\}$, $\rho\in\{\pm i\}$. Hence $Z=\{\rho=u\}$ lies inside one level $H$ of $\lambda$. On $H$ the factor $i^{\ell}$ equals a constant times $(-1)^{(\text{quadratic})}$, since $\ell/2$ on a $\lambda$-level is a quadratic, as with $\lvert x\rvert/2\equiv e_2$. So $Z$ is a quadratic level set of $H$.
- If $\lambda$ is constant then $H=A$, and $T=A\setminus Z$ is again a quadratic level set: case (i).
- Otherwise $H$ is an affine hyperplane and $T\supseteq A\setminus H$: case (ii). If $\lvert T\rvert=2^{d-1}$ then $T=A\setminus H$. $\square$

**Theorem 2.2 (cluster inequality for clusters of size $\le2$; Proved).** Every cluster with $\lvert K\rvert\le2$ satisfies
$$e_K\ \le\ 6\lvert K\rvert+3j_K .$$
For $\lvert K\rvert=2$, equality holds only for the $K_6$ sieve ($e=15$, $j=1$).

*Proof.* Throughout we use $e\le E(d)=\binom{d+1}2$ for $d\ge3$, and $E(0..2)=1,2,4$ (round 4 F1, as in Entry 10).
- $\lvert K\rvert=1$: $T_K=A$ is a $d$-flat. For $d\le3$, $e\le E(d)\le6$. For $d\ge4$, $j=2^d-e\ge2^d-\binom{d+1}2$, and $\binom{d+1}2\le6+3(2^d-\binom{d+1}2)$ holds at $d=4$ ($10\le24$) and trivially for larger $d$.
- $\lvert K\rvert=2$, case (i): $T_K$ is a quadratic level set, and Entry 10 (the slack lemma) gives $e\le12+3j$, with equality only for the $K_6$ sieve.
- $\lvert K\rvert=2$, case (ii): write $\sigma=12+3\lvert T\rvert-4e$. If $d\le4$, then $e\le10$ and $\lvert T\rvert\ge e$ give $\sigma\ge12-e\ge2$. If $d=5$ and $\lvert T\rvert=16$, then $T$ is a 4-flat, $e\le10$, and $\sigma\ge20$. If $d=5$ and $\lvert T\rvert\ge17$, then $\sigma\ge12+51-60=3$. If $d\ge6$, then $\sigma\ge12+3\cdot2^{d-1}-4\binom{d+1}2$, which is $24$ at $d=6$ and increasing. $\square$

**Corollary 2.3 (Proved).** For every decomposition,
$$\lvert E\rvert\ \le\ 6r+3J_{\rm res}+\sum_{\lvert K\rvert\ge3}\big(e_K-6\lvert K\rvert-3j_K\big)_+ .$$
In particular, **if no flat carries three or more terms, then $\lvert E\rvert\le6r+3J_{\rm res}$.** So efficiency above 6 needs residual junk, or a support flat carrying $\ge3$ terms.

This is the "cluster inequality" asked for, with $a=6$ and $b=3$. The constant $a=6$ is forced by the $K_6$ sieve, and it matches the efficiency-6 conjecture.

**Remark 2.4 (large clusters).** For $\lvert K\rvert\ge3$ I have no general inequality, and there is a reason. A cluster with $j_K=0$ whose support meets no other cluster is itself a common-support tile of rank $\lvert K\rvert$. So any bound $e_K\le a\lvert K\rvert+bj_K$ contains the statement $f_{\rm cs}(k)\le ak$ for common-support tiles. That statement is known only for $k\le3$ (`12-rank4-tiles.md` Thm 6.1 and route 5). **Conjecture 2.5:** $e_K\le6\lvert K\rvert+3j_K$ for all clusters. Unlike Thm 2.2 this is not a finite case check. Common-support sums of $k$ quadratic phases can have nonzero sets as small as $2^{d-\log_2k}$ (products of $\tfrac12(1\pm(-1)^{x_i})$), so the size argument breaks down.

## 3. The cancellation inequality: junk count is the wrong currency

Corollary 2.3 reduces $\lvert E\rvert\le Cr$ (for size-$\le2$ clusters) to $J_{\rm res}\le c\,r$. All three natural forms of that bound are false.

**Prop 3.1 (padding; Proved).** $J_{\rm res}$ is not bounded by any function of $r$, even when all clusters have size 2.

*Proof.* Take a flat $B$ of dimension $b$, a quadratic level set $T\subseteq B$, and an affine hyperplane splitting $B=B_0\sqcup B_1$. Then
$$0=\mathbf 1_T-\mathbf 1_{T\cap B_0}-\mathbf 1_{T\cap B_1}.$$
Each term on the right is a level set on a flat, i.e. two stabilizer terms, so this is 6 terms in 3 clusters of size 2 (supports $B$, $B_0$, $B_1$). Add these 6 terms to any decomposition of $\mathbf 1_E$, with $B$ disjoint from all other supports. Then $r$ grows by 6 and $J_{\rm res}$ by about $2\lvert T\rvert\approx2^{b}$. $\square$

So a usable junk bound must assume some minimality. The weakest version is **local minimality**: $\chi(\sum_{l\in S}t_l)=\lvert S\rvert$ for every subset $S$ of terms. That already excludes Prop 3.1.

**Prop 3.2 (naive cancellation inequality is False; Proved).** Consider the statement "if a cluster $K$ has residual junk $Z$, cancelled by terms of other supports, then those terms number at least $\lvert Z\rvert/c$". It is false by an exponential factor.

*Proof.* Let $A=V_{\rm even}(n)$ and $W=A\cap\{x_1=0\}$. Let $S_A,S_W$ be the $K_n$- and $K_{n-1}$-sieves ($\tfrac12\mathbf 1-\tfrac12(-1)^{e_2}\mathbf 1$ on $A$ and on $W$). The two clusters of $S_A-S_W$ cancel each other on $W\cap\{\lvert x\rvert\equiv2\ (4)\}$: that is $\approx2^{n-3}$ junk points of $S_A$ cancelled by 2 terms. The sum $S_A-S_W$ is the single level set $\{x_1=1,\ \lvert x\rvert\equiv2\ (4)\}$ on the coset $A\setminus W$. So the 4 terms are not locally minimal. $\square$

The same computation shows that the cluster decomposition is not canonical: nested supports can be merged. After merging, what is left is again a level set on a flat.

**Prop 3.3 (self-similarity; Proved).** Let $g_n:=\mathbf 1_{\{x\in V_{\rm even}(n):\ \lvert x\rvert\equiv2\ (4),\ \lvert x\rvert\ge6\}}$ be the residual junk of the $K_n$ sieve. Then
$$\chi(D^n_2)-2\ \le\ \chi(g_n)\ \le\ \chi(D^n_2)+2,$$
while $\lvert\operatorname{supp}g_n\rvert=2^{n-2}-\binom n2+O(2^{n/2})$.

*Proof.* $D^n_2=S_{V_{\rm even}(n)}-g_n$, and the sieve pair costs 2. $\square$

So the cancellation cost of this junk is polynomial in $n$ (at most $n^2/12+O(n)$), while its mass is exponential. More importantly, the cost is exactly the original problem up to $\pm2$.

**Consequence (Proved, given Thm 11.1 of route 4).** Any correct cancellation inequality must measure residual junk by stabilizer rank, not by count. The sharp form is route 4's Theorem 11.1, which in cluster language reads: for size-2 clusters with pairwise disjoint edge sets,
$$\mathrm{eff}>6\iff6\,\chi(\mathbf 1_F-g)<\lvert F\rvert+\sum_K\big(e_K-12\big).$$
With junk measured in rank, the "cancellation inequality" becomes a statement about the rank of a signed point set $g$ living on the weight-$\ge4$ layers. Prop 3.3 shows that this statement is as hard as the original problem.

**What would still close Corollary 2.3.** Conjecture 3.4 below is the only junk-count statement I could not refute.

**Conjecture 3.4 (bounded residual junk; open, low confidence).** In a locally minimal decomposition whose clusters all have size $\le2$, $J_{\rm res}\le c\,r$ for an absolute $c$.

Evidence:
- The $K_6$-design tiles have $J_{\rm res}=2t$ and $r=\tfrac52t$ ($t$ sieve pairs with one residual junk point each, and $t/2$ lines each carrying two junk points), so $c\ge4/5$.
- The (T5) constructions have $J_{\rm res}\le r$.

Against: I cannot rule out a locally minimal decomposition where a large sieve's junk $g_n$ is killed by $\mathrm{poly}(n)$ other size-2 clusters. By Prop 3.3 this is possible in principle whenever $\chi(g_n)$ is realised without the support $V_{\rm even}(n)$. If that happens, then $J_{\rm res}\approx2^{n}$ with $r=\mathrm{poly}(n)$. Avoiding the support alone is easy: split the sieve along $W=\{x_1=0\}$ to get
$$g_n=S_W+S_{A\setminus W}-D',$$
where $D'$ is any decomposition of $D^n_2$ (e.g. the $K_6$-design one). This uses $\mathrm{poly}(n)$ terms and avoids the support $V_{\rm even}(n)$. But substituting it into $\mathbf 1_E=S_A-g_n$ produces the zero-sum $S_A-S_W-S_{A\setminus W}$, so the result is not locally minimal. **Test (open):** is there a locally minimal decomposition of some tile that contains a sieve cluster of dimension $d\to\infty$? If there is, Conjecture 3.4 is False, and all that route 26 can prove in general is Corollary 2.3.

## 4. Low-overlap decompositions: junk forces many partners

Here I replace junk mass with a combinatorial count that cannot be padded: the number of overlapping partners.

**Lemma 4.1 (Proved; Jamison 1977, Brouwer–Schrijver 1978).** Let a $d$-flat $A$ be the disjoint union of a nonempty set $X$ with $\lvert X\rvert=s$ and of $m$ subflats. Then $m\ge d-\lfloor\log_2s\rfloor$.

*Proof.* Halve $X$:
- While $\lvert X\cap U\rvert\ge2$ (starting from $U=A$), pick $p\ne q$ in $X\cap U$ and an affine functional on $U$ separating them.
- Pass to the coset containing fewer, but at least one, of the points of $X\cap U$.
- After at most $\lfloor\log_2s\rfloor$ steps we reach a flat $U$ of dimension $\ge d-\lfloor\log_2s\rfloor$ with $U\cap X=\{p\}$.

The traces of the $m$ subflats on $U$ are flats avoiding $p$, and they partition $U\setminus\{p\}$. A flat $F=v+L$ avoiding $p$ lies in an affine hyperplane avoiding $p$: translate $p$ to $0$ and choose a functional $\phi$ with $\phi(L)=0$ and $\phi(v)=1$. By Jamison's theorem, covering $\mathbb F_2^{k}\setminus\{0\}$ by affine hyperplanes avoiding $0$ needs $\ge k$ of them. So $m\ge\dim U$. $\square$

**Prop 4.2 (structure when $\mathrm{cov}\le2$; Proved).** Assume every point is covered by at most two terms. For a term $a$ let:
- $W_{ab}:=A_a\cap A_b$ for $b\ne a$; these are pairwise disjoint because triple overlaps are empty;
- $X_a:=A_a\setminus\bigcup_bW_{ab}$ be its exclusive part;
- $m_a$ be the number of nonempty $W_{ab}$.

Then:
1. $X_a\subseteq E$ (by 1.2), so $\lvert X_a\rvert\le E(d_a)$.
2. On each $W_{ab}$, the function $t_a+t_b$ equals $\mathbf 1_{E\cap W_{ab}}$, so $T_{ab}:=\{t_a+t_b\ne0\}\cap W_{ab}$ consists of edges only, and it is a rank-$\le2$ tile. Hence $\lvert T_{ab}\rvert\le10$ (paper `prop:rank2general`).
3. If $X_a\ne\emptyset$, then $m_a\ge d_a-\log_2E(d_a)\ge d_a-2\log_2d_a$ (Lemma 4.1).
4. Consequently $\lvert E\rvert\le\sum_a\lvert X_a\rvert+10P$, where $P$ is the number of overlapping pairs.

*Proof.* Items 1–3 are immediate from the definitions and Lemma 4.1. For 4, every edge is either exclusive to one term or lies in exactly one $W_{ab}$, where it belongs to $T_{ab}$. $\square$

**What is missing.** Item 3 says that a term of dimension $d$ with an exclusive edge has about $d$ partners. It carries at most about $d^2/2$ exclusive edges, which is quadratic in its degree $m_a$, and $P$ can be as large as $\binom r2$. Two further statements would give $\lvert E\rvert=O(r)$ in the $\mathrm{cov}\le2$ world:
- **(Conjecture 4.3)** $\lvert X\rvert\le C\,m$ whenever a flat minus $m$ disjoint subflats is a set $X\subseteq\Lambda_2$.
  - Hand checks: $V_{\rm even}(5)$ minus 3 lines leaves $K_5$, ratio $10/3$. $V_{\rm even}(6)$ minus five flats leaves $K_6$, ratio $3$. Those five flats are $\{0\}\cup(\text{complements of a perfect matching})$, three 2-flats of complements of the octahedron's three 4-cycles, and the point $1^6$.
- **(Conjecture 4.4)** The pairs with $T_{ab}\ne\emptyset$ number $O(r)$.

I have no proof of either. Conjecture 4.4 is where the whole difficulty goes. It is the $\mathrm{cov}\le2$ shadow of "many terms of large dimension meeting pairwise, each contributing a few edges". The $\mathrm{cov}\le2$ world also excludes the record tiles: in the $K_6$-design, the junk point $1_B$ has coverage 3. So even a proof here would be a special case.

## 5. Interface with routes 29 and 32 (added after the coordinator's message)

- **Overlap.** My Prop 3.3 is the same as route 29 §1: the sieve junk has rank $\chi(D^n_2)\pm2$. Both were found independently, and route 29 adds the complement-Clifford form.
- **How route 29 Thm 2.3 enters the cluster picture (Sketch).** Stabilizer phases on a flat form a group $\mathcal P_A$. By route 29 Thm 2.3, the mod-8 character $\omega^{W}$ lies in $\mathcal P_A$ iff the direction space is self-orthogonal. A cluster $K$ is a vector in $\mathrm{span}\,\mathcal P_A$. So the question "how many terms must a cluster have for $f_K$ to separate weight 2 from weight 6 on $A$" is the stabilizer rank, within $\mathrm{span}\,\mathcal P_A$, of a function that is $1$ on the edges of $A$ and $0$ on the weight-6 points of $A$.
  - Theorem 2.2 settles it for $\lvert K\rvert\le2$: such a cluster has slack, i.e. residual junk, unless it is the $K_6$ sieve. The $K_6$ sieve has one junk point, and that point is its weight-6 point.
  - For $\lvert K\rvert\ge3$, route 29's theorem implies $\lvert K\rvert\ge2$ is needed as soon as $A$'s edge graph contains a $P_3$ outside a $C_4$. This is weaker than Theorem 2.2 already gives.
  - So the useful form for Conjecture 2.5 would be quantitative: $\omega^W$, or any separator, needs $\Omega(\text{edges of }A)$ terms of $\mathcal P_A$. I have not proved this.
- **Division of labour.** Route 32 does pointwise pairing of weight-2 and weight-6 points inside supports. This file keeps the per-support-cluster charges: Thm 2.2, Cor 2.3 and Conjectures 2.5 and 3.4. A pointwise pairing lemma from route 32 would feed Conjecture 3.4 directly, by bounding residual junk by weight-6 partners.

## Summary

**Proved.**
1. **Bookkeeping (§1).** WLOG $c_l\in\mathbb Q(i)$. Coverage-1 points are edges carried by unit terms. Linked terms (sharing a coverage-2 non-edge) have equal moduli. On the unit-only region $E$ is the odd-coverage set. On the unit-plus-half region, half terms cover evenly.
2. **Two-term zero-set lemma (Lemma 2.1).** The nonzero set of $c_1\omega_1+c_2\omega_2$ on a $d$-flat is either a quadratic level set, or contains the complement of an affine hyperplane.
3. **Cluster inequality (Thm 2.2, Cor 2.3).** Every common-support cluster with at most 2 terms satisfies $e_K\le6\lvert K\rvert+3j_K$, for arbitrary coefficients. Equality at size 2 holds only for the $K_6$ sieve. Hence **if no flat carries $\ge3$ terms, then $\lvert E\rvert\le6r+3J_{\rm res}$**, where $J_{\rm res}$ counts junk surviving inside clusters. This extends route 4's slack lemma from sieve pairs to all two-term clusters.
4. **Junk count is the wrong currency (§3).** It fails in three ways:
   - $J_{\rm res}$ is unbounded in $r$ once zero-sums are allowed (Prop 3.1);
   - the naive cancellation inequality "cancelling $J$ junk costs $\ge J/c$ terms" is false by a factor $2^{n}$ (Prop 3.2, sieve minus hyperplane sieve);
   - the $K_n$ sieve's junk $g_n$ has mass about $2^{n-2}$ but rank $\chi(D^n_2)\pm2$ (Prop 3.3), so killing junk is exactly the original problem.

   The correct cancellation statement is rank-valued, and it is route 4's Thm 11.1.
5. **Low-overlap structure (§4).** If $\mathrm{cov}\le2$, then $\lvert E\rvert\le\sum_a\lvert X_a\rvert+10P$. A term of dimension $d$ with an exclusive edge has at least $d-2\log_2d$ overlapping partners, by a Jamison-type partition lemma (Lemma 4.1).

**Conjectures (open).**
- 2.5: $e_K\le6\lvert K\rvert+3j_K$ for clusters of every size.
- 3.4: in locally minimal decompositions with clusters of size $\le2$, $J_{\rm res}=O(r)$. Together with Cor 2.3 this would give $\lvert E\rvert\le(6+3c)r$. The deciding test is whether a locally minimal tile decomposition can contain a sieve of unbounded dimension.
- 4.3 and 4.4: $\lvert X\rvert\le Cm$ for flat-minus-subflats edge sets, and $O(r)$ productive overlapping pairs.

**False.**
- (JC) and (CI): junk-count cancellation inequalities (Props 3.1, 3.2).
- Any charge that depends only on the numbers of edges and junk points per cluster (Prop 3.3).

**Verdict (Part 1).** The junk-accounting route gives a clean linear bound with the right constant ($a=6$) for the cluster part. It cannot close $\lvert E\rvert\le Cr$, because its second ingredient is either false (junk counted) or equivalent to the original problem (junk measured by rank). The only non-circular remaining target is Conjecture 3.4, or its $\mathrm{cov}\le2$ shadow, Conjecture 4.4.

---

# Part 2: the deciding test for Conjecture 3.4

Question from the coordinator: can a locally minimal decomposition contain a sieve cluster of unbounded dimension? Tools: route 29 Thm 2.3, route 18 Thm 2.1, and Lemma 4.1.

## 6. Definitions and normalisation

**Definition 6.1.** A decomposition $\mathbf 1_E=\sum_{l\le r}t_l$ is **locally minimal (LM)** if for every sub-collection $S$ of terms, $\chi\big(\sum_{l\in S}t_l\big)=\lvert S\rvert$. That is, no sub-collection can be replaced by fewer stabilizer terms with the same sum. A decomposition with $r=\chi(\mathbf 1_E)$ is LM, since a replacement would give a shorter decomposition.

**Lemma 6.2 (hull normalisation; Proved).** In a minimal decomposition, every support can be taken inside $\mathrm{aff}(E)$, so $d_l\le\dim\mathrm{aff}(E)\le\lvert V(G)\rvert-1$. So for fixed $r$ the dimension is bounded: $d_l\le2f(r)\le24r^2$.

*Proof.* Restrict every term to the flat $\mathrm{aff}(E)$. Restrictions of stabilizer states to flats are stabilizer states or $0$, and the sum is unchanged. No term can vanish, by minimality. Every vertex of $G$ lies on an edge, so $\lvert V(G)\rvert\le2\lvert E\rvert\le2f(r)$. $\square$

So "unbounded dimension" only makes sense relative to $r$. The relevant scale is $d\gg\sqrt r$, where one cluster alone could carry about $d^2/2\gg r$ edges.

## 7. From junk to a dimension budget (Proved)

**Theorem 7.1.** Suppose every cluster has size $\le2$. Put $\varepsilon_K:=(e_K-6\lvert K\rvert)_+$. Then
$$\lvert E\rvert\ \le\ 6r+\sum_K\varepsilon_K,\qquad \varepsilon_K\le\min\big(3j_K,\ E(d_K)\big),$$
and $\varepsilon_K=0$ unless $d_K\ge4$ ($\lvert K\rvert=1$) or $d_K\ge5$ ($\lvert K\rvert=2$). Clusters of dimension $\le5$ contribute $\varepsilon_K\le9$, and $\le3$ at size 2.

*Proof.* $\lvert E\rvert\le\sum_Ke_K$ as in §2. Theorem 2.2 gives $\varepsilon_K\le3j_K$, and trivially $e_K\le E(d_K)$. The thresholds and the dimension-$\le5$ values are $E(3)=6$, $E(4)=10$ and $E(5)=15$. $\square$

So what has to be bounded is not the junk mass but the **excess budget** $\Sigma_\varepsilon:=\sum_K\varepsilon_K$. It is at most about $\sum_{d_K\ge5}d_K^2/2$, which is polynomial in the dimensions, whereas the junk is exponential in them. This removes Prop 3.3's exponential gap.

**Conjecture 7.2 (excess budget).** In LM decompositions with clusters of size $\le2$, $\Sigma_\varepsilon\le C\,r$. This would give $\lvert E\rvert\le(6+C)r$. Conjecture 3.4 implies it with $C=3c$. Conjecture 7.2 is strictly weaker: it survives the instance of §8 whenever $c^\ast>0$.

## 8. The deciding instance: the full sieve inside an optimal decomposition

Let $A=V_{\rm even}(n)$, let $S_A=\tfrac12\mathbf 1_A-\tfrac12(-1)^{e_2}\mathbf 1_A$ be the full sieve, and let $g_n=S_A-D^n_2$ (Prop 3.3).

**Proposition 8.1 (Proved).** Some optimal decomposition of $D^n_2$ contains the exact sieve pair $\{\tfrac12\mathbf 1_A,-\tfrac12(-1)^{e_2}\mathbf 1_A\}$ iff $\chi(g_n)=\chi(D^n_2)-2$.

*Proof.* If it does, the other $\chi(D^n_2)-2$ terms sum to $-g_n$. Conversely, the sieve pair plus an optimal decomposition of $-g_n$ has $\chi(g_n)+2$ terms. By Prop 3.3, $\chi(g_n)\ge\chi(D^n_2)-2$. $\square$

**Data (Proved from the cited results).**
- $n=5$: $g_5=0$. The sieve is the unique optimum ($d=4$).
- $n=6$: $g_6=\delta_{1^6}$, and $\chi=3=2+1$. The sieve occurs ($d=5$); it is the unique optimum by route 1 Thm 7.
- $n=7$: $g_7=D^7_6\cong W_7$, of rank 4. The sieve occurs iff $\chi(D^7_2)=6$ ($d=6$). Currently $\chi(D^7_2)\in\{5,6\}$.
- $n=8$: $g_8=D^8_6=X^{\otimes8}D^8_2$, so $\chi(g_8)=\chi(D^8_2)$. **The full sieve never occurs in an optimal decomposition of $D^8_2$** (route 16's observation, restated).
- $n\ge10$: $g_n=\sum_{k\ge1}D^n_{4k+2}$ has at least two layers. Nothing is known.

**Corollary 8.2 (Proved).** Suppose that for infinitely many $n$ some optimal decomposition of $D^n_2$ has all clusters of size $\le2$ and contains the full sieve. Then Conjecture 3.4 is **False**: that cluster alone has $j_K=\lvert\operatorname{supp}g_n\rvert\approx2^{n-2}$, while $r=\chi(D^n_2)\le n^2/12+O(n)$.

Conjecture 7.2 is not refuted by the same instance: there $\varepsilon_K=\binom n2-12$, and $\Sigma_\varepsilon\le Cr$ holds iff $\chi(D^n_2)=\Omega(n^2)$. That is circular, but not false.

**Question 8.3 (the sharp form of the deciding test).** Is $\chi(g_n)\ge\chi(D^n_2)-1$ for all $n\ge8$? Equivalently: is the full sieve absent from every optimal decomposition of $D^n_2$ once $n\ge8$? It is true at $n=8$. A yes answer (for sieves on every $V_{\rm even}(S)$ and every tile) is exactly the statement that the self-similar decompositions of Prop 3.3 are never optimal, and that is what Conjecture 3.4 needs. I do not see how to prove it: it compares two ranks that are both unknown.

**A useful special class, and why it is route 18/31's partition problem (Proved).** Consider decompositions consisting of one sieve cluster, with level set $T$ on a $d$-flat, plus $k$ terms $-\mathbf 1_{F_i}$, where the $F_i$ partition the junk $T\setminus E$. There are no other cancellations. Then $r=k+2$ and $\lvert E\rvert=\lvert T\cap\Lambda_2\rvert$.
- If $T$ is itself a flat (the case $\lvert T\rvert=2^{d-2}$), Lemma 4.1 gives $k\ge(d-2)-\log_2\lvert E\rvert\ge d-2\log_2d-3$. So $d\le r+O(\log r)$, which is only linear.
- For the $K_{d+1}$ sieve, $k$ is exactly the least number of flats partitioning $\operatorname{supp}g_{d+1}$. That is a sub-problem of route 18's $P(n)$ (partitioning $\mathrm{Even}(n)\setminus\Lambda_2$). **So within this class, Conjecture 7.2 is equivalent to a partition lower bound $k=\Omega(d^2)$, i.e. route 31's question.**
- For non-flat $T$, Jamison-type arguments give only $k\ge d/2-O(\log d)$ (Sketch). Through an edge $x\in T$ there is a flat $x+U\subseteq T$ with $\dim U\ge d/2-1$, since $u\mapsto Q(x+u)-Q(x)$ is a quadratic form on $\mathbb F_2^d$ whose Witt index is at least $d/2-1$. Then apply Lemma 4.1 on $x+U$. The gap between these linear bounds and the needed quadratic bound is precisely route 31's Graham–Pollak-type problem.

## 9. The mod-4 wall for two-term clusters, quantitatively (Proved)

**Proposition 9.1.** Let $K$ be a cluster with $\lvert K\rvert\le2$ whose nonzero set $T_K$ contains all edges of $K_S$ for some $S$ with $s=\lvert S\rvert\ge6$. Then
$$j_K\ \ge\ \min\Big(N_s,\ 2^{s-2}-\tbinom s2\Big),\qquad N_s:=\#\{x\in V_{\rm even}(S):\lvert x\rvert\equiv2\ (4),\ \lvert x\rvert\ge6\}\ge\tbinom s6,$$
and the junk counted here consists of non-edges inside $V_{\rm even}(S)$. For $s=6..10$ the bound is $1,7,28,84,211$, and it grows exponentially.

*Proof.* The edges of $K_S$ affinely span $V_{\rm even}(S)$ (it contains $0=ab+bc+ca$), so $V_{\rm even}(S)\subseteq A_K$.
- For $\lvert K\rvert=1$, $T_K=A_K\supseteq V_{\rm even}(S)$, which contains $2^{s-1}-\binom s2$ non-edges.
- For $\lvert K\rvert=2$, apply Lemma 2.1.
  - In case (ii) with $V_{\rm even}(S)\not\subseteq H$, $T_K$ contains the coset $V_{\rm even}(S)\setminus H$ of $2^{s-2}$ points, at most $\binom s2$ of them edges.
  - Otherwise $T_K\cap V_{\rm even}(S)$ is a quadratic level set of $V_{\rm even}(S)$ containing every edge. By the S1 parametrisation (Lemma Q; route 4 Entry 10), $Q=c_0(1+\lvert x\rvert/2)+e_H$ equals $1$ on all edges only if $H=K_S$. Then $T_K\cap V_{\rm even}(S)$ is $\{\lvert x\rvert\equiv2\ (4)\}$ ($c_0=0$) or all of $V_{\rm even}(S)$ ($c_0=1$, using $\binom w2\equiv w/2$). Either way it contains the $N_s$ points of weight $6,10,\dots$. $\square$

This is the cluster form of route 29's wall. A single term or a two-term cluster cannot switch off the weight-6 layer of any $K_6$ it fully contains: the cost is at least one junk point at $s=6$, and exponentially many at larger $s$. It combines with Thm 7.1 as follows. A cluster with $\varepsilon_K>0$ at $d_K\ge6$ contains many edges; if they include a $K_s$ with $s\ge6$, its junk is exponential in $s$ and must be cancelled elsewhere. This is exactly where Question 8.3 sits.

## 10. A dimension bound in the "enclosed" case (Proved, given route 18 Thm 2.1)

**Proposition 10.1.** Let $K$ be a cluster on a $d$-flat $A$ with $E\cap A\ne\emptyset$. Suppose every term not in $K$ that meets $A$ has support $\supseteq A$. Let $k$ be the number of terms meeting $A$ (including $K$). Then $2^{d-3(k-1)}\le\lvert E\cap A\rvert\le E(d)$, so
$$d\ \le\ 3(k-1)+2\log_2(d+1).$$

*Proof.* On $A$ the restrictions are $k$ full-support terms summing to $\mathbf 1_{E\cap A}\ne0$. Route 18 Thm 2.1 then gives $\lvert E\cap A\rvert\ge2^{d-3(k-1)}$. $\square$

This is only linear in $k$. With $d\approx3k$, one cluster could still carry about $4.5k^2$ edges, matching route 18's common-support bound. So even this favourable case does not give Conjecture 7.2. The general case, where other terms meet $A$ in proper subflats, has no dimension bound beyond Lemma 6.2: the Jamison staircase $\mathbf 1_A-\sum_{i\le d}\mathbf 1_{F_i}=\delta_0$ shows that proper-subflat terms can cancel a full-support term down to a point with $d$ terms. That staircase is not LM ($\delta_0$ has rank 1), but LM is the only thing that excludes it.

## Summary 2

**Answer to the deciding test.** Neither a general dimension bound nor a counterexample. Instead, the test is reduced to one sharp question.
- **Absolute dimension bounds are trivial (Lemma 6.2).** Minimal decompositions live in $\mathrm{aff}(E)$, so $d\le2f(r)\le24r^2$. The real question is $d\gg\sqrt r$.
- **The decisive instance (Prop 8.1).** The full sieve on $V_{\rm even}(n)$ lies in an optimal decomposition of $D^n_2$ iff $\chi(g_n)=\chi(D^n_2)-2$, where $g_n=\sum_{k\ge1}D^n_{4k+2}$.
  - It does for $n=5,6$ ($d=4,5$).
  - It does at $n=7$ iff $\chi(D^7_2)=6$.
  - It **never** does at $n=8$, since $g_8\cong D^8_2$.
  - If it happens for infinitely many $n$ (with clusters of size $\le2$), then **Conjecture 3.4 is False** (Cor 8.2).
  
  **Question 8.3:** is $\chi(g_n)\ge\chi(D^n_2)-1$ for all $n\ge8$?

**Proved.**
1. **Theorem 7.1 (dimension budget replaces junk).** $\lvert E\rvert\le6r+\sum_K\varepsilon_K$ with $\varepsilon_K\le\min(3j_K,E(d_K))$. The excess is polynomial in dimension, which removes Prop 3.3's exponential gap. The replacement **Conjecture 7.2** is $\sum_K\varepsilon_K=O(r)$ in LM decompositions. It is weaker than 3.4 and survives the full-sieve instance, though only circularly: there it is equivalent to $\chi(D^n_2)=\Omega(n^2)$.
2. **Prop 9.1 (cluster form of route 29's mod-4 wall).** A cluster of size $\le2$ containing all edges of a $K_s$ ($s\ge6$) has at least $\min(N_s,2^{s-2}-\binom s2)\ge1,7,28,84,211,\dots$ junk points inside $V_{\rm even}(S)$.
3. **Prop 10.1 (enclosed case).** If all terms meeting a cluster's flat contain it, then $d\le3(k-1)+2\log_2(d+1)$. This is linear in $k$, so still consistent with about $4.5k^2$ edges.
4. **Sieve-plus-partition class (§8).** Here Conjecture 7.2 is *equivalent* to a quadratic lower bound for partitioning the sieve junk into flats. That is route 18/31's $P(n)$/Graham–Pollak question. Jamison gives only $k\ge d-O(\log d)$ for flat $T$, and $\ge d/2-O(\log d)$ in general (the latter a Sketch).

**False / excluded.** The Jamison staircase shows that without local minimality, dimension is unbounded at cost $d$. Local minimality is the only thing excluding it.

**Verdict (Part 2).** Conjecture 3.4 in its junk-count form is at risk. It fails if large full sieves ever occur in optimal decompositions, and Question 8.3 decides that. The right replacement is the excess budget, Conjecture 7.2. In the cleanest subclass it becomes route 31's partition problem, and in general it is as hard as $c^\ast>0$. The junk-accounting route contributes:
- the constant 6 (Thm 2.2);
- the reduction of the cancellation half to a polynomial dimension budget (Thm 7.1);
- a precise map of where that budget is decided: Question 8.3, and route 31.
