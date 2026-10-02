# Route 46 (round 21): referee of the remaining new theorems

Pure reasoning; every step re-derived by hand. Verdicts: **Correct** / **Gap-fixable** (with the fix) / **Wrong** (with a counterexample).

## 1. `36-junk-rank-lower.md` §6.2: junk slack lemma $e_K\le2\lvert K\rvert+j_K$ (Correct)

**$\mathrm{cap}(d)$.** Take the vectors $(1,p)\in\mathbb F_2^{d+1}$.
- A linear dependency among them is an even-size set with $\sum p=0$, i.e. an even relation. So no dependency of size $\le7$ exists.
- This gives $\mathrm{cap}(d)=d+1$ for $d\le5$.
- $\mathrm{cap}(6)=8$: two words of weight $\ge8$ in a $[9,\ge2]$ kernel code would sum to weight $\le2$.
- For $d\ge7$ the kernel code has distance $\ge8$, and sphere packing of radius 3 gives $\sum_{i\le3}\binom mi\le2^{d+1}$. So $\mathrm{cap}(7)\le11$ ($232\le256<299$) and $\mathrm{cap}(8)\le14$ ($470\le512<576$).

**$\lvert K\rvert=1$.** We need $2e\le2+2^d$.
- $d=1$: $e\le2$, with equality possible.
- $d=2$: $e\le3$, with equality.
- $d\ge3$: $2\,\mathrm{cap}(d)<2+2^d$.

**$\lvert K\rvert=2$.** We need $2e\le4+\lvert T\rvert$.
- $e\le4$: this follows from $\lvert T\rvert\ge e$.
- $e=5$: this needs $d\ge4$. At $d=4$ the size-4 level sets are planes (at most 3 points of $P$), so $\lvert T\rvert\ge6$. At $d\ge5$, $\lvert T\rvert\ge8$.
- $e=6$: $d\ge5$ and $\lvert T\rvert\ge2^{d-2}=8$.
- $e=7,8$: $d\ge6$ and $\lvert T\rvert\ge16$.
- $e\ge9$: $d\ge7$, and $2\,\mathrm{cap}(d)\le4+2^{d-2}$. Check $\mathrm{cap}(9)\le18$ ($988\le1024$): $36\le132$.

Lemma 2.1's case (ii) gives $\lvert T\rvert\ge2^{d-1}$, which only helps. The equality cases in $\Xi_6$ check.

## 2. `38-dense-junk.md`

**Lemma 3.1 (tight clusters): Correct.**
- $\lvert K\rvert=1$: equality only for $d=1,e=2$ (L) and $d=2,e=3,j=1$ (Pl).
- $\lvert K\rvert=2$ with $e\le4$: $\lvert T\rvert=2e-4\ge e$ forces $e=\lvert T\rvert=4$.
  - On a plane this is a length-4 relation, excluded.
  - Case (ii) at $d=3$ gives $T=A\setminus H$, a plane, excluded.
  - At $d\ge4$, $\lvert T\rvert=4=2^{d-2}$ forces a plane again.
  - So the only possibility is a non-flat level set on a 3-flat, which is Q4.
- $e=5$: forces $d=4$, $\lvert T\rvert=6$ (E).
- $e=6$: $\lvert T\rvert=8$ at $d=5$ would be a 3-flat holding 6 points, but $\mathrm{cap}(3)=4$.
- $e=7,8$: $\lvert T\rvert=10,12<16$.
- $e\ge9$: slack is positive.
- Q4 is a level set because every even-size subset of $\mathbb F_2^3$ has degree $\le2$ (the top coefficient is the parity of the size).

**Thm 3.2 ($r\ge\tfrac38t$ for tight pieces): Correct.**
- Cost and coverage re-check.
- An aux point lying in exactly one nonzero cluster has a nonzero value. So each aux point lies in $\ge2$ pieces, and only E and Pl pieces carry aux points (exactly one each).
- So there are $\le(n_E+n_P)/2$ aux points.
- Two Pl pieces sharing $x$: disjoint triples give a relation of length 6; one shared point gives length 4; two shared points give the same triple, hence the same plane, hence the same cluster.
- Hence $n_P\le n_E$, and $r-\tfrac38t\ge\tfrac18(n_E-n_P)+\tfrac14n_L+\tfrac12n_Q\ge0$.

