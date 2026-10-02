# 06: referee report on 04-fourier.md

**Status (2026-09-27): done.** Lemma 3.1, Lemma 4.1, Thms 4.2 and 4.3, Lemmas 5.1 and 5.4, Prop 5.5: Correct. Cor 5.2 and Prop 5.3: Correct after fixes. Prop 6.1/6.2: the "$o(1)$" threshold is Wrong (fix: $k\log_2n+a\log_2M$). Remark 2.4 is overstated. New: $O_k(N^k)$ for arbitrary single-flat clusters.

Scope: Lemma 2.1 and Cor 2.2 were verified by the coordinator and are not re-refereed. Section 1 and section 7 are only spot-checked. Verdict scale: Correct / Correct after fixes / Gap / Wrong.

---

## 1. Lemma 3.1 (Warning point capture for phase groups): **Correct**

**Step 1 (span = fibre functions).** $y\mapsto\chi_y$, with $\chi_y(\omega)=\omega(y)$, is well defined as a map $A\to\widehat\Gamma$, because the group law is pointwise multiplication, so $\chi_y(\omega\omega')=\chi_y(\omega)\chi_y(\omega')$. The characters of $\widehat\Gamma$ are the evaluations $c\mapsto c(\omega)$, $\omega\in\Gamma$ (Pontryagin duality), and they span $\mathbb C^{\widehat\Gamma}$. So for any $f:\widehat\Gamma\to\mathbb C$, $f(\chi_y)=\sum_\omega\hat f(\omega)\omega(y)$ lies in $\mathrm{span}(\Gamma)$. Conversely every $\omega$ is the function $y\mapsto\chi_y(\omega)$ of $\chi_y$. Hence $\mathrm{span}(\Gamma)=\{f\circ\chi\}$ exactly, i.e. the functions constant on the fibres $Z_c$. With orthonormal basis $\mathbf 1_{Z_c}/\lvert Z_c\rvert^{1/2}$, $P_V\delta_x=\mathbf 1_{Z}/\lvert Z\rvert$ for $Z=Z_{\chi_x}$, so $c_V(x)=1/\lvert Z\rvert$. ✓

**Intrinsic coordinates.** The step uses that a Clifford phase on $A=a+U$, written in coordinates $y\in\F_2^d$ of $A$, is again $c\cdot i^{\ell'(y)}(-1)^{q'(y)}$. This holds: each ambient bit $x_i$ is an $\F_2$-affine function of $y$, and its integer lift satisfies $\widetilde{u\oplus v}=u+v-2uv$, so a $\Z_4$-linear form becomes $\Z_4$-linear plus $2\cdot$quadratic plus a constant. Worth one sentence in 04. ✓

**Steps 2–3 (degrees).** $\omega^4\equiv1$, so $\Gamma\cong\Z_2^a\times\Z_4^b$. Fix a basis adapted to this decomposition. $\chi_y$ is determined by the values on the basis. Let $e(y)=\ell(y)+2q(y)\bmod4$ with $\ell(y)=\sum_ia_iy_i$. Then:
- low bit $=\sum_{a_i\ \rm odd}y_i$;
- high bit $=e_2\big((y_i)_{a_i\ \rm odd}\big)+\sum_i\lfloor a_i/2\rfloor y_i+q(y)$. Write $\sum_ia_iy_i=S+2T$ with $S=\sum_{\rm odd}y_i$; bit 1 of $S$ is $e_2$ of those $y_i$ (Lucas), and bit 1 of $S+2T$ is $\mathrm{bit}_1(S)+T\bmod2$. ✓
- An order-2 element is $\pm1$-valued. Then $\ell\bmod2$ is constant, so all $a_i$ are even and only the degree-2 equation remains. (If the element carries a global phase, the equation is shifted by a constant; the degree is unchanged.) ✓

Degree sum $\le2a+3b=2\log_2N-b\le2\log_2N$. ✓

**Step 4 (Warning).** Warning's second theorem: a nonempty common zero set over $\F_q$ of polynomials in $d$ variables with degree sum $\Delta<d$ has $\ge q^{d-\Delta}$ points (trivially true for $\Delta\ge d$). The fibre contains $x$, so it is nonempty, and $\lvert Z\rvert\ge2^{d-2\log_2N}$. ✓

