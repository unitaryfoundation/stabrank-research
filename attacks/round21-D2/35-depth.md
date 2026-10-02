# Route 35: bounded denominator depth in minimal decompositions

Pure reasoning; labels **Proved / Sketch / Conjecture / False**. Notation of routes 19/30: $t=\sum_{l\le r}c_ls_l$, $s_l=i^{q_l}\mathbf 1_{A_l}$ (values units or $0$), $\pi=1+i$, depth $\kappa_l=-v_\pi(c_l)$, $\kappa=\max_l\kappa_l$. "Monomial" means $c_l=i^m\pi^{-\kappa_l}$. The target $t$ is a $\{0,1\}$-vector. **Proper-locally minimal** means every *proper* sub-collection $S$ has $\chi(\sum_Sc_ls_l)=\lvert S\rvert$. (With $S$ = everything included, local minimality is the same as optimality.)

## Plan
1. Where depth comes from: Cramer/Smith form. $\kappa$ is bounded by the top elementary divisor of the evaluation matrix, a property of the family of supports and phases alone.
2. Layer decomposition by depth, and the gap inequality in the monomial case: $\kappa\le2\log_2\prod_j(1+m_j)\le2r$ (layer sizes $m_j$).
3. The two-term top layer: gap $\le2$, and in a locally minimal decomposition it is a genuine sieve.
4. Counterexample direction: tensor products of sieves give proper-locally-minimal decompositions with $\kappa=2\log_2r$ (proved for $r=4$). Optimality is reduced to a multiplicativity question. So no absolute depth bound holds for general $\{0,1\}$ targets without using global optimality, and Conjecture D's shape $2\log_2r$ would be sharp.
5. What this means for $D^n_2$.

(Process note: I ran one read-only `grep` via Bash on `19-degree-method.md` before remembering the no-Bash rule; everything else uses Read/Write/Edit only.)

## 1. Depth is a property of the family (Smith form)

Let $M$ be the $2^n\times r$ evaluation matrix $M_{xl}=s_l(x)\in\{0,\pm1,\pm i\}$. In an optimal decomposition the terms are linearly independent, so $M$ has full column rank and $c$ is unique. By Cramer, $c\in\mathbb Q(i)^r$. Let $R=\mathbb Z[i]_{(\pi)}$, a DVR with residue field $\mathbb F_2$.

**Proposition 1.1 (Proved).** Let $M=U\,\mathrm{diag}(\pi^{e_1},\dots,\pi^{e_r})\,V$ be the Smith form over $R$, with $U\in GL_{2^n}(R)$, $V\in GL_r(R)$ and $e_1\le\dots\le e_r$. Then:
- (a) $\kappa\le e_r$ for **every** $\pi$-integral target $t$ in the column span.
- (b) $e_r=\nu(\{s_l\}):=\max\{\min_xv_\pi((Ma)(x)):a\in R^r\text{ primitive}\}$, the highest order to which a primitive combination of the terms can vanish $\pi$-adically.
- (c) $\#\{i:e_i=0\}=\mathrm{rk}_{\mathbb F_2}\bar M$, where $\bar M_{xl}=[x\in A_l]$ is the support incidence matrix (units are $\equiv1\bmod\pi$).

In particular, **if the support indicators $\mathbf 1_{A_1},\dots,\mathbf 1_{A_r}$ are linearly independent over $\mathbb F_2$, then every coefficient is $\pi$-integral ($\kappa=0$)**.

*Proof.* (a) $Mc=t$ gives $\mathrm{diag}(\pi^{e})Vc=(U^{-1}t)_{[r]}$, which is $\pi$-integral, so $v(Vc)_i\ge-e_i\ge-e_r$ and $c=V^{-1}(Vc)$. (b) Put $b=Va$, primitive iff $a$ is. $U$ preserves the minimum valuation of a vector, so $\min_xv((Ma)(x))=\min_i(e_i+v(b_i))$. For primitive $b$ some $b_i$ is a unit, so this is $\le e_r$; $b=\epsilon_r$ attains it. (c) Reduce mod $\pi$. $\square$

