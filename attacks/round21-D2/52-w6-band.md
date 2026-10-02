# Route 52 (round 21): (W$_6$) in the band

Pure reasoning; Read/Write/Edit only. Labels: **Proved / Sketch / Conjecture / False**.

**Outcome in one line.** The band is **not closed**. But the slope-$\tfrac23$ criterion is simplified drastically: no scales and no clusters (Thm 1.1). The remaining hypothesis is reduced to an *exponentially weak* Schur-complement statement about terms of dimension between $2\log_2(2r)$ and $0.87\sqrt m$ (Thm 2.3, (W$_8$)). Floor-level ill-conditioning (all plane chains) is proved harmless. One correction to route 47 is recorded (§1.3).

## 0. Standing setting and one uniform fact

Take an optimal decomposition $T_{m,\gamma}=\sum_{k\le r}c_k\hat s_k$ with $r<\tfrac23m$, $m\ge m_0$ and $\lvert\gamma\rvert^2\le N_m=\binom m2$. Assume that no R1 move and no R5 move ($\lvert K\rvert\ge2$) applies. By route 23 Lemma 16.2 (refereed Correct in route 46), every non-orthogonal pair is pure-$Z$. By Lemma 9.2 its overlap is $2^{-\dim(L_k+L_l)/2}$. Hence:

**(PZ) (Proved).** For all $k\ne l$: $\lvert G_{kl}\rvert\le2^{-\max(d_k,d_l)/2}$.

Notation:
- $d_k=\dim A_k$.
- $\mathcal T_{\le h}=\{k:d_k\le h\}$, and $P_{\le h}$ is the orthogonal projector onto $\mathrm{span}\{\hat s_l:l\in\mathcal T_{\le h}\}$.
- $U_{\le h}=\bigcup_{l\in\mathcal T_{\le h}}A_l$, so $\lvert U_{\le h}\rvert\le r2^h$.
- $H_m$ is the largest $h$ with $e(h)=\binom{h+1}2\le\tfrac38(m-1)$. So $H_m\approx0.866\sqrt m$.

## 1. The slope criterion without scales or clusters

**Theorem 1.1 (Proved).** Let $h\ge2\log_2(2r)-1$ and
$$\Lambda(h):=\sum_{k:\,d_k>h}\lVert P_{\le h}\hat s_k\rVert^2 .$$
If $\Lambda(h)\le\tfrac14$, then
$$r\ \ge\ \min\Big(\tfrac{2}{225}\tfrac{N_m^2}{N_m+\lvert\gamma\rvert^2},\ \tfrac{N_m}{2e(h)}\Big).$$

