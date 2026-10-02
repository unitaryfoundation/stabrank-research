# Route 62: referee of route 21 Thm 19.3 (G1), then route 57 (large sieve blocks), Part 1

## Part A (done first, per coordinator): route 21 §§18–19, Theorem 19.3

**Lemma 19.1: Correct.**
- Correctors (non-carriers) have only singleton classes on $B$, by block-coherence and disjoint blocks. So the direction space of their restriction to $F_T$, namely $U_s\cap\mathbb F_2^{B\setminus T}$ (an even code), has no weight-2 vector.
- Lemma 4.4 then says their "$y$-edges", i.e. the weight-6 points $1_T+e_i+e_j$, form a matching, $\le(b-4)/2$ of them.
- A matching of $p$ such points is affinely independent: differences of disjoint pairs are independent. So the dimension is $\ge p-1$. ✓

**Lemma 19.2: Correct.**
- Carriers are even and active on $B$, so $U\cap\mathbb F_2^B=\mathrm{Even}(B)$ exactly, and their trace on $F_B$ is the even or the odd coset. ✓
- **Slice identity (checked).** $\binom{4+w}2=\binom w2+4w+6\equiv\binom w2\pmod2$, so $e_2(1_T+y)\equiv e_2(y)$. For affine $\ell=\lambda\cdot x+\kappa$: $\ell(1_T+y)=\ell(y)+\lambda\cdot1_T$. ✓
- A $y$-edge $e_i+e_j$ must be covered iff $\lambda_i+\lambda_j$ equals a constant $c_T$ that depends on $\lambda\cdot1_T$. So the required set is either the cut edges of the colouring $\lambda$ on $B\setminus T$ or the within-colour edges. Its complement is the other set, so the larger one has $\ge\tfrac12\binom{b-4}2$ edges.
- **Choice of $T$'s parity.**
  - Four elements of the larger colour give $\lambda\cdot1_T=0$.
  - Three of the larger colour plus one of the smaller give $1$.
  - So both parities are available whenever $\lambda\vert_B$ is non-constant and $b\ge5$. ✓
- **Constant colouring.** $\lambda\cdot1_T=0$ and $\lambda\cdot y=0$ on even $y$, so the $y$-edge rule coincides with the rule on all internal edges of $B$. The outcome is $b-5$ or $b-1$. ✓
- **Two cases implicit in the text** (both land in "all $y$-edges required", giving $b-5$):
  - two carriers on **different** cosets. The odd one vanishes on $F_T\cap\mathrm{Even}(B)$, so this acts as a single carrier;
  - $\lvert\alpha\rvert=\lvert\beta\rvert$ but $\beta/\alpha\notin\{\pm1\}$, so $h$ never vanishes.

  Worth one sentence each.

**Theorem 19.3: Correct.**
- **Step 1 (tightness count).**
  $$(r-2)\tfrac{b-4}2-\tfrac12\tbinom{b-4}2=\tfrac{b-4}2\Big(r-2-\tfrac{b-5}2\Big)\le(b-4)\Big(\tfrac{m-b}4+\tfrac{\epsilon m}2+\tfrac14\Big)$$
  for $r\le(\tfrac12+\epsilon)m$. ✓ Each corrector with $\mathrm{cov}_j<(b-4)/4$ has deficit $>(b-4)/4$, so there are fewer than $(m-b)+2\epsilon m+1$ of them. ✓
  - Every required $y$-edge needs a nonzero corrector, since $h\ne0$ there and the target is 0.
  - The others have dimension $\ge(b-4)/4-1\ge m/5$ for large $m$. The carriers have dimension $\ge b-1$.
- **Steps 2–4.**
  - Low terms are only the low-coverage correctors.
  - The windows lie in $[D_0,m/5)$, below the floor, as route 56 requires.
  - $H$ is far and well-conditioned (the Fact).
  - $\mu_H\le r^22^{-g}\le1/64$ and $\lVert c_H\rVert^2\le(N+\lvert\gamma\rvert^2)/(\tfrac12-\tfrac1{64})\le2.07(N+\lvert\gamma\rvert^2)$. ✓
  - **Constant check:** "$c_3+2c_4<1/12$" is right if $\log=\log_2$ in the hypotheses. With natural logs, $m/\ln m\approx1.44\,m/\log_2m$, so one needs $c_3+2c_4<1/16$. Harmless, but fix the base.