**Corollary 1.2 (top layer parity; Proved; this is route 19's pointwise parity).** If $\kappa\ge1$, the deepest terms $S_1=\{l:\kappa_l=\kappa\}$ satisfy $\sum_{l\in S_1}\mathbf 1_{A_l}\equiv0$ over $\mathbb F_2$. *Proof:* reduce $\pi^\kappa t=\sum\pi^\kappa c_ls_l$ mod $\pi$. $\square$

So depth measures $\mathbb F_2$-*dependence among supports*. Positive depth needs supports that sum to $0$ mod 2, for example two equal supports (sieve pairs) or a flat split into sub-flats (merge chains). Everything that follows studies how deep such dependences can go.

## 2. Layers and the gap inequality (monomial case)

Let $d_1>d_2>\dots$ be the distinct depths, $m_j$ the number of terms of depth $d_j$, and $\kappa=d_1$.

**Theorem 2.1 (layer bound; Proved for monomial coefficients and independent terms, any nonzero $\pi$-integral target in $\mathbb Z[i]^{2^n}$).**
$$\kappa\ \le\ 2\log_2\Big(m_1\prod_{j\ge2,\ d_j\ge0}(1+m_j)\Big)\ \le\ 2(r-1).$$
Moreover $m_1\ge2$ when $\kappa\ge1$ (Cor 1.2).

*Proof.* Let $J$ be the last index with $d_J\ge0$. For $j\le J$ put $G_j=\sum_{\kappa_l\ge d_j}\pi^{d_1}c_ls_l$.
- **Integrality and size.** By monomiality $\pi^{d_1}c_l\in\mathbb Z[i]$ with $\lvert\pi^{d_1}c_l\rvert=2^{(d_1-\kappa_l)/2}$. So $G_j$ is $\mathbb Z[i]$-valued and $\lvert G_j(x)\rvert\le S_j:=\sum_{i\le j}m_iy_i$, where $y_i=2^{(d_1-d_i)/2}$.
- **Divisibility.** $G_j=\pi^{d_1}t-\sum_{\kappa_l\le d_{j+1}}\pi^{d_1}c_ls_l$, so $v_\pi(G_j(x))\ge d_1-d_{j+1}$ for $j<J$, and $\ge d_1$ for $j=J$ (terms of negative depth have $v(\pi^{d_1}c_l)>d_1$).
- **Nonvanishing.** $G_j\ne0$: for $j<J$ it is a nontrivial combination of independent vectors; for $j=J$ it is either such a combination or $\pi^{d_1}t\ne0$.
- **Norm bound.** A nonzero element of $\pi^e\mathbb Z[i]$ has modulus $\ge2^{e/2}$. So $y_{j+1}\le S_j$ for $j<J$, and $2^{d_1/2}\le S_J$.

Hence $S_{j+1}=S_j+m_{j+1}y_{j+1}\le(1+m_{j+1})S_j$ with $S_1=m_1$, which gives the first bound. For the second, use $1+m\le2^m$ and $m_1\le2^{m_1-1}$ ($m_1\ge2$), so $m_1\prod(1+m_j)\le2^{r-1}$. $\square$

**Tightness (hand checks).**
- *Merge chain of route 30 Ex 4.1:* $m_1=2$ at depth $K$, then single terms at depths $K-2,\dots,2$, so $r=K/2+1$. The bound gives $2\log_2(2\cdot2^{K/2-1})=K$, **exactly the chain's depth**, i.e. $\kappa=2(r-1)$.
- *Fourier identity* $\sum_{u\in U}(-1)^{u\cdot x}=\lvert U\rvert\mathbf 1_{U^\perp}$ with $\lvert U\rvert=2^k$: one layer, $m_1=2^k$, bound $2k$ = actual depth.

So **Conjecture D$'$ of route 30 ($\kappa\le2(r-1)$ for independent terms) is proved in the monomial case**, and both extremal families are tight for the finer layer form. The layer form says that depth is paid for either by *many layers* (chains) or by *wide layers* (Fourier sums). In the monomial case Conjecture D ($\kappa=O(\log r)$) **follows from** $\prod_j(1+m_j)=r^{O(1)}$, e.g. from "optimal decompositions have $O(\log r)$ depth layers".

*Remark (non-monomial).* With odd denominators the modulus lower bound $\lvert z\rvert\ge2^{e/2}$ fails in $\mathbb Z_{(\pi)}[i]$. Clearing a common odd denominator $D$ gives the same proof with $S_j$ multiplied by $\lvert D\rvert\max_l\sqrt{\rho_l}$, which is useless without a bound on $D$. Whether optimal decompositions of $\{0,1\}$ targets can be taken monomial is open. All known ones are monomial.

## 3. A two-term top layer is a sieve

**Proposition 3.1 (Proved; any coefficients in $\mathbb Q(i)$).** Suppose $\kappa\ge1$ and the top layer is $\{s_1,s_2\}$, with $s_1,s_2$ non-proportional. Then:
- $A_1=A_2=:A$;
- the gap satisfies $d_1-d_2\le2$ (with $d_2:=0$ if there is no second layer);
- if the gap is $2$ and the coefficients are monomial, then $c_1s_1+c_2s_2=\text{unit}\cdot\pi^{2-d_1}\,i^{q_1}\mathbf 1_{A\cap\{Q=0\}}$ for an $\mathbb F_2$-quadratic $Q$ on $A$.

In a proper-locally-minimal decomposition, $A\cap\{Q=0\}$ is then **not a flat**, i.e. the pair is a genuine sieve (the quadratic part of $Q$ has rank $\ge4$, or rank 2 with a level set that is not a flat).

*Proof.* Cor 1.2 gives $\mathbf 1_{A_1}+\mathbf 1_{A_2}\equiv0$, so $A_1=A_2$. Write $\pi^{d_1}(c_1s_1+c_2s_2)=u_1i^{q_1}(1+u\,i^{p})\mathbf 1_A$ with units $u_1,u$ and $p=q_2-q_1$. Note $p\bmod2$ is affine, since stabilizer phases $i^q$ have $q\bmod2$ affine. This function must have valuation $\ge$ gap everywhere on $A$ (as in the proof of 2.1).
- If $p$ takes both parities on $A$: $(1+u\omega)-(1+u\omega i)=u\omega(1-i)$ has valuation 1, so the gap is $\le1$.
- If $p$ has constant parity: the values are $1+u\omega$ and $1-u\omega$ ($\omega=i^{p_0}$). If both occur, their sum is $2$, so the gap is $\le2$. If only one occurs, then $s_2\propto s_1$ on $A$, which is excluded.

In the monomial case $u\omega\in\{\pm1,\pm i\}$. Gap $\ge2$ forces $u\omega=\pm1$, and then $1\pm(-1)^{Q}$ with $Q=(p-p_0)/2\bmod2$ is $2\cdot\mathbf 1_{\{Q=c\}}$. If $A\cap\{Q=c\}$ were a flat, the pair would sum to a single stabilizer state, so the pair would have rank 1, contradicting proper local minimality. $\square$

So the first two levels of depth in a two-term top layer are exactly a sieve. After that, Cor 1.2 at the next layer says: **the next layer's supports sum mod 2 to the (non-flat) quadric level set $A\cap\{Q=c\}$**. A single flat cannot do this, so the next layer has $m_2\ge2$. Iterating, a "sieve chain" needs width $\ge2$ at every layer. Theorem 2.1 then allows depth up to about $2\log_2(3^{L})$ for $L$ layers, so layer counting alone gives no absolute bound.

## 4. Depth $2\log_2r$ in proper-locally-minimal decompositions: tensor products of sieves

Facts used (standard, **Proved**). Let $Q$ be an $\mathbb F_2$-quadratic function on $\mathbb F_2^k$ whose quadratic part has rank $2h\ge4$. Then:
- (F1) every level set $\{Q=c\}$ has density in $[\tfrac12-2^{-h-1},\tfrac12+2^{-h-1}]\subseteq[\tfrac38,\tfrac58]$;
- (F2) no level set is a flat: $1+Q+c$ would be a product of affine forms, hence of degree $\le2$ with a rank-2 quadratic part;
- (F3) no level set lies in an affine hyperplane $H$: $Q$ restricted to the complementary hyperplane has quadratic rank $\ge2h-2\ge2$, so it is not constant.

**Theorem 4.1 (Proved).** Let $Q_1,Q_2$ be such functions on disjoint variable blocks $\mathbb F_2^{k_1},\mathbb F_2^{k_2}$ and $Z=\{Q_1=0\}\times\{Q_2=0\}$. Then
$$\mathbf 1_Z=\tfrac14\sum_{a,b\in\{0,1\}}T_{ab},\qquad T_{ab}=(-1)^{aQ_1+bQ_2},$$
is a monomial decomposition with $r=4$ and **depth $\kappa=4=2\log_2r$**, and every proper sub-collection has rank equal to its size.

*Proof.* The identity is $(1+(-1)^{Q_1})(1+(-1)^{Q_2})=4\cdot\mathbf 1_Z$, and $\tfrac14=-\pi^{-4}$.
- *Pairs.* $\tfrac14(T_a+T_b)=\tfrac12T_a\mathbf 1_{\{R=0\}}$ with $R\in\{Q_1,Q_2,Q_1+Q_2\}$, each of quadratic rank $\ge4$. By (F2) the support is not a flat, so the rank is 2.
- *Triples.* The sum of all but $T_d$ is $\mathbf 1_Z-\tfrac14T_d$. Multiplying by $T_d$ (a diagonal Clifford) and using $T_d=1$ on $Z$ gives $g=\mathbf 1_Z-\tfrac14\mathbf 1$. Suppose $g=\alpha s+\beta s'$ with supports $A,A'$. Since $g$ has full support, $A\cup A'$ is the whole space, so one of them is the whole space, or they are complementary parallel hyperplanes.
  - *Complementary hyperplanes.* $\lvert g\rvert$ would be constant on each, so $Z$ would have density $0$, $\tfrac12$ or $1$. But by (F1) its density lies in $[\tfrac9{64},\tfrac{25}{64}]$.
  - *$A$ everything, $A'$ proper.* Off $A'$, $\lvert g\rvert=\lvert\alpha\rvert$ is constant, so $Z\subseteq A'$ or $Z^c\subseteq A'$. The second is impossible by density. The first contradicts (F3), since $Z$ lies in no affine hyperplane: if $\lambda_1\ne0$, fixing $y\in\{Q_2=0\}$ would put $\{Q_1=0\}$ inside a hyperplane.
  - *Both whole.* $g=\alpha i^{q}(1+\gamma i^{p})$ with $p=q'-q$. The modulus $\lvert g\rvert$ depends only on $p(x)\in\mathbb Z_4$, so $Z$ is a union of level sets $\{p=v\}$. For a stabilizer-type $p$, the low bit of $p$ is affine and the high bit is quadratic, so each $\mathbf 1_{\{p=v\}}$ has $\mathbb F_2$-degree $\le3$. But $\mathbf 1_Z=(1+Q_1)(1+Q_2)$ has degree exactly 4 (the product of the two quadratic parts on disjoint blocks). Contradiction.

  Rank 1 is clear. $\square$

**Consequences.**
- **"Proper local minimality $\Rightarrow\kappa\le2$" is False.** Any proof of bounded depth must use *global* optimality, i.e. $\chi(\text{whole})=r$, not only the sub-collections. This sharpens route 30's (i): merge chains are excluded by collapse, but sieve products are not.
- **Conditional sharpness of Conjecture D.** Suppose $\chi(\mathbf 1_{\{Q_1=0\}}\otimes\mathbf 1_{\{Q_2=0\}})=4$ and every optimal decomposition of it has depth $\ge3$ (**Conjecture M$_2$**). Then optimal decompositions of $\{0,1\}$ targets need depth $\ge3$. The $k$-fold product $\bigotimes_j\mathbf 1_{\{Q_j=0\}}$ has the analogous decomposition with $r=2^k$ and $\kappa=2k=2\log_2r$. Its proper local minimality for $k\ge3$ needs M$_{k-1}$, since sub-sums over subgroups are $(k-1)$-fold products (Sketch). So **if sieves are multiplicative, depth $2\log_2r$ is attained and Conjecture D is sharp**, and no absolute bound holds for general $\{0,1\}$ targets.
- A cheap partial check of M$_2$: for a single sieve with quadratic rank $\ge6$, *every* rank-2 decomposition has depth exactly 2. (Depth 0 needs $1+Q\equiv\mathbf 1_A+\mathbf 1_{A'}\pmod2$. The quadratic part of a sum of two flat indicators has rank $\le4$: codim-$\le2$ flats contribute rank-2 products, and for higher codims the cubic parts must cancel, which forces parallel flats whose union is a codim-2 flat. Depth 1, monomial case: by Prop 3.1's computation the values of $\pi^{-1}u_1i^{q_1}(1+ui^p)$ are $0$, units, or of modulus $\sqrt2$. A $\{0,1\}$ target excludes the last, which makes the support $A\cap\{p\text{ odd}\}$, a flat.) So for $k=1$ depth 2 is forced. For $k=2$ I could not exclude a 4-term decomposition of depth $\le2$ by hand. The route-19 symbol calculus at weight 4 is the natural tool.

## 5. What this means for $D^n_2$ and the route-30/34 program

1. **Existence is enough.** Route 30's conditional statement ("depth $\le K$ plus super-linear $h(n,K)$ gives super-linear rank") is applied to *one* optimal decomposition. So the needed statement is **D$_\exists(K)$: some optimal decomposition of $D^n_2$ has depth $\le K$**. This is weaker than "all optimal decompositions have bounded depth", and it is the only form that can plausibly hold for all $\{0,1\}$ targets, given §4.
2. **Global optimality is needed.** By Thm 4.1, no argument that uses only proper sub-collections can bound depth by 2. Merge chains (route 30) are excluded by collapse, but sieve products are not.
3. **What a deep optimal decomposition of $D^n_2$ must look like (Proved, monomial case).** Suppose $\kappa\ge3$. Then:
   - by Thm 2.1, $\prod_j(1+m_j)\ge2^{\kappa/2}$;
   - by Cor 1.2, the top layer's supports sum to $0$ mod 2, and it has $\ge2$ terms;
   - if the top layer has exactly two terms, it is a genuine sieve (Prop 3.1), and the next layer's supports sum mod 2 to a non-flat quadric level set.

   Since $D^n_2$ has no product structure, the natural deep configuration is a *product of sieves across variable blocks*, and $\mathbf 1_{\Lambda_2}$ is far from such a product. I could not make this into a proof.
4. **A usable sufficient criterion (Prop 1.1(c)).** If the support indicators of an optimal decomposition are $\mathbb F_2$-independent, the depth is $0$. More precisely $\kappa\le e_r$, and $e_r>0$ requires $\mathrm{rk}_{\mathbb F_2}\bar M<r$. So depth can only come from families of equal, or $\mathbb F_2$-dependent, supports: sieve pairs, flat splittings, character sums.

## Summary

**Verdict.** No absolute depth bound was proved. I found strong evidence that no such bound holds for general $\{0,1\}$ targets unless the proof uses global optimality, and a proof of Conjecture D$'$ in the monomial case.

**Proved.**
1. **Smith-form bound (Prop 1.1).** $\kappa\le e_r(M)=\nu(\{s_l\})$, the maximal $\pi$-adic vanishing order of a primitive combination of the terms. This is a property of the family, not of the target. The number of zero elementary divisors is $\mathrm{rk}_{\mathbb F_2}$ of the support incidence matrix. So **$\mathbb F_2$-independent supports force $\kappa=0$**, and positive depth needs $\mathbb F_2$-dependent supports (top layer sums to $0$ mod 2, Cor 1.2).
2. **Layer bound (Thm 2.1, monomial coefficients, independent terms).** $\kappa\le2\log_2\big(m_1\prod_{j\ge2}(1+m_j)\big)\le2(r-1)$, where $m_j$ are the sizes of the depth layers. This proves route 30's Conjecture D$'$ in the monomial case. The merge chain and the Fourier identity are both exactly tight. In the monomial case Conjecture D follows from "$\prod_j(1+m_j)=r^{O(1)}$".
3. **Two-term top layer (Prop 3.1, any coefficients).** Equal supports, gap $\le2$; if the gap is 2 (monomial) the pair is a sieve, genuine under local minimality, and the next layer must have width $\ge2$.
4. **Theorem 4.1: sieve products.** For $Q_1,Q_2$ on disjoint blocks with quadratic rank $\ge4$, $\mathbf 1_{\{Q_1=0\}\times\{Q_2=0\}}=\tfrac14\sum_{a,b}(-1)^{aQ_1+bQ_2}$ has depth $4=2\log_2r$, and every proper sub-collection has full rank. **So "proper local minimality $\Rightarrow$ depth $\le2$" is False**, and a depth bound must use global optimality. Also: single sieves of quadratic rank $\ge6$ force depth exactly 2 in every rank-2 decomposition.

**Conjectures.**
- **M$_k$:** $\chi(\bigotimes_{j\le k}\mathbf 1_{\{Q_j=0\}})=2^k$, with all optimal decompositions of depth $2k$. If true, optimal decompositions of $\{0,1\}$ targets reach depth $2\log_2r$, Conjecture D is sharp, and no absolute depth bound holds in general.
- **D$_\exists(2)$ for $D^n_2$:** *some* optimal decomposition has depth $\le2$. This is what route 30 + 34 actually need (§5.1). It is consistent with all data ($n\le6$, all constructions), but I have no proof.

**Next steps.**
- Decide M$_2$ with route 19's weight-4 symbol calculus. A 4-term depth-$\le2$ decomposition of $\mathbf 1_{Z}$ must match the degree-4 symbol $q_1q_2$ using terms of codimension $\ge2$.
- For $D^n_2$, use the $S_n$-symmetry: average an optimal decomposition's layer structure over coordinate permutations. $\mathbf 1_{\Lambda_2}$ is not close to a product across any block split, and that is the property that would have to exclude sieve-product layers.

---

# Part 2: towards D$_\exists(K)$ for $D^n_2$

Target: some optimal decomposition of $D^n_2$ has depth $\le K$ (ideally $K=2$). Note: `34-odd-flat-hitting.md` does not exist in the folder yet. I use route 30's form of the requirement, Question Q: pairs $(A_l,\kappa_l)$ with $\kappa_l\le K$, and every odd flat $F$ meets some $A_l$ in a nonempty flat of dimension $\le\kappa_l$ (route 19 Lemma 2.1(i)).

## 6. The minimal-total-depth reduction

**Lemma 6.1 (the deep part is shallow as a function; Proved).** Let $t$ be $\pi$-integral and $t=\sum_lc_ls_l$. For $K\ge0$ put $\mathrm{Deep}_K=\{l:\kappa_l>K\}$ and $G_K=\sum_{l\in\mathrm{Deep}_K}c_ls_l$. Then every value of $G_K$ has valuation $\ge-K$, i.e. $\pi^KG_K$ is $\pi$-integral.

*Proof.* $G_K=t-\sum_{\kappa_l\le K}c_ls_l$, and each subtracted term has values of valuation $\ge-\kappa_l\ge-K$. $\square$

**Proposition 6.2 (swap; Proved).** Take an optimal decomposition of $t$. If the function $G_K$ has *some* decomposition into $\lvert\mathrm{Deep}_K\rvert$ terms of depth $\le K$, then $t$ has an optimal decomposition of depth $\le K$.

*Proof.* Replace the deep terms by that decomposition. The size is unchanged, all depths are now $\le K$, and the count is still $\chi(t)$. $\square$

So, running from a decomposition of minimal total depth, D$_\exists(K)$ for $t$ **reduces to**:

**(Swap$_K$)** every function $g$ with $\pi^Kg$ integral that occurs as a deep part $G_K$ of an optimal decomposition of $t$ has an optimal decomposition of depth $\le K$.

Note that $\chi(G_K)=\lvert\mathrm{Deep}_K\rvert$ by optimality.

**Remark 6.3 (Swap needs the target; Proved modulo M$_2$).** (Swap$_K$) fails for general functions of value depth $0$ if M$_2$ holds: $g=\mathbf 1_Z$ of §4 is $\{0,1\}$-valued, and every optimal decomposition would have depth 4. Unconditionally, Thm 4.1 shows that the property "every proper sub-collection has full rank" is compatible with depth 4. **A proof of D$_\exists(K)$ must use a property of $D^n_2$ that $\mathbf 1_{\{Q_1=0\}\times\{Q_2=0\}}$ lacks.**

## 7. Where forced depth could come from, and the small cases

**Proposition 7.1 (restriction never deepens; Proved).** Let $R$ be a restriction to a flat. It maps $c\,i^q\mathbf 1_A$ to $c\,i^q\mathbf 1_{A\cap F}$ with the same coefficient. Merging proportional restricted terms, $cs+c'\omega s$, gives a coefficient of valuation $\ge\min(v(c),v(c'))$. So the restricted decomposition has depth $\le\kappa$.

