# Route 39 (round 21): referee of the conditional slope-$\tfrac23$ chain

Pure reasoning; every step re-derived by hand. Verdicts: **Correct** / **Gap-fixable** (with the fix) / **Wrong** (with a counterexample).

Scope:
- `23-hybrid.md` Part II: Lemma 9.1, Lemma 9.2, Cor 9.3, Prop 10.1, Example 10.2, Remark 10.3, Lemmas 11.1–11.2, Example 11.3.
- `23-hybrid.md` Part III: Prop 12.1, Thm 13.1, Lemma 13.2, Cor 13.3, Thm 13.4, Lemma 13.5, Example 13.6, §14.
- `21-slope.md` Part II: §7.1–7.2, Thm 7.3, Props 8.1 and 8.2.

Notation: $T_{m,\gamma}=D^m_2+\gamma\delta_0$, $N_m=\binom m2$, and $\theta$-close means $\lvert\langle\hat s_k|\hat s_l\rangle\rvert\ge\theta$.

## 1. The moves and the $\delta_0$-class (23 Lemma 9.1; 21 §7.1)

**Lemma 9.1: Correct.**
- (R1): restricting $x_i=0$ keeps $0$, so $T_{m,\gamma}\mapsto T_{m-1,\gamma}$.
- (R2): at $x_{\{j,k,l\}}=0$ the point $x+a$ has weight $\ge3$ and is $\ne0$, so both parts of $T(x+a)$ vanish, giving $\tfrac12T_{m-3,\gamma}$.
- (R2'): at $x_a=x_b=0$, $\lvert x+e_a+e_b\rvert=\lvert x\rvert+2$, so the shifted target contributes only $D(e_a+e_b)=1$ times a unit phase at $x=0$, and nothing from $\delta_0$. So $\gamma'=\gamma+u$ with $\lvert u\rvert=1$.
- Even terms may be assumed at every stage: $\tfrac12(1+Z^{\otimes m})$ fixes $T_{m,\gamma}$. The induction is over targets, and a fresh optimal even decomposition is chosen at each stage.

**21 §7.1 (cherry bookkeeping): Correct, but the global bound is loose.**
- For $t=2$ the three sums $a_k,a_l,a_k+a_l$ all have weight 2, so $\gamma'=\gamma+(\le3\text{ units})$.
- Per vertex, $\gamma$ grows by $\le1$ under a cherry and by $\le\tfrac12$ under (R2'). So along any run started at stage $m_0$ with $\gamma=0$:
$$\lvert\gamma\rvert\le m_0-m\qquad(\text{and }\le(m_0-m)/2\text{ without cherries, as in 23 §9}).$$
- 21's "$K\le3n$" is valid but loose; $K\le n$ suffices.

## 2. Pure-$Z$ structure (23 Lemma 9.2, Cor 9.3, Remark 10.3, Prop 10.1, Example 10.2)

**Lemma 9.2: Correct.**
- Common $X$-parts lie in $L_k\cap L_l\subseteq V_{\rm even}$.
- The pure-$Z$ elements common to both terms are $Z^w$ with $w\in(L_k+L_l)^\perp$. Their signs agree iff $w\cdot(v_k+v_l)=0$, which holds because the supports meet (a non-orthogonal pair), so $v_k+v_l\in L_k+L_l$.
- Hence $\dim\mathcal I=n-\dim(L_k+L_l)$ and the overlap is $2^{-\dim(L_k+L_l)/2}$.

**Cor 9.3: Correct.** Closeness gives $\dim(L_k+L_l)\le2\log_2(1/\theta)$.

**Remark 10.3: Correct.**
- A common element with $X$-part $u\in M=L_k\cap L_l$ exists iff $(\beta_k+\beta_l)u\in L_k^\perp+L_l^\perp=M^\perp$, i.e. iff $u$ is in the radical of $(\beta_k+\beta_l)\vert_M$.
- $\dim(L_k+L_l)=d_k+d_l-\dim M$.

**Prop 10.1: Correct.** Only (a)–(b) matter downstream. For (c), with a pivot set $J$ of $L_k+L_l$, the flat meets $\{x_J=0\}$ in a single point $y\ne0$; add one coordinate where $y_i=1$.

**Example 10.2: Correct.**
- $V_{\rm ev}(S)\cap V_{\rm ev}(S')=\{0\}$ when $\lvert S\cap S'\rvert\le1$.
- The overlap is $2^{-5}$.
- The joint flat contains $0$.

## 3. Gadget lemmas (23 §11)

**Lemma 11.1: Correct.** $1=\sum c_j\langle\hat v|t_j\rangle<\theta\lVert c\rVert_1\le\theta\sqrt k\lVert c\rVert$, and $1=c^*Gc\ge\lambda\lVert c\rVert^2$.

**Lemma 11.2: Correct.** On a common support with zero radical every non-orthogonal overlap is exactly $2^{-p/2}$. Then use Gershgorin, or $k>2^{p/2}/2$.

**Example 11.3: Sketch-level, and not used downstream.**
- The inequality $2^m+2^{d-m-1}\ge2^{(d+1)/2}$ (AM–GM) is right.
- The claim that the overlap with each far term is "exactly $2^{-d/2}$" is asserted, not derived. It is not load-bearing, since Part III supersedes it.

## 4. Part III (23 §§12–14)

**Prop 12.1 (path gadget): Correct.**
- Adjacent $e_i,e_{i+1}$ have overlap $-\tfrac12$ and $L_i\cap L_{i+1}=0$. Non-adjacent pairs have disjoint supports.
- The spectrum is $1-\cos\tfrac{\pi j}{N+1}$.
- The rigorous form of the overlap bound: $\sqrt{\lambda_{\min}}\sqrt{2/(N+1)}=2\sin\tfrac{\pi}{2(N+1)}/\sqrt{N+1}\le\pi(N+1)^{-3/2}$.
- $N=40$: $2\pi\cdot40\approx251.3<41^{3/2}\approx262.5$. ✓

So the corrected Conjecture 8.4 is indeed false.

**Thm 13.1 (projection form): Correct.**
- $P^\perp T=P^\perp f_F$, since $f_{\mathcal C}\in\mathrm{span}\,\mathcal C$.
- $\lVert Pf_F\rVert\le\sum_F\lvert c_k\rvert\lVert P\hat s_k\rVert\le\sqrt{\mu'}\lVert c_F\rVert$.
- $k\in F$ is far from *all* terms, so the off-diagonal row sums of $G_F$ are $<r\theta\le\tfrac12$.
- These give $\tfrac12\lVert c_F\rVert^2\le\tfrac14\lVert c_F\rVert^2+N_m+\lvert\gamma\rvert^2$.
- Off $U$ we have $f_F=T$, and $T=1$ on edges. The number of edges outside $U$ is $\ge N_m-\lvert\mathcal C\rvert e(D_\theta)$.
- Arithmetic: $N_m^2/4\le4(N_m+\lvert\gamma\rvert^2)\tfrac{225}{32}r$, i.e. $r\ge\tfrac2{225}N_m^2/(N_m+\lvert\gamma\rvert^2)$. ✓
- If $\mathcal C_\theta=\emptyset$ the statement still holds, with $\mu'=0$.

**Lemma 13.2: Correct.**
- (i) $\lVert P\hat s_k\rVert^2=g_k^*G_{\mathcal C}^{-1}g_k\le\lVert g_k\rVert^2/\lambda_\theta$.
- (ii) uses $\dim(L_j+L_k)\le d_j+d_k$, $P\le\Pi_U$ and $\lvert U\rvert\le\lvert\mathcal C\rvert2^{D_\theta}$.
- $\lvert F\rvert\lvert\mathcal C\rvert\le r^2/4$. ✓

**Cor 13.3: Correct.** At $\theta=1/(2r)$: $\tfrac1{16}2^{2D}\le\tfrac14\iff D\le1$, and $\tfrac1{16\lambda}\le\tfrac14\iff\lambda\ge\tfrac14$.

**Thm 13.4: Correct.**
- At $\theta_a=2^{-a}/(2r)$: $\mu'<\tfrac{4^{-a}}{16}\min(2^{2D_a},1/\lambda_a)$. So $\mu'>\tfrac14$ forces $D_a\ge a+2$ and $\lambda_a<4^{-a-1}$.
- $D_a\le2a+2\log_2(2r)$.
- $e(D)\le\tfrac38(m-1)\iff$ coverage $\ge\tfrac23m$, which gives $D\approx0.866\sqrt m$ and $4^{-a^\ast-1}=r^2\,2^{-D}$. ✓

**Lemma 13.5: Correct.**
- Per-term global phases are a diagonal unitary conjugation, so they do not change the determinant.
- The scaled Gram matrix is Hermitian positive definite with entries in $\mathbb Z[i]$, so its determinant lies in $\mathbb Z_{>0}$.
- $\lambda_{\max}\le s$.

**Example 13.6: Correct.** $\lVert v\rVert^2=2^{-e}$ and $\lVert c\rVert^2\approx2$, so $\lambda_{\min}\le2^{-e-1}$.

**§14 tiling Gram bound: Gap-fixable (the constant is slightly wrong).**
- The two sieve terms of one block are *orthogonal*: $\sum_{V_{\rm ev}(6)}(-1)^{e_2}=1-15+15-1=0$. They do not overlap by $\tfrac1{32}$.
- So $G_{\rm sieve}=\tfrac{31}{32}I+\tfrac1{32}J-\tfrac1{32}P_{\rm pair}$, and $\lambda_{\min}\ge\tfrac{30}{32}$.
- The Schur bound $\lVert B\rVert\le\tfrac14$ re-checks (overlap $2^{-3}$; 4 couplings per line, 1 per sieve term).
- Hence $\lambda_{\min}\ge\tfrac{30}{32}-\tfrac14=0.6875$, not "$>0.7$". The conclusion (not residual) is unaffected.

## 5. Route 21 Part II

**§7.2 (fidelity with $\gamma$): Wrong as stated; fixable.**
- The bound $r\ge\lambda\tfrac{32}{225}N^2/(N+K^2)$ is right: pair with $\mathbf 1_{\Lambda_2}$, which is orthogonal to $\delta_0$, and use $\lVert\psi_\gamma\rVert^2=N+\lvert\gamma\rvert^2$.
- The next step, "$K\le3m$, so $K^2\le18N$", is **false**. $K$ is bounded in terms of the *initial* size $n$ ($K\le n-m$, see §1), not the current $m$. At stage $m\ll n$ we can have $K\gg m$, and then $N^2/(N+K^2)\ll N$.
- *Counterexample to the inference.* Take $n$ large, $m=n^{1/2}$ and $\lvert\gamma\rvert=n/4$ (reachable after $n/2$ vertices of (R2') steps). Then $N^2/(N+K^2)\approx m^4/(2n^2)=\tfrac12\ll m$. So the branch gives nothing, let alone $N/19$.
- The same slip propagates:
  - Thm 7.3's branch (Q) "$f_K(m)=\Omega(m^2/\log^2m)$";
  - Prop 8.1's "$r\ge\tfrac{16}{225}\cdot\tfrac N{19}$";
  - Thm 7.3's conclusion "$\min(\rho,\tfrac23)n-O(1)$".
- *Fix.* Either accept $-O(n^{2/3})$ as route 23 does, or use the reset argument of §6, which gives $-O(\log n)$.

**Thm 7.3 (combined dichotomy): Correct as a case split; its constants need the fix above.**
- Exhaustive: a confined term, then a non-orthogonal pair with a common $X$-weight-$\ge3$ element, then a cherry, then no close pair (Gershgorin), then an empty window or Thm 7.4. What remains is by definition laminar $\cap$ (Res$^\ast$).
- Remark: it omits the Bell kill (R2'), so its residual still contains pairs with common weight-2 $X$-directions. Adding (R2') (23 §9) shrinks (Res$^\sharp$) to *laminar $\cap$ pure-$Z$*. That is the right residual for the SCNC.

**Prop 8.1 (Hessian families): Correct up to the §7.2 constant.**
- A close pair gives (R2) or $d\le D_0$, via 23 Cor 6.3.
- No close pair gives $\lambda_{\min}\ge\tfrac12$.
- A class $C$ gives $\mathrm{Even}(C)\subseteq U$, so $d\ge\lvert C\rvert-1$.
- Replace "$N/19$" by $N^2/(N+K^2)$.

**Prop 8.2 (pair-laminar): Correct.**
- All classes form one matching: two distinct pairs of different terms meeting at a vertex would be non-nested (a cherry), and the classes of one term are disjoint.
- (a) Per block type: $2\times2$ gives 4 edges from 2 classes, $2\times1$ gives 2 edges from 1 class, and $1\times1$ gives 1 edge from 2 singletons. So a term covers $\le2c_k+\tfrac m2$ edges.
- (b) $2\sum c_k\ge\binom m2-\tfrac m2(\tfrac12+\epsilon)m$.
- (c) $h\cdot\tfrac m2+r\tfrac m{16}\ge\sum c_k$ gives $h\ge(\tfrac3{16}-\tfrac58\epsilon)m-O(1)$, slightly better than stated.
- (d) Incidences $\ge h\,m/16$ over $\le m/2$ pairs give $\tfrac3{128}m$.

## 6. The key question: does the SCNC imply slope $\tfrac23$? (Proved: yes)

**Hypotheses.**
- **(SCNC)** There are constants $c_0,\kappa$ such that every linearly independent family of $s$ stabilizer states, in which every non-orthogonal pair is pure-$Z$ (no common stabilizer with nonzero $X$-part), has $\lambda_{\min}(G)\ge c_0s^{-\kappa}$.
- **(W), the weak multi-scale form.** There is an $m_0$ such that for $m\ge m_0$, every family as above with $s\le m$ members, on $m$ qubits, and all dimensions $\le D_m:=\lfloor0.86\sqrt m\rfloor$, has $\lambda_{\min}\ge4m^2\,2^{-D_m}$. (SCNC implies (W) for large $m$, since $c_0m^{-\kappa}\gg4m^22^{-0.86\sqrt m}$.)

**Theorem 6.1.** (W) implies $\chi(D^n_2)\ge\tfrac23n-O(\log n)$. In particular, the SCNC implies $\chi(D^n_2)\ge\tfrac23n-O(\log n)$, which is stronger than the claimed $-O(n^{2/3})$.

*Step 1 (one stage).* Let $r=\chi(T_{m,\gamma})\le m$, with $m\ge m_0$ and $\lvert\gamma\rvert^2\le N_m$. Take an optimal even decomposition. It is linearly independent (a dependent term could be dropped). Then one of the following holds.
- (R1) $r\ge1+\chi(T_{m-1,\gamma})$.
- (R2) $r\ge2+\chi(T_{m-3,\gamma})$.
- (R2') $r\ge2+\chi(T_{m-2,\gamma+u})$.
- Otherwise every non-orthogonal pair is pure-$Z$ (Lemma 9.2). Put $\theta=2^{-a}/(2r)$ with $a:=\lfloor D_m/2\rfloor-\lceil\log_2(2r)\rceil\ge0$ (for $m\ge m_0$).
  - Then $D_\theta\le2\log_2(1/\theta)=2a+2\log_2(2r)\le D_m$.
  - The cluster $\mathcal C_\theta$ satisfies the hypotheses of (W), with $s\le r\le m$.
  - From $2a\ge D_m-1-2\log_2(2r)-2$ we get $4^{-a-1}\le8r^2\,2^{-D_m}$. For $r<\tfrac23m$ this is $<4m^2\,2^{-D_m}$. So it suffices that (W) holds with $\lambda_{\min}\ge4m^22^{-D_m}$ (adjust the constant in (W) accordingly). Then $\lambda_\theta\ge4^{-a-1}$.
  - By Lemma 13.2, $\mu'<\tfrac{4^{-a}}{16}\cdot\tfrac1{\lambda_\theta}\le\tfrac14$.
  - Thm 13.1 then gives $r\ge\min\big(\tfrac2{225}N_m^2/(N_m+\lvert\gamma\rvert^2),\ N_m/(2e(D_m))\big)$.
  - With $\lvert\gamma\rvert^2\le N_m$ the first term is $\ge\tfrac1{225}N_m$.
  - With $e(D)=\binom{D+1}2\le\tfrac38(m-1)$ the second term is $\ge\tfrac23m$.

  For $m\ge m_1$ both exceed $\tfrac23m$, contradicting $r<\tfrac23m$. So if $r<\tfrac23m$, one of (R1), (R2), (R2') holds.

*Step 2 (runs with resets).* Put $g(m)=\chi(D^m_2)$. From stage $m_0'$ with $\gamma=0$, iterate Step 1. Stop at the first stage $m\le m_0'/(1+1/\sqrt2)$, or earlier if $r\ge\tfrac23m$ at some stage.
- Along the run, $\lvert\gamma\rvert\le(m_0'-m)/2\le m/\sqrt2$, so $\lvert\gamma\rvert^2\le m^2/2$. (With cherries, use $m_0'-m\le m/\sqrt2$ directly and stop at $m\le m_0'/(1+1/\sqrt2)$.) Hence $\lvert\gamma\rvert^2\le N_m(1+O(1/m))$ throughout; at the boundary the constant $\tfrac1{225}$ becomes $\tfrac1{230}$.
- Each move gains $\ge\tfrac23$ per vertex.
- At the stopping stage $m_1$, either a quadratic or coverage branch fired, or we pass to a fresh run. The fresh run uses $\chi(T_{m_1,\gamma})\ge\chi(T_{m_1,0})-1=g(m_1)-1$, since $\gamma\delta_0$ is one term.

So $g(m_0')\ge\tfrac23(m_0'-m_1)-O(1)+g(m_1)-1$ with $m_1\le0.586\,m_0'$. There are $O(\log n)$ runs, so $g(n)\ge\tfrac23n-O(\log n)$. $\square$

**Answers to the key question.**
- Yes: the SCNC, or the weaker (W), implies slope $\tfrac23$. The stated error term $-O(n^{2/3})$ is valid, and can be improved to $-O(\log n)$ by the reset in Step 2.
- Every constant in the chain re-checks: $\tfrac{16}{225}$, $\tfrac2{225}$, $\tfrac14$, $\tfrac1{16}$, $a+2$, $4^{-a-1}$, $\tfrac38(m-1)$ and $0.866\sqrt m$.
- The chain uses **only** 23's moves (R1), (R2), (R2') plus Part III. Route 21's cherry and laminarity are not needed for this implication. They would only matter if one wanted a hypothesis restricted to laminar families.
- The $\delta_0$-class bookkeeping is right, with one error: route 21 §7.2's $K\le3m$.
- (W) is exactly what is used. It could be weakened further to clusters that also carry $\mu'>\tfrac14$, but not below the scale-$a^\ast$ condition $\lambda_{\min}\ge r^22^{-D}$.

## Verdict

| item | verdict |
|---|---|
| 23 Lemma 9.1 (moves in the $\delta_0$-class) | Correct |
| 23 Lemma 9.2, Cor 9.3, Remark 10.3 | Correct |
| 23 Prop 10.1, Example 10.2 | Correct |
| 23 Lemmas 11.1, 11.2 | Correct |
| 23 Example 11.3 | Sketch-level (one overlap asserted); not load-bearing |
| 23 Prop 12.1 (path gadget) | Correct |
| 23 Thm 13.1, Lemma 13.2, Cor 13.3, Thm 13.4, Lemma 13.5, Ex 13.6 | Correct |
| 23 §14 tiling $\lambda_{\min}>0.7$ | Gap-fixable: same-block sieve terms are orthogonal; correct bound $\ge0.6875$ |
| 23 §9 "$\lvert\gamma\rvert\le(n-m)/2$" | Correct without cherries; $\le n-m$ when cherries are stacked |
| 21 §7.1 | Correct (loose: $K\le n$ suffices) |
| 21 §7.2 "$K\le3m\Rightarrow N/19$" | **Wrong** ($K$ scales with $n$, not $m$; at $m=\sqrt n$, $\lvert\gamma\rvert=n/4$ the bound is $O(1)$). Fix: reset (§6) or accept $O(n^{2/3})$ |
| 21 Thm 7.3 | Correct case split; branch (Q) and the "$-O(1)$" need the fix |
| 21 Props 8.1, 8.2 | Correct (8.1 up to the same constant) |
| **SCNC $\Rightarrow\chi(D^n_2)\ge\tfrac23n-O(n^{2/3})$** | **Correct**, and in fact $\tfrac23n-O(\log n)$ (Thm 6.1). The weak form (W) suffices |
