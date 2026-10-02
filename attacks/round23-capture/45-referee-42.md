# Route 45: referee report on route 42 (phased layers, squaring lemma)

**Status (2026-09-27): DONE; see Hand-back (end of file).** No Wrong verdict on a theorem. Every proof checks. One Reading claim is Wrong: "strictly stronger than the paper's Conjecture H". Cor 2.4 needs its $\delta$-regimes and its "Conjecture H" hypotheses fixed. There is a new observation (fidelity transfer, §2.4 below) that supersedes part of Cor 2.4.

Pure reasoning; Read/Write/Edit only. Notation as in 42.

Verdict legend: **Correct** / **Correct after fixes** / **Gap** / **Wrong**.

## 1. Theorem 2.3 and the squaring lemma (priority 1)

### 1.1 Lemma 2.1 and Lemma 2.2: Correct
- Lemma 2.1 is the coordinator-verified core.
  - It needs one standard fact: $i^{\ell}$ restricted to an affine parametrisation $x=x_0+Gy$ is again of the form $i^{\ell'(y)}(-1)^{q'(y)}$.
  - This follows from $i^{a\oplus b}=i^{a+b}(-1)^{ab}$ for bits $a,b$.
- Lemma 2.2 re-derived:
  - $\langle g,D\rangle=N^{-1/2}\sum_\Lambda\lvert f\rvert^2$ and $\lVert g\rVert^2=\lVert f\rVert_4^4$.
  - $\mathrm{cap}\ge\lvert\langle g,D\rangle\rvert^2/\lVert g\rVert^2$ because $g$ lies in the span.
  - The span has at most $M^2$ generators. Capture is monotone in $M$, so "at most $M^2$" is enough.
- Remark on real $\sigma$: Correct.
  - $s_ls_m$ is again a stabilizer multiple.
  - $\mathrm{Re}\,f=(f+\bar f)/2$ at cost $M\to2M$.
  - For real $f$, $f^2=\lvert f\rvert^2$, with $M(M+1)/2$ unordered products.

### 1.2 Theorem 2.3: Correct (error propagation re-derived)
Let $e=f-\psi_\sigma$ with $\lVert e\rVert\le\delta$.

**On-layer mass.** $\lVert\mathbf 1_\Lambda f\rVert\ge\lVert\psi_\sigma\rVert-\lVert\mathbf 1_\Lambda e\rVert\ge1-\delta$.

**$\ell^4$ norm.**
- By Minkowski in $\ell^4$, $\lVert f\rVert_4\le\lVert\psi_\sigma\rVert_4+\lVert e\rVert_4$.
- $\lVert\psi_\sigma\rVert_4^4=N\cdot N^{-2}=N^{-1}$. This uses $\lvert\sigma\rvert=1$; for $\lvert\sigma\rvert\le1$ one only gets $\le N^{-1}$, which is still fine.
- $\lVert e\rVert_4\le\lVert e\rVert_2\le\delta\le\eta N^{-1/4}$.

**Conclusion.**
$$\mathrm{cap}_{M^2}(D)\ \ge\ \frac{(1-\delta)^4}{N\cdot N^{-1}(1+\eta)^4}\ =\ \frac{(1-\delta)^4}{(1+\eta)^4}.$$

**The bound $\delta'^2\le4(\delta+\eta)$.**
- Bernoulli gives $(1-\delta)^4\ge1-4\delta$ for $\delta\in[0,1]$ and $(1+\eta)^{-4}\ge1-4\eta$.
- If both right sides are $\ge0$, their product is $\ge1-4\delta-4\eta$.
- Otherwise $4(\delta+\eta)>1\ge\delta'^2$ trivially.

**Is $\delta\sim N^{-1/4}$ necessary for the argument? Yes, and the proof is honest about it.**
- The only lossy step is $\lVert e\rVert_4\le\lVert e\rVert_2$, which is tight for a spike.
- Spikes are realisable: $f=\psi_\sigma+\delta\,\delta_{x_0}$ with $x_0\notin\Lambda$ costs one extra term.
- Then $\lVert f\rVert_4^4\ge\delta^4$, and $\Phi(f)\approx1+N\delta^4$. This blows up once $\delta\gg N^{-1/4}$.
- So the window is a genuine limit of $\lvert f\rvert^2$ without truncation. It is not a slack in the write-up.
- (Truncating spikes is not a stabilizer operation, so no cheap repair is available.)