**§4 (A): Correct.** Sieve pairs cost $2t$ with $t=n(n-1)/30$, plus the junk at $o(t)$, gives $\chi\le\tfrac{n^2}{15}(1+o(1))$ along design orders. Monotonicity extends this to all $n$.

**§4 (B): Gap-fixable (overclaim).**
- The $K_6$ part is correct: $\chi(\text{junk})\ge\rho t$ gives $\mathrm{eff}\le15/(2+\rho)$ for $K_6$-sieve tiles without fresh edges.
- The added clause "by route 36 Thm 4.1 the whole sieve-packing class is capped strictly below $15/2$" does **not** follow. Hypothesis (B) is about $K_6$-packing junk ($-\sum\delta$ on weight-6 points) only, while class $\mathcal S$ also allows fresh edges and other sieves.
- *Counterexample to the inference.* A $K_7$-sieve block has $e=21$ and junk the 7 weight-6 points of $V_{\rm even}(7)$. (B) says nothing about the cost of such junk. If it were killed at rate $\to0$, the class efficiency would approach $21/2>15/2$.
- Route 36 §6.5 itself restricts the conclusion to the $K_6$ case.
- *Fix:* state (B)'s conclusion for $K_6$-sieve tiles without fresh edges only, or strengthen the hypothesis to all mixed junk configurations of class $\mathcal S$.

## 3. `34-odd-flat-hitting.md`

**Thm 3.1 ($h^\ast\le1+3.47(n-K)$): Correct.** The displayed probability formula is loose, but the bound it is used for holds. Via duals:
- $\mathrm{dir}A+\mathrm{dir}F=\mathbb F_2^n$ iff $(\mathrm{dir}A)^\perp\cap(\mathrm{dir}F)^\perp=0$.
- For a uniform $(n-a)$-subspace against a fixed $(n-D)$-subspace, this has probability $\prod_{j=0}^{D-K-1}\frac{1-2^{j-D}}{1-2^{j-n}}\ge\prod_{i=K+1}^{D}(1-2^{-i})\ge c_0$.
- When it holds, $A\cap F\ne\emptyset$ and $\dim(A\cap F)=a+D-n=K$.
- Total weight $\le1+(n-K)/c_0$, and $1/c_0\approx3.463$.

Cor 3.2 is standard LP duality.

**Prop 1.2 (robust form fails): Correct.**
- An edge avoiding $B_1\cup B_2\cup B_3$ needs $x_1=x_2=x_3=1$. Every odd flat contains an edge, so no odd flat avoids them: $h=0$.
- For $t=2$ only $e_1+e_2$ survives, so a single point with $\kappa=0$ suffices.

## 4. `31-flat-partition.md`

**Prop 7.1 (Alon $r=4$, re-derived): Correct.**
- Every disjoint pair $(e,f)$ lies in a unique part, whose 4-set has one vertex per class. So exactly one of the three splits matches.
- $A_{KG}=\sum_H\sum_{\rm splits}(J_{P\times Q}+J_{Q\times P})$ is exact, with $P$ the pairs across classes $A,B$ and $Q$ the pairs across $C,D$.
- Each summand has inertia $(1,1)$.
- $n_+(A_{KG(n,2)})=1+\binom n2-n=\binom{n-1}2$ (eigenvalues $\binom{n-2}2$, $-(n-3)$, $1$).
- Weyl gives $3t\ge\binom{n-1}2$.

**Thm 8.2 (order-$k$ inertia): Correct.**
- $N^{(k)}_{X_n}=J-A_{J(n,k)}$: the diagonal $a+b=0\in X_n$ is covered by $J$.
- Johnson eigenvalues $(k-j)(n-k-j)-j$. At $j=k-1$ this is $n-3k+2>0$ iff $n\ge3k-1$, and it is $-k$ at $j=k$.
- So $N-I$ is positive exactly on $V_0\oplus V_k$, giving $n_+=1+\binom nk-\binom n{k-1}$.
- Lemma 8.1: the classes $\sigma(a)=\sum_{i\in a}u_i$ pair up disjointly as $\{\sigma,\sigma+q\}$, giving inertia $(p_k,p_k)$. The $F_0$ part is $\sum_C(J_C-I_C)$ plus $I$, with $\le\binom nk/2$ classes of size $\ge2$.
- Weyl then gives the bound.

