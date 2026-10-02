# Route 59: referee of route 42 (`42-scnc-algebraic.md` §1–10)

Pure reasoning; Read/Write/Edit only. Verdicts: **Correct** / **Gap-fixable** (with fix) / **Wrong** (with counterexample). Notation as in `42`.

## Prop 1.1: Correct (with one gap-fixable wording in (a))

**(a).**
- If two non-orthogonal states are pure-$Z$, their common (unsigned) group is $\{Z^w:w\in(L_k+L_l)^\perp\}$, so $\lvert G_{kl}\rvert^2=2^{\dim I-n}=2^{-\dim(L_k+L_l)}$. The signs agree iff $y_k+y_l\in L_k+L_l$, i.e. iff the supports meet.
- The identity $\lvert G_{kl}\rvert^2=\lvert A_k\cap A_l\rvert/(\lvert A_k\rvert\lvert A_l\rvert)$ for non-orthogonal pairs is correct.
- **Gap (wording).** Under (H) alone the direction "supports meet $\Rightarrow G_{kl}\ne0$" fails. (H) restricts only *non-orthogonal* pairs, and an intersecting pair can be orthogonal through a common $X$-type stabilizer of opposite signs; the sieve pair $\tfrac12\mathbf 1_V,\tfrac12(-1)^{e_2}\mathbf 1_V$ is an example. The "iff" needs **(H$^+$)**.
- Every later use (Lemmas 2.3 and 5.1) needs only the upper bound $\lvert G_{kl}\rvert\le2^{-(d_k+d_l-m_{kl})/2}\,[A_k\cap A_l\ne\emptyset]$, which holds under (H). Fix: state "iff" under (H$^+$).

**(b)** (under (H$^+$)).
- $\Delta(\rho_k)=\mathrm{diag}(\mu_k)$, because $Z$-Paulis are diagonal and $X$-Paulis have zero diagonal.
- $\mathrm{tr}(\rho_k\rho_l)=2^{-n}\sum_{\text{common }P}\sigma_k\sigma_l$, and the cross terms $\mathrm{tr}(\Delta\rho_k\,O_l)$ vanish.
- $\mathrm{tr}(O_kO_l)=0$ since no common element has an $X$-part.
- $\lVert O_k\rVert^2=1-2^{-d_k}$.
- So $G\circ\bar G=\mathrm{diag}(1-2^{-d_k})+\mathrm{Gram}(\mu)$. Correct. The Schur-product remark is also correct: $\lambda_{\min}(A\circ B)\ge\lambda_{\min}(A)\min_iB_{ii}$.

## §2: Correct

- **Lemma 2.1.** Since $\mathrm{tr}\,G=s$, $\prod_{i\ge2}\lambda_i\le(s/(s-1))^{s-1}<e$, so $\lambda_{\min}\ge\det G/e$. Also $\det G=2^{-\sum d}\det K$ with $K$ Hermitian positive definite over $\mathbb Z[i]$. So $\det K$ is a positive rational integer, hence $\ge1$. Correct.
- **Lemma 2.2 (localisation).** Off-block entries are $<\epsilon$, so $\lVert W\rVert<s\epsilon$ (maximal row sum), and Weyl applies. Blocks: singletons have $\lambda=1$, others have $\ge2^{-\sum d}/e$ by Lemma 2.1 (sub-families are independent). The dimension claim: a neighbour $l$ with $\lvert G_{kl}\rvert\ge\epsilon$ is pure-$Z$ by (H), so $\epsilon\le2^{-\dim(L_k+L_l)/2}\le2^{-d_k/2}$. Correct. (The numerical remark about (W) was not checked; it is commentary.)
- **Lemma 2.3 (weighted Schur test).** For a Hermitian $W$ with $\lvert W_{kl}\rvert=\lvert W_{lk}\rvert$, one weight vector serves rows and columns, so $\lVert W\rVert\le\max_k\sum_l\lvert W_{kl}\rvert h_l/h_k$. With $h_k=2^{d_k/2}$ the term is $2^{m_{kl}/2-d_k}$ for non-orthogonal pairs and $0$ otherwise. Correct. The "Reading" claim follows from $\lvert A_k\cap A_l\rvert\le2^{d_k}$: the row sum is $\le s2^{-d_k/2}\le\tfrac14$.