**Exact form.** $\chi(\mathbf 1_Y)\le\chi(\sigma\mathbf 1_Y)^2$ for arbitrary $Y\subseteq\mathbb F_2^n$ and unimodular $\sigma$ on $Y$: Correct, since $\lvert\sigma\mathbf 1_Y\rvert^2=\mathbf 1_Y$ pointwise.

**Sub-target version.** Correct: $\lVert\,\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y\rVert_4^4=\lvert Y\rvert^{-1}$.

**Remark (free improvement).** $\eta$ may itself be polynomially small, e.g. $\eta=n^{-c}$. Then $\delta'$ is polynomially small as well, which is the regime the $T$-transfer needs (paper abstract, §transfer). So Thm 2.3 also reads, at polynomially small errors on both sides:
$$\chi_{2\sqrt{\delta+\eta}}(D)\le\chi_\delta(\psi_\sigma)^2\qquad\text{for }\delta\le\eta N^{-1/4}.$$

### 1.3 Corollary 2.4: Correct after fixes

**Fix A: the upper inequality $\beta_{\rm pb}\le\beta_D$ compares two different $\delta$-regimes.**
- $\beta_D$ is defined at the $\delta'$ of Thm 2.3, which is constant when $\eta$ is constant.
- $\beta_{\rm pb}$ is defined at $\delta\le\eta N^{-1/4}$.
- Taking $\sigma=1$ gives $\beta_{\rm pb}\le\beta_D^{\rm small}$, the exponent of $\chi_{\eta N^{-1/4}}(D)$. Since $\chi_\delta$ decreases in $\delta$, $\beta_D^{\rm small}\ge\beta_D^{\rm const}$. The inequality points the wrong way for concluding $\beta_{\rm pb}\le\beta_D^{\rm const}$.
- Correct statement: $\tfrac12\beta_D^{\rm const}\le\beta_{\rm pb}\le\beta_D^{\rm small}$.
- Or, using the Remark in §1.2, take $\eta=n^{-c}$ and define everything at polynomially small error. Then $\tfrac12\beta_D(\delta'=n^{-c'})\le\beta_{\rm pb}(\delta=n^{-c}N^{-1/4})\le\beta_D(n^{-c}N^{-1/4})$, with both $D$-exponents taken at polynomially small error.
- The lower inequality, which is the substantive one, is Correct as stated.

**Fix B: "Conjecture H" is used in two senses, and the $k=5$ parenthetical is wrong as written.**
- The paper's Conjecture H (`conj:H`, main.tex line 101) is the Mehraban–Tahmasbi fidelity–rank conjecture: $F(\psi)\ge c/\chi(\psi)$ for **all** states. It is an **exact-rank** statement.
- "Conjecture H at $k=5$" in 42 means $\chi(D^n_5)=\Omega(n^5)$, also an exact-rank statement.
- The $k=5$ bullet needs $\beta_D(5)>4$ for the **robust** rank at constant $\delta'$. Neither exact statement implies this.
- So "(e.g. under Conjecture H at $k=5$)" must be replaced by "under $\chi_{\delta_0}(D^n_5)\ge n^{4+\epsilon}$ for some constant $\delta_0$". Then choose $\eta$ with $2\sqrt{2\eta}\le\delta_0$, using $\delta\le\eta$.
- With that hypothesis the $k=5$ conclusion is Correct: every phased $k=5$ layer has $\chi_\delta(\psi_\sigma)\ge n^{2+\epsilon/2}$ at $\delta\le\eta N^{-1/4}$.
- The exact-rank analogue follows from the exact form of Thm 2.3 and does use exact information. If $\chi(D^n_5)\ge n^{4+\epsilon}$ (exact), then $\chi(\psi_\sigma)\ge n^{2+\epsilon/2}$ for every unimodular $\sigma$.