**Cor 8.3: Correct.**
- $(\tfrac12\binom n3-\binom n2)/(Cn)=\tfrac{n^2}{12C}-O(n)$.
- Prop 4.4 flats: $\Sigma_3=\{(\text{wt }1\text{ or }3,\gamma)\}$, and the pairs $\{(w_i,\gamma),(w_{[4]\setminus i},\gamma)\}$ number $4\lvert D\rvert=n$.
- $p_3\le3n\lvert F\cap\Lambda_{\le6}\rvert$: a weight-4 point is $a+b$ in $3(n-4)$ ways, a weight-6 point in $10$.
- The profile-flat estimate $p_3\le3n$ is plausible but was not re-derived.

**Thm 9.1 (the sieve saturates every order): Correct for the negative-inertia statement. The positive side is checked only at $k=3$.**
- $e_2(a+b)=e_2(a)+e_2(b)+\lvert a\rvert\lvert b\rvert+\lvert a\cap b\rvert$, which is $\equiv\lvert a\cap b\rvert+k$ for $k$-sets.
- On $V_k$: $E_d(k)=(-1)^d\binom kd$, so the eigenvalue is $(-1)^k\sum_d(-1)^{k-d}(-1)^d\binom kd=2^k$.
- $A_{J(n,k)}$ has $n_-=\dim V_k$, and $-\tfrac12s$ alone has eigenvalue $-2^{k-1}$ on all of $V_k$.
- The $k=3$ check re-derives: $E_d(2)=1,\ n-7,\ 11-2n,\ n-5$, giving $4n-24$ and hence $2n-12>0$ on $V_2$.
- The sentence "no inequality of the form $\#\text{terms}\ge n_\pm/\max n_\pm$" is proved for $n_-$ at all $k$. For $n_+$ it is shown only at $k=3$ ("most of" the positive inertia). Label the $n_+$ half a Sketch for general $k$.

## 5. `23-hybrid.md` Part IV

**Prop 15.1 (dyadic chain): Correct.**
- (a) For $i<j$: $\ell_j=0$ on $A_i\subseteq A_{j-1}$, and $\ell_i$ is a nonconstant character on $A_i$.
- (b) Non-orthogonal pairs are only $(\delta_0,\hat s_j)$, and these are pure-$Z$, since $L_{\delta_0}=0$.
- (c) The spectrum is $1\pm\lVert g\rVert$ and $1$, with $\lVert g\rVert^2=1-2^{-t}$.
- (d) Haar identity at $x\in A_i\setminus A_{i-1}$: $-2^{-i}+(2^{-i}-2^{-t})+2^{-t}=0$; at $0$ the sum is $1$.

**Cor 15.2: Correct.**
- $\hat s_j$ is $\theta_a$-close to $\delta_0$ iff $j\le J_a$.
- $\lambda_a\le2^{-J_a}\le4^{-a}/(2r^2)<4^{-a-1}$ for $r\ge2$.
- By Schur, $[G_{\mathcal C}^{-1}]_{00}=2^{J}$, so $\lVert P\hat s_j\rVert^2=2^{J-j}$ and $\mu'=1-2^{J-t}\ge\tfrac12$.

**Consequence: route 39's (W) and the SCNC are false.** Take $t=D_m$, which gives $s=D_m+1\le m$ and $\lambda\le2^{-D_m}$. Route 39's implication (W) $\Rightarrow$ slope $\tfrac23$ remains valid but vacuous. I accept this refutation of my own route-39 hypothesis.