- **Step 5 (edge accounting for near-global $B$).**
  - $L$-terms are non-carriers: the carriers have dimension $\ge b-1$ and lie in $H$. So each $L$-term's edges inside $B$ form a matching ($\le b/2$, route 57 Lemma 1.1(b)).
  - All edges touching $O=[m]\setminus B$ number $\le(m-b)(m-1)$, and they are simply written off.
  - Both losses are $O(m^2/\log m)$, so $\lvert E'\rvert\ge N/2$ for large $m$. ✓
- **Step 6.** Fidelity gives $\lvert H\rvert=\Omega(N/(1+\lvert\gamma\rvert^2/N))=\Omega(m^2)$ with $\lvert\gamma\rvert=O(m)$. This contradicts $\lvert H\rvert\le r$. ✓
- The non-bichromatic cases give $r\ge b-5\ge(\tfrac12+\epsilon)m$ for large $m$. ✓
- **Route 57's model obstruction is correctly dissolved:** tightness forces high-dimensional correctors, and fidelity kills them. **Route 57's Lemma P is not needed for (G1).**

**§18 (induction arithmetic): Correct**, with one constant to add.
- (a) Moves: $\varphi'(x)\le\tfrac12+c/\log_2x$, so $\varphi(m)-\varphi(m-j)\le j(\tfrac12+c/\log_2(m-j))$, which is $<1,2,2$ for $j=1,2,3$ when $c\le\tfrac16$. ✓
- (c) Concavity surplus:
  $$\varphi(b)+\varphi(m-b)-\varphi(m)=c\Big[\tfrac b{\log b}+\tfrac{m-b}{\log(m-b)}-\tfrac m{\log m}\Big]\ge cs\Big(\tfrac1{\log_2s}-\tfrac1{\log_2m}\Big)\ge\frac{cs}{\log_2^2m},$$
  using $\log_2s\le\log_2m-1$ and $\tfrac1{L-1}-\tfrac1L\ge\tfrac1{L^2}$. Then $C_\kappa=(\kappa+C_1)/c$ works. ✓