**Fix C: the last bullet's wording.** "It is consistent with Conjecture H for $k\ge5$ and not for $k\le4$" should read: "Conjecture H (on $D$) supplies $\beta_D(k)>4$ only when $k\ge5$. For $k\le4$ the transfer is silent; there is no inconsistency."

### 1.4 New observation (Proved here): the fidelity transfer, which supersedes part of Cor 2.4

**Lemma R1.** For every $\lvert\sigma\rvert\le1$ and every $Y\subseteq\Lambda_k$:
- $F(\psi_\sigma)\le F(D)=\rho_k/N$;
- more generally $F(\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y)\le\rho_k/\lvert Y\rvert$.

*Proof.* For a stabilizer state $s$ on a $d$-flat $A$, $\lvert\langle s,\psi_\sigma\rangle\rvert\le2^{-d/2}N^{-1/2}\lvert A\cap\Lambda\rvert$, the same bound 42 uses in Prop 4.1. Square it and take the max: this gives $\rho_k/N$. The sub-target case is identical, with $\lvert A\cap Y\rvert\le\lvert A\cap\Lambda\rvert$. $\square$

**Consequence 1 (exact).** Under the paper's Conjecture H, every phased layer has $\chi(\psi_\sigma)\ge cN/\rho_k$. Every phased tile has $\lvert Y\rvert\le\rho_k\chi(\sigma\mathbf 1_Y)/c$. So under Conj H, $\beta_{\rm pb}=k$ for exact rank.

**Consequence 2 (robust, from exact Conj H).**
- Let $f$ be an $M$-term approximant with $\lVert f-\psi_\sigma\rVert\le\delta$.
- Then $\max_s\lvert\langle s,f\rangle\rvert\le\sqrt{\rho_k/N}+\delta$ and $\lVert f\rVert\ge1-\delta$.
- Conj H applied to $f/\lVert f\rVert$ gives
$$M\ \ge\ \frac{c(1-\delta)^2}{(\sqrt{\rho_k/N}+\delta)^2}.$$
- At $\delta\le\sqrt{\rho_k/N}$ this is $\Omega(N)$: full exponent $k$.
- At $\delta=\eta N^{-1/4}$ it is $\Omega(\eta^{-2}N^{1/2})$: exponent $k/2$, the same as squaring.

**What this changes in 42.**
1. **Reading 2 after Prop 1.1 is Wrong** where it says "a strictly stronger statement than the paper's Conjecture H".
   - By Consequence 1, "Conjecture H for all phased tiles" (at $a=1$) is **implied by** the paper's Conjecture H, which quantifies over all states.
   - It is stronger only than the $D$-restricted statement $\chi(D^n_k)=\Omega(n^k)$.
   - Fix: replace "the paper's Conjecture H" by "Conjecture H restricted to $D^n_k$".