Suppose $R$ is **tight** for an optimal decomposition of $t$, i.e. the restricted, merged decomposition has $\chi(Rt)$ terms. Then $Rt$ has an optimal decomposition of depth $\le\kappa$. Contrapositive: if every optimal decomposition of $Rt$ has depth $>K$, then every optimal decomposition of $t$ for which $R$ is tight has depth $>K$. $\square$

So a counterexample to D$_\exists(K)$ for $D^n_2$ would most naturally be inherited from a tight restriction whose target forces depth (a sieve-product-like target). Check the tight restrictions of $D^n_2$ that are known:
- $x_n=1$ gives $W_{n-1}$. **$W_m$ has depth-0 optimal decompositions**: $W_{2k}=\sum_{j\le k}(\lvert01\rangle+\lvert10\rangle)_{\text{pair }j}\otimes\lvert0\cdots0\rangle$, and for odd $m$ add one $\delta_{e_m}$. This gives $\lceil m/2\rceil$ terms, all with coefficient 1.
- The odd–odd restriction gives $W_A\otimes W_B$. Products of the depth-0 decompositions have depth 0 and $\lceil a/2\rceil\lceil b/2\rceil$ terms. This is optimal at $(2,2t)$ and $(4,4)$, but not at $(3,3)$ or $(3,6)$ (routes 9 and 25). The known better decompositions ($\gamma(3,6)\le5$) use sieves, so depth 2. I know of no optimal $W\otimes W$ decomposition that is forced to depth $>2$.
- $x_n=0$ gives $D^{n-1}_2$ (induction).