## Thm 3.1 (SCNC in dimension $\le1$, $\lambda_{\min}\ge1/(4(s+1)^2)$): Correct (one clarification)

- $G=B^*B$, and the nonzero spectrum of $BB^*=\mathcal L$ equals that of $G$. The quadratic form is right, and $\mathcal L$ is block-diagonal over the components. $n_K\le e_K+1\le s+1$.
- **(a) Grounded component.** Moduli drop by at most $\delta$ per edge, since $\delta_{pq}\ge\lvert\lvert y_p\rvert-\lvert y_q\rvert\rvert$. Cauchy–Schwarz over $\le n_K$ terms gives $1/n_K\le n_K(\sum\delta^2+\lvert y_u\rvert^2)\le2n_K\,y^*\mathcal Ly$. So the bound is $\ge1/(2n_K^2)$. Correct.
- **(b) Unbalanced component.** Transport: $y_q=-\zeta y_p+\zeta e$ with $\lvert e\rvert=\delta_{pq}$. Around the cycle, $\lvert(1-g)y_w\rvert\le\sum\delta$, and $\lvert1-g\rvert\ge\sqrt2$ for $g\in U\setminus\{1\}$. $\mathcal L_K$ is positive definite here.
  - **Clarification:** the path should be taken as a *shortest path from $v$ to the cycle*, so that path and cycle share no edge. Then at most $2n_K$ distinct edges are used, and $(\sum\delta)^2\le2n_K\sum\delta^2\le4n_K\,y^*\mathcal Ly$ gives $1/(4n_K^2)$ as claimed.
  - Without disjointness the constant would be $1/(8n_K^2)$, which still gives SCNC with exponent 2.
- **(c) Balanced component.** A unitary gauge ($U$-valued) gives $\tfrac12\times$ the ordinary Laplacian. Balanced parallel edges with different $\zeta$ would form an unbalanced 2-cycle, and equal $\zeta$ would give duplicate states, so the graph is simple. Mohar's bound $\lambda_2\ge4/(n\,\mathrm{diam})\ge4/n^2$ then gives $\ge2/n_K^2$. Correct.
- Overall minimum: $1/(4(s+1)^2)$. Correct. Sharpness via the path is plausible (not re-derived).

## Thm 4.1 / Lemma 4.2 / Cor 4.3: Correct

- **Thm 4.1.**
  - Cosets partition the space, so $\lVert v\rVert^2=\sum_C\lVert v\vert_C\rVert^2$.
  - $\lVert\hat s_k\vert_C\rVert^2=2^{w-d_k}$, hence the coefficient $2^{-(d_k-w)/2}$.
  - Each $k$ receives total weight $2^{d_k-w}\cdot2^{-(d_k-w)}=1$.
  - Correct (a dependent local family simply gives $\lambda=0$ there).
- **Lemma 4.2.**
  - The restricted relative phase on $C$ has Hessian $b\vert_W$. A $\mathbb Z_4$-Gauss sum over $W$ has modulus $0$ or $2^{(w+r)/2}$, where $r$ is the dimension of the radical of $b\vert_W$.
  - For nondegenerate $b$ on $M$: $\mathrm{rad}(b\vert_W)=W\cap W^{\perp_b}$, and $\dim W^{\perp_b}=\dim M-w$.
  - Non-orthogonal pure-$Z$ implies $b$ is nondegenerate on $M$, because the overlap modulus $2^{-(d_k+d_l-\dim M)/2}$ forces a full Gauss sum.
  - Under (W$_5$), $\dim W^{\perp_b}\le\dim M-w+1$.
  - Correct.
- **Cor 4.3.** Gershgorin on $\Phi^C$ (unit diagonal, $q_C-1$ off-diagonal entries $\le2^{-(w-r)/2}$) plus Thm 4.1. Correct as a conditional statement. Note the hypothesis explicitly assumes the Lemma 4.2 bound for all coset-sharing pairs, which is automatic under (H$^+$) or (W$_5$). Numbers: $w\ge7$ gives $3\cdot2^{-3}\le\tfrac12$. ✓

## Thm 5.2 (gap theorem) and Cor 5.3 (staircase): Correct