*Proof.* Put $C'=\mathcal T_{\le h}$ and $F'=\{k:d_k>h\}$. This is route 23 Thm 13.1 with the roles reassigned.
1. *Diagonal dominance of $F'$.* For $k\ne l$ in $F'$, (PZ) gives $\lvert G_{kl}\rvert\le2^{-(h+1)/2}$. So the off-diagonal row sums are $\le(r-1)2^{-(h+1)/2}\le\tfrac12$, and $\lVert f_{F'}\rVert^2\ge\tfrac12\lVert c_{F'}\rVert^2$.
2. $T=f_{C'}+f_{F'}$ with $f_{C'}\in\mathrm{span}\,C'$, so $P_{\le h}^\perp T=P_{\le h}^\perp f_{F'}$. Also $\lVert P_{\le h}f_{F'}\rVert\le\sum_{F'}\lvert c_k\rvert\lVert P_{\le h}\hat s_k\rVert\le\lVert c_{F'}\rVert\sqrt{\Lambda(h)}$. Hence
$$\tfrac12\lVert c_{F'}\rVert^2\le\tfrac14\lVert c_{F'}\rVert^2+\lVert T\rVert^2,\qquad\text{so}\quad\lVert c_{F'}\rVert^2\le4(N_m+\lvert\gamma\rvert^2).$$
3. *Coverage.* Let $E'=\Lambda_2\setminus U_{\le h}$. Then $\lvert E'\rvert\ge N_m-r\,e(h)$. On $E'$, $f_{C'}=0$, so $f_{F'}=T=1$. Route 23 Cor 3.2 gives $\lvert E'\rvert=\langle\mathbf 1_{E'},f_{F'}\rangle\le\lVert c_{F'}\rVert\sqrt{r\cdot225/32}$.
4. If $r\,e(h)\le N_m/2$, then $N_m^2/4\le4(N_m+\lvert\gamma\rvert^2)\tfrac{225}{32}r$. Otherwise $r>N_m/(2e(h))$. $\square$

No closeness, no scale $\theta$ and no cluster is used. Only (PZ) and the dimension split enter.

**Corollary 1.2 (the criterion; Proved).** Suppose that in every such residual configuration with $r<\tfrac23m$ there is an $h\in[2\log_2(2r),H_m]$ with $\Lambda(h)\le\tfrac14$. Then $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

*Proof.*
- The first branch of Thm 1.1 is $\ge N_m/450$, because $\lvert\gamma\rvert^2\le N_m$.
- The second is $\ge\tfrac23m$ by the choice of $H_m$.
- For $m\ge m_0$ both exceed $\tfrac23m>r$. That is a contradiction, so R1 or R5 always applies.
- Then run route 39 Step 2 with R5 added: the resets every factor $1+1/\sqrt2$ keep $\lvert\gamma\rvert^2\le N_m$. This bookkeeping was refereed Correct in routes 39 and 46. $\square$

This replaces (W), (W$_5$) and (W$_6$): the whole question is now **one leakage sum at one threshold $h$ of our choosing.**

**1.3 Support bound, and a correction to route 47 (Proved).** For $d_k>h$:
$$\lVert P_{\le h}\hat s_k\rVert^2\le\lVert\Pi_{U_{\le h}}\hat s_k\rVert^2=\lvert A_k\cap U_{\le h}\rvert2^{-d_k}\le r2^{h-d_k}.$$
So the terms with $d_k\ge h+g$ contribute at most $r^22^{-g}$ in total, which is $\le\tfrac18$ for $g=2\log_2r+3$.

*Correction to route 47 §4.4.* The per-term fraction $\le m2^{h-d}$ is right, but summed over up to $r$ terms it needs $2^{d-h}\gtrsim r^2$. The band that the support bound cannot handle is therefore $(h,\,h+2\log_2r+3)$, of width $2\log_2r$, not $\log_2m$.

**Lemma 1.4 (Bessel; Proved).** For $d_k>h$, $\lVert P_{\le h}\hat s_k\rVert^2\le\sum_{l\in\mathcal T_{\le h}}\lvert G_{kl}\rvert^2/\lambda_{\min}(G_{\le h})\le r2^{-d_k}/\lambda_{\min}(G_{\le h})$.

*Proof.* $\lVert P\hat s_k\rVert^2=g^*G_{\le h}^{-1}g$ with $g_l=G_{lk}$, then use (PZ). $\square$

So $\lambda_{\min}(G_{\le h})\ge8r^22^{-h}$ already gives $\Lambda(h)\le\tfrac18$. The plane chain (route 40) violates this at low dimension, which is why §2 removes the floor first.

## 2. Removing the floor: the two-level Schur reduction

Fix $f$ and $h$ with $2\log_2(2r)-1\le f<h$. Split $\mathcal T_{\le h}$ into:
- the **floor** $\mathrm{Fl}=\mathcal T_{\le f}$;
- the **middle** $\mathrm{Mid}=\{t:f<d_t\le h\}$.

Let $P_{\rm Fl}$ project onto $\mathrm{span}\,\mathrm{Fl}$, put $w_t=P_{\rm Fl}^\perp\hat s_t$ ($t\in\mathrm{Mid}$), and let $\Sigma'$ be the Gram matrix of the $w_t$. That is the Schur complement of $G_{\rm Mid}$ over $G_{\rm Fl}$.

**Lemma 2.1 (Proved).** $\lVert G_{\rm Mid}\rVert\le\tfrac32$, and $0\le\Sigma'\le G_{\rm Mid}$.

*Proof.* Middle terms have dimension $\ge f+1$. By (PZ), the off-diagonal row sums are $\le(r-1)2^{-(f+1)/2}\le\tfrac12$. And $\Sigma'=G_{\rm Mid}-\mathrm{Gram}(P_{\rm Fl}\hat s_t)$ with the subtracted Gram matrix $\ge0$. $\square$

**Proposition 2.2 (Proved).** For every $k$ with $d_k>h$:
$$\lVert P_{\le h}\hat s_k\rVert^2\ \le\ r\,2^{f-d_k}\Big(1+\frac{4}{\lambda_{\min}(\Sigma')}\Big).$$

*Proof.*
- $\mathrm{span}\,\mathcal T_{\le h}=\mathrm{span}\,\mathrm{Fl}\oplus S'$ orthogonally, with $S'=\mathrm{span}\{w_t\}$. So $\lVert P_{\le h}x\rVert^2=\lVert P_{\rm Fl}x\rVert^2+\lVert P_{S'}x\rVert^2$.
- Floor part: $\lVert P_{\rm Fl}\hat s_k\rVert^2\le\lvert U_{\rm Fl}\rvert2^{-d_k}\le r2^{f-d_k}$ (§1.3).
- Middle part: $\lVert P_{S'}\hat s_k\rVert^2=b^*\Sigma'^{-1}b\le\lVert b\rVert^2/\lambda_{\min}(\Sigma')$, with
$$b_t=\langle w_t,\hat s_k\rangle=G_{tk}-\langle P_{\rm Fl}\hat s_t,P_{\rm Fl}\hat s_k\rangle .$$
- For the first part, (PZ) gives $\sum_t\lvert G_{tk}\rvert^2\le r2^{-d_k}$.
- For the second, put $v=P_{\rm Fl}\hat s_k$. Then $\sum_t\lvert\langle P_{\rm Fl}\hat s_t,v\rangle\rvert^2\le\lVert v\rVert^2\,\lVert\mathrm{Gram}(P_{\rm Fl}\hat s_t)\rVert\le\tfrac32\,r2^{f-d_k}$ (Lemma 2.1).
- So $\lVert b\rVert^2\le2r2^{-d_k}+3r2^{f-d_k}\le4r2^{f-d_k}$ (using $f\ge1$). $\square$

**Theorem 2.3 (criterion (W$_8$); Proved sufficiency).** Suppose that for some $f\ge2\log_2(2r)-1$ and $h\le H_m$ with $h-f\ge2\log_2r+3$,
$$\text{(W}_8\text{)}\qquad\lambda_{\min}(\Sigma'_{f,h})\ \ge\ 11\,r^2\,2^{f-h}.$$
Then $\Lambda(h)\le\tfrac14$. If this holds in every residual configuration with $r<\tfrac23m$, then $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

*Proof.* Sum Prop 2.2 over the $\le r$ terms with $d_k\ge h+1$:
$$\Lambda(h)\le r^22^{f-h-1}+\frac{2r^22^{f-h}}{\lambda_{\min}(\Sigma')}\le\tfrac1{16}+\tfrac2{11}<\tfrac14 .$$
Then apply Cor 1.2. $\square$

**Size of the requirement.** Take $f=\lceil2\log_2(2r)\rceil$ and $h=H_m$. Then (W$_8$) asks only
$$\lambda_{\min}(\Sigma')\ \ge\ 11r^2\,2^{f}\,2^{-0.866\sqrt m}=O(r^4)\,2^{-0.866\sqrt m}.$$
That is **exponentially small in $\sqrt m$**, against the polynomial $1/r$ of route 47's (W$_6$).

What it forbids: a unit combination of the middle terms (dimensions in $(f,h]$, pairwise nearly orthogonal by Lemma 2.1) lying within squared distance $2^{-\Theta(\sqrt m)}$ of the span of the floor.

**2.4 What is now provably harmless (Proved).**
- *Every ill-conditioning inside the floor*, however extreme: plane chains (route 40, $2^{-0.528m}$), dyadic chains (killed by R5 anyway), and flat-plus-points of dimension $\le f$. $\Sigma'$ depends on the floor only through its span, not through its conditioning.
- *Every middle term of dimension $\ge f+2\log_2r+3+s$* contributes $\le2^{-s}/(8r)$ of leakage into the floor (§1.3). A counterexample to (W$_8$) must therefore involve middle terms within $2\log_2r+O(1)$ dimensions of the floor, or near-dependencies among middle terms modulo the floor.
- *Near-dependencies among middle terms alone:* $\lambda_{\min}(G_{\rm Mid})\ge\tfrac12$ (Lemma 2.1). So any failure of (W$_8$) needs the floor span.

## 3. Why the band is not closed, and the precise residual question

**3.1 What a counterexample to (W$_8$) must contain (Proved, by §2).** There must be a unit $x$ on Mid and floor coefficients $y$ with
$$\Big\lVert\sum_{t\in\rm Mid}x_t\hat s_t+\sum_{l\in\rm Fl}y_l\hat s_l\Big\rVert^2<11r^22^{f-h}=2^{-\Theta(\sqrt m)}.$$
- Since $\lVert\sum x_t\hat s_t\rVert^2\ge\tfrac12$ and each floor term overlaps each middle term by $\le2^{-d_t/2}$, Bessel forces $\lVert y\rVert\ge2^{(f+1)/2}/(2r)$.
- The floor family must be ill-conditioned at level $\le r^22^{-f}$ on the relevant directions.
- Plane chains supply that ill-conditioning. What is not excluded is that some floor near-null combination has an **output** close to a middle-term combination.

**3.2 Heuristic (Sketch, not a proof).** The two known exponential mechanisms both have tiny outputs:
- the plane chain outputs a point;
- R5-free cancellations are further constrained: a floor term can match a middle term's phase only on an isotropic subflat of their intersection. By the sharing condition the relative quadratic is nondegenerate, or corank 1 with a twist, so that subflat has dimension $\le\tfrac12\dim+1$.

Matching a middle term $t$ (support $2^{d_t}>2^f\ge4r^2$) to precision $2^{-\Theta(\sqrt m)}$ would then need $\gtrsim2^{d_t}/2^{f/2+1}\gtrsim r$ independent output pieces, each needing $\Theta(\sqrt m)$ chain terms to reach that precision. That is $\gtrsim r\sqrt m\gg m$ terms. The step that is not proved is **"outputs of near-null floor combinations are unions of few isotropic pieces"**: output vectors are arbitrary elements of a span, and phases across many pieces can interfere.

**3.3 The precise open statement.**

> **Conjecture 52.1 (no fine leakage).** There are constants $C,c>0$ with the following property. Let $\mathcal F$ be at most $m$ stabilizer states of dimension $\le f$ and $t$ one stabilizer state of dimension $d\in(f,f+C\log m]$, with the sharing conditions of Lemma 16.2 pairwise on $\mathcal F\cup\{t\}$. Then
> $$\mathrm{dist}(\hat t,\mathrm{span}\,\mathcal F)^2\ \ge\ 2^{-c\,d}\,m^{-C}.$$

**Proposition 3.4 (Proved).** A multi-term version of Conj 52.1 implies (W$_8$). That version replaces $\hat t$ by any unit combination $\sum x_t\hat s_t$ of middle terms, all of dimension $\le h$, and asserts $\mathrm{dist}^2\ge2^{-ch}m^{-C}$ for some $c<1$.

*Proof.* $\lambda_{\min}(\Sigma')=\min_{\lVert x\rVert=1}\mathrm{dist}(\sum x_t\hat s_t,\mathrm{span}\,\mathrm{Fl})^2\ge2^{-ch}m^{-C}$. With $f=\lceil2\log_2(2r)\rceil$ and $h=H_m\approx0.866\sqrt m$, this is $\ge11r^22^{f-h}$ as soon as $2^{(1-c)h}\ge11r^22^fm^C$. That holds for all large $m$ when $c<1$. $\square$

Even $c$ close to 1 suffices. So Conj 52.1 asks only that fine leakage cost more than $2^{-d}\mathrm{poly}(m)$. That is exactly the Bessel scale for one well-conditioned representation, and ill-conditioned floors must not beat it.

**3.5 Tests of Conj 52.1 (hand checks).**
- *Points as the floor.* $\mathrm{dist}^2=1-\lvert\text{points of }A_t\text{ used}\rvert2^{-d}\ge1-m2^{-d}$. ✓
- *Half-flats of $A_t$ with nondegenerate relative phase*, well-conditioned: Bessel gives $\ge1-m2^{-d}$. ✓
- *Plane chain inside $A_t$:* its span has near-null outputs that are points, so $\mathrm{dist}^2\ge1-O(m2^{-d})$. ✓
- *Characters or restrictions of $t$ itself:* excluded by the sharing conditions (dimension of shared $X$-part $\ge2$, or R5). ✓

No test comes close to violating it. The gap is a proof that controls interference among outputs.

## 4. Private points in the scale-free setting, and relation to routes 21, 23, 40

(Added after reading `23-hybrid.md` Parts VI–VIII and `40-scnc-adversary.md` Parts 4–6.)

**4.1 Overlap.**
- Route 23 Thm 22.1 and Thm 28.3 are the cluster/scale versions of my Thm 2.3.
- Route 21 Thm 14.1 is my §1.3 plus a gap window.

What is new here:
- **Thm 1.1 needs no $\theta$, no cluster and no far/close split.** The "close" side is simply all terms of dimension $\le h$. Diagonal dominance of the rest is automatic from (PZ).
- Consequently, **private parts need only be private with respect to terms of dimension $\le h$** (Prop 4.2). Terms above $h$ may cover them freely.

**Lemma 4.1 (off-support reduction; route 23 Lemma 28.1, same proof).** For any point set $Q'$ disjoint from $U_{\rm Fl}$, $\Sigma'\succeq\mathrm{Gram}\{\Pi_{Q'}\hat s_t\}_{t\in\rm Mid}$.

**Proposition 4.2 (Proved).** In the setting of §2 ($f\ge2\log_2(2r)-1$), take $t\in\mathrm{Mid}$ and define its private set relative to the low terms,
$$\mathrm{Pr}_t:=A_t\setminus\bigcup_{k\in\mathcal T_{\le h},\,k\ne t}A_k,\qquad\pi_t:=\lvert\mathrm{Pr}_t\rvert\,2^{-d_t}.$$
For any partition $\mathrm{Mid}=H_1\sqcup H_2$ put $c_2:=\sum_{t\in H_2}\lvert A_t\cap(U_{\rm Fl}\cup\bigcup_{H_1}A_k)\rvert\,2^{-d_t}$. Then
$$\lambda_{\min}(\Sigma')\ \ge\ \min\Big(\min_{t\in H_1}\pi_t,\ \tfrac12-c_2\Big).$$

*Proof.* Take $Q=(U_{\rm Fl}\cup\bigcup_{H_1}A_k)^c$ and $Q'=Q\sqcup\bigsqcup_{H_1}\mathrm{Pr}_t$. These pieces are pairwise disjoint and avoid $U_{\rm Fl}$.
- On $\mathrm{Pr}_t$ only $\hat s_t$ lives among the terms of dimension $\le h$. On $Q$ only $H_2$ terms live.
- So by Lemma 4.1, $\lVert\sum u_tw_t\rVert^2\ge\sum_{H_1}\lvert u_t\rvert^2\pi_t+\lVert\sum_{H_2}u_t\Pi_Q\hat s_t\rVert^2$.
- $\mathrm{Gram}(\Pi_Q\hat s_t)_{H_2}=G_{H_2}-\mathrm{Gram}(\Pi_{Q^c}\hat s_t)\succeq(\tfrac12-c_2)I$. Here $G_{H_2}\succeq\tfrac12I$ by (PZ), and the subtracted matrix has trace $\le c_2$. $\square$

**Corollary 4.3 (Proved).** (W$_8$) holds, hence $\Lambda(h)\le\tfrac14$, whenever Mid splits as above with $c_2\le\tfrac14$ and every $t\in H_1$ having $\ge11r^22^f\,2^{d_t-h}$ private points. For $d_t\le h-f-2\log_2r-4$, **one private point** suffices.

So a counterexample needs middle terms that are fully covered by *other terms of dimension $\le h$*, with that cover carrying mass $>\tfrac14$. Route 23 Lemma 29.1 then applies within $\mathcal T_{\le h}$: every fully covered $d$-flat has a heavy partner of dimension $\le h$ meeting it in dimension $\ge d-\log_2r$. That partner is nondegenerate or corank-1 twisted (Prop 20.1 of route 40).

**4.4 Route 40 Parts 4–6 in this language.**
- Prop 23.1 of route 40 (R5-free sharing pairs are orthogonal) means $\Sigma'$ only sees the non-orthogonality graph $\Gamma$.
- The depth lemma (Lemma 19.1) handles pivoted middle families. A pivot is in particular a private point relative to later terms, so it is a triangular refinement of Prop 4.2.
- The remaining shapes are the ones route 40 and route 23 both isolate:
  - pivot-free, fully covered, R5-free families of middle dimensions (route 40 Conj 25.1);
  - heavy near-duplicate pairs (route 23 Remark 29.3).

My contribution to the residual is only that the covering must be done by terms of dimension $\le h$, for an $h\le0.866\sqrt m$ **of our choosing**.

## Summary

**Not closed.** (W$_6$) in the band is not proved, and no counterexample was found.

**Proved.**
1. **Scale-free criterion (Thm 1.1, Cor 1.2).** Assume no R1/R5 move. If some $h\in[2\log_2(2r),0.866\sqrt m]$ has
$$\Lambda(h)=\sum_{d_k>h}\lVert P_{\le h}\hat s_k\rVert^2\le\tfrac14,$$
then $r\ge\min(N_m/450,\,N_m/(2e(h)))$. Hence $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ if this holds in every residual. Put all terms of dimension $\le h$ on the "close" side: (PZ) makes the rest automatically diagonally dominant. Route 23's scales and clusters, and route 39's Step 1, collapse into one leakage sum.
2. **Correction to route 47.** The support bound handles $d\ge h+2\log_2r+3$ in aggregate. The band has width $2\log_2r$, not $\log_2m$.
3. **Two-level Schur reduction (Prop 2.2, Thm 2.3).** Take a floor at $f\approx2\log_2(2r)$ and $h=H_m$. Then $\Lambda(h)\le\tfrac14$ follows from **(W$_8$): $\lambda_{\min}(\Sigma')\ge O(r^4)2^{-0.866\sqrt m}$**, where $\Sigma'$ is the Gram matrix of the middle terms (dimension $(f,h]$) projected off the floor span. This requirement is exponentially weaker than (W$_6$)'s $1/r$.
4. **Harmless (§2.4).** All ill-conditioning inside the floor (plane chains at $2^{-0.528m}$ included). All middle terms $\ge2\log_2r+O(1)$ above the floor. Near-dependencies among middle terms alone.

5. **Private points (Prop 4.2, Cor 4.3).** $\lambda_{\min}(\Sigma')\ge\min(\min_{H_1}\pi_t,\tfrac12-c_2)$, with privacy measured **only against terms of dimension $\le h$**. So a middle term of dimension $\le h-O(\log r)$ with a single point not covered by other terms of dimension $\le h$ is harmless. A counterexample needs fully covered middle flats, covered by terms of dimension $\le h$ with cover mass $>\tfrac14$, through heavy near-duplicate partners. That is the same residual shape as route 23 Part VIII and route 40 Conj 25.1.

**Open: Conjecture 52.1 (no fine leakage).** The distance from a $d$-dimensional state to the span of $\le m$ lower-dimensional states satisfying the sharing conditions is $\ge2^{-cd}m^{-C}$ with $c<1$. Its multi-term form implies (W$_8$), hence slope $\tfrac23$.
- Every tested configuration satisfies it with room to spare.
- The missing step is to show that outputs of near-null floor combinations cannot assemble a $2^{d}$-point stabilizer pattern from isotropic pieces.

---

# Part 2: attacking Conjecture 52.1

**Note for route 56 (`56-referee-pairblock.md` did not exist when I checked, so I record it here).** My band-width correction (§1.3) does **not** affect route 21 Thm 14.1. That theorem already sums over all pairs: step 4 bounds $\mu_H\le r^2\,2^{T_0}2^{-T_0-g}$ with $g=\lceil2\log_2r\rceil+6$, i.e. the aggregate $r^2$ factor is present. My correction concerned only route 47 §4.4, which used $\log_2m$.

## 5. Reformulations, and what any proof must use

**5.0 Correction to the statement (Proved).** As stated, Conj 52.1 does not require $\mathcal F\cup\{t\}$ to be linearly independent. In the application it always is, because terms of an optimal decomposition are independent. It must be read that way: exact dependencies satisfying the sharing conditions are not excluded a priori (route 23 §18.1 has one), and for them $\mathrm{dist}=0$. **Conj 52.1 below means: $\mathcal F\cup\{t\}$ independent.**

**5.1 Localisation to $A_t$ and untwisting (Proved).**
- Since $\hat t$ is supported on $A:=A_t$, $\mathrm{dist}(\hat t,\mathrm{span}\,\mathcal F)\ge\mathrm{dist}(\hat t,\mathrm{span}\,\Pi_A\mathcal F)$.
- Each $\Pi_A s$ is a (scaled) stabilizer state on the flat $A\cap A_s$.
- Multiply everything by $\bar\phi$, where $\phi$ is $t$'s phase (a diagonal Clifford, an isometry). Then $\hat t$ becomes $u=2^{-d/2}\mathbf 1_A$, and each piece becomes $\tau_s=\rho_s\mathbf 1_{B_s}$ with $B_s=A\cap A_s$ of dimension $b_s\le f$.
- The sharing conditions with $t$ say that $\rho_s$ has a nondegenerate $\mathbb Z_4$-Hessian on $\vec B_s$ (non-orthogonal pair) or corank exactly 1 with twisted radical (orthogonal pair).
- So Conj 52.1 asks: the constant function on $\mathbb F_2^d$ is far from the span of such pieces.

**5.2 Fourier picture, and why flatness alone is not enough (Proved).** Fourier transform on $A\cong\mathbb F_2^d$:
- $\hat u=2^{d/2}\delta_0$, a spike.
- A nondegenerate piece has $\lvert\hat\tau_s(\xi)\rvert=2^{b_s/2}$ for **every** $\xi$: Gauss sums with linear twists are flat.
- A twisted piece has $\lvert\hat\tau_s\rvert=2^{(b_s+1)/2}$ on the half-space $\{\xi\cdot r_s=1\}$ and $0$ elsewhere.

So the question is a spike versus few flat vectors. Flatness alone does not suffice: two flat vectors that differ only at $\xi=0$ span the spike. Any proof must use the joint constraint "supported on a small flat **and** phase nondegenerate there", not the Fourier moduli alone.

**5.3 The equivalent "spread output" form (Proved).** Put $\epsilon_s=\langle\mathbf 1_A,\hat\tau_s\rangle\in\{\pm1,\pm i,0\}$ (the Gauss-sum units). Then
$$\lVert P_{\rm span}u\rVert^2=2^{-d}\,\epsilon^*G_{\mathcal F}^{-1}\epsilon .$$
So capture ($\lVert Pu\rVert^2\ge1-\delta$) needs $\epsilon^*G^{-1}\epsilon\ge(1-\delta)2^d$. Equivalently, there is a combination $g=\sum y_s\hat\tau_s$ with $\lvert\sum_Ag\rvert^2\ge(1-\delta)2^d\lVert g\rVert^2$: a near-null combination whose **output is nearly constant on all $2^d$ points**.

Known near-null outputs, for comparison:
- Fibonacci: a single point;
- flat plus points: a single point;
- dyadic: a flat, but that one is killed by R5.

**5.4 Tools that already give bounds (Proved; collected).**
- (a) *Private point:* if some point of $A$ lies in no $B_s$, then $\mathrm{dist}^2\ge2^{-d}$. In the (W$_8$) application this is enough for every middle term of dimension $\le h-f-2\log_2r-4$ (Cor 4.3).
- (b) *Cauchy–Binet (route 23 Lemma 26.1):* for independent $\mathcal F\cup\{t\}$,
$$\mathrm{dist}^2=\frac{\det G_{\mathcal F\cup t}}{\det G_{\mathcal F}}=\frac{\kappa(\mathcal F\cup t)}{\kappa(\mathcal F)}\,2^{-d}\ \ge\ 2^{-d-\sum_{\mathcal F'}d_s}.$$
  Here $\mathcal F'$ may be restricted to the $\Gamma$-component of $t$. So capture to precision $2^{-0.87\sqrt m}$ needs a component of total dimension $\ge0.87\sqrt m-d$.
- (c) *Support bound:* $\lVert Pu\rVert^2\le\lvert\bigcup B_s\rvert\,2^{-d}$.

## 6. A small-scale test: the sharing conditions block the natural exact capture

To see whether the sharing conditions bite, I tried to capture the constant on $\mathbb F_2^3$ with pieces of dimension $\le2$. The natural ansatz writes each half as a nondegenerate plane plus a correction:
$$\mathbf 1_{\mathbb F_2^3}=\sum_{j=0,1}\big(\rho_j\mathbf 1_{P_j}+(1-\rho_j)\mathbf 1_{P_j}\big),\qquad P_j=\{x_3=j\},$$
with $(1-\rho_j)\mathbf 1_{P_j}$ a single line $\ell_j$.

**Proposition 6.1 (Proved).** No choice of $\rho_0,\rho_1$ makes the five states $\{\hat u,\hat\rho_0\mathbf 1_{P_0},\hat\rho_1\mathbf 1_{P_1},\hat\ell_0,\hat\ell_1\}$ pairwise satisfy the post-R5 conditions.

*Proof.* Let $M_j$ be the $2\times2$ symmetric $\mathbb F_2$-matrix of $\rho_j$ (diagonal = the $\mathbb Z_4$ linear part mod 2).
- $1-\rho_j$ is a single line iff $\rho_j=1$ at exactly one nonzero point $w_j$. The line is then $P_j\setminus\{0,w_j\}$, with direction $w_j$, so $(M_j)_{w_jw_j}=0$. Its step ratio is $(1\mp i)/(1\pm i)=\mp i$, so $\ell_j$ has Hessian $1$ along $w_j$.
- $\ell_0$ and the $P_1$-plane have disjoint supports, and $w_0\in\vec P_1$. They share a stabilizer with $X$-part $w_0$ up to sign iff $(M_1)_{w_0w_0}=1$. For disjoint supports the relative sign can be flipped by $Z^{e_3}$, so any sharing gives equal signs and R5 fires. Hence R5-freeness forces $(M_1)_{w_0w_0}=0$, and symmetrically $(M_0)_{w_1w_1}=0$.
- The two planes are disjoint with the same direction space, so R5-freeness forces $M_0+M_1$ nondegenerate.
- If $w_0=w_1=w$, then $(M_0+M_1)_{ww}=0$. Each $M_j$ has the form $\begin{pmatrix}0&1\\1&*\end{pmatrix}$ in the basis $(w,\cdot)$, so $M_0+M_1=\begin{pmatrix}0&0\\0&*\end{pmatrix}$, which is singular.
- If $w_0\ne w_1$, use the basis $(w_0,w_1)$. Both diagonals vanish for both $M_j$, so $M_0=M_1=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $M_0+M_1=0$. $\square$

(A first version of this computation, with the diagonals $(M_1)_{w_0w_0}=1$, appeared to satisfy everything. The explicit sign check showed that $\ell_0$ and the $P_1$-plane then share $X^{w_0}Z^{\cdot}$ with equal signs once $Z^{e_3}$ is included. **Moral: for disjoint supports, sharing up to sign is always R5.** Route 40 Prop 20.1 and route 23 Lemma 16.2 both say this. It is the mechanism that blocks corrections.)

**Reading.** Constant phase (relative to $t$) along even one direction is forbidden to every piece. Every "correction" of a nondegenerate piece is constant-phase along its own direction, and it is killed by R5 against parallel pieces elsewhere in $A$. This is the concrete form of "isotropic pieces cannot be glued": a piece may agree with $u$ only on a totally isotropic subset, and the leftovers need further pieces with *new* nondegenerate Hessians. The disjoint-parallel-sharing rule then forbids repeating Hessian data across parallel cosets.

**6.2 What this suggests (Conjecture/Sketch).** Say a cover of $A$ uses $N_b$ pieces of dimension $b$ lying on parallel cosets of one $b$-space $L$. R5-freeness forces their Hessians on $L$ to have **pairwise nondegenerate differences**: a rank-metric code, and route 40's Kerdock bound caps its size at $2^{b-1}$. Together with the support bound, that forces capturing covers to use many *non-parallel* directions. Non-parallel pieces meet in lower-dimensional flats, where their relative phases must again be nondegenerate or twisted. I expect an induction on $b$ along these lines to give Conj 52.1 with $c=1$, i.e. $\mathrm{dist}^2\ge2^{-d}/\mathrm{poly}(m)$. I have not carried it out.

## Summary 2

**Proved.**
1. **Statement fix.** Conj 52.1 must assume $\mathcal F\cup\{t\}$ independent, which the application guarantees. Without that, exact dependencies can make $\mathrm{dist}=0$.
2. **Reformulations.**
   - Localise to $A_t$ and untwist by $t$'s phase: capture means approximating the **constant** on $\mathbb F_2^d$ by pieces with nondegenerate (or twisted corank-1) relative phases on flats of dimension $\le f$.
   - In Fourier terms: a **spike** versus pieces with flat Fourier modulus. Flatness alone is insufficient (two flat vectors can span a spike), so a proof must use support and phase jointly.
   - Equivalently: capture needs a near-null combination whose **output is nearly constant on all $2^d$ points** ($\epsilon^*G^{-1}\epsilon\ge(1-\delta)2^d$). Every known near-null output (Fibonacci, flat+points) is a single point.
3. **Available bounds.**
   - Private point gives $\mathrm{dist}^2\ge2^{-d}$, which already suffices for middle terms of dimension $\le h-O(\log r)$.
   - Cauchy–Binet gives $\mathrm{dist}^2\ge2^{-d-\sum d}$ over $t$'s $\Gamma$-component, so capture to precision $2^{-0.87\sqrt m}$ needs a component of total dimension $\gtrsim0.87\sqrt m$.
4. **Small-scale test (Prop 6.1).** The natural exact capture of the constant on $\mathbb F_2^3$ (two nondegenerate planes plus two correction lines) is **impossible** under the post-R5 conditions. The reason is the rule "disjoint supports sharing a stabilizer up to sign $\Rightarrow$ R5": correction pieces carry constant-phase directions and collide with parallel pieces. A first sign-careless check had missed this.
5. **Route 56.** No effect on route 21 Thm 14.1, which already has the $r^2$ aggregate factor.

**Not proved (see Part 3).** Conjecture 52.1 (independent form). The suggested route (6.2) is an induction on piece dimension. R5 forces parallel pieces to form a rank-metric (Kerdock-bounded) code of Hessians. Non-parallel pieces meet in flats carrying nondegenerate relative phases. The target is $\mathrm{dist}^2\ge2^{-d}/\mathrm{poly}(m)$ ($c=1$), which by Prop 3.4 would close (W$_8$) and give $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

---

# Part 3: the induction on piece dimension, and why it cannot be purely pairwise

(Checked: `23-hybrid.md` ends at Part X (§33–35, Conj 35.1 cluster decoupling); there is no Part XI yet. `42-scnc-algebraic.md` ends at its Part 3 (§11–13, the "$2\log$ wall"); there is no Part 4 yet.)

## 7. The rank-metric input, made uniform

**Proposition 7.1 (relative rank equals common dimension, up to 1; Proved).** In an R5-free family satisfying route 23 Lemma 16.2, let $\beta_j$ be the Hessians and $M=L_j\cap L_{j'}$ for any two terms $j\ne j'$. Then
$$\mathrm{rank}\big((\beta_j+\beta_{j'})\vert_M\big)\ \ge\ \dim M-1,$$
with equality possible only for intersecting orthogonal pairs (twisted corank 1).

*Proof.* There are three cases.
- Intersecting non-orthogonal pairs are pure-$Z$, so the relative Hessian is nondegenerate on $M$ (route 23 Remark 10.3).
- Intersecting orthogonal pairs have corank exactly 1 (Lemma 16.2 and §16 there).
- Disjoint pairs have a nondegenerate relative Hessian on $M$ by R5 (route 42 Lemma 6.1; my Prop 6.1 is the $2\times2$ instance). $\square$

**Consequences.**
- *Parallel pieces* (the same direction space $L$, any cosets) form a rank-metric code of symmetric forms on $L$ with minimum rank distance $\ge\dim L-1$. There are at most $4^{\dim L}$ of them (route 42 Cor 6.2), and at most $2^{\dim L}$ when no pair is intersecting-orthogonal. This is the "Kerdock-bounded Hessian code" of the coordinator's formulation.
- *For route 23's Conj 35.1 (cluster decoupling).* In position space, "low relative rank" between two pieces is **the same as** "small common direction space" ($\mathrm{rank}\ge\dim M-1$). So a rank-metric cluster is a family of pieces that pairwise share few directions. Note that route 23's clusters are defined via the Fourier-side forms $Q_i-Q_j$ on the band flat, which I have not related exactly to $M$.

## 8. The Kerdock–Fourier dual: exact capture of a constant (Proved)

The induction needs a quantitative base: how many pieces of dimension $m$ can exactly represent a constant on an $m$-flat? The answer is about $2^{m/2}$, and this is attained.

**Proposition 8.1.** Let $H\cong K^2$, $K=\mathbb F_{2^k}$ (so $\dim H=2k$), let $f$ be an anisotropic $K$-quadratic form, and put $q_a=\mathrm{Tr}(af)$. Write $q_a^\ast(\xi):=q_a(B_a^{-1}\xi)$ for the dual quadratic, where $B_a$ is the (nondegenerate) polar form of $q_a$. Then
$$\mathbf 1_H\ =\ 2^k\,\delta_0\ -\ \sum_{a\in K^\times}(-1)^{q_a^\ast}.$$
The $2^k$ states on the right (one point and $2^k-1$ full-support real phases on $H$) satisfy:
- each phase is nondegenerate relative to the constant;
- every pair of phases is non-orthogonal and pure-$Z$;
- the point is pure-$Z$ with everything.

So the family is post-R5, and it represents the constant **exactly**.

*Proof.*
- Route 23 Prop 34.1: $\delta_0=2^{-k}\sum_{a\in K}(-1)^{q_a}$.
- Apply the unitary Fourier transform $\mathcal F$ on $H$. First, $\mathcal F\delta_0=2^{-k}\mathbf 1_H$ and $\mathcal F1=2^k\delta_0$.
- For $a\ne0$: $\sum_x(-1)^{q_a(x)+\xi\cdot x}=(-1)^{q_a(c)}\sum_x(-1)^{q_a(x+c)}$ with $B_a(c,\cdot)=\xi\cdot$. This equals $\epsilon_a2^k(-1)^{q_a^\ast(\xi)}$, with $\epsilon_a=(-1)^{\mathrm{Arf}(q_a)}=-1$, since $q_a$ is anisotropic over $K$ and hence elliptic over $\mathbb F_2$.
- Evaluating at $\xi=0$ checks the constant: $1=2^k-(2^k-1)$ ✓.
- Relative forms: the polar form of $q_a^\ast$ is $B_a^{-1}$, and $B_a=B_1\circ(a\cdot)$ because $f$ is $K$-bilinear. So $B_a^{-1}+B_{a'}^{-1}=((a^{-1}+a'^{-1})\cdot)\circ B_1^{-1}$, which is invertible for $a\ne a'$. Pairwise overlaps are $2^{-k}\ne0$. $\square$

**Reading.**
- Inside one $m$-flat, $\approx2^{m/2}$ pieces with pairwise nondegenerate differences represent the constant exactly. That is the Kerdock bound, attained.
- In the band, pieces have dimension $m\le\ell$ and the target has dimension $d\le\ell+2\log_2r+3$. Covering $A_t$ by cosets of $m$-flats and using Prop 8.1 per coset would cost $\approx2^{d-m}\cdot2^{m/2}\ge2^{d/2}$ pieces.
- The cross-coset pairs must also be rank-metric separated (Prop 7.1). Additive Kerdock sets make this plausible, but I have not verified it.
- So **exact** capture is at the threshold $r\approx2^{d/2}$, i.e. at $d\approx2\log_2r$. That is the lower edge of the window, in agreement with route 23 Prop 34.1.

## 9. Why the proposed induction reduces to pairwise data, and where it stops

**9.1 The induction (Sketch of its logic).** Group the pieces inside $A_t$ by direction space. The data an induction on piece dimension can use per step are:
- (i) parallel groups are rank-metric codes (Prop 7.1), so each group is Gershgorin-conditioned on its common coset structure (route 42 Cor 4.3);
- (ii) non-parallel pieces meet in lower-dimensional flats, where their relative Hessians have rank $\ge$ (common dimension) $-1$.

Both are **pairwise** statements.

**9.2 The wall (Proved, by route 42 Prop 13.1).** Route 42 shows that no pairwise-overlap certificate (Gershgorin, Frobenius, Schur test), at any coset or flag localisation, can certify non-capture in the band when pieces have dimension $\le2\log_2s+O(1)$. That is exactly the regime of route 23's split $\ell=2\log_2r$. **So the induction on piece dimension, as I proposed it in 6.2, cannot close Conj 52.1 at the small split.** Prop 8.1 shows why: the extremal objects (Kerdock duals) are pairwise as good as possible and still capture once their number reaches $2^{m/2}$. With $m\approx2\log_2r$ that number is $\approx r$, so pairwise data cannot separate "$\le r$ pieces" from "$2^{m/2}$ pieces".

**9.3 The escape route this suggests: split high (Proved as a reduction).** In my scale-free Theorem 1.1 the split $h$ is free in $[2\log_2(2r),H_m]$, and Prop 2.2 allows a floor $f$ far below $h$. Take $h\ge\tfrac12H_m$. Then, for a band term $t$ (dimension $d\in(h,h+2\log_2r+3]$) and the pieces inside $F=A_t$:
- *Small pieces* (restricted dimension $\mu_j\le\sigma:=2\log_2(4r)+\rho$) carry mass $\le r2^{\sigma-d}$ of $\hat t$ by support. That is exponentially small, since $d\ge h\gg\log r$.
- *Large pieces* ($\mu_j>\sigma$) have pairwise restricted overlaps $\le2^{(\rho_{jj'}-\max\mu)/2}$. Here $\rho_{jj'}$ is the radical of the relative Hessian of $t_j,t_{j'}$ **restricted to $F$'s directions** (Lemma 4.2 of route 42: $\rho_{jj'}\le\dim(L_j\cap L_{j'})-\dim(L_j\cap L_{j'}\cap L_F)$, plus 1).
- So if every pair of large pieces has **restricted radical $\le\rho$**, the large pieces are Gershgorin-conditioned ($\lambda\ge\tfrac34$), and the Bessel/Schur computation of Prop 2.2 applies *inside $F$*.

**Proposition 9.1 (Proved).** Fix $h\ge2\log_2(4r)+\rho+2\log_2r+6$. Suppose that for every band term $t$ ($d_t\in(h,h+2\log_2r+3]$), every pair of terms $j,j'$ of dimension $\le h$ whose restrictions to $A_t$ have dimension $>\sigma$ satisfies
$$\mathrm{rad}\Big((\beta_j+\beta_{j'})\big\vert_{L_j\cap L_{j'}\cap L_t}\Big)\ \le\ \rho\qquad\text{(RR}_\rho\text{)} .$$
Suppose also that the large restricted pieces are not captured by the small ones: $\lambda_{\min}(\Sigma''_t)\ge\tfrac14$, where $\Sigma''_t$ is the Gram matrix of the large pieces projected off the span of the small pieces inside $A_t$. Then
$$\lVert P_{\le h}\hat s_t\rVert^2\ \le\ r\,2^{\sigma-d_t}+20\,r\,2^{\sigma-d_t}\ \le\ \frac1{8r},$$
so $\Lambda(h)\le\tfrac14$ and (Cor 1.2) $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

*Proof.*
- Route 42 Lemma 8.1 reduces $\lVert P_{\le h}\hat s_t\rVert$ to the restricted pieces.
- Then run Prop 2.2's computation inside $A_t$, with small pieces as the floor ($\sigma$ in place of $f$) and large pieces as the middle. Use $\langle\hat\pi_j,\hat s_t\rangle=2^{-d_t/2}$ or $0$ (Gauss sum of the nondegenerate or twisted relative phase of $(t,t_j)$ on $A_j\cap A_t$, which needs no restriction since $A_t$ is $t$'s own support).
- Gershgorin on the large pieces uses (RR$_\rho$) and $\mu>\sigma$.
- Sum over the $\le r$ band terms.
- The terms above the band are handled by the support bound (§1.3). $\square$

**What 9.1 isolates.** Two new, cleanly separated conditions:
- **(RR$_\rho$)**, a *pairwise* condition on restricted radicals. It is exactly route 23's "caveat after Prop 31.1". Route 42 Lemma 12.2 shows it holds for *random* restrictions with $\mathbb E\,2^{\rm rad}\le4$. For the specific restriction to $A_t$ it can fail: two low terms whose relative Hessian is nondegenerate on $L_j\cap L_{j'}$ but vanishes on $L_j\cap L_{j'}\cap L_t$.
- **$\lambda(\Sigma''_t)\ge\tfrac14$**, which is (W$_8$) again, one level down: large pieces ($\mu>\sigma$) versus small pieces ($\mu\le\sigma$) inside a $d_t$-flat. The requirement is now $\tfrac14$ rather than exponentially small, but the ambient flat has lost nothing, so **the recursion does not terminate by itself.**

**9.4 Honest verdict on the induction.**
- Splitting low ($h\approx2\log r$) meets route 42's pairwise wall. Kerdock duals (Prop 8.1) show that pairwise data are genuinely insufficient there.
- Splitting high escapes the wall for the top level. It trades the band problem for (RR$_\rho$) plus a copy of the same leakage problem one level down, with the small/large threshold at $\sigma\approx2\log_2r+\rho$.

So the induction does not close. It does localise the obstruction to a **pairwise restricted-radical condition** plus the **same capture problem at the bottom threshold $\sigma$**, which is route 23's Conj 32.2 in its original regime. Every road leads to 32.2.

## 10. Coordination

- **For route 23 Part XI (cluster decoupling, Conj 35.1).** Prop 7.1 is the uniform version of my Prop 6.1 mechanism: under R5, every pair of terms has relative rank $\ge\dim(L_j\cap L_{j'})-1$ on its common directions, whether the supports meet or not. So low-rank "clusters" are exactly families of pieces with small pairwise common direction spaces. If Conj 35.1 is phrased in position space (common direction spaces instead of Fourier-side rank), Prop 7.1 is the input it needs: clusters with large internal common directions are impossible under R5.
- **For route 42 Part 4 (hand adversary for 32.2).** Prop 8.1 gives an exact, post-R5, pairwise-extremal family for the constant (the Fourier dual of route 23's Kerdock family). A hand adversary for 32.2 in the band should start from Prop 8.1 on cosets of a hyperplane-type partition of $A_t$, with cross-coset rank-metric separation (additive Kerdock sets). Its size $\approx2^{d/2}$ is the quantity to beat. Any construction that captures with $\ll2^{d/2}$ pieces must use ill-conditioning *across* cosets (chains of Kerdock blocks), not within them.

## Summary 3

**Proved.**
1. **Uniform rank-metric input (Prop 7.1).** Under R5 and Lemma 16.2, every pair of terms has relative Hessian of rank $\ge\dim(L_j\cap L_{j'})-1$ on its common directions (nondegenerate unless intersecting-orthogonal), whether the supports meet or not. Parallel pieces form a rank-metric code: $\le4^{\dim L}$, or $\le2^{\dim L}$ without intersecting-orthogonal pairs.
2. **Kerdock–Fourier dual (Prop 8.1).** $\mathbf 1_H=2^k\delta_0-\sum_{a\ne0}(-1)^{q_a^\ast}$ on $H\cong\mathbb F_{2^k}^2$: an exact, post-R5, pairwise-nondegenerate representation of the constant by $2^{\dim H/2}$ pieces. This is the sharp base case of any induction: capture of a constant by rank-metric-separated $m$-dimensional pieces needs, and can achieve, $\approx2^{m/2}$ pieces per coset.
3. **The induction reduces to pairwise data and hits route 42's wall at the small split (9.2).** Kerdock duals are pairwise extremal and capture at $2^{m/2}\approx r$ pieces when $m\approx2\log_2r$. So pairwise certificates cannot prove Conj 52.1 there.
4. **Splitting high (Prop 9.1).** For $h\ge\Theta(\log r)$ large, $\Lambda(h)\le\tfrac14$, and hence $\tfrac23n-O(\log n)$, follows from two conditions:
   - (RR$_\rho$): restricted relative radicals $\le\rho$ for pairs of low terms meeting a band flat in dimension $>\sigma$;
   - large pieces not captured by small ones inside each band flat, with $\lambda\ge\tfrac14$.

   The second is the original capture problem at the bottom threshold $\sigma\approx2\log_2r+\rho$, i.e. route 23's Conj 32.2. The induction relocates but does not remove it.

**Not proved.** Conjecture 52.1 / 32.2. **Every reduction so far (routes 23, 42, 52) ends at the same finite statement:** no capture of a constant on a $d$-flat, $d\in[2\log_2r,\,4\log_2r+O(1)]$, by $\le r$ post-R5 pieces of dimension $<d$. Pairwise data provably cannot decide it (route 42 wall, Prop 8.1). The missing ingredient is a *global* Fourier-uncertainty or cancellation argument that uses the spread of the capturing vector together with the flat spectrum of the pieces (route 23 §33, Lemma 33.2 is the only such tool so far, giving $\ge d/3$ generators).

**Coordination.**
- For route 23 Part XI: Prop 7.1 is the position-space decoupling input (low relative rank means few common directions).
- For route 42 Part 4: Prop 8.1 is the pairwise-extremal building block. A capture adversary with $\ll2^{d/2}$ pieces must chain Kerdock blocks across cosets.