**Sharpness check.** On $\F_2^2$, $\omega=(-1)^{1+(1+y_1)(1+y_2)}$ equals $+1$ at $y=0$ and $-1$ elsewhere. So $\Gamma=\{1,\omega\}$ gives $\tfrac12(1+\omega)=\delta_0$, and the fibre of $0$ is $\{0\}$: $c=1=N^22^{-d}$. Tensor powers give $N=2^t$, $d=2t$, $c=1$. ✓ The degree count is tight here: one quadratic equation, $2^{2-2}=1$.

**Small $\Z_4$ test.** $d=1$, $\Gamma=\{i^{jy}\}_{j<4}$, $N=4$: the fibres are singletons, $c=1\le16/2$. The bound holds with room, as expected, since $b>0$.

**Remarks (not errors).**
1. The same proof covers a *coset* $\omega_0\Gamma$ (the span is multiplied by the unimodular $\omega_0$, and point capture is unchanged). It also covers any subset $S\subseteq\Gamma$, with $N$ replaced by $\lvert\langle S\rangle\rvert$.
2. **Unconditional strengthening (Proved here).** For *any* set $S$ of $N$ Clifford phases on $A$, with no group hypothesis, $\mathrm{span}(S)$ consists of functions of $y\mapsto(\omega(y))_{\omega\in S}$. Each fibre is cut out by $\le N$ degree-1 and $N$ degree-2 equations, so $c_V\le2^{3N-d}$ (compare route 40's $2^{4N-d}$). With Lemma 4.1, **every single-flat cluster of $N$ states has $\binom nk\mathrm{cap}\le(\max(d_k,6N)+1)^k=O_k(N^k)$**:
   - if $d\le\max(d_k,6N)$, use $D(d)\le(d+1)^k$;
   - otherwise $2^{3N-d}(d+1)^{2k}\le2^{3N-d/2}<1$.

   So Theorem 4.3(a) holds with **no group or R5 hypothesis** for clusters of size $N_i=O(\mathrm{polylog}\,n)$, at cost $O_k(N_i^k)$ instead of $O_k(\log^kN_i)$. It is useless for large clusters, but it removes the hypothesis in the regime where most small components live.

---

## 3. Lemma 4.1 (layer capture from point capture): **Correct**

- $V\subseteq L^2(A)$, so $\mathbf 1_{A^c}\psi\perp V$ and $P_V\psi=\binom nk^{-1/2}P_V\mathbf 1_{L_A}$. ✓
- $\lVert P_V\mathbf 1_{L_A}\rVert\le\sum_{x\in L_A}\lVert P_V\delta_x\rVert\le\lvert L_A\rvert\sqrt\gamma$, and $\lVert P_V\mathbf 1_{L_A}\rVert^2\le\lVert\mathbf 1_{L_A}\rVert^2=\lvert L_A\rvert$. ✓
- Lemma 2.1 gives $\lvert L_A\rvert\le D(d)$. ✓

The author's warning that the triangle inequality is lossy is accurate. It costs a factor $\lvert L_A\rvert$ over the orthogonal case, and that is harmless only because $\lvert L_A\rvert$ is polynomial in $d$.

## 4. Theorem 4.2 (single-flat cluster amplification is polylog): **Correct** (groups: $C_0=1$; post-R5: $C_0=4$ via §2 above)

Arithmetic check, with $T=\max(d_k,4\log_2(N+1)+2\log_2C_0)$:
- $D(d)=\sum_{j\le k}\binom dj\le\sum_{j\le k}d^j/j!\le\sum_j\binom kjd^j=(d+1)^k$. ✓
- $d\le T$: $\binom nk\mathrm{cap}\le(T+1)^k=g_k(N)$. ✓
- $d>T$: $d\ge d_k$, so $(d+1)^{2k}\le2^{d/2}$, and
$$C_0N^2D(d)^22^{-d}\le C_0N^22^{-d/2}<C_0N^22^{-T/2}\le C_0N^2(N+1)^{-2}C_0^{-1}<1\le g_k(N).$$ ✓
- Units: $F=\rho_k\binom nk^{-1}$, so $\binom nk^{-1}=F/\rho_k$. ✓

**Adversarial checks.**
1. *All characters on $A$* ($N=2^d$, a group): $V=L^2(A)$ and $\binom nk\mathrm{cap}=\lvert L_A\rvert\le D(d)\le(d+1)^k$, while $g_k(2^d)\ge(4d)^k$. Consistent.
2. *The $\delta_0$ gadget tensored* ($N=2^t$, $d=2t$, $c(0)=1$): if $A$ is positioned so that $0\in A$ is a layer point (translate so the gadget's spike sits on $L_A$), capture is $\ge\binom nk^{-1}$, which is $\le g_k$. Consistent. Spikes at *all* layer points of $A$ at once would need the span to contain all $\delta_x$, $x\in L_A$. The bound says this costs $2^d\lesssim N^2$, i.e. $\lvert L_A\rvert\le D(2\log_2N)$. Consistent with the mechanism paragraph.
3. *Kerdock-dual clusters* (round 21): common support, pure-$Z$ pairs, post-R5 (route 70, Thm 17.1 bullet 4). Covered with $C_0=4$. They are not evidently phase groups: Fourier transforms of the Kerdock phases carry roughly the inverse forms, and I see no reason for those to be closed under products. So the post-R5 branch is what covers them. It is good that 04 has both branches.

**Wording fix.** The mechanism paragraph says "the partial Gauss sum ... is not needed on the layer". That is proved only for **single-flat** clusters (and the §5 special families). For multi-flat components the Gauss-sum question is exactly the residual 04 isolates. Scope the sentence accordingly.

## 5. Theorem 4.3 (overlap-component class): **Correct**

**Orthogonality.** Components are defined by *support intersection*. States in different components have disjoint supports, so every cross inner product is $0$. Hence $V=\bigoplus_iV_i$ with the $V_i$ mutually orthogonal, $P_V=\sum_iP_{V_i}$, and $\mathrm{cap}(V)=\sum_i\mathrm{cap}(V_i)$ exactly. ✓
- The worry "components are defined by overlaps, so do they really add?" is unfounded. Even if the graph were defined by *nonzero inner product*, spans of different components would still be orthogonal, since all cross inner products vanish; additivity would hold too. It is only the per-component bounds that need the support-based definition: (a) needs every state meeting $A$ to be in the cluster, and (b) uses the support union.

**Per-type bounds.**
- (a) Theorem 4.2. ✓
- (b) $\binom nk\mathrm{cap}(V_i)\le\lvert\Lambda_k\cap\bigcup_{l\in K_i}A_l\rvert\le N_iD(d_{\max})$ (Cor 2.2 plus Lemma 2.1). ✓
- (c) Two distinct stabilizer states have $\lvert\langle s_1,s_2\rangle\rvert\le2^{-1/2}$, so the Gram has $\lambda_{\min}\ge1-2^{-1/2}$. Then $\mathrm{cap}\le\sum_j\lvert\langle s_j,\psi\rangle\rvert^2/\lambda_{\min}\le2F/(1-2^{-1/2})$. In units $\binom nk\mathrm{cap}\le2\rho_k/(1-2^{-1/2})\approx6.83\rho_k$. ✓ For a size-1 component the bound is $\rho_k$.

**Bookkeeping for the corollary.** Per term, a component contributes $\le\max(g_k(N_i)/N_i,D(d_{\max}),3.42\rho_k)\le\max(g_k(M),D(d_{\max}),7\rho_k)$, using $g_k(N_i)\le g_k(M)\le N_ig_k(M)$. Summing over at most $M$ terms: $1-\delta^2\le\mathrm{cap}\le M\binom nk^{-1}\max(\cdots)$. ✓ The WLOG $M\le\binom nk$ holds because point states give $\chi\le\binom nk$. Then $\log_2(M+1)\le k\log_2n+1$ and $g_k(M)=O_k(\log^kn)$. ✓

**Scope claim.** "Strictly contains the known classes": correct. Disjoint supports are size-1 components, size-$\le2$ components are (c), and dimension $O(1)$ is (b). Kerdock-dual clusters are in (a) and in none of the old classes. The class is conditioning-free as claimed: (a) never uses the Gram of the cluster (groups) or uses it only in the trivial branch (post-R5).

**Suggested extension (from §1, Remark 2).** Add a type (a$'$): an arbitrary single-flat cluster of $N_i$ states, charged $O_k(N_i^k)$. For $N_i\le\mathrm{polylog}\,n$ the final bound is unchanged up to the polylog.

---

## 6. Section 5 (multi-flat cases)

### Lemma 5.1 (refinement principle): **Correct**
Each $s_l=\sum_{i:E_i\subseteq A_l}s_l\vert_{E_i}\in\bigoplus_iV_i$. The $V_i\subseteq L^2(E_i)$ are orthogonal because the $E_i$ are disjoint. Capture is monotone under inclusion of subspaces, and the capture of an orthogonal sum is the sum. The restriction of $i^\ell(-1)^q$ to a subflat is a Clifford phase there (intrinsic-coordinates remark in §1). ✓ The key point is that $V\subseteq\bigoplus V_i$ sidesteps the conditioning of $V$ entirely. That is what makes the nested chain harmless.

### Cor 5.2 (nested chains): **Correct as stated; two precision fixes**
With codimension-one steps, $E_j=A_j\setminus A_{j-1}$ is the nontrivial coset of $\vec A_{j-1}$ in $A_j$, hence a flat, and $A_j=E_1\sqcup\dots\sqcup E_j$. Lemma 5.1, then Thm 4.2 on each shell, gives the bound. ✓

Round-21 chain check: $\delta_0$ and $2^{-j/2}(-1)^{\ell_j}\mathbf 1_{A_j}$ with $\dim A_j=j$. On $E_j$ the restricted phases are characters times constants, so they are pairwise orthogonal or proportional, and point capture is $(\#\text{distinct})2^{-\dim E_j}\le N2^{-\dim E_j}$. This is $\le N^22^{-\dim E_j}$, so the $C_0=1$ computation of Thm 4.2 applies. ✓ The identity $\delta_0=\sum_j2^{-j}(-1)^{\ell_j}\mathbf 1_{A_j}+2^{-t}\mathbf 1_{A_t}$, which makes the Gram exponentially ill-conditioned, is irrelevant to the shell bound, as claimed.

Fixes:
1. **Define $N$:** it is the maximum over shells of the order of the phase group generated on $E_j$ (group case), or of the size of the restricted family (post-R5 case). Deduplicate proportional restrictions first; duplicates violate post-R5 but do not change the span.
2. **General nested chains** (steps of codimension $c>1$). $A_j\setminus A_{j-1}$ is then a union of $2^c-1$ flats. Either apply Lemma 5.1 to all of them, giving a per-shell charge $\min\big(D(\dim A_j),\,C_0N^2D(\dim A_j)^22^{-\dim A_{j-1}}\big)$, which is fine when $\dim A_{j-1}\gtrsim2\log N+2k\log\dim A_j$, or refine to a codimension-one chain by inserting intermediate flats. Refinement gives $t\le\dim A_t\le n$ and preserves the **group** hypothesis (restriction is a homomorphism). It does **not** preserve post-R5: restricting a nondegenerate difference form to a subflat can create a radical. So for post-R5 chains the hypothesis must be checked on the refined shells, which is how 04 phrases it.

**Strength caveat.** The bound is $t\,g_k(N)$, not $M\,g_k(N)$. A single state on an $n$-flat, sliced into a length-$n$ chain, is charged $n\,g_k(1)$ while its true charge is $\le\rho_k$. This is harmless for the Hand-back claim ("polylog amplification"), since $t\le n$ loses at most a factor $n$ per chain. But a chain is polylog *per term* only when $t=O(M_{\rm chain})$, e.g. when every flat of the codimension-one chain carries a state. Say so.

### Prop 5.3 (linear–quadratic algebra families): **Correct after a wording fix**
**Wording fix.** "Every support is a fibre of a fixed linear map $\lambda:H\to\F_2^{\lambda_0}$" literally makes all supports parallel cosets of $\ker\lambda$: pairwise disjoint or equal. Then every component is a single-flat cluster and the proposition says nothing new. The intended (and proved) statement is: **every support is a union of fibres of $\lambda$**, e.g. $A_l=\{y\in H:\lambda_i(y)=c_{l,i},\ i\in I_l\}$ for subsets $I_l\subseteq[\lambda_0]$.

**Proof check under that reading.** $s_l=\mathbf 1_{A_l}\cdot\tilde\omega_l\vert_{A_l}$ with $\tilde\omega_l\in\Gamma$ on $H$. $\mathbf 1_{A_l}$ is a function of $\lambda(y)$ and $\tilde\omega_l$ is a function of $\chi_y$. So $V\subseteq W:=\{$functions of $(\lambda(y),\chi_y)\}$, and $c_V\le c_W=1/\lvert Z\rvert$. The fibre $Z$ is cut out by $\lambda_0$ equations of degree $1$ plus degree sum $\le2\log_2\lvert\Gamma\rvert$, so by Warning $\lvert Z\rvert\ge2^{h-\lambda_0}\lvert\Gamma\rvert^{-2}$. Lemma 4.1 on $H$ finishes. ✓ Polylog in $2^{\lambda_0}\lvert\Gamma\rvert$ by the computation of Thm 4.2. ✓

### Lemma 5.4 (far clusters decouple): **Correct**
- $\lVert P_{V_A}u\rVert\le\lVert\mathbf 1_Au\rVert$ because $V_A\subseteq L^2(A)$.
- For unit $u\in V_B$, $\lvert u(x)\rvert^2=\lvert\langle P_{V_B}\delta_x,u\rangle\rvert^2\le c_{V_B}(x)$.
- $\lvert A\cap B\rvert=2^{\dim B-\mathrm{codim}}$ (or $0$).
- The arithmetic gives exactly $\tfrac14$. ✓

"Factor 2 for two decoupled clusters": with cosine $c\le\tfrac12$, $\lVert v_1+v_2\rVert^2\ge(1-c)(\lVert v_1\rVert^2+\lVert v_2\rVert^2)$, so $\mathrm{cap}\le2(\mathrm{cap}_1+\mathrm{cap}_2)$. ✓ The warning that pairwise decoupling of many clusters does not compose is correct: Gershgorin over $s$ clusters needs cosines $\lesssim1/s$.

### Prop 5.5 ($s$ near clusters): **Correct** (phase groups only)
- $U_0\subseteq\vec A_i$ for all $i$, so each $A_i$ is a union of cosets of $U_0$. The cosets of $U_0$ in $H$ partition $H$. So Lemma 5.1 applies. ✓
- On a coset $E$, the family is $\bigcup_{i:E\subseteq A_i}\Gamma_i\vert_E$. It lies in the group generated by these images, of order $\le\prod_iN_i$. Point capture is monotone under enlarging the span, so Lemma 3.1 gives $\le(\prod N_i)^22^{-e}$. ✓
- $\sum_E\lvert L_E\rvert^2\le(\sum_E\lvert L_E\rvert)^2\le\lvert\Lambda_k\cap H\rvert^2\le D(h)^2$. ✓
- The "harmless when $h-e=O(\log\prod N_i)$" consequence is correct.

**Scope.** Only phase groups. For post-R5 clusters the restrictions to $U_0$-cosets need not be post-R5 and need not generate a small group, so the proposition does not extend. Remark 2 of §1 gives a weak substitute: on $E$ the family has $\le\sum_iN_i$ elements, so $c\le2^{3\sum N_i-e}$, which is useful only for $\sum N_i=O(\log n)$. The Hand-back line "near-equal clusters are polylog" should say "near-equal phase-group clusters".

### "Where it stops": **Sketch, labelled correctly**
The description of the residual (general-position high-dimensional flats, exponentially many atoms, $\lambda_0\approx\sum\mathrm{codim}$) is accurate as a description. No claim to check.

---

## 7. Section 6 (conditional on PCCP$_a$)

**On PCCP$_a$ itself.** It is correctly labelled a Conjecture. The $\delta_0$ gadget (tensored: $N=2^t$ states of dimension $d=2t$, $c=1$) forces $a\ge2$ (or a large $C$), so "PCCP$_a$ with $a<2$" is false. Only $a\ge2$ is a live statement. The nested chain started at dimension $d$ does *not* break it: by §6, Cor 5.2, its point capture at $x\in A_1$ is $\le N2^{-d}$.

### Prop 6.1: **the inequality is Correct; the "$o(1)$" threshold is Wrong**
The inequality is correct. Under PCCP$_a$ (with $N=M$), $c_V(x)\le CM^a2^{-d}$ everywhere. Lemma 4.1's argument with $L=\Lambda_k\cap\bigcup_lA_l$, $\lvert L\rvert\le\binom nk$, gives $\binom nk\mathrm{cap}\le CM^a2^{-d}\binom nk^2$, i.e. $\mathrm{cap}\le C\binom nkM^a2^{-d}$. ✓

**The threshold claim is false as stated.** Take $d=(k+a)\log_2n+\log_2C+2$. Then
$$\mathrm{cap}\le C\binom nkM^a\cdot\frac{1}{4Cn^{k+a}}\le\frac{1}{4k!}\Big(\frac Mn\Big)^a .$$
This is $o(1)$ only when $M=o(n)$. In the regime that matters ($M\approx n^2$) the bound is $\approx n^a$, i.e. vacuous.

**Fix.** The threshold must involve $M$: terms of dimension $\ge k\log_2n+a\log_2M+\log_2C+2$ give $\mathrm{cap}\le\tfrac14$ (and $+\omega(1)$ gives $o(1)$). For $M\le n^{2+\epsilon}$ this is $\ge(k+(2+\epsilon)a)\log_2n+O(1)$: still $O(\log n)$, so nothing qualitative downstream changes. With $a=2$, $k=3$ the threshold moves from $5\log_2n$ to $\approx7\log_2n$.

### Prop 6.2: **Correct after the same fix**
- Decoupling. $\lvert U_{\rm lo}\rvert\le M2^\ell$. PCCP applied to the high family ($\le M$ states, dimension $\ge h$) gives $\sup c_{V_{\rm hi}}\le CM^a2^{-h}$. So $\lVert P_{V_{\rm lo}}u\rVert^2\le\tfrac14$ for unit $u\in V_{\rm hi}$, i.e. cosine $\le\tfrac12$. ✓
- Friedrichs with $c=\tfrac12$ gives the factor $2$; 04's factor $4$ is valid but loose. ✓
- $\mathrm{cap}(V_{\rm lo})\le\binom nk^{-1}MD(\ell)$ by Cor 2.2, and $\mathrm{cap}(V_{\rm hi})\le C\binom nkM^a2^{-h}$ by Prop 6.1. ✓
- **Implicit hypothesis.** No term has dimension in $(\ell,h)$. The statement says "split the terms into low and high", which reads as a partition. State it explicitly: this *is* the empty-window hypothesis.
- **The second displayed hypothesis** $h\ge(k+a)\log_2n+\log_2C+3$ is not used in the proof. Its only purpose is to make the second term small, and it fails to do so for $M\gg n$ (same computation as 6.1). Replace it by $h\ge k\log_2n+a\log_2M+\log_2C+3$.

**Window remark.** The window length $(a+1)\log_2M+O(1)$ is right (it comes from the first hypothesis). With the fix, the admissible range becomes $[k\log_2n+a\log_2M+O(1),\ n^{1-2/k-\epsilon}]$. The pigeonhole count "$M\lesssim n^{1-2/k}/\log n$ forces an empty window" is correct, as is the conclusion that this is far below $n^2$. The identification with round 21's Thm 32.1 / Conj 32.2 window wall is apt.

---

## 8. Spot checks outside the requested list

- **1.2 (Friedrichs frame bound).** $\lVert\mathbf 1_UH^{\otimes n}\mathbf 1_{U'}\rVert_{\rm op}\le\lVert\cdot\rVert_{\rm HS}=(\lvert U\rvert\lvert U'\rvert2^{-n})^{1/2}$. ✓ The Cauchy–Schwarz step is fine. **Correct.**
- **1.4.** $\mathbf 1_{\Lambda_k}\cdot\ket+^{\otimes n}\propto\psi$ and $P_{\rm Sym}\delta_x\propto D^n_{\lvert x\rvert}$. ✓ The refutations as routes stand.
- **7.2 (Lucas).** Bit 1 of $\lvert x\rvert$ is $\binom{\lvert x\rvert}2\bmod2=e_2(x)\bmod2$. ✓ The fibre-size claim is plausible as a Sketch; I did not check which symmetric phase groups can add further (parity-type) constraints. $2^{n-3}$ allows for one extra linear constraint beyond the mod-4 class.
- **Remark 2.4.** "Every zoo adversary falls in a proved class": the plane chain and the path basis fall under (b) of Thm 4.3 only if their *whole component* is low-dimensional. In round 21 they were used together with high-dimensional pieces (the interlacing obstruction of route 47: chain plus an unrelated high-dimensional close pair). A mixed component of that kind is in none of 04's classes. So the remark should read "each zoo adversary *in isolation*". Mixed components are exactly the residual 04 identifies.
- **Conj 7.3** evidence: "proved on nested chains" should add "with the $t\le n$ caveat" (see Cor 5.2).

---

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 3.1 (Warning point capture, groups) | **Correct**. The fibre claim and span = fibre functions are both verified. Sharp (the $\delta_0$ gadget). Add one sentence on intrinsic coordinates of a Clifford phase on a flat. |
| Post-R5 point capture via route 42 Thm 18.2 | **Correct**. The citation applies with target $\delta_x$ ($d_b=\tau_b=0$), and the round-21 band context is not used. I give a 5-line self-contained proof (§2): post-R5 pairs have overlap exactly $0$ or $2^{-d/2}$, then Gershgorin. Recommend citing that instead. "Post-R5" is a class hypothesis on the layer, not WLOG. |
| Lemma 4.1 | **Correct**. Only point capture is transferred, never flat-state capture. |
| Theorem 4.2 | **Correct** ($C_0=1$ groups, $C_0=4$ post-R5); the arithmetic is checked. Wording fix: "Gauss sums not needed on the layer" holds only for single-flat clusters. |
| Theorem 4.3 | **Correct**. Components have disjoint supports, so spans are orthogonal and capture adds exactly; the per-term bookkeeping $\max(g_k(M),D(d_{\max}),7\rho_k)$ is checked. |
| Lemma 5.1 | **Correct** |
| Cor 5.2 (nested chains) | **Correct**, with fixes: define $N$ per shell; codimension-one steps are needed (refinement preserves groups, not post-R5); the bound is $t\,g_k(N)$ with $t\le n$, not per term. |
| Prop 5.3 | **Correct after a wording fix**: "fibre of $\lambda$" must be "union of fibres of $\lambda$" (literally, supports would be parallel and the statement trivial). |
| Lemma 5.4 and the factor 2 | **Correct** |
| Prop 5.5 | **Correct**, for phase groups only (it does not extend to post-R5). |
| Prop 6.1 | **The inequality is Correct; the threshold claim is Wrong.** At $d=(k+a)\log_2n+\log_2C+2$ the bound is $(M/n)^a/(4k!)$, vacuous for $M\gg n$. Fix: $d\ge k\log_2n+a\log_2M+\log_2C+2$. |
| Prop 6.2 | **Correct after the same fix.** The second hypothesis should be $h\ge k\log_2n+a\log_2M+\log_2C+3$; the empty window in $(\ell,h)$ must be made explicit; the factor $4$ can be $2$. |
| Remark 2.4 | **Overstated**: zoo adversaries are covered only in isolation; mixed components (route 47's interlacing: chain plus a high-dimensional pair) are in no proved class. |

**No counterexample found** to any proved statement. The one false claim (the Prop 6.1/6.2 threshold) is a bookkeeping slip, and the window picture survives with the lower end moved from $(k+a)\log_2n$ to $k\log_2n+a\log_2M$.

**New in this report (Proved, §1 Remark 2).** For **any** set of $N$ Clifford phases on a $d$-flat (no group or R5 hypothesis), $c_V\le2^{3N-d}$ by Warning on the joint value map. Hence every single-flat cluster has $\binom nk\mathrm{cap}\le(\max(d_k,6N)+1)^k=O_k(N^k)$. This extends Thm 4.3(a) unconditionally to clusters of size $\mathrm{polylog}\,n$. Also: post-R5 clusters are *linear* ($2N2^{-d}$) in the non-trivial regime.

**What 04 should change:**
1. Replace the route-42 citation by the direct Gershgorin proof.
2. Fix the Prop 6.1/6.2 thresholds.
3. Apply the Prop 5.3 wording fix.
4. Add the Cor 5.2 precision fixes.
5. Scope the "no Gauss sums needed" and "every zoo adversary" sentences.
6. Optionally add type (a$'$).

The main contribution stands: single-flat coherent amplification on $\Lambda_k$ is polylogarithmic, and the residual is cross-flat coherence among high-dimensional terms.





## 2. The post-R5 case and the route-42 citation: **Correct, but replace the citation by the direct proof below**

**What route 42 Thm 18.2 is.** From `attacks/round21-D2/70-referee-cosetclass.md` (lines 25–32): a cluster $\mathcal C$ of $p$ post-R5 pieces on a common $\sigma$-flat, and target states $\hat s_b$ on flats of dimension $d_b$ meeting the support in a $\tau_b$-flat. Then $\lVert P_{\mathcal C}\hat s_b\rVert^2=2^{\tau_b-d_b}c_b$, with $c_b\le2p2^{-\sigma}$ by Gershgorin when $p\le2^{\sigma/2}/2$, and $c_b\le1\le4p^22^{-\sigma}$ otherwise. Route 70 refereed it Correct.

**Transfer to the layer.** 04 uses it only with the target $\delta_x$, a stabilizer state of dimension $0$ ($d_b=\tau_b=0$). This is point capture $c_V(x)\le4N^22^{-d}$ with $d=\sigma$ the support dimension. The band-flat context of round 21 (the "$d>\ell$", the residual) plays no role in the Gershgorin step. The layer is never used as a flat target: 04 converts point capture to layer capture only through Lemma 4.1 (triangle inequality over $L_A$). **So the question "does capture of a flat state transfer to capture of the layer piece" does not arise; the only thing transferred is point capture, and that transfer (Lemma 4.1) is correct.**

**Self-contained proof (Proved here; recommend 04 cite this instead).** Let $s_j=2^{-d/2}\omega_j$ on $A$ be pairwise post-R5: no nonzero $h\in\vec A$ with $D_h(\omega_i\bar\omega_j)\equiv1$.
- For a Clifford phase $r$, $D_hr(y)=r(y+h)\overline{r(y)}$ is a constant times a $\pm1$ character. (For one coordinate: $a((y\oplus h)-y)=ah-2ahy$, so $i^{ah}(-1)^{ahy}$; the $q$-part is affine.)
- So $\lvert\mathbb E_yr\rvert^2=\mathbb E_h\mathbb E_yD_hr=2^{-d}\sum_{h\in R}c_h$, where $R=\{h:D_hr\text{ constant}\}$ and $c_h$ is the constant. The cocycle identity $D_{h+h'}r(y)=D_hr(y+h')D_{h'}r(y)$ makes $c:R\to\mu_4$ a character.
- $s_i,s_j$ share a stabilizer $X^hZ^b$ with equal sign iff $D_h\omega_i=D_h\omega_j$, i.e. $h\in R$ and $c_h=1$ for $r=\omega_i\bar\omega_j$. Post-R5 therefore says $\ker c=0$. So either $R=0$, giving $\lvert\langle s_i,s_j\rangle\rvert=2^{-d/2}$, or $c$ is nontrivial and the overlap is $0$.
- Gram $\succeq(1-(N-1)2^{-d/2})I$, and $\lvert\langle s_j,\delta_x\rangle\rvert^2=2^{-d}$. If $N2^{-d/2}\le\tfrac12$, then $c_V(x)\le2N2^{-d}$; otherwise $4N^22^{-d}>1\ge c_V(x)$. ✓ So $C_0=4$ is right.

This also explains why route 70 says the radical is $\le1$ "after R5": in fact the overlap is exactly $0$ or $2^{-d/2}$. Note that in the non-trivial regime post-R5 clusters are **linear** ($2N2^{-d}$); the $N^2$ is only the trivial regime.

**Caveat on scope (not an error).** In round 21, R5 was a *reduction move* justified inside the $D^n_2$ induction. On the layer there is no such reduction in 04, so "post-R5" in class (a) is a **hypothesis on the approximant, not WLOG**. 04 states it as a class condition, which is fine, but the Hand-back phrase "post-R5 via refereed route 42" should say "for clusters that happen to be post-R5".