**Lemma 16.1 (R5): Correct.**
- $\Pi_{-\sigma g}$ kills every $+\sigma$ eigenvector.
- The $X$-part $a$ lies in $L_k$, which is even, so $\lvert a\rvert=2$ or $\ge4$.
- Restricting 3 coordinates of $\mathrm{supp}\,a$ gives $\tfrac12T_{m-3,\gamma}$. Restricting $x_a=x_b=0$ gives $\tfrac12T_{m-2,\gamma+u}$: a single projector, so a single unit.
- The chain check: $X^{v_1}$ fixes $\hat s_j$ with sign $(-1)^{\ell_j(v_1)}=+1$ for $j\ge2$, and $\delta_0$ is not an eigenvector. So $t-1$ terms die.
- R5 contains (R2) and (R2') as the non-orthogonal $\lvert K\rvert=2$ case.

**Lemma 16.2: Correct.**
- The ratio of the two sign functions on $\mathcal I$ is a homomorphism $\chi$, because the Pauli-product phase cocycles cancel.
- Elements of $\ker\chi$ with nonzero $X$-part would be an R5 move with $K=\{k,l\}$. So $X(\ker\chi)=0$, and $[\mathcal I:\ker\chi]\le2$ gives $\dim X(\mathcal I)\le1$.
- Non-orthogonal pairs have $\chi\equiv1$.

(The paragraph after 16.2 about corank-1 twisted Hessians and Prop 16.3 were not requested; not refereed.)

**Does (W$_5$) $\Rightarrow\tfrac23n-O(\log n)$ go through route 39's reset argument with R5 added? Yes (Proved).**
- **Step 1, the move list becomes R1, R5 ($\lvert K\rvert\ge2$).** R5 gains $\ge2$ terms per $\le3$ vertices (weight $\ge4$) or per 2 vertices (weight 2): rate $\ge\tfrac23$.
- **The residual hypothesis is Lemma 16.2, for every pair of terms.** Every use in Part III survives:
  - $D_\theta\le2\log_2(1/\theta)$ needs close pairs to be pure-$Z$, which holds since they are non-orthogonal;
  - Lemma 13.2(ii) needs "far and non-orthogonal to a cluster term $\Rightarrow$ pure-$Z$", which also holds;
  - Lemma 13.2(i) needs only $\lambda_\theta$.
- The cluster $\mathcal C_\theta$ is independent (optimality), has $s\le r\le m$ members of dimension $\le D_m$, and satisfies both (W$_5$) pair conditions. So $\lambda_\theta\ge4m^22^{-D_m}\ge4^{-a-1}$, hence $\mu'\le\tfrac14$, and Thm 13.1 applies with the same constants.
- **Step 2 (resets).** Weight-$\ge4$ R5 moves leave $\gamma$ unchanged. Weight-2 R5 moves shift $\gamma$ by one unit per 2 vertices. So $\lvert\gamma\rvert\le(m_0'-m)/2$ as before, and the reset every factor $1+1/\sqrt2$ gives $O(\log n)$ total loss.
- **Conclusion:** (W$_5$) implies $\chi(D^n_2)\ge\tfrac23n-O(\log n)$. The chain does not satisfy (W$_5$), so it is not a counterexample to it. For $2\le i<j$ the orthogonal pair $\hat s_i,\hat s_j$ has $X(\mathcal I)\supseteq A_i$, of dimension $\ge2$, and the elements $X^u$ with $u\in A_{i-1}$ carry equal signs $+1$.

## Verdict

| item | verdict |
|---|---|
| 36 §6.2 junk slack lemma | **Correct** ($\mathrm{cap}$ values and every case re-derived) |
| 38 Lemma 3.1 (tight clusters) | **Correct** |
| 38 Thm 3.2 (rate $\ge3/8$ for tight pieces) | **Correct** |
| 38 §4 (A) | **Correct** |
| 38 §4 (B) | **Gap-fixable**: the "whole sieve-packing class" clause does not follow ($K_7$-sieve junk is outside the hypothesis). Restrict to $K_6$ tiles without fresh edges, as route 36 §6.5 does |
| 34 Thm 3.1 ($h^\ast\le1+3.47(n-K)$) | **Correct** (probability formula loose, bound $\ge c_0$ right) |
| 34 Prop 1.2 | **Correct** |
| 31 Prop 7.1 (Alon $r=4$) | **Correct** |
| 31 Thm 8.2, Cor 8.3 | **Correct** (profile-flat $p_3\le3n$ not re-derived) |
| 31 Thm 9.1 | **Correct** for the eigenvalue $2^k$ on $V_k$ and the $n_-$ no-go; the $n_+$ no-go is shown only at $k=3$ (Sketch for general $k$) |
| 23 Prop 15.1, Cor 15.2 (chain refutes (W), SCNC) | **Correct**. Route 39's (W) is false; the implication is vacuous |
| 23 Lemmas 16.1 (R5), 16.2 | **Correct** |
| (W$_5$) $\Rightarrow\tfrac23n-O(\log n)$ via route 39 + R5 | **Correct**: Step 1 and the reset argument go through verbatim, with Lemma 16.2 as the residual hypothesis |
