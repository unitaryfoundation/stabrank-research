# Route 15: adversarial referee of the round-18 README

Started 2026-09-19. Hand checks only, no computation.

**Plan.** Go through `README.md` claim by claim: Prop 1.1 (normal form, ancilla count), Lemma 2.1 (Galois span, support corollary), Lemma 2.2 (peeling), Lemma 2.3 (every case, recompute projections and supports), Lemma 3.1, Lemma 3.2 (incl. Lemma R of `round16-ideas/20-b6-candidate.md` and the gluing claim for $Z^A$), Theorem 3.3, Corollary 3.4 and the Fibonacci kill (source/range of $\chi(m)\ge\chi(m-2)+1$), the $n=6$ table, entry 4 cheap-$Q$ facts. Mark each CORRECT / FIXABLE / WRONG.

## 2026-09-19, entry 1: Section 1 (framework, table)

**Prop 1.1 and normal form: CORRECT (97%).** A bipartite stabilizer state on $m+n$ qubits is local-Clifford equivalent to $p$ Bell pairs times $\ket0$'s (Fattal et al.). Reading the Choi state as a map gives $F(v)=C_B\big((\bra{0^{m-p}}C_A^{T}v)\otimes\ket{0^{n-p}}\big)$. So $k=m-p$, the ancilla count is $n-p=n-m+k\ge d$, and $C_A^T$ is Clifford. The recursion and the rate are standard. The special cases are right: an image of $T$ is a pair $a+\omega\mu Pa$ (for $k=0$) or one stabilizer state (for $k=1$); QPG is $\{4,4,4\}$.

**Weights: CORRECT.** $3^{-d/4}=0.760,0.577,0.439,0.333,0.253,0.192,0.146$.

**$\lambda$ column: three entries WRONG (minor; no winner changes status).** I bracketed each root by hand at two nearby values of $\lambda$:
- $\{1,6\}$: at $\lambda=1.3$ the sum $\lambda^{-1}+\lambda^{-6}=0.769+0.207=0.976<1$, so the root lies below $1.3$. At $1.285$ the sum is $0.7782+0.2221=1.0003$. So $\lambda\approx1.285$ and $\alpha\approx0.362$, not $1.300/0.379$.
- $\{5,5,6,6\}$: the sum is $1.032$ at $1.281$ and $0.994$ at $1.29$. So $\lambda\approx1.289$ and $\alpha\approx0.366$, not $1.281/0.357$.
- $\{4,5,6,6\}$: the sum is $1.010$ at $1.306$ and $0.9945$ at $1.31$. So $\lambda\approx1.309$ and $\alpha\approx0.388$, not $1.306/0.385$.
- Rechecked and correct: $\{2,4\}$ $0.347$, $\{4,4,5\}$ $1.2907/0.368$, $\{3,5,5\}$ $1.298/0.376$, $\{3,4,6\}$ $1.304/0.383$, $\{5,5,5,6\}$ $1.304/0.383$, $\{5,5,5\}$ $0.317$, $\{4,5,5\}$ $1.267/0.342$. All weight sums are correct.

**Completeness of the $n=6$ table: FIXABLE (three patterns missing, all dead).** I enumerated all multisets with $\sum3^{-d/4}<1$ and $\sum\chi(6-d)\ge6$, using ranks $\chi(6-d)=6,4,3,2,2,1$ for $d=1..6$. Three are missing from the table:
- $\{1\}$: weight $0.760$, rank $6$. Killed by 2.5, since the complement is $0$.
- $\{2,5\}$: weight $0.830$, rank $4+2$, $\alpha\approx0.307$. Killed by 2.5 and 3.4, since the $d=2$ complement is $2$.
- $\{3,3\}$: weight $0.877$, rank $3+3$, $\alpha=1/3$. It **survives Cor 2.5**, whose threshold is 3, so the entry-2 list "leaves $\{4,4,5\},\{3,5,5\},\{3,4,6\},\{4,5,6,6\}$" was incomplete. Cor 3.4 kills it, since the complement is $3<4$.

The final open list at $n=6$ is unchanged. The $n=5$ claim is CORRECT: the maximum rank sum over winning patterns is $5$, from $\{2,4\}$ and $\{4,4,5\}$.