- **Lemma 5.1.** $\lVert P\hat s_k\rVert^2\le\lvert A_k\cap U\rvert2^{-d_k}\le\sum_j\lvert A_k\cap A_j\rvert2^{-d_k}$. Under (H$^+$) an intersecting cross pair is non-orthogonal, and Prop 1.1 gives $\lvert A_k\cap A_j\rvert2^{-d_k}=\lvert G_{jk}\rvert^22^{d_j}<\theta^22^{d_j}$. Correct.
- **Thm 5.2**, step by step:
  - The gap makes $\mathcal L\sqcup\mathcal H$ a partition.
  - $S=G_{\mathcal H\mathcal H}-Q$ holds exactly.
  - Step 2: the Lemma 2.3 row ratio is $\le\lvert\mathcal H\rvert2^{-\delta'/2}\le\lvert\mathcal C\rvert/(4\lvert\mathcal C\rvert)=\tfrac14$.
  - Step 3: $\mathrm{tr}\,Q\le\lvert\mathcal H\rvert\lvert\mathcal L\rvert2^{\delta-\delta'}\le\lvert\mathcal C\rvert^2/(16\lvert\mathcal C\rvert^2)$, so $\lambda_{\min}(S)\ge\tfrac34-\tfrac1{16}\ge\tfrac12$.
  - Step 4: $\langle\rho_h,\hat s_k\rangle=G_{hk}-\langle P_{\mathcal L}\hat s_h,P_{\mathcal L}\hat s_k\rangle$, and the projection onto $\mathrm{span}(\rho)$ is $g^*S^{-1}g\le\lVert g\rVert^2/\lambda_{\min}(S)$.
  - Total: $\lvert\mathcal C\rvert2^\delta+4\lvert\mathcal C\rvert+4\lvert\mathcal C\rvert^22^\delta\le9\lvert\mathcal C\rvert^22^\delta$ (times $\theta^2$). Correct.
- **Cor 5.3.** If the window $(\delta,\delta+g]$ is empty and $9\lvert\mathcal C\rvert^22^\delta\le\lvert\mathcal C\rvert^K$, then (PC) holds with that bound. So failure forces every window with $\delta\le(K-2)\log_2\lvert\mathcal C\rvert-\log_29$ to be occupied. The paper's "$-4$" is safe. Correct.
  - Minor: "confined to dimensions $\ge2\log_2(4\lvert\mathcal C\rvert)$" should read "$>$" (a member of dimension exactly $g$ lies in the window $(0,g]$), or shift $\delta$.

## Lemma 6.1: Correct. Cor 6.2: Gap-fixable (false for $\nu=0$)

- **Lemma 6.1.**
  - A common unsigned element with $X$-part $u\in M$ exists iff $(\beta_j+\beta_{j'})u\in L_j^\perp+L_{j'}^\perp=M^\perp$, i.e. iff $u\in\mathrm{rad}$.
  - Multiplying by $Z^v$, $v\in(L_j+L_{j'})^\perp$, flips the relative sign by $(-1)^{v\cdot(y_j+y_{j'})}$.
  - Disjoint supports means $y_j+y_{j'}\notin L_j+L_{j'}$, so some $v$ flips it.
  - So a degenerate relative Hessian on a disjoint pair gives a same-sign common $X$-stabilizer, and R5 fires. Correct.
- **Cor 6.2.**
  - The row-injectivity argument needs $\nu\ge2$ (two basis vectors).
  - **Counterexample for $\nu=0$:** any number of distinct point terms $\delta_p$. They are pairwise disjoint, $M=\{0\}$ has no radical, so the family is R5-free and (W$_5$), and they all share $N=\{0\}$. So the bound $4^0=1$ fails.
  - For $\nu=1$ the bound $4$ holds by a direct check. Disjoint parallel lines need relative phase ratio $\pm i$, which allows 2 values of $\zeta$. Each coset carries $\le2$ independent states.
  - **Fix:** state it for $\nu\ge1$.
  - Nothing in §§7–10 uses Cor 6.2.

## Lemma 7.1: Correct

- If $\hat s_k$ is orthogonal to all of $\mathcal L$, its projection is 0.
- Otherwise a non-orthogonal $j$ is pure-$Z$ (post-R5), so $2^{-(d_j+d_k)/2}\le2^{-\dim(L_j+L_k)/2}<\theta$, i.e. $2^{-d_k}<2^\delta\theta^2$. Then $\lVert P\hat s_k\rVert^2\le\lvert U\rvert2^{-d_k}\le\lvert\mathcal L\rvert4^\delta\theta^2$.
- Correct. The consequence for Thm 5.2 also checks: step 1 and step 4 use this bound, steps 2 and 3 are unchanged, and (H) inside $\mathcal C$ holds post-R5. The bound becomes $9\lvert\mathcal C\rvert^24^\delta\theta^2$.

## Lemma 8.1, Lemma 8.2, Cor 8.3: Correct

- **8.1.** $w=\Pi_{A_h}v$ is linear, norm-nonincreasing, lies in the span of the pieces, and preserves $\langle\hat s_h|\cdot\rangle$. Correct: **capture localises exactly to $A_h$.**
- **8.2.** $\{e_\xi\}$ is an orthonormal basis of $\mathbb C^{A_h}$ with $e_0=\hat s_h$. A linear twist leaves the Hessian unchanged.
  - Non-orthogonal pieces are pure-$Z$, hence nondegenerate on $L_j\cap L_h$, the direction of $A_j\cap A_h$. The full Gauss sum then gives $2^{-d/2}$ for every $\xi$.
  - Orthogonal intersecting pieces cannot have a nondegenerate Hessian (it would give a nonzero overlap), so their corank is exactly 1 under (W$_5$). The Gauss sum is $0$ or $2^{(\mu+1)/2}$, and it is $0$ at $\xi=0$.
  - Correct.
- **8.3.** $\tfrac12\le\sum\lvert a_j\rvert2^{-d/2}$. By Cauchy–Schwarz on $\sum_x\lvert v(x)\rvert$, $\lvert\mathrm{supp}\,v\rvert\ge2^d/4$. And $\lambda_{\min}\le4k/2^d$ from $\lVert a\rVert^2\ge(\sum\lvert a\rvert)^2/k$. Correct.

## Thm 9.1: Correct. Cor 9.2: Gap-fixable (definition of $\rho$)

- **9.1.**
  - $\langle\hat s_h|v\rangle=\sum_C2^{-(d-w)/2}\langle e^C_0|v\vert_C\rangle$, and $\lvert\langle e_0^C|v\vert_C\rangle\rvert\le\kappa_C\lVert v\vert_C\rVert$ since $v\vert_C\in V_C$.
  - Cauchy–Schwarz over the $2^{d-w}$ cosets finishes.
  - Correct, and indeed no alignment is used. (Thm 12.1's averaged form, $\le\mathbb E_C\kappa_C^2$, is also correct: the same Cauchy–Schwarz without extracting the max.)
- **9.2.** On a coset $C$ the local pieces and $e_0^C$ have full support, and pairs sharing $C$ intersect.
  - The local relative Hessian of $(j,j')$ is $b\vert_W$, where $b$ is the relative Hessian on $M=L_j\cap L_{j'}$, with $\dim\mathrm{rad}\,b\le1$ under (W$_5$).
  - Correct bound: $\dim\mathrm{rad}(b\vert_W)\le\dim W^{\perp_b}\le\dim M-w+1$ **with $M=L_j\cap L_{j'}$**.
  - **Gap:** `42` defines $\rho$ via $\dim(L_j\cap L_{j'}\cap L_h)$. That is not justified: $b$ restricted to $M\cap L_h$ can have a larger radical than $b$.
  - **Counterexample to the step:** $M$ 4-dimensional with $b$ hyperbolic, $M\cap L_h$ a 2-dimensional totally isotropic subspace, and $W=M\cap L_h$ ($w=2$). Then $\mathrm{rad}(b\vert_W)=2$, but "$\dim(M\cap L_h)-w+1$" $=1$.
  - **Fix:** define $\rho:=1+\max\{\dim(L_j\cap L_{j'})-w\}$ over coset-sharing pairs in $\{h\}\cup\{\text{pieces}\}$. For pairs involving $h$ the two definitions agree.
  - With this $\rho$, the rest is correct:
    - Gershgorin on $q_C+1$ vectors gives $\lambda\ge1-q_C2^{-(w-\rho)/2}$, and this makes the pieces independent;
    - $\mathrm{dist}^2(e_0^C,V_C)\ge\lambda_{\min}$;
    - $\kappa_C^2\le q_C2^{-(w-\rho)/2}$;
    - there is no capture once $w\ge\rho+2\log_2(4s)$.
  - The examples are unaffected: fattened chains have $L_j\cap L_{j'}=\text{line}\oplus W$, so $\rho=2$ either way.

## Is Conj 10.1 equivalent to route 23's Conj 32.2? **No, not as stated.** They are the same problem up to three mismatches.

Route 42's own §11 says "32.2 ⇒ 10.1 (special case)" and "same finite problem up to bookkeeping". The bookkeeping is not trivial:
1. **Twisted pieces.**
   - 32.2 quantifies only over flat-spectrum vectors, i.e. pieces whose relative Hessian is nondegenerate.
   - 10.1 (via Lemma 8.2) allows orthogonal, corank-1 twisted pieces. These have zero overlap with $e_0$ but lie in the span and can help capture through the Gram coupling.
   - So **32.2 does not imply 10.1**, and 32.2 by itself does not even cover route 23's own reduction (Prop 31.1 keeps the twisted pieces in the span) unless twisted pieces are added to it.
   - Fix: add twisted corank-1 pieces to 32.2's family. The Fourier picture then has vectors vanishing at the trivial character.
2. **Thresholds.** 32.2 bounds the squared projection by $\tfrac12$; 10.1 by $\tfrac14$. The downstream consumer (route 23 Prop 24.2 / Conj 24.4, giving $\Lambda\ge\tfrac14$) needs $\tfrac14$ when captures are summed over high terms. With $\tfrac12$ one needs an extra Gershgorin margin. So 32.2 with $\tfrac12$ is weaker.
3. **Hypothesis on the family.**
   - 10.1 assumes direction diversity.
   - 32.2 assumes nothing structural, but restricts to $d\le3\log_2r+4$ and (after route 23's §34 correction) piece dimension $<d$.
   - Families that are neither diverse nor aligned enough for Cor 9.2 (a common $W$ serving a constant fraction of pieces) are covered by 32.2 but by neither 10.1 nor Cor 9.2. So **10.1 does not imply 32.2** either.
   - Conversely, 10.1's range $d\ge\ell+1$ above the band is automatic: cover (Cor 8.3, route 23 Lemma 33.1) rules out capture for $d>\ell+\log_2r+2$.

**Summary of the relation.** Take 32.2′ := 32.2 with twisted pieces included and threshold $\tfrac14$. Then 32.2′ ⇒ 10.1. And 10.1 + Cor 9.2 ⇒ 32.2′ minus the intermediate-alignment regime. The unified target should be 32.2′.

## Verdict

- **Correct:**
  - §2: Lemmas 2.1, 2.2, 2.3;
  - **Thm 3.1** ($\lambda_{\min}\ge1/(4(s+1)^2)$ for points and lines; clarify "shortest path to the cycle" in case (b), or accept the constant $1/8$);
  - Thm 4.1, Lemma 4.2, Cor 4.3;
  - Lemma 5.1, **Thm 5.2, Cor 5.3** (minor "$\ge$" vs "$>$" in one remark);
  - Lemma 6.1;
  - Lemma 7.1, including the (W$_5$) version of Thm 5.2;
  - **Lemma 8.1**, Lemma 8.2, Cor 8.3;
  - **Thm 9.1** (and Thm 12.1's averaged form).
- **Gap-fixable:**
  - Prop 1.1(a): "$G_{kl}\ne0$ iff supports meet" needs (H$^+$); the modulus statement and every use hold under (H).
  - Cor 6.2: false for $\nu=0$ (arbitrarily many point terms); correct for $\nu\ge1$. It is unused downstream.
  - **Cor 9.2:** $\rho$ must be defined with $\dim(L_j\cap L_{j'})$, not $\dim(L_j\cap L_{j'}\cap L_h)$. The counterexample to the step is a hyperbolic $M$ with isotropic $M\cap L_h$. With the fix the corollary holds, and all examples (fattened chains, $\rho=2$) are unaffected.
- **Wrong:** none of the load-bearing statements.
- **Conj 10.1 vs route 23's Conj 32.2:** **not equivalent as stated.** They differ on twisted pieces, on the threshold ($\tfrac14$ vs $\tfrac12$), and on the diversity/intermediate-alignment regime. The recommended unified target is **32.2′**: include twisted corank-1 pieces, threshold $\tfrac14$, piece dimension $<d$. Then 32.2′ ⇒ 10.1, and 32.2′ is what the slope-$\tfrac23$ programme consumes.