**Proposition 7.2 (depth 2 is forced at $n=5,6$, so $K=2$ is best possible; Proved for $n=5$ in the monomial case, $n=6$ from route 1).**
- $n=6$: the rank-3 decomposition of $D^6_2$ is unique (route 1 Thm 7), namely the sieve pair plus $-\delta_{1^6}$. Its depth is 2.
- $n=5$, monomial: a rank-2 decomposition of depth 0 needs $\Lambda_2(5)=A\,\triangle\,A'$ for flats $A,A'$ (reduce mod $\pi$; if only one residue is nonzero, $\Lambda_2$ would be a flat).
  - Sizes: $\lvert A\rvert+\lvert A'\rvert-2\lvert A\cap A'\rvert=10$ with all three powers of 2, or $0$ for the intersection. The only solutions are $(8,4,1)$ and $(8,2,0)$.
  - Both put $\ge7$ weight-2 points on a 3-flat, but $e(3)=6$ (route 23 Lemma 3.1).
  - Depth 1: by Prop 3.1 both terms share a support $A$, and the $\{0,1\}$-valued target is supported on $A\cap\{p\text{ odd}\}$, which is a flat. So depth is exactly 2.

## 8. What route 34 can use without D$_\exists$: the deep-core form

**Proposition 8.1 (deep-core odd-flat lemma; Proved).** Fix $K$. Split an optimal decomposition of $\mathbf 1_E$ into shallow terms ($\kappa_l\le K$) and deep terms, and let $U_{\rm deep}=\bigcup_{l\in\mathrm{Deep}_K}A_l$. For every flat $F$ with $\lvert E\cap F\rvert$ odd, one of the following holds:
- (a) some shallow term has $A_l\cap F$ nonempty of dimension $\le\kappa_l\le K$;
- (b) $F\cap U_{\rm deep}\ne\emptyset$ and $\sum_{x\in F}G_K(x)$ is a $\pi$-unit.