## 2026-09-19, entry 2: Section 2 (Lemmas 2.1-2.3)

**Lemma 2.1: CORRECT (97%).**
- A stabilizer state is a scalar times a vector with entries in $\{0,\pm1,\pm i\}$, so $W$ is spanned by $\mathbb Q(i)$-vectors. Choose a basis among the terms. The coordinates of $v$ are unique, and by Cramer's rule they lie in $\mathbb Q(\omega)$. Since $[\mathbb Q(\omega):\mathbb Q(i)]=2$, the componentwise split into $\mathbb Q(i)$ and $\omega\,\mathbb Q(i)$ parts is unique.
- Part 2: $r=1$ is excluded by independence. For $r=2$ the argument is right: $\alpha\beta\ne0$ and the supports are disjoint, so the support of each $s_k$ is the disjoint union.
- **Caveat.** The hypothesis "neither part is a stabilizer ray" is needed exactly where a support size is a power of 2, namely $32$ in the $a=0$ case. I checked that case independently, below.

**Lemma 2.2: CORRECT.** $\bra p_i\Pi_{\sigma Q}=\bra p_i\otimes\Pi_{\sigma\varepsilon Q'}$. The overlap $\langle p\vert T\rangle$ is $1$, $\omega$, $1\pm\omega$ or $1\mp i\omega$, never $0$. "Either sign" needs at least one peeled support site, which holds because $S$ is a proper subset of the support.

**$K$: CORRECT.** $KT=\tfrac1{\sqrt2}\big(\omega(1-i)\ket0+(1+i)\ket1\big)=T$, $KXK=Y$, $KZK=-Z$.

**Lemma 2.3: CORRECT (95%). I recomputed every amplitude.**
- **Odd $b$.** $\Pi_{+Z^6}\Pi_{\sigma Q}=\tfrac12(\Pi_{+Z}+\sigma Q\,\Pi_{-Z})$, so it sends $\mathrm{cat}_6$ to $\tfrac12\mathrm{cat}_6$. This gives $\ge3$.
- **$a=6$.** $\chi(D_6)=\chi(\mathrm{cat}_6)$ via $K_1$.
- **$a=4$.**
  - $\Pi_{+XX}T^{\otimes2}=\tfrac{1+i}2\Phi^++\omega\Psi^+$ and $\Pi_{-XX}T^{\otimes2}=\tfrac{1-i}2\Phi^-$. Both check out.
  - $\bra{00}_{56}$ gives $\tfrac{1\pm i}2\mathrm{cat}_4+\omega\tfrac{1\mp i}2D_4$. Lemma 2.1 then gives $\ge\chi(4)=4$.
- **$a=2$.** The split is correct with $\mathrm{cat}^o_n=iD_n=\sum_{\rm odd}i^{(\lvert x\rvert+1)/2}\ket x$.
  - Using $X^{\otimes4}\mathrm{cat}_4=-\overline{\mathrm{cat}_4}$: $\Pi_+\mathrm{cat}_4$ has amplitudes $(0,i,0)$ on $\lvert x\rvert/2=0,1,2$, which is $iD^4_2$, and $\Pi_-\mathrm{cat}_4$ has $(1,0,-1)$.
  - $\mathrm{cat}^o_4$ is $i$ on weight 1 and $-1$ on weight 3. So $\Pi_+\mathrm{cat}^o_4=\tfrac{i-1}2O_4$ and $\Pi_-\mathrm{cat}^o_4=\tfrac{1+i}2(D_1-D_3)$.
  - $v_1$ picks up the coefficient $-i\cdot\tfrac{i-1}2=\tfrac{1+i}2$, as stated.
  - Supports: $2\cdot6+2\cdot8=28$ and $2\cdot8+2\cdot2=20$. With the sign swapped they are $20$ and $28$. All correct.
- **$a=0$.**
  - $X^{\otimes6}\mathrm{cat}_6=-i\,\overline{\mathrm{cat}_6}$. $\Pi_+\mathrm{cat}_6=\tfrac{1-i}2(1,-1,-1,1)$ and $\Pi_-\mathrm{cat}_6=\tfrac{1+i}2(1,1,-1,-1)$.
  - $X^{\otimes6}D_6=-\overline{D_6}$. $\Pi_+D_6=iD^6_3$ and $\Pi_-D_6=D^6_1-D^6_5$. Supports $52$ and $44$.
  - The identification with $E_6,K_6$ holds if $E_6$ is the uniform even vector and $K_6$ is $(-1)^{\lvert x\rvert/2}$. That choice also reproduces the QPG identity on all four classes.
  - **Independent proof that $(1,-1,-1,1)$ and $(1,1,-1,-1)$ are not stabilizer rays.** Suppose the support is the even code, the phase is quadratic, and $f(0)=1$, $f(\text{wt }2)=c$, $f(\text{wt }4)=d$. The second-difference form $B$ is bilinear. Then
  $$B(e_{12},e_{34})=B(e_{12},e_{23})+B(e_{12},e_{24})=0,$$
  so $d=c^2$. Both patterns violate this.

## 2026-09-19, entry 3: Section 3

**Lemma 3.1: CORRECT (98%).** $\bra{00}X_jX_k=\bra{11}$ and $\langle11\vert T^{\otimes2}\rangle=\omega^2=i$. $(I+iQ_r)/\sqrt2=e^{i\pi Q_r/4}$ is Clifford. $Y$-sites go to $X$-sites under $K$ with no sign change. The closing remark about $Z$-type and mixed site pairs is unproved; it is not load-bearing.

**Lemma R (route 20): CORRECT (95%). Hypotheses hold.**
- It needs weight $1\le w\le n-1$, so that a site $k$ outside the support exists.
- $\varphi\perp Q_jT$ gives $\langle\varphi\vert T\rangle\ne0$. Otherwise $T$ would be an eigenvector of $Q_j$.
- $\varphi$ is a Clifford image of $T$: the 12-point orbit is closed under negation.
- The bilinear Bell pairing gives $\langle\varphi\vert\cdot\rangle$ on site $j$.

**Gluing for $Z^A$: CORRECT but redundant.** $\bra{00}$ gives $\mathrm{cat}_{a-1}$, and $-i\bra{11}$ gives $-i\omega\,\mathrm{cat}^o_{a-1}=\omega D_{a-1}$. The case $1\le a<n$ has weight $<n$, so Lemma R already covers it. Gluing even gives $\ge\chi(n-1)$.

**Lemma 3.2: CORRECT as stated, but NOT SHARP. The second exception is spurious.** New claim, proved here by hand:

> **Lemma 3.2'.** For a full-weight $Q$ with exactly one $X/Y$ site, $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-1)$. So the only exception in Lemma 3.2 is $\pm Z^{\otimes n}$.

*Proof.* Use $K$ to reduce to $Q=Z^{\otimes(n-1)}X_n$. We have $Z^{\otimes(n-1)}T^{\otimes(n-1)}=\mathrm{cat}_{n-1}-\omega D_{n-1}$ and $XT=\omega\bar T$. With $T+\omega\bar T=(1+\omega)(\ket0+\ket1)$ and $T-\omega\bar T=(1-\omega)(\ket0-\ket1)$,
$$\Pi_{+Q}T^{\otimes n}=\tfrac12\big[(1+\omega)A+(\omega-i)B\big],\qquad A=\mathrm{cat}_{n-1}\otimes(\ket0+\ket1),\ \ B=D_{n-1}\otimes(\ket0-\ket1).$$
- The Galois parts are $A-iB$ and $A+B$. Their determinant is $1+i\ne0$, so the Galois span is $\mathrm{span}(A,B)\ni A+\omega B$.
- Apply $H_n$, then CNOTs from every other qubit onto qubit $n$. This takes $A+\omega B$ to $\sqrt2\,(\mathrm{cat}_{n-1}+\omega D_{n-1})\otimes\ket0=\sqrt2\,T^{\otimes(n-1)}\otimes\ket0$.
- For $\sigma=-$, $\ket\pm$ swap and the coefficients become $(1-\omega)$ and $(\omega+i)$. The Galois parts are $A'+iB'$ and $-A'+B'$, with determinant $1+i$. Lemma 2.1 gives $\ge\chi(n-1)$. $\square$

At $n=6$ this gives $\ge6=\chi(5)$. That is tight: the display is a sum of two rank-3 pieces.

Consequences:
- **Theorem 3.3 part 2** can be restated as: if $A$ is fixed by a signed Pauli other than $\pm Z^{\otimes n}$, then $\chi(B)\ge\chi(n-2)$; for $\pm Z^{\otimes n}$ the bound is $c_n$.
- The README's part 2 ("$\ge c_n$") is fine only because $c_n\le\chi(n-2)$ happens to hold for $3\le n\le8$, from the known values. For general $n$ it should read $\ge\min(c_n,\chi(n-2))$. With 3.2' this is moot.
- Cor 3.4 simplifies: a $d=1$ term needs a complement $\ge\chi(n-2)$ unless its check is $\pm Z^{\otimes n}$.
- Entry 4's bullet "everything else gives $\ge4$" was **not** justified by Lemma 3.2 as written. That lemma only gives $\ge3$ for $Z^5X$ and contradicts the bullet. The bullet is now **true** by 3.2'.

**Theorem 3.3 part 1: CORRECT (95%).** I rechecked the product table:
- $Z^n\cdot E_2(j)$ has weight 1.
- $E_2(j)\cdot E_2(k)$ with $j\ne k$ has weight 2 with $b=2$.
- The same site with $X$ and $Y$ gives $Z_j$.

So among $Q_1,Q_2,Q_1Q_2$ at most two are exceptions, and the other one works with its induced sign. With 3.2' the proof is even shorter.

**Corollary B (the source of $\chi(m)\ge\chi(m-2)+1$): CORRECT for $m\ge3$.** A term's Lagrangian has dimension $m$. The kernel of restriction to qubit 1 has dimension $\ge m-2\ge1$, which gives an element of weight between $1$ and $m-1$. Kill that term with it and apply Lemma R.

**Fibonacci kill at every $n$: CORRECT (93%).**
- For $n\ge5$ we need $\chi(n-4)\ge\chi(n-2)$, which Cor B at $m=n-2\ge3$ rules out.
- For $n=4$ we have $\chi(0)=1<\chi(2)=2$ directly.
- For $n<4$ the pattern does not exist.

**"Two-term patterns with both $d\ge2$ are dead": WRONG in general.** The bound needs $\chi(n-d_i)\ge\chi(n-2)$ for both terms. That fails for $d\ge4$ by Cor B, but **not for $d=3$ on a plateau $\chi(n-3)=\chi(n-2)$**. The winning two-term pattern $\{3,3\}$, with $\alpha=1/3$, therefore survives Cor 3.4 at:
- **$n=4$**, since $\chi(1)=\chi(2)$. It is killed there by $\nu(T^{\otimes4})=3$ (round 13), because images of $T$ are units.
- **$n=8$**, since $\chi(5)=\chi(6)=6$. Here $T^{\otimes8}=F_1(T^{\otimes5})+F_2(T^{\otimes5})$ passes the counting test ($12\ge\chi(8)$, and $\chi(8)\le12$ is known) and Theorem 3.3 (tight, $6\ge6$). **It is not excluded by anything in the README.**
- On any later plateau $\chi(n-3)=\chi(n-2)$, e.g. if $\chi(7)=\chi(8)$.

Corrected claim: two-term patterns with both $d\ge2$ are dead except $\{3,3\}$ at sizes with $\chi(n-3)=\chi(n-2)$.

Similarly, at $n=8$ the three-term pattern $\{3,4,6\}$ passes the counting test ($6+4+2=12$) and every complement test ($6,8,10\ge6$). The heuristic "$d\ge4$" is only asymptotic. The plateau $\chi(5)=\chi(6)$ is where these tools lose their bite.

## 2026-09-19, entry 4: $n=6$ table after Section 3, and entry 4's cheap-$Q$ facts

**Updated $n=6$ table: CORRECT.** I recomputed every complement at the thresholds $\chi(4)=4$ for $d\ge2$ and $c_6=3$ for $d=1$:
- killed: $\{2,6,6\}$ (complement 2), $\{3,4,6\}$ (3), $\{3,5,6\}$ (3), $\{2,4\}$ (2), $\{1,6\}$ (1);
- also killed: the missing $\{2,5\}$ (2), $\{3,3\}$ (3) and $\{1\}$ (0);
- $\{5,5,5\}$, $\{5,5,6,6\}$ and $\{5,5,5,6\}$ pass 3.4 but have at most 4 units, so $\nu(T^{\otimes6})\ge5$ kills them;
- survivors: $\{4,5,5\}$ with complements $4,4$; $\{4,4,5\}$ with $4,4$; $\{3,5,5\}$ with $4,5$; $\{4,5,6,6\}$ with $4,4,5$.

**Entry 4 facts:**
- **Weight 1: CORRECT.** $\lvert p\rangle\otimes T^{\otimes5}$ has rank 6. The conclusion holds for **all four** survivors, since every complement is $\le5<6$, not just $\{4,5,5\}$ and $\{4,4,5\}$.
- **"No term is a product across any qubit": FIXABLE overclaim.** A term such as $T_1\otimes F'(T^{\otimes(m-1)})$ is a product with no weight-1 stabilizer. Correct statement: no term has a weight-1 element in its stabilizer group, i.e. no term factors off a one-qubit **stabilizer** state.
- **$ZZ$ and $(XX,-)$: CORRECT.** Rank exactly 4.
- **$(XX,+)$: CORRECT.** $\varphi\propto\Phi^++\sqrt2\Psi^+$. $\mathrm{CNOT}_{12}$ maps it to $\ket+\otimes(\ket0+\sqrt2\ket1)$, so the open question is about the 1-qubit state $\ket0+\sqrt2\ket1$. Its Bloch vector is $(2\sqrt2/3,0,-1/3)$, which is not in the $T$ orbit.
- **$ZX$: CORRECT.** On the code $\{\ket{0+},\ket{1-}\}$ the amplitudes are $(1+\omega)$ and $(\omega-i)=\omega(1-\omega)$. The ratio is $\omega\cdot(-i\tan\tfrac\pi8)=\bar\omega\tan\tfrac\pi8$. So the logical state is $\cos\tfrac\pi8\ket0+\bar\omega\sin\tfrac\pi8\ket1$, and its Bloch vector is $(\tfrac12,-\tfrac12,\tfrac1{\sqrt2})$, as claimed. The $-$ sign gives the antipode $(-\tfrac12,\tfrac12,-\tfrac1{\sqrt2})$, which is Clifford-equivalent to it via a $\pi$-rotation about $(1,1,0)/\sqrt2$. $K$ reduces the $Y$-containing weight-2 checks to these classes.
- **Full weight: conclusion CORRECT; the cited proof was a GAP.** Lemma 3.2' closes it.
- **Absorption question:** labelled open and correctly flagged as unproved; no error. The counterexample $\chi(T\otimes T)=\chi(T)$ is right.

## Verdict

| item | mark | conf. |
|---|---|---|
| Prop 1.1, normal form, ancillas $\ge n-m$ | CORRECT | 97% |
| weights; $\lambda$ for $\{1,6\},\{5,5,6,6\},\{4,5,6,6\}$ | weights CORRECT; three $\lambda$ WRONG (minor) | 90% |
| $n=6$ enumeration | FIXABLE: $\{1\},\{2,5\},\{3,3\}$ missing (all dead) | 90% |
| Lemma 2.1, 2.2, 2.3 (every amplitude and support) | CORRECT | 95% |
| Lemma 3.1, Lemma R, $Z^A$ gluing | CORRECT | 95% |
| Lemma 3.2 | CORRECT but weak: 3.2' removes the $b=1$ exception ($\ge\chi(n-1)$) | 90% |
| Theorem 3.3 | part 1 CORRECT; part 2 needs $\min(c_n,\chi(n-2))$, moot after 3.2' | 92% |
| Fibonacci kill, all $n\ge4$ (Cor B for $m\ge3$) | CORRECT | 93% |
| "two-term, both $d\ge2$, dead" | WRONG: $\{3,3\}$ ($\alpha=1/3$) survives at plateaus; open at $n=8$ | 90% |
| entry-4 cheap-$Q$ facts, Bloch vectors | CORRECT; "product" claim FIXABLE; full-weight bullet needed 3.2' | 90% |

**Small computation that would settle the new gap:** is $T^{\otimes8}=F_1(T^{\otimes5})+F_2(T^{\otimes5})$ possible? Equivalently: do two stabilizer maps, each with $\ge3$ ancillas and all checks tight at rank 6, work?