2. **Cor 2.4, $k=3$ bullet.** "Under Conjecture H one only gets $\beta_{\rm pb}(3)\ge3/2$" is true only in the window $\delta\approx N^{-1/4}$.
   - Under the full conjecture, $\beta_{\rm pb}(3)=3$ at $\delta\lesssim N^{-1/2}$, and also exactly.
   - The genuine content of Thm 2.3 is different: it uses **only** information about $D$ itself (the round's actual target), not a conjecture about all states. It should be framed that way.
3. **Framing of Q 6.2.** Every fidelity-based lower bound, and every conjecture of the shape $\chi_\delta(\psi)\ge g(F(\psi),\delta)$ with $g$ decreasing in $F$, treats phased layers at least as well as $D$ by Lemma R1.
   - So a cheap phased layer (the barrier) would refute every such conjecture, at the corresponding $\delta$.
   - Equivalently, the barrier lives exactly in the gap between "true for $D$" and "true for all states of fidelity $\le F(D)$".
   - This belongs in 42 §1 as the one-line reason why the barrier is unlikely, even though it is not excluded.

**Caveat paragraph after Cor 2.4: Correct.** At constant capture $\Phi(f)$ is uncontrolled. The spike example of §1.2 shows why.

## 2. Section 3: diagonal transfer (priority 2)

### 2.1 Proposition 3.1: Correct after a definitional fix

**What checks.**
- $h=\sum_j\bar\alpha_j\bar\tau_j$ on all of $\mathbb F_2^n$ has $\lVert h\rVert_\infty\le\sum\lvert\alpha_j\rvert$.
- $\bar\tau_js_l$ is a stabilizer state, since a diagonal Clifford acts on $s_l$.
- $h\psi_\sigma=N^{-1/2}\lvert\sigma\rvert^2\mathbf 1_\Lambda=D$.
- $\lVert h(f-\psi_\sigma)\rVert\le\lVert h\rVert_\infty\delta$.
- The reverse direction uses $h'=\sum\alpha_j\tau_j$, which equals $\sigma$ on $\Lambda$, and $h'D=\psi_\sigma$.

**Fix.** $A_\Lambda(\sigma)$ is defined as the least $\ell^1$ weight among representations with **exactly** $r_\Lambda(\sigma)$ terms.
- But Prop 3.3 bounds $A$ for explicit representations that need not have the minimal number of terms. For example, in 3.3(b), a $\phi$ with $r_\Lambda<4$ still gets its $A$ from the 4-term representation.
- The proof of 3.1 works for **any** representation $\sigma=\sum_{j\le r}\alpha_j\tau_j$ on $\Lambda$: $\chi_{A\delta}(D)\le r\,\chi_\delta(\psi_\sigma)$ with $A=\sum\lvert\alpha_j\rvert$.
- State 3.1 for pairs $(r,A)$ realised by a single representation, and drop the "with $r_\Lambda(\sigma)$ terms" clause from the definition of $A_\Lambda$.
- Then every $(r,A)$ quoted in 3.3 is valid as stated.

### 2.2 Proposition 3.2: Correct (trivial)
- For $\lvert T\rvert=\lvert T_0\rvert=k$, $x^T(1_{T_0})=[T\subseteq T_0]=[T=T_0]$.
- It holds for any root of unity, not only $2^j$-th ones.

The description of the $r_\Lambda=1$ patterns at $k=3$ is Correct:
- a Clifford phase restricted to $\Lambda_3$ is $i^{\sum_{t\in T}c_t}(-1)^{e_G(T)+\sum_{t\in T}a_t+{\rm const}}$;
- the count $2^{\binom n2+O(n)}$ is right up to collisions.

### 2.3 Proposition 3.3: Correct after fixes (a), (b), (c) and (d) all re-derived

**(a)** Trivial.

**(b)** Correct at $k\le3$. Recomputed value vectors on $j=0,1,2,3$:
- $1\mapsto(1,1,1,1)$;
- $i^j\mapsto(1,i,-1,-i)$;
- $(-1)^{\binom j2}\mapsto(1,1,-1,-1)$;
- $i^j(-1)^{\binom j2}\mapsto(1,i,1,i)$.

$i^{\lvert x\cap S\rvert}$ is $\mathbb Z_4$-linear and $(-1)^{e_2(x_S)}$ is quadratic.

With $v_1,\dots,v_4$ the four functions in this order:
- $v_1+v_3=2(1,1,0,0)$, $v_2+v_4=2(1,i,0,0)$, $v_1-v_3=2(0,0,1,1)$ and $v_4-v_2=2(0,0,1,i)$;
- each point indicator is $[i\,a-b]/(i-1)$ or $[a-b]/(1-i)$ for the relevant pair $(a,b)$;
- so its coefficients on the $v$'s all have modulus $1/(2\sqrt2)$, and its $\ell^1$ weight is $\sqrt2$.

Then the coefficient of $v_b$ in $\sum_j\phi(j)\mathbf 1_{j}$ has modulus $\le4\max\lvert\phi\rvert/(2\sqrt2)$, so $A\le4\sqrt2\max\lvert\phi\rvert$ for this 4-term representation (subject to the fix of §2.1).

The remark on $k=5$ (only $j\bmod4$ is visible) is a correct diagnosis, labelled open.

**(c)** Correct.
- Write $a_j=2b_j+\epsilon_j$. Then $\omega_8^{\sum a_jx_j}=i^{\sum b_jx_j}\omega_8^{\lvert x\cap S\rvert}$, and the first factor is $\mathbb Z_4$-linear.
- So $r\le4$ and $A\le4\sqrt2$. The phrase "up to $\delta\mapsto O(\delta)$" is $\delta\mapsto4\sqrt2\,\delta$.
- Wording: "applying any number of $T$ gates" means a single diagonal layer $\bigotimes_jT^{a_j}$, not $T$ gates interleaved with other Cliffords. The text says "product phases", so this is only a gloss issue in the sentence.

**(d)** Correct.
- The number of weak compositions of $3$ into $b$ parts is $\binom{b+2}{b-1}=\binom{b+2}3$.
- A composition indicator is a product of at most $3$ one-block indicators, because the other blocks are forced to $0$ on $\Lambda_3$. So $r\le4^3$ per composition.
- The $A$ bound can be tightened to $A\le2^{3/2}\binom{b+2}3\max\lvert\phi\rvert$: each one-block indicator has weight $\sqrt2$, so a product of three has weight $\le2^{3/2}$. The stated bound, with an extra factor $64$, is valid but crude.

**Fix to the Reading after 3.3.** "Far from every phase that depends on the triple only through a partition into $\le n^{1/3}$ blocks" is off by a constant.
- $b=n^{1/3}$ gives $r\le64\binom{b+2}3\approx\tfrac{32}3n$, which is not below the threshold $r\gtrsim n^{1-o(1)}$.
- Replace with $b\le n^{1/3-\epsilon}$, or with $b\le c\,n^{1/3}$ for small $c$ together with an explicit constant in the threshold.

## 3. Proposition 1.1 (priority 3): Correct; Reading 2 Wrong in one clause

**(a) Correct.**
- 37 Prop 1.1 with $U=\emptyset$ gives $\sup_{\lvert\sigma\rvert\le1}\mathrm{cap}(W;u_\sigma)=\kappa(W)/N$.
- The sup over $f$ is attained, since the ratio is continuous on the unit sphere of the finite-dimensional $W$.
- Redefining $\sigma$ unimodularly where the optimal $f$ vanishes leaves $\langle f,u_\sigma\rangle$ unchanged. So $\mathrm{cap}(W;\psi_\sigma)\ge\kappa/N$, and the reverse inequality holds because $\lvert\sigma\rvert\le1$.
- Take the sup over the finitely many $M$-sets.

**(b) Correct.** `thm:capture` gives both directions.

**(c) Correct.** Re-derived:
- Let $t=\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y$ and $f=P_Wt$, so $\lVert f\rVert^2=\mathrm{cap}\ge1-\delta^2$.
- $\lVert f\rVert^2=\langle f,t\rangle\le\lvert Y\rvert^{-1/2}\sum_Y\lvert f\rvert$.
- Hence $\lVert f\rVert_{1,\Lambda}^2/\lVert f\rVert^2\ge\lvert Y\rvert\,\lVert f\rVert^2\ge(1-\delta^2)\lvert Y\rvert$.

**(d) Correct.**
- Embedding a state as $s\otimes\ket{0\cdots0}$ keeps it a stabilizer state.
- The two embedded supports meet at most in $0\notin\Lambda_k$ ($k\ge1$), so the layer parts are disjoint.
- Rotating $f_2$ by a unimodular constant makes the cross term $2\alpha\beta\,\mathrm{Re}(\overline{f_1(0)}f_2(0))\le0$.
- Then $(\alpha\sqrt{K_1}+\beta\sqrt{K_2})^2/(\alpha^2+\beta^2)$ is maximised at $K_1+K_2$.
- The spans may share states, but then fewer than $M_1+M_2$ states are used; $K$ is monotone in $M$.

**(e) Correct.** This is (c) applied to the embedded approximant, whose target is exactly $\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y$ with $Y=\Lambda_k([d])$.

**Readings.**
- Reading 1: Correct, using $F=\rho_k/N$.
- Reading 2: the implication "phase-blind with $a=1$ $\Rightarrow$ $\lvert Y\rvert\le C'\chi(\sigma\mathbf 1_Y)$ for all phased tiles" is Correct. The clause "a strictly stronger statement than the paper's Conjecture H" is **Wrong**. The paper's Conj H is for all states, and it implies the phased-tile statement by Lemma R1 (§1.4). It is stronger than Conj H **restricted to $D^n_k$**, and "strictly" is unproved even there.
- Reading 3: Correct.

**Lower bounds on $K$.**
- $K_n(\lfloor\binom d3/14\rfloor)\ge\binom d3$ needs $\chi(D^d_3)\le\binom d3/14$ **exactly at that $d$**.
- REPORT records the tile bound both as exact and as "$(1+o(1))$". Cite the exact version with its range of $d$, or write $K_n((1+o(1))\binom d3/14)\ge\binom d3$.
- The zoo Z2 constant $16/15$ was not re-checked here; it is cited.
- "No superlinear lower bound on $K$ is known": Correct as far as I know. Superadditivity from $K_n(1)=\rho_k$ gives only $\rho_kM$.

## 4. Propositions 4.1–4.3, 5.1 and 6.1 (priority 4)

### 4.1 Proposition 4.1: Correct
- The identity $\mathrm{cap}=a^\dagger G^{-1}a$ is standard. If $G$ is singular, first pass to a linearly independent subfamily; this only lowers $M$.
- The entrywise bound on $a_l(\sigma)$ is the same as in Lemma R1.
- $G$ is $\sigma$-independent. The conclusion "amplification beyond $M\rho_k/N$ needs $\lambda_{\min}\to0$" is exactly what the inequality says.

### 4.2 Proposition 4.2: Correct, with a scope note
**Re-derived.**
- $f=H\circ Q$ with $H$ the Fourier transform of the coefficients, which is arbitrary.
- $\lVert f\rVert^2=\sum_y\lvert H(y)\rvert^2\lvert Z_y\rvert$ and $\lVert f\rVert_{1,\Lambda}=\sum_y\lvert H(y)\rvert p_y$.
- The Cauchy–Schwarz step is as stated.
- Warning's second theorem applies to the system $q_i(x)=y_i$ ($r$ polynomials of degree $\le2$ on $\mathbb F_2^d$): a nonempty zero set has $\ge2^{d-2r}$ points.
- Hence $\kappa\le\sum_yp_y^2/\lvert Z_y\rvert\le M^22^{-d}\sum_yp_y^2\le p^2M^22^{-d}$ and $\kappa\le p$. The geometric mean gives $p^{3/2}2^{-d/2}$.
- If $S$ contains the constant form, states repeat up to sign. The bound still holds with $M=2^r$ counted with multiplicity.

**Scope.** The proposition covers clusters whose phases form an $\mathbb F_2$-**linear space** of real quadratic forms on one flat. It does not cover:
- $i^{\ell}$-twisted members ($\mathbb Z_4$-linear parts);
- non-linear sets of forms.

The claim "the Fourier / Kerdock-dual clusters of round 21" is fine, but the heading "single-flat quadratic clusters" should say "linear-space". For arbitrary sets of forms on one flat, cite 04 Thm 4.2 (refereed, polylog), which is phase-blind by 37 Prop 1.2.

### 4.3 Proposition 4.3: Correct for vertex labels; general labels are a Sketch (as labelled)
**Re-derived.**
- $F=\tfrac14\sum_{t=0}^3i^{t(\lvert x\rvert-2)}$.
- $(-1)^{q_{G_z}(x)}=(-1)^{\langle z,\sum_{e\subseteq x}u_e\rangle}$.
- Wording: the $4\cdot2^r$ spanning states are $i^{t\lvert x\rvert}(-1)^{q_{G_z}(x)}$, not "$F\cdot i^{\cdot}(-1)^{q}$". The span then contains $F\cdot H(\sum u_e)$.

**Vertex labels.**
- For $s=\lvert x\rvert\equiv2\pmod4$, both $s-1$ and $\binom s2$ are odd, so the clique sum is $\sum_{i\in x}a_i+b$.
- $U$-avoidance means $\sum_{i\in x}a_i\ne a_p+a_q$.
- The sets $x\triangle\{p,q\}$ realise every even size $\ge4$: size $\equiv0\pmod4$ from $p,q\in x$ (sizes $\ge4$), and size $\equiv2\pmod4$ from $p\in x$, $q\notin x$ (sizes $\ge6$). This assumes $m$ is large enough to place $p,q$.
- So the condition is exactly "no even set of $\ge4$ labels sums to $0$".
- A binary linear code whose nonzero words all have weight $2$ has dimension $\le2$. Two weight-2 words must share a coordinate, and the star $\{12,13,14\}$ produces $12+34$ of weight 4.
- Hence $r\ge m-3$ and $\ge2^{m-1}$ states. Correct.

**Scope.** This is an exact construction with this particular filter and this particular labelling class. "Exponentially bad, whatever $H$" is fair within that class.

### 4.4 Proposition 5.1: Correct
- $\mathbb E\sigma\sigma^\dagger=I$ for both ensembles, so $\mathbb E\,\mathrm{cap}=\mathrm{tr}(P_\Lambda P_V)/N\le M/N$.
- Hanson–Wright applies to bounded, independent, mean-zero entries (for the circle, apply it to the real and imaginary parts or use the complex version), with $\lVert Q\rVert\le1$ and $\lVert Q\rVert_F^2\le M$.
- There are $2^{n^2/2+O(n)}$ stabilizer states, and $t=CMn^2$ beats the union bound.
- The consequence $\chi_\delta\ge(1-\delta^2)N/(Cn^2)$ is linear at $k=3$, as stated.

### 4.5 Proposition 6.1: Correct; the §6 "Answer" paragraph needs fixes
**The proposition.** Correct: Lemma 2.2 with $\lvert Y\rvert$ in place of $N$, and $\kappa\ge\lVert f\rVert_{1,\Lambda}^2$ trivially. The consequence $\lvert Y\rvert\le C\rho_k\Phi_YM^{2a}$ is Correct.

**Answer 1, "$\kappa\le C'M^{2a}$".**
- Correct for the optimal $\kappa$-vector **if it has $\Phi=O(1)$**, using $\lVert f\rVert_{1,\Lambda}^2\le\lvert Y\rvert$.
- The hypothesis is the **capture-form** plain conjecture for sub-targets, $\mathrm{cap}_{M'}(\lvert Y\rvert^{-1/2}\mathbf 1_Y)\le CM'^a\rho_k/\lvert Y\rvert$, at the constant capture level $1/\Phi$.
- "Under Conjecture H ($a=1$)" is wrong as a citation: Conj H is exact-rank and says nothing about capture at level $1/\Phi<1$. Replace with "under the capture-form conjecture with $a=1$".

**Final sentence, $k=5$.** It concludes "$\chi_\delta(D^n_5)\le n^{4+o(1)}$ at constant capture, contradicting Conjecture H at $k=5$". This is **Wrong as stated.** What follows is only:
$$\mathrm{cap}_{M^2}(\lvert Y\rvert^{-1/2}\mathbf 1_Y)\ \ge\ 1/\Phi\quad\text{with }\lvert Y\rvert\approx M^{5/2}.$$
- This concerns a **sub-target** $Y$, not $D$.
- It holds at **capture level $1/\Phi$**, not $1-\delta^2$ with $\delta$ small. It gives $\chi_{\sqrt{1-1/\Phi}}(\lvert Y\rvert^{-1/2}\mathbf 1_Y)\le M^2$, with an error close to $1$ when $\Phi$ is large.
- It contradicts the capture-form conjecture for sub-targets at $a<5/4$. It contradicts neither Conj H nor a rank bound for $D^n_5$.

Suggested replacement: "... forces plain sub-target capture at exponent $\ge5/4$, contradicting the capture-form conjecture ($a=1$) at $k=5$."

## Hand-back

### Verdicts
| item | verdict |
|---|---|
| Lemma 2.1, Lemma 2.2, remarks | Correct |
| Thm 2.3, robust and exact, sub-targets | **Correct**. The window $\delta\lesssim N^{-1/4}$ is necessary for this argument: the spike example shows it. |
| Cor 2.4 | **Correct after fixes**: (A) $\tfrac12\beta_D^{\rm const}\le\beta_{\rm pb}\le\beta_D^{\rm small}$; (B) the $k=5$ bullet needs the *robust* hypothesis $\chi_{\delta_0}(D^n_5)\ge n^{4+\epsilon}$, since exact Conj H does not supply it, while the exact analogue follows from the exact form; (C) "not consistent for $k\le4$" should read "silent for $k\le4$" |
| Prop 1.1 (a)–(e) | Correct |
| Reading 2 after 1.1, "strictly stronger than the paper's Conj H" | **Wrong**: the phased-tile statement is implied by Conj H (Lemma R1) |
| Lower bounds on $K$ | Correct up to citing the exact tile bound with its range of $d$ |
| Prop 3.1 | Correct after fix: state it for any representation $(r,A)$, not only minimal-length ones |
| Prop 3.2 | Correct |
| Prop 3.3 (a)–(d) | Correct (all value vectors and coefficients recomputed). The $A$ in (d) can be tightened to $2^{3/2}\binom{b+2}3\max\lvert\phi\rvert$. The Reading's "$\le n^{1/3}$ blocks" should be $n^{1/3-\epsilon}$. |
| Prop 4.1 | Correct |
| Prop 4.2 | Correct; the scope is linear spaces of real quadratic forms on one flat |
| Prop 4.3 | Correct (vertex labels); Sketch (general), as labelled; one wording fix |
| Prop 5.1 | Correct |
| Prop 6.1 | Correct |
| §6 Answer 1 and the final $k=5$ sentence | **Correct after fixes / Wrong as stated**: the conclusion concerns a sub-target at capture level $1/\Phi$. It contradicts the capture-form conjecture, not Conj H and not a rank bound for $D^n_5$. |

### New result (Proved, §1.4): fidelity transfer
**Lemma R1.** $F(\psi_\sigma)\le F(D)=\rho_k/N$ for every $\lvert\sigma\rvert\le1$, and $F(\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y)\le\rho_k/\lvert Y\rvert$ for $Y\subseteq\Lambda_k$.

Hence, under the paper's Conjecture H (all states):
- every phased layer has $\chi\ge cN/\rho_k$, and $\chi_\delta\ge c(1-\delta)^2/(\sqrt{\rho_k/N}+\delta)^2$;
- so $\beta_{\rm pb}=k$ at $\delta\lesssim N^{-1/2}$, and $k/2$ at $\delta\approx N^{-1/4}$, matching squaring.

The value of Thm 2.3 is that it needs **only** a bound on $D$ itself, not a conjecture about all states. The barrier of Q 6.2 lives exactly in the gap between "a bound true for $D$" and "a bound true for all states of fidelity $\le F(D)$". Any fidelity-shaped conjecture already covers phased layers.

### Best exponent
Unchanged; no new lower bound on $\chi_\delta(D^n_k)$.

### Next steps
1. 42 should apply fixes A–C, the Reading 2 fix, the §6 fixes and the Prop 3.1 definitional fix. All are local.
2. The most useful open item from 42 is a transfer with exponent loss $<2$ that uses only $D$-information. Lemma R1 shows the loss disappears if one assumes a fidelity-type statement, so any such transfer must exploit something between "$D$ only" and "all states of small fidelity". For example: a bound for all **flat-modulus** targets on $\Lambda_k$, which is exactly the class $\{\psi_\sigma\}$.
3. $r_\Lambda(\omega_8^{\lvert x\cap S\rvert})$ on $\Lambda_5$ remains open, as 42 says.