Hence
$$\chi(D^n_2)\ \ge\ \lvert\mathrm{Deep}_K\rvert+h\big(n,K;\ \mathcal F(U_{\rm deep})\big),$$
where $h(n,K;\mathcal F)$ is route 30's hitting number restricted to the odd flats avoiding $U_{\rm deep}$.

*Proof.* $\sum_{x\in F}\mathbf 1_E(x)$ is odd, so a $\pi$-unit. The contribution of a term is $c_l$ times a Gauss sum over $A_l\cap F$, of valuation $\ge\dim(A_l\cap F)$ (route 19). So if (a) fails, the shallow contribution has valuation $\ge1$, and the deep contribution $\sum_FG_K$ must be a unit. That is impossible if $F$ misses $U_{\rm deep}$. $\square$

**Corollary 8.2 (excess depth costs terms; Proved, monomial).** Apply Thm 2.1's argument to the deep layers alone, with "target" $\pi^KG_K$, which is integral (Lemma 6.1) and nonzero (independence). This gives $\kappa-K\le2\log_2\big(m_1\prod_{\text{deep }j\ge2}(1+m_j)\big)\le2(\lvert\mathrm{Deep}_K\rvert-1)$. So
$$\lvert\mathrm{Deep}_K\rvert\ \ge\ \tfrac{\kappa-K}2+1 .$$
Every two units of depth above $K$ cost at least one deep term.