- (d) Thm 19.3 supplies (GS$'$) in the form "$r\ge(\tfrac12+c_4/\log m)m$", not "no such decomposition". So Theorem 18.1's constant must be **$c=\min(c',\tfrac16,c_4)$**, with $c_4$ added (same log base).
- The boundary is fine: $C_\kappa\log^2m\le c_3m/\log m$ for large $m$, so cases (c) and (d) overlap.

**Verdict on Part A.** **Theorem 19.3 is Correct, and (G1) is closed.** Minor fixes:
- (i) state the two implicit cases in Lemma 19.2 (carriers on different cosets; $\beta/\alpha\notin\pm1$);
- (ii) fix the log base in step 3's constant;
- (iii) add $c_4$ to the minimum defining $c$ in Theorem 18.1.

With these, $\chi(D^n_2)\ge(\tfrac12+c/\log n)n-O(\log n)$ is conditional **only on (G2)**, as route 21 states. This takes as given route 56's referee of Thm 14.1/16.2 and route 39's resets.

---

## Part B: route 57, Part 1

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**. Part 2 of `57` had not appeared when I wrote this.

**Inputs used as given:**
- route 21 Lemma 4.4 (edges on a flat), Lemma 15.1 (a block of size $\ge3$ is active in $\le2$ terms, and a surviving pair has $M_{kl}$ equal to the dot product on $\mathrm{Even}(B)$), and Thm 14.1 (under referee by route 56);
- the bound $\gamma(a,b)\ge\lfloor\tfrac{a-1}2\rfloor+\lfloor\tfrac{b-1}2\rfloor+1$.

## 1. Lemma 1.1 (non-active traces): **Correct**

- $A_s\cap R_B$ is a coset of $U_s\cap\mathbb F_2^B$ (intersection with a coordinate subspace).
- A weight-2 vector $e_u+e_v$ there puts $u\sim v$ in $s$. The class is a block of $\mathcal B$ meeting $B$, so by disjointness it equals $B$: $s$ is active on $B$. ✗ ✓
- (a): two slice points $1_F+e_a$, $1_F+e_{a'}$ differ by a weight-2 vector. ✓
- (b): Lemma 4.4 with a classless even direction space (restrictions of the even $U_s$ are even), so the edges form a matching of $K_B$. ✓

## 2. Lemma 1.2 (two colours): **Correct**, one cosmetic point

- The symmetric Hessian $B_k(a,a')=a'\cdot b_k(a)$ of Lemma 15.1 is the phase Hessian $\beta_k$, since $L_k=\{(u,\beta_ku+w)\}$. So $M_{kl}=\beta_k+\beta_l$ is the relative Hessian of $\phi=s_l/s_k$. It equals the dot product on $\mathrm{Even}(B)$, which is also the Hessian of $(-1)^{e_2}$.
- So $\theta=\phi(-1)^{e_2}$ has trivial second differences on $\mathrm{Even}(B)$, and $a\mapsto\theta(x+a)/\theta(x)$ is a character $\chi$ into $\langle i\rangle$. Then $\chi(a)^2=\chi(0)=1$ gives $\chi=(-1)^{\eta\cdot a}$. ✓
- Two remarks:
  - $\eta$ is determined modulo $\mathbf 1_B$ (because $\mathbf 1_B\cdot x=0$ on even $x$), so the colour classes are defined up to swapping. "Monochromatic" means $\eta\in\{0,\mathbf 1_B\}$. Harmless.
  - $\rho_0$ is a constant of modulus $2^{(d_k-d_l)/2}$, not necessarily a unit, if the two normalised states have different dimensions. This only changes wording: the vanishing condition is "$\lambda\rho_0\in\{\pm1\}$ and $(-1)^{\eta\cdot x}=(\lambda\rho_0)^{-1}$" either way.
- **Vanishing rule:** $e_2$ is odd at weights 2 and 6, so the same condition governs edges and weight-6 points. ✓

## 3. Prop 2.1 / Cor 2.2 (block-slice bound): **Correct**, with an off-by-one in Cor 2.2 (fix given)

**Case analysis.**
- Every term is active on $B$ or outside. At weight-6 points of $\mathrm{Even}(B)$ the target is 0.
- An active term's flat meets $R_B$ in a coset of a space containing $\mathrm{Even}(B)$ (as $B$ is a class). So it either contains $\mathrm{Even}(B)$ or lies in the odd coset. In the second case it carries no internal edges and no weight-6 points. ✓
- **Single term, or a pair with exactly one support $\supseteq\mathrm{Even}(B)$.**
  - That support is nonzero at every $1_F+e_a$. For fixed $F$, the $b-5$ slice points each need an outside term, and each outside term serves $\le1$ of them (Lemma 1.1(a)). So $\omega_B\ge b-5$. ✓
  - If no active support contains $\mathrm{Even}(B)$, all $\binom b2$ internal edges fall to outside terms, $\le b/2$ each, so $\omega_B\ge b-1$. ✓
- **Monochromatic pair.** $\eta\cdot x\equiv0$ on $\mathrm{Even}(B)$ for $\eta\in\{0,\mathbf 1_B\}$. So the pair vanishes on all edges and all weight-6 points ($\omega\ge b-1$), or on none of them ($\omega\ge b-5$). ✓
- **Bichromatic pair.** At $1_F+e_a$ the exponent is $\eta(F)+\eta_a$.
  - Four elements of the larger class plus a fifth from the larger class give one parity of $\eta(F)$. A fifth from the smaller (nonempty) class gives the other.
  - So $F$ can be chosen to make the vanishing set exactly the smaller class. The pair is then nonzero at $1_F+e_a$ for the $\ge\lvert P_{\rm large}\rvert-5$ larger-class $a\notin F$, giving $\omega\ge\max\lvert P_i\rvert-5\ge\lceil b/2\rceil-5$.
  - $b\ge10$ guarantees that the larger class has $\ge5$ elements. ✓
  - If $\lambda\rho_0\notin\{\pm1\}$ nothing vanishes, and $\omega\ge b-5$. ✓

**Off-by-one in Cor 2.2 (Gap-fixable).** The right bound is $r\ge\#\text{active}(B)+\omega_B$, and a single-term block has only **one** active term. So:
- **single-term block:** $r\ge b-4$ (not $b-3$);
- **monochromatic sieve pair:** $r\ge b-3$;
- **bichromatic pair:** $r\ge\lceil b/2\rceil-3$.

The "giant block $\Rightarrow$ slope 1" and "$b\ge(\tfrac12+c/\log^2m)m+O(1)\Rightarrow$ target" conclusions are unaffected.

**Range.** The single-term and monochromatic arguments need only $b\ge6$, so that weight-6 slice points exist; $b\ge10$ is needed only for the bichromatic case. This makes the **$n=6$ sharpness check legitimate**. $V_{\rm even}(6)$'s sieve has relative phase exactly $(-1)^{e_2}$, i.e. $\eta=0$, monochromatic. Here $b-3=3=\chi(D^6_2)$, attained by sieve pair plus $-\delta_{1^6}$. ✓ As written, the Prop's standing hypothesis $b\ge10$ does not cover $b=6$. Stating (i)–(ii) for $b\ge6$ fixes this.

## 4. Prop 3.1 (parity kill): **Correct**, one boundary condition

- $\tfrac12(1-Z^{1_B})$ is the restriction to $\{\lvert x_B\rvert\text{ odd}\}$, which is stabilizer-preserving. Terms of constant even $B$-parity vanish, and so does $\delta_0$.
- The target becomes $K_{B,O}$, of rank $\gamma(b,m-b)$. ✓
- **Condition:** the bound $\gamma(b,m-b)\ge\tfrac m2-1$ needs $m-b\ge1$. For $B=[m]$ the restricted target is $0$. For $m-b\ge1$ the cited formula gives $\ge\tfrac{b-2}2+\tfrac{m-b-2}2+1=\tfrac m2-1$. ✓
- The consequence $r\ge\tfrac m2+\tfrac b2-O(1)$ holds under its stated hypotheses: active terms of constant even $B$-parity, and the Prop 2.1 outside terms in $\Omega^{\rm ev}_B$. The remark that a nonzero point of even $B$-parity dies unless the direction space has an odd-$B$-weight vector is correct.
- **Lemma P** is correctly labelled open.

## 5. §5.1 sketch (small blocks): **plausible, correctly labelled Sketch**

- The coverage bookkeeping is right:
  - relative to the baseline $c_k+\tfrac m2$, a large block $X$ adds at most $\binom{b_X}2$ (type (i)) or $\lvert X\rvert\lvert Y\rvert\le b_Xb_{\max}$ (type (ii), charged to $X$);
  - each large block is active in $\le2$ terms, so $\sum_k\mathrm{ex}_k\le2mb_{\max}$. ✓
- In Thm 14.1 this replaces $\epsilon$ by $\epsilon'=\epsilon+O(b_{\max}/m)$:
  - Prop 12.2(b) still gives all but $O(\sqrt{\epsilon'}m)$ terms of large dimension, since active pair blocks still give $d_k\ge c_k$;
  - the empty window needs $O(\sqrt{\epsilon'}m)<m/(3g)$, i.e. $b_{\max}/m\lesssim1/g^2=\Theta(1/\log^2m)$. That is consistent with the regime $b_{\max}\le c_1m/\log^2m$ for $c_1$ small;
  - step 6 uses $e_k\le m+\mathrm{ex}_k$ on $L$.
- I see no gap beyond the dependence on Thm 14.1 itself (route 56) and untracked constants.

## Verdict

**Route 21 Thm 19.3 (G1): Correct.**
- Checked: the slice identity $e_2(1_T+y)\equiv e_2(y)$; the parity choice of $T$; the tightness count; the near-global edge accounting; and §18's concavity surplus.
- Minor fixes:
  - two implicit carrier cases in Lemma 19.2;
  - the log base in the step-3 constant;
  - $c=\min(c',\tfrac16,c_4)$ in Thm 18.1.
- **(G1) is closed. The slope $\tfrac12+c/\log n$ now rests only on (G2)**, plus previously refereed inputs. Route 57's Lemma P is not needed for (G1).

**Route 57:**
- **Lemma 1.1: Correct.**
- **Lemma 1.2: Correct.** Wording: $\rho_0$ is a constant, not necessarily a unit, and $\eta$ is defined modulo $\mathbf 1_B$.
- **Prop 2.1: Correct.** Parts (i)–(ii) hold already for $b\ge6$; only (iii) needs $b\ge10$.
- **Cor 2.2: Gap-fixable (off by one).** $r\ge\#\text{active}+\omega_B$ gives $b-4$ for single-term blocks. It gives $b-3$ for monochromatic sieve pairs, sharp at $n=6$, and $\lceil b/2\rceil-3$ for bichromatic pairs. The regime conclusions (slope 1 for giant monochromatic blocks; the target for $b\ge(\tfrac12+c/\log^2m)m+O(1)$) are unaffected.
- **Prop 3.1: Correct.** It needs $m-b\ge1$ for the $\tfrac m2-1$ bound.
- **§5.1: plausible Sketch.** The large-block coverage error $\le2mb_{\max}$ is right, and the window argument survives for $b_{\max}\le c_1m/\log^2m$. It stands or falls with route 21 Thm 14.1.
- No mathematical errors beyond the off-by-one.