**Consequence for the route 30/34 program.** Suppose route 34 proves a super-linear bound on $h(n,K;\mathcal F)$ that is robust to deleting the odd flats meeting a union of $s$ flats, for $s$ up to the target bound. Then no depth hypothesis is needed. The deep terms are simply paid for as $\lvert\mathrm{Deep}_K\rvert$, and their supports are removed from the flat family. **So the precise requirement on route 34 is a "robust" hitting number: $h(n,2;\mathcal F(U))$ stays super-linear when $U$ is a union of $s=o(n^{1+\epsilon})$ flats.** This is testable in pure $\mathbb F_2$ terms. The danger is a single deep support $A=V_{\rm even}(n)$ (full support), which meets every odd flat through its even points. So the robust version must exclude full-dimensional deep terms. By Lemma 6.1 their combined function $G_K$ is $\pi^{-K}$-integral, which route 30's mass bounds ($2^{a-\kappa}$) control only weakly.

**8.3 Why the suggested tools do not close D$_\exists$ (diagnosis).**
- *$S_n$-averaging.* A coordinate permutation of an optimal decomposition is again optimal, with the same multiset of depths. Symmetry moves depth around but never lowers it. Lowering needs a *replacement* of terms, i.e. (Swap$_K$).
- *Restriction structure.* By Prop 7.1 restrictions only transport depth *downwards*, to the restricted target. They can certify forced depth, but not the existence of shallow decompositions. The tight restrictions of $D^n_2$ that are known ($W_{n-1}$, $W\otimes W$) all have shallow optima, so nothing forces depth $>2$; they give no upper bound either.
- *"Far from a product".* Sieve products force depth only through **exact** product structure: the $\mathbb F_2$-degree $4$ of $(1+Q_1)(1+Q_2)$ against degree $\le3$ for two-term level sets (Thm 4.1). For $D^n_2$ the deep part $G_K$ is some function of value depth $\le K$, not $\mathbf 1_{\Lambda_2}$ itself. So "far from a product" would have to be proved for every possible deep part, which is again (Swap$_K$).

## Summary 2

**D$_\exists(K)$ is not proved.** The problem is reduced to one swap statement, $K=2$ is shown to be best possible, and route 34 gets a depth-free (deep-core) version of the hitting argument.

**Proved.**
1. **Reduction (Lemma 6.1, Prop 6.2).** In any decomposition of a $\pi$-integral target, the sum $G_K$ of the terms of depth $>K$ is $\pi^{-K}$-integral as a function. So D$_\exists(K)$ follows from (Swap$_K$): every such deep part has an optimal decomposition of depth $\le K$. Swap needs target structure: it fails for $\mathbf 1_{\{Q_1=0\}\times\{Q_2=0\}}$ if M$_2$ holds, and Thm 4.1 shows proper local minimality allows depth 4 unconditionally.
2. **Depth inheritance (Prop 7.1).** Restrictions never increase depth, so forced depth propagates up only along tight restrictions. The known tight restrictions of $D^n_2$ have shallow optima: $W_m$ has **depth-0** optimal decompositions (Bell pairs), and products of these serve $W\otimes W$ (depth 0). So there is no inherited obstruction.
3. **$K=2$ is sharp (Prop 7.2).** Every optimal decomposition of $D^6_2$ (unique, route 1) and every monomial optimal decomposition of $D^5_2$ has depth exactly 2. The $n=5$ case uses the flat-size enumeration $\{(8,4,1),(8,2,0)\}$ and $e(3)=6$.
4. **Deep-core hitting bound (Prop 8.1, Cor 8.2).** For any $K$: $\chi(D^n_2)\ge\lvert\mathrm{Deep}_K\rvert+h(n,K;\mathcal F(U_{\rm deep}))$, where the hitting number is over odd flats avoiding the deep supports. Also $\lvert\mathrm{Deep}_K\rvert\ge(\kappa-K)/2+1$ in the monomial case. So route 34 needs no depth hypothesis if its hitting bound is robust to removing the odd flats that meet a union of few flats. The one dangerous case is deep full-dimensional terms, which meet every odd flat.

**Conjecture (Swap$_2$ for $D^n_2$).** In a minimal-total-depth optimal decomposition of $D^n_2$ there are no terms of depth $\ge3$. Equivalently, every deep part admits a depth-$\le2$ decomposition of the same size. Consistent with $n\le6$ and every known construction.

**Next steps.**
- Hand to route 34: prove robustness of $h(n,2)$ under removing the odd flats met by $s$ given flats, at least when those flats have dimension $\le n-2$. Deep full-support terms are then the only case left.
- Deep full-support terms: they are Hessian-family terms on $V_{\rm even}(n)$. Combine Prop 8.1(b) (their aggregate $G_K$ must be a unit on every unresolved odd flat) with route 18's support bound $2^{p-3(k-1)}$ for $k$ full-support terms. A small deep core cannot be a unit on many odd flats while cancelling its junk.
