# Route 43: the phase-free exclusion residual (referee 40, next step 1)

**Addendum status (coordinator follow-up, same day): see §6 at the end.**
- 41 Prop 2.1 checked independently: **Correct**.
- Conj 4.7 is **necessary** for 37's Conj 6.1, so it is not an artefact of rooting.
- Its whole-cube case is the integer flat-tiling question.
- Proved partial results: an RM-parity lemma and a subcube lower bound. Neither proves nor refutes Conj 4.7.
- The combinatorial core is Conj 6.5 (flat-tiling bound), which is open.

**Status (2026-09-27): DONE; see Hand-back.** The phase-free residual is **Refuted**, cheaply and in every form tried:
- $n$ heavy hyperplanes shatter the whole cube into singleton cells (§2);
- padding any family with them makes Cor 2.2$^\ast$ vacuous (§3);
- a double inversive plane with $\approx4n^{1.5}$ flats refutes the $K=2$ dense-part budget of 36 Prop 2.4 (§4).

None of these families captures anything: all have exponentially small capture, for any phases in §4. So "shattering" carries no information, and the residual has to be the conditioning half of 37's (R$^\ast$) (§5).

Labels: **Proved** (full proof here, or a one-line reduction to a refereed lemma), **Sketch**, **Conjecture**, **Refuted**. Notation as in 36, 37, 40:
- $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, $u=N^{-1/2}\mathbf 1_\Lambda$;
- pieces $\tau_j=2^{-d_j/2}\omega_j\mathbf 1_{A_j}$;
- "heavy" = private fraction $<\eta=\tfrac12$, where the private part of $A_j$ is the set of its points covered by no other piece of the family (36 §0, 03 §0);
- $H_{\rm hi}$ = the heavy pieces of dimension $>T$;
- $U$ = any superset of the low supports; the cost of $U$ is $\lvert\Lambda\cap U\rvert$;
- for $x\in U^c$, $J(x)=\{j\in H_{\rm hi}:x\in A_j\}$;
- the **cell** of $x$ is $\{y\in U^c:J(y)=J(x)\}$ (phases dropped, which only coarsens 36's parts, so the phase-free cells are unions of parts);
- a cell is **dense** if its layer density exceeds $F/(6M)$.

## 0. Verdict

1. **The goal is false (Refuted, Prop 2.2).** The goal asked for layer mass in dense cells $\le CM\,\mathrm{polylog}$ for $M\le n^{2+\epsilon}$ heavy high flats.
   - Take the $n$ coordinate hyperplanes $\{x_i=0\}$. They are all heavy, of dimension $n-1$, and have no low part.
   - For **every** $U$, every layer point outside $U$ is alone in its cell.
   - So all of $\Lambda\setminus U$ is in dense cells, with $M=n$.
   - The capture of this family is $<2N2^{-(n-1)}$ (Prop 2.3).
2. **Both mechanisms in the task are realised at once, for free.**
   - $\{x_i=0\}$: the intersection flat $B_x=\F_2^{\mathrm{supp}\,x}$ has dimension $k$. This is the "low-dimensional intersection" mechanism, and rigidity is useless here because the number of distinct $B_x$ is $N$, not $M$.
   - $\{x_i=1\}$: $B_x$ has dimension $n-k$, and the other $n-k$ hyperplanes Kraft-cover all of $B_x$ except $x$. This is the "near-cover" mechanism.
3. **Generic shattering (Proved, Prop 2.1).** Any $n$ affine hyperplanes with linearly independent normals make the cover-set map an injective affine map $\F_2^n\to\F_2^n$, so every cell is a single point.
4. **Padding kills every local-rank-one charge (Proved, Prop 3.1, Cor 3.2, Prop 3.3).**
   - For every family $S$, adding the $n$ hyperplane pieces makes every cellwise rank-one superspace in the sense of 36 Thm 2.1 have singleton cells. This holds for every generating set, because the coarsest such partition is intrinsic to the span. Then $\Psi=\lvert\Lambda\setminus U\rvert/N$.
   - Restricted to genuine $\delta$-approximants, the dense-cell goal is **logically equivalent to the lower bound itself**, since being an approximant survives padding. So it has no combinatorial content, and no hypothesis that is monotone under adding pieces can rescue it. Examples of such hypotheses: "each flat meets the layer in many points", "genuine approximant", "heavy".
5. **$K=2$ is already shattered (Refuted: 36 Prop 2.4's budget for $K\ge2$; Proved, Thm 4.1).** Take two copies of the Miquelian inversive plane $3$-$(q^2+1,q+1,1)$, the second relabelled by a suitable permutation, and use the blocks as coordinate subspaces, each with a private "shield".
   - This gives $M\approx4n^{1.5}$ flats of dimension $\approx\sqrt n$.
   - Every point of weight $\ge3$ lies in at most $2$ heavy flats.
   - Every layer point lies in a pairwise intersection of dimension $O(\log n/\log\log n)$, so it sits in a cell of size $n^{o(1)}$.
   - All of $\Lambda_3$ is in dense cells, for every $U$.
   - Capture $\le2^{-\Omega(\sqrt n)}$ for **every** choice of Clifford phases (Prop 4.2, Gershgorin).
   - **So 36 Cor 2.3 ($K=1$) is the exact limit of phase-free cell arguments.**
6. **What survives.** Every family here is closed by 37 Thm 5.2 with the shattered region certified by conditioning:
   - Gershgorin for §4;
   - an explicit Gram for §2, with the prefix-ladder hyperplane phases giving $\lambda_{\min}=1-\cos\frac\pi{n+1}\asymp n^{-2}$, which is harmless.
   
   The residual is therefore **not** a covering or incidence question about flats. It is 37's (R$^\ast$) (ii)–(iii): **exponential ill-conditioning (below $2^{-T}$) on the shattered region that survives every re-basing.** Shattering (37 (R$^\ast$)(i), 36 Cor 2.2) costs the adversary only $n$ extra pieces, so it is not evidence of anything.

**Best exponent.** Unchanged. This route removes a dead end; it does not add a class.

## 1. The statement being tested

**Goal (task, phase-free form of referee 40 next step 1).** For $M\le n^{2+\epsilon}$ heavy flats of dimension $>T$, and some admissible $U$ with $\lvert\Lambda\cap U\rvert\le CM\,\mathrm{polylog}$, the layer points in dense cells number at most $CM\,\mathrm{polylog}(n)$.

With Cor 2.2$^\ast$ (40, Proved) this would give $\mathrm{cap}\le C'M\,\mathrm{polylog}/N$, i.e. $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$.

## 2. Hyperplanes shatter everything

**Proposition 2.1 (affine shattering). Proved.** Let $H_i=\{x:\ell_i(x)=c_i\}$, $i=1,\dots,n$, be affine hyperplanes whose linear forms $\ell_1,\dots,\ell_n$ are linearly independent. Then, in any family containing these $n$ pieces, whatever their phases:
1. each $H_i$ is heavy, with private part at most one point;
2. for every $U$, every cell of $U^c$ that meets $\bigcup_iH_i$ is a single point.

*Proof.* Put $\varphi(x)=(1+\ell_i(x)+c_i)_{i\le n}\in\F_2^n$. Then $\varphi(x)_i=1$ iff $x\in H_i$. The linear part of $\varphi$ is invertible, so $\varphi$ is a bijection.
1. A point private to $H_i$ (among the $H$'s) has $\varphi(x)=e_i$, so there is exactly one such point. Hence the private fraction is $\le2^{-(n-1)}<\tfrac12$, and other pieces can only lower it.
2. Every $H_i$ is heavy of dimension $n-1>T$, so it is in $H_{\rm hi}$. So $J(x)\supseteq\{i:\varphi(x)_i=1\}$, and $J(x)$ determines $\varphi(x)$ (restrict to the $H$-indices). If $J(y)=J(x)$ then $\varphi(y)=\varphi(x)$, so $y=x$. Points with $\varphi(x)=0$ (one point) may lie in no hyperplane; they are the only possible exception. $\square$

Phases play no role: 36's parts refine these cells, and these cells are already points.

**Proposition 2.2 (the goal is false at $M=n$). Proved.** Let $\mathcal H_0=\{\tau_i=2^{-(n-1)/2}\mathbf 1_{\{x_i=0\}}\}_{i\le n}$ (or the same with any Clifford phases), with $T<n-1$ and no low pieces. Then for every $U$ and every $1\le k<n$:
- every $x\in\Lambda\setminus U$ is a singleton cell, of layer density $1>F/(6M)$;
- hence $\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert=N$, and Cor 2.2$^\ast$ yields only $\mathrm{cap}\le3(1+2nF+F)$;
- the same holds for 36 Prop 2.4(2)'s charge criterion ($\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert=1>\rho_k/(6M\lvert\mathcal P\rvert)$).

The family $\mathcal H_1=\{x_i=1\}$ behaves the same way.

*Proof.* Prop 2.1 with $\ell_i=x_i$, $c_i=0$ (resp. $1$). For $\mathcal H_0$, $\varphi(x)=\mathbf 1-x$, which is nonzero on $\Lambda$ because $k<n$. For $\mathcal H_1$, $\varphi(x)=x\ne0$ on $\Lambda$. $\square$

*The two mechanisms of the task.*
- In $\mathcal H_0$ the intersection flat of $x$ is $B_x=\bigcap_{i\notin\mathrm{supp}\,x}H_i=\F_2^{\mathrm{supp}\,x}$, of dimension $k$. So this is the "low-dimensional intersection" case. Rigidity bounds each $B_x$ by $D(k)$ layer points, but there are $N$ distinct $B_x$, generated by only $n$ flats. **The number of distinct intersection flats is not controlled by $M$** (it can be $2^M$), and that is what any rigidity-charge count would need.
- In $\mathcal H_1$, $B_x=\{y:y_i=1\ \forall i\in\mathrm{supp}\,x\}$ has dimension $n-k$. The $n-k$ other hyperplanes cover $B_x\setminus\{x\}$ exactly (a Kraft-full cover by codimension-1 traces). This is the "near-cover" case.

In the language of 40 Lemma 3.1, the exclusions have total codimension $n-k$, which is exactly what a singleton needs: Warning's bound $2^{\dim B_x-\sum c_t}$ is sharp here.

**Proposition 2.3 (the hyperplane family captures nothing). Proved.**
- (a) Uniform phases: $\mathrm{cap}(\mathcal H_0;u)<2\binom{n-1}k^2\,2^{-(n-1)}/N\le2N2^{-(n-1)}$, and the same bound holds for every $\sigma$-target $u_\sigma$. For $\mathcal H_1$, replace $\binom{n-1}k$ by $\binom{n-1}{k-1}$.
- (b) Any phases: $\mathrm{cap}(\mathcal H_0;u_\sigma)\le n\binom{n-1}k^2\,2^{-(n-1)}/(N\lambda_{\min}(G))$, where $G$ is the Gram matrix. So the family is harmless unless $\lambda_{\min}(G)\le n^{k+1}2^{-n}$.
- (c) Prefix phases $\omega_i=(-1)^{x_1+\dots+x_{i-1}}$ give $G=I+\tfrac12A_{\rm path}$ exactly, so $\lambda_{\min}=1-\cos\frac\pi{n+1}\asymp5/n^2$. This is polynomial ill-conditioning, harmless by (b).

*Proof.*
- (a) Write $f=\sum a_i\tau_i$ and $s=\sum_ia_i$. Then $f(x)=2^{-(n-1)/2}\sum_{i:x_i=0}a_i$. Since $\lvert H_i\cap H_j\rvert=2^{n-2}$ for $i\ne j$,
$$\lVert f\rVert^2=2^{-(n-1)}\Big(2^{n-1}\lVert a\rVert^2+2^{n-2}\sum_{i\ne j}a_i\bar a_j\Big)=\tfrac12\big(\lVert a\rVert^2+\lvert s\rvert^2\big).$$
  Also $\lVert f\rVert_{1,\Lambda}\le2^{-(n-1)/2}\sum_i\lvert a_i\rvert\binom{n-1}k$. For $u$ itself, $\langle f,u\rangle=N^{-1/2}2^{-(n-1)/2}\binom{n-1}ks$, and $\sup_a2\lvert s\rvert^2/(\lVert a\rVert^2+\lvert s\rvert^2)=2n/(n+1)<2$. For $u_\sigma$ use $\lVert a\rVert_1^2\le n\lVert a\rVert^2\le2n\lVert f\rVert^2$; the bound gains a factor $n$, which is still exponentially small.
- (b) $\lvert\langle f,u_\sigma\rangle\rvert\le N^{-1/2}\sum_i\lvert a_i\rvert\,\lVert\tau_i\rVert_{1,\Lambda}\le N^{-1/2}\sqrt n\,\lVert a\rVert\,\binom{n-1}k2^{-(n-1)/2}$, and $\lVert f\rVert^2\ge\lambda_{\min}\lVert a\rVert^2$.
- (c) For $i<j$, the relative phase on $H_i\cap H_j$ is $(-1)^{x_i+\dots+x_{j-1}}=(-1)^{x_{i+1}+\dots+x_{j-1}}$ (since $x_i=0$ there). It is constant ($=1$) iff $j=i+1$, and otherwise a nonconstant character, which averages to $0$. So $G_{ij}=\tfrac12[\lvert i-j\rvert=1]$. The path spectrum is $2\cos(\pi l/(n+1))$. $\square$

*Remark 2.4 ($\Z_4$ prefix). Sketch.* With $\omega_i=i^{x_1+\dots+x_{i-1}}$, $G_{ij}=\tfrac12((1+i)/2)^{j-i-1}$ for $i<j$. The Toeplitz symbol is $1+\mathrm{Re}[(1-i)z]$ with $z$ on the circle of centre $1$ and radius $\sqrt2$ (40 §4.3), and it vanishes at one point. So $\lambda_{\min}\asymp n^{-2}$, again harmless.

**Question 2.5.** Can $M\le\mathrm{poly}(n)$ stabilizer states supported on hyperplanes (any hyperplanes, any Clifford phases) have $\kappa_\emptyset(\mathrm{span})\gg M\,\mathrm{polylog}$? This is the smallest "shattered but support-crowded" test case. The support-overlap matrix $\Theta_{ij}=\lvert A_i\cap A_j\rvert/\sqrt{\lvert A_i\rvert\lvert A_j\rvert}=\tfrac12$ is far from diagonally dominant, so a support-only argument cannot close it. Phases must enter. I conjecture $\lambda_{\min}\ge n^{-O(1)}$ modulo exact dependences (**Conjecture**), which would suffice by 2.3(b) after re-basing.

## 3. Padding: no local-rank-one charge survives $n$ extra pieces

Fix $U$ and a subspace $W\subseteq L^2(U^c)$. Call a partition $\mathcal P$ of (a subset of) $U^c$, together with unit vectors $b_\alpha$ supported on $\alpha$, a **cellwise rank-one cover** of $W$ if $W\subseteq\mathrm{span}\{b_\alpha\}$. 36 Thm 2.1 is the statement that the proportionality parts form such a cover of $\mathbf 1_{U^c}V_{\rm hi}$. Its charge is $\Psi_{\mathcal P}=\sum_\alpha\lvert\langle b_\alpha,u_\sigma\rangle\rvert^2$ (phase-aware), which is at most $\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/(\lvert\alpha\rvert N)$.

**Lemma 3.1 (the coarsest cover is intrinsic). Proved.** If $(\mathcal P,b)$ is a cellwise rank-one cover of $W$ and $x,y$ lie in one part, then the evaluation functionals $\mathrm{ev}_x,\mathrm{ev}_y$ restricted to $W$ are linearly dependent. Conversely, the classes of the relation "$\mathrm{ev}_x|_W$ and $\mathrm{ev}_y|_W$ are nonzero and proportional" carry a cellwise rank-one cover, and it is the coarsest one.

*Proof.* On a part $\alpha$, every $f\in W$ satisfies $\mathbf 1_\alpha f=\langle f,b_\alpha\rangle b_\alpha$. So $f(x)=\langle f,b_\alpha\rangle b_\alpha(x)$ and $f(y)=\langle f,b_\alpha\rangle b_\alpha(y)$ for all $f$, i.e. $b_\alpha(y)\mathrm{ev}_x=b_\alpha(x)\mathrm{ev}_y$ on $W$.

For the converse, on a class $\alpha$ fix $x_0$ and write $\mathrm{ev}_y=c(y)\mathrm{ev}_{x_0}$. Then every $f\in W$ equals $f(x_0)c(\cdot)$ on $\alpha$, so $b_\alpha=c\mathbf 1_\alpha/\lVert c\mathbf 1_\alpha\rVert$ works. Points with $\mathrm{ev}_y|_W=0$ carry no mass of $W$ and can be dropped. $\square$

So **no choice of generating set** can make 36's re-basing coarser than Lemma 3.1's classes. These classes depend only on the span.

**Proposition 3.2 (padding). Proved.** Let $S$ be any family of stabilizer states and let $S^+=S\cup\mathcal H$, where $\mathcal H$ is any $n$ hyperplane pieces with independent normals (Prop 2.1), with any phases. Let $W^+=\mathbf 1_{U^c}\mathrm{span}(S^+_{\rm hi})$. Then for every $U$:
1. every class of Lemma 3.1 for $W^+$ that meets $\bigcup\mathcal H$ is a single point;
2. every cellwise rank-one cover of $W^+$ has $\Psi_{\mathcal P}\ge(\lvert\Lambda\setminus U\rvert-1)/N$, even with the phase-aware charge;
3. Cor 2.2$^\ast$ and 36 Thm 2.1(2) give nothing better than $\mathrm{cap}\le O(1)$ for $S^+$. Meanwhile $\mathrm{cap}(S^+)\ge\mathrm{cap}(S)$, and $\lvert S^+\rvert=\lvert S\rvert+n$.

*Proof.*
1. The hyperplanes are heavy and high in $S^+$ (Prop 2.1(1)), so $\mathbf 1_{U^c}\tau\in W^+$ for each $\tau\in\mathcal H$. Take $x\ne y$ in $U^c\cap\bigcup\mathcal H$. Since $\varphi$ is injective, some $H_i$ contains exactly one of them, say $x$. Then $\mathrm{ev}_x(\mathbf 1_{U^c}\tau_i)\ne0=\mathrm{ev}_y(\mathbf 1_{U^c}\tau_i)$, so proportionality would force $\mathrm{ev}_y|_{W^+}=0$. But $y$ lies in some $H_j$, so $\mathrm{ev}_y(\mathbf 1_{U^c}\tau_j)\ne0$, a contradiction. Now apply Lemma 3.1.
2. Every part of any cover lies inside a class, so it is a point. A singleton part $\{x\}$ with $x\in\Lambda$ has $\lvert\langle\delta_x,u_\sigma\rangle\rvert^2=\lvert\sigma(x)\rvert^2/N$, which is $1/N$ for $u$. At most one point ($\varphi=0$) is exempt.
3. From 1–2. $\square$

**Corollary 3.3 (the dense-cell goal has no combinatorial content). Proved.** Let $\mathcal Q$ be any property of families that is preserved under adding the $n$ pieces of $\mathcal H_0$. Examples:
- "is a $\delta$-approximant of $D^n_k$";
- "every flat meets $\Lambda$ in at least $m\le\binom{n-1}k$ points";
- "all high pieces are heavy";
- "no low pieces".

Suppose the goal of §1 held for all $\mathcal Q$-families of size $\le M_0$. Then there is no $\mathcal Q$-family of size $\le M_0-n$ (for $CM_0\,\mathrm{polylog}<N/2$).

In particular, for $\mathcal Q$ = "$\delta$-approximant", the goal at $M_0=n^{2+\epsilon}$ holds **iff** $\chi_\delta(D^n_k)>n^{2+\epsilon}-n$ (given 40 Cor 2.2$^\ast$). So it is exactly as hard as the theorem sought, and it says nothing about arrangements.

*Proof.* Pad a putative family of size $\le M_0-n$ by $\mathcal H_0$. It keeps $\mathcal Q$ and has size $\le M_0$. By Prop 2.2 applied to the padded family (the cells only get finer when pieces are added), every admissible $U$ has $\lvert\Lambda\cap U\rvert+\lvert\Lambda\cap Y_{\rm dens}\setminus U\rvert=N$. So one of the two terms is $\ge N/2>CM_0\,\mathrm{polylog}$, contradicting the goal. For the "iff": if $\chi_\delta>n^{2+\epsilon}$ the goal is vacuous; conversely apply the first part. $\square$

*Reading.* Cor 2.2$^\ast$ is a valid bound, but its hypothesis ("few layer points in dense cells") is **not implied by any property of flat arrangements that approximants inherit under padding**. A useful hypothesis would have to fail for padded families, i.e. it must see that $n$ hyperplane states span only $n$ dimensions. That is conditioning, not incidence.

*Non-monotone hypotheses* (irredundancy, minimality, well-conditioning of the presented family) escape Cor 3.3's formal argument. But §4 gives a stand-alone family that is well-conditioned ($\lambda_{\min}\ge\tfrac12-o(1)$), irredundant, and still has $K=2$ with every layer point in a dense cell. So they do not rescue the cell statement either.

## 4. Bounded multiplicity does not help: $K=2$ via two inversive planes ($k=3$)

36 Prop 2.4 reduces $K$-locally finite families to a "dense-part budget" and leaves it open for $K\ge2$. 36 Cor 2.3 proves $K=1$. Here the budget fails at $K=2$.

**Ingredients.**
- **Inversive plane.** Let $q$ be a prime power and $n=q^2+1$. Identify $[n]$ with $\mathrm{PG}(1,q^2)$. The Miquelian inversive plane has $q^3+q$ circles (the images of $\mathrm{PG}(1,q)$ under $\mathrm{PGL}(2,q^2)$), each of size $q+1$. Every $3$-subset of $[n]$ lies in **exactly one** circle, so two circles share $\le2$ points. Call the block set $\mathfrak B$.
- **Lemma 4.1 (a transversal relabelling). Proved.** Let $r_0=\lceil4\ln n/\ln\ln n\rceil$. For $n$ large there is a permutation $\pi$ of $[n]$ with $\lvert B\cap\pi B'\rvert\le r_0$ for all $B,B'\in\mathfrak B$.

  *Proof.* Take $\pi$ uniformly at random. Then $\pi B'$ is a uniform $(q+1)$-subset, and the expected number of $r$-subsets of $B$ inside it is
  $$\binom{q+1}r\frac{\binom{q+1}r}{\binom nr}\le\frac1{r!}\Big(\frac{(q+1)^2}{n-r}\Big)^r\le\frac{2^r}{r!}\qquad(r\le q/2,\ q\ge3),$$
  using $\binom{n-r}{s-r}/\binom ns=\binom sr/\binom nr$. There are $\le(q^3+q)^2\le n^3$ pairs. Also $\ln(r_0!/2^{r_0})\ge r_0\ln(r_0/2e)=(4-o(1))\ln n>3\ln n$. So by the union bound some $\pi$ works. $\square$

**The family $\mathcal I_q$.** For each $S\in\mathfrak B\cup\pi\mathfrak B$ (these are $2(q^3+q)$ distinct sets, since $\lvert B\cap\pi B'\rvert\le r_0<q+1$), include:
- a **block piece** $g_S=2^{-(q+1)/2}\omega_S\mathbf 1_{\F_2^S}$, where $\F_2^S=\{x:\mathrm{supp}\,x\subseteq S\}$;
- a **shield** $h_S=2^{-(q+3)/2}\omega'_S\mathbf 1_{\F_2^{S\cup Z_S}}$ with $Z_S$ any two coordinates outside $S$.

All phases $\omega_S,\omega'_S$ are **arbitrary** Clifford phases. So $M=4(q^3+q)\approx4n^{1.5}$, all dimensions are $\ge q+1\approx\sqrt n>T$, and there are no low pieces.

**Theorem 4.2 ($K=2$ shattering of $\Lambda_3$). Proved.** For $n=q^2+1$ large and every choice of phases:
1. every block piece is heavy (private fraction $0$), and every shield has private fraction $\ge\tfrac34-o(1)$, so shields are in $L$;
2. with $U_0=\{x:\lvert x\rvert\le2\}$ (no layer points, since $k=3$), every point of $U_0^c$ lies in at most $2$ heavy high supports: **the family is $2$-locally finite**;
3. for **every** $U$, every $x\in\Lambda_3\setminus U$ lies in a cell of size $\le2^{r_0}=n^{o(1)}$, which is dense. Hence $\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert=N$;
4. the dense-part budget of 36 Prop 2.4(3) fails, both in the density form and in the charge form: dense parts carry $N-\lvert\Lambda\cap U\rvert$ layer points, against a budget $CMD(T+\log_2M)=\tilde O(n^{1.5})$ when $T=\mathrm{polylog}$.

*Proof.*
1. $g_S$ is covered by its own shield. For a shield, the support $\F_2^{S\cup Z_S}$ has $2^{q+3}$ points. The block $\F_2^S$ covers a quarter of it. Any other piece $P$ has coordinate set $S_P\in\{S',S'\cup Z_{S'}\}$ with $S'\ne S$, so
   $$\lvert(S\cup Z_S)\cap S_P\rvert\le\lvert S\cap S'\rvert+4\le r_0+4,$$
   using $\lvert B_1\cap B_2\rvert\le2$ within one system and Lemma 4.1 across systems. Hence the covered fraction is $\le\tfrac14+4(q^3+q)2^{r_0+4-(q+3)}=\tfrac14+o(1)$.
2. The heavy high pieces are exactly the block pieces. Let $\lvert y\rvert\ge3$ and pick a $3$-set $t\subseteq\mathrm{supp}\,y$. Then $y\in\F_2^S$ forces $t\subseteq S$, and exactly one block of $\mathfrak B$ and one of $\pi\mathfrak B$ contain $t$.
3. Let $x\in\Lambda_3\setminus U$ have $t=\mathrm{supp}\,x$, and let $B_1\ni t$, $\pi B_2\ni t$ be its two blocks. Then $J(x)=\{B_1,\pi B_2\}$, and every $y$ in the cell lies in both flats. So the cell is contained in $\F_2^{B_1\cap\pi B_2}$, of size $\le2^{r_0}$. Its layer density is $\ge2^{-r_0}=n^{-o(1)}$, while $F/(6M)=\Theta(n^{-4.5})$.
4. From 3. For the charge form, $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert\ge2^{-r_0}>\rho_3/(6M(4M)^2)$. $\square$

**Proposition 4.3 ($\mathcal I_q$ captures nothing, for all phases). Proved.** For every choice of Clifford phases and every $\lvert\sigma\rvert\le1$,
$$\mathrm{cap}(\mathcal I_q;u_\sigma)\ \le\ \frac{2M\binom{q+3}{\le3}^2\,2^{-(q+1)}}{(1-o(1))\,N}\ =\ 2^{-\Omega(\sqrt n)} .$$
*Proof.* Order the pieces in pairs $(g_S,h_S)$ and let $G$ be the Gram matrix.
- Within a pair, $\lvert\langle g_S,h_S\rangle\rvert\le2^{q+1}/2^{q+2}=\tfrac12$.
- Across pairs, $\lvert\langle P,P'\rangle\rvert\le\lvert\mathrm{supp}P\cap\mathrm{supp}P'\rvert/\sqrt{\lvert\mathrm{supp}P\rvert\lvert\mathrm{supp}P'\rvert}\le2^{r_0+4}/2^{q+1}$, by the intersection count in the proof of Thm 4.2(1).

So $G=G_0+E$, where $G_0$ is block diagonal with $2\times2$ blocks of least eigenvalue $\ge\tfrac12$, and $\lVert E\rVert\le M2^{r_0+3-q}=o(1)$ (Gershgorin). Hence $\lambda_{\min}(G)\ge\tfrac12-o(1)$.

Each piece has $\lvert\langle P,u_\sigma\rangle\rvert\le\lvert\mathrm{supp}P\cap\Lambda\rvert\,2^{-\dim/2}N^{-1/2}\le\binom{q+3}{\le3}2^{-(q+1)/2}N^{-1/2}$ (04 Lemma 2.1). For $f=\sum a_PP$, $\lvert\langle f,u_\sigma\rangle\rvert^2\le\lVert a\rVert^2\sum_P\lvert\langle P,u_\sigma\rangle\rvert^2$ and $\lVert f\rVert^2\ge\lambda_{\min}\lVert a\rVert^2$. $\square$

So $\mathcal I_q$ is a **Gershgorin-good, irredundant, fully covering, $2$-locally finite family whose every layer point sits in a pairwise intersection of dimension $O(\log n/\log\log n)$**. It answers the task's rigidity-charge question ("how many layer points can lie in pairwise intersections of dimension $\le T'$?") with **all of them, using $O(n^{1.5})$ flats**. The number of intersecting pairs is $\Theta(M^2)$, not $O(M)$.

The phases can be taken generic, e.g. independent random full-rank quadratics, so that no two pieces share a frame. Then every piece is "bad" in 30's sense, and a partition built from bad pieces only is refuted too.

**Proposition 4.4 ($k=5$, and $k=3$ without designs). Sketch.** Let $s=n^{1-2/k+\gamma}$ and $M_0=C\log n\,(n/s)^k$. Take $M_0$ independent uniform $s$-subsets of $[n]$ as coordinate blocks, each with a shield. Then, for $C=C(k)$ large, with high probability:
- every $k$-set lies in $\Theta(\log n)$ blocks (Chernoff for both tails, union bound over $\binom nk$ sets). So the family is $O(\log n)$-locally finite off the points of weight $<k$, and those points are free for $U$;
- the intersection of all blocks containing a given $k$-set $t$ is $t$ itself. Each other element survives in all $\Theta(\log n)$ blocks with probability $(s/n)^{\Theta(\log n)}=n^{-\omega(1)}$. So every layer point is in a cell of size $\le2^k$.

This gives $M\approx n^{2-k\gamma}\log n\le n^2$ and dimension $n^{1-2/k+\gamma}$ ($n^{3/5+\gamma}$ at $k=5$). Pairwise block intersections are $\approx s^2/n\le s/2$. So cross Gram entries are $\le2^{-s/2+o(s)}$, and Gershgorin as in 4.3 gives capture $2^{-\Omega(s)}$. I have not written out the concentration constants, hence Sketch. **Exact $K=2$ at $k=5$ needs a $5$-design with large blocks and small cross-intersections; I know none.**

## 5. What survives, and the corrected residual

### 5.1 A phase-free certificate that does close §4 (and why §2 escapes it)

Put $W=\mathbf 1_{U^c}V_{\rm hi}$, where $V_{\rm hi}$ is the span of all pieces of dimension $>T$ (37 Remark 1.5, $L=\emptyset$). Define the **restricted support-overlap matrix**
$$\Theta_{ij}=\frac{\lvert A_i\cap A_j\setminus U\rvert}{\sqrt{\lvert A_i\setminus U\rvert\,\lvert A_j\setminus U\rvert}},\qquad\theta=\max_i\sum_{j\ne i}\Theta_{ij}.$$

**Proposition 5.1 (support Gershgorin). Proved.** For every choice of phases, if $\theta<1$ then
$$\kappa_U(W)\ \le\ \frac1{1-\theta}\sum_j\frac{\lvert A_j\cap\Lambda\setminus U\rvert^2}{\lvert A_j\setminus U\rvert}.$$
*Proof.* Let $b_j=\mathbf 1_{U^c}\tau_j/\lVert\mathbf 1_{U^c}\tau_j\rVert$. Since $\lvert\tau_j\rvert$ is constant on $A_j$, $\lvert\langle b_i,b_j\rangle\rvert\le\Theta_{ij}$, so $\lambda_{\min}\ge1-\theta$ by Gershgorin. Also $\lVert b_j\rVert_{1,\Lambda\setminus U}^2=\lvert A_j\cap\Lambda\setminus U\rvert^2/\lvert A_j\setminus U\rvert$. Apply 37 Prop 2.3. $\square$

Combined with 37 Lemma 5.1 (spatial subadditivity), Prop 5.1 may be applied on the shattered region $R$ alone, with $\Theta$ computed on $R$.
- $\mathcal I_q$ (with $U=\emptyset$): $\theta\le\tfrac12+o(1)$, so it closes. This is Prop 4.3 again.
- The hyperplane family: $\Theta_{ij}=\tfrac12$ for all $i\ne j$, so $\theta=(n-1)/2$ and Prop 5.1 says nothing. Only phases close it (Prop 2.3).

### 5.2 The residual, stated correctly

Sections 2–4 show that the "phase-free exclusion residual" of referee 40 (next step 1) is not a true statement, in any of the forms: unrestricted, $K$-bounded, or approximant-restricted. What the examples do show:
- **Shattering is free.** $n$ pieces shatter everything (Prop 2.1). $O(n^{1.5})$ Gershgorin-good pieces with multiplicity $2$ shatter $\Lambda_3$ (Thm 4.2). So 36 Cor 2.2 ("an approximant must shatter") and 37 (R$^\ast$)(i) put **no** restriction on counterexamples. They are necessary conditions satisfied by harmless families.
- **Support sparsity is a genuine, phase-free closing mechanism** (Prop 5.1), and it is independent of cell sizes.
- The first family that neither cells nor support sparsity close is the **support-crowded, shattered** family of $n$ hyperplanes. It is harmless, but provably so only with phase information: an explicit Gram (Prop 2.3) or tameness in $Q=1$ when the phases are characters.

**Residual (R$^{\ast\ast}$), replacing referee 40's phase-free residual.** A counterexample must carry $\Omega(N)$ layer points on a region $R$ where, simultaneously:
- (a) cells are small (free, by §2, so this is no restriction);
- (b) the pieces meeting $R$ are **support-crowded on $R$** ($\theta_R\ge1-o(1)$; otherwise Prop 5.1 closes);
- (c) the Gram of the restricted pieces, after every re-basing, is ill-conditioned below $2^{-T}/\mathrm{polylog}$ (otherwise 37 Prop 3.3(b) / Cor 2.5 closes).

Condition (c) is a statement about Gauss sums on the pairwise and multiple intersections. It is not a statement about the arrangement. **A phase-free (support-only) proof must therefore bound $\sup_{\text{phases}}\kappa_U$ for support-crowded arrangements.** The smallest such arrangement is $M$ hyperplanes (Question 2.5).

### 5.3 A phase-free question that is not refuted

**Conjecture 5.2 (support-crowded arrangements are well-conditioned).** Let $A_1,\dots,A_M$ ($M\le n^{O(1)}$) be affine flats of dimension $>T$, and let $\tau_j$ carry arbitrary Clifford phases. Then $\sup_{\rm phases}\kappa_\emptyset(\mathrm{span}\{\tau_j\})\le M\,\mathrm{polylog}(n)\cdot\max_j\lVert\tau_j\rVert_{1,\Lambda}^2\cdot2^{o(T)}$.

**Status: Conjecture, not refuted.** The double Haar chain (37 Prop 4.1) is the nearest threat. Its presented $\lambda_{\min}$ is exponentially small, but its $\kappa$ is linear (after re-basing), so it satisfies the $\kappa$ form. The conjecture is a support-only strengthening of 37 Conj 6.1. Its first nontrivial case is Question 2.5, where $\kappa\le n\max c^2/\lambda_{\min}$, so everything reduces to a lower bound on $\lambda_{\min}$ for hyperplane Grams with Clifford phases. Known values: $\tfrac12$ (constant phases), $\asymp n^{-2}$ (both prefix ladders, 2.3(c) and 2.4).

## Hand-back

**Main results.**
1. **Refuted:** the phase-free dense-cell goal (referee 40, next step 1), in the strongest sense.
   - Prop 2.1 (Proved): $n$ hyperplanes with independent normals shatter $\F_2^n$ into singleton cells, for every $U$ and any phases, and they are automatically heavy.
   - Prop 2.2 (Proved): so $M=n$ heavy high flats put all of $\Lambda_k\setminus U$ into dense cells, and Cor 2.2$^\ast$ is vacuous.
   - Prop 2.3 (Proved): the family's capture is $<2N2^{-(n-1)}$ (constant phases), and $\le nN^22^{-(n-1)}/(N\lambda_{\min})$ in general. The prefix ladder has $\lambda_{\min}=1-\cos\frac\pi{n+1}$.
   - Both mechanisms in the task (low-dimensional intersections, Kraft near-covers) are realised at $M=n$: $\{x_i=0\}$ and $\{x_i=1\}$.
2. **Proved:** the padding barrier (Lemma 3.1, Prop 3.2, Cor 3.3).
   - The coarsest cellwise rank-one superspace of 36 Thm 2.1 is intrinsic to the span.
   - For any family plus $n$ hyperplane pieces, it has singleton cells, and even the phase-aware charge equals $\lvert\Lambda\setminus U\rvert/N$.
   - Restricted to $\delta$-approximants (or to any padding-stable class: "flats meet the layer in many points", "heavy", "no low pieces"), the dense-cell goal is **equivalent to the lower bound itself**. It has no combinatorial content.
3. **Refuted:** 36 Prop 2.4's dense-part budget at $K=2$, for $k=3$ (Thm 4.2, Proved).
   - Two inversive planes $3$-$(q^2+1,q+1,1)$ in transversal position (Lemma 4.1, Proved), with shields for heaviness, give $M\approx4n^{1.5}$ coordinate-subspace pieces of dimension $\approx\sqrt n$, $2$-locally finite.
   - Every layer point sits in a pairwise intersection of dimension $\le4\ln n/\ln\ln n$, i.e. in a dense cell.
   - Capture is $2^{-\Omega(\sqrt n)}$ for **all** Clifford phases (Prop 4.3, Proved, Gershgorin).
   - **36 Cor 2.3 ($K=1$) is the exact limit of cell arguments.** For $k=5$, a random-block version gives $O(\log n)$-local finiteness (Prop 4.4, Sketch).
4. **Proved:** support Gershgorin (Prop 5.1), a phase-free certificate that is independent of cells. It closes §4 but not §2.
5. **Conjecture 5.2 / Question 2.5:** support-crowded arrangements (first case: $M$ hyperplanes with Clifford phases) have $\sup_{\rm phases}\kappa\le M\,\mathrm{polylog}\cdot\max c^2$.

**No capture counterexample was found.** Every construction here is harmless, for all phases in §4 and for the tested phases in §2.

**Best exponent.** Unchanged.

**Next step.**
- (i) Stop pursuing cell or incidence bounds: shattering costs $n$ pieces.
- (ii) Restate the residual as (R$^{\ast\ast}$) (§5.2): shattered **and** support-crowded ($\theta_R\ge1-o(1)$) **and** exponentially ill-conditioned after re-basing.
- (iii) Cheapest concrete test: Question 2.5, $\lambda_{\min}$ of the Gram of $n$ (or $\mathrm{poly}(n)$) hyperplane stabilizer states with adversarial Clifford phases. A lower bound $2^{-o(n)}$ closes all hyperplane arrangements via Prop 2.3(b). Numerics would decide it quickly; at $n\le12$ it is a small search over phase assignments.
- (iv) A structural guess to test: exponential ill-conditioning needs a **dimension ladder** (nested or telescoping flats, as in Haar and double Haar). Equal-dimension support-crowded families (hyperplanes, sheets, Kerdock on one flat) seem stuck at polynomial ill-conditioning. If that holds, the residual reduces to ladders, which 36 §3 and 37 §4 already handle by re-basing.

**Needs from other routes.**
- A referee for Thm 4.2 and Lemma 4.1: the inversive-plane facts are classical; the union bound is short.
- Route 41 (hybrid) should drop any step that bounds dense-cell mass by counting. It should test on $\mathcal H_0$ plus a Haar chain, and on $\mathcal I_q$ with generic phases.
- Numerics (route 27 or a successor) for Question 2.5.
- The REPORT line "Residual is now PHASE-FREE" should be corrected: the phase-free version is false (this file); the residual is conditioning.

## 6. Coordinator follow-up: 41 Prop 2.1, and Conj 4.7 (anchored carving)

### 6.1 Independent check of 41 Prop 2.1. Verdict: Correct

Re-derived step by step.
- **Heaviness.** $g_i,g'_i$ share the support $Q_i$, so neither has private points; $m>T$. Correct.
- **Cells.** For $x\in\Lambda_3$ with support $t$, the cover set is $\{g_i,g'_i:S_i\supseteq t\}$. Any $y$ in the cell lies in $Q_i\cap Q_{i'}$ for a good pair, so $\mathrm{supp}\,y\subseteq S_i\cap S_{i'}=t$, and the cell has $\le8$ points. Taking phases into account only refines this. It holds for every $U$. Correct.
- **Good triples.**
  - $\lvert\mathcal S_t\rvert\sim\mathrm{Bin}(M_0,p)$ with mean $\ge\tfrac C2\log n$.
  - Conditioned on $i,i'\in\mathcal S_t$, the sets $S_i\setminus t$ and $S_{i'}\setminus t$ are independent uniform $(m-3)$-subsets of $[n]\setminus t$, and they meet with probability $\le(m-3)^2/(n-m)=O(n^{-2\epsilon})$.
  - The bad fraction is $O(n^{-2\epsilon}+n^{-2})$. Correct. (Using only the first two members of $\mathcal S_t$ is legitimate.)
- **Capture.**
  - $h_i^b$ are stabilizer states spanning the same space.
  - $\Pr[\lvert S_i\cap S_{i'}\rvert\ge r_0]\le(m^2/n)^{r_0}=n^{-2\epsilon r_0}\le n^{-4}$ at $r_0=\lceil2/\epsilon\rceil$. The union over $M_0^2=n^{3+6\epsilon+o(1)}$ pairs is $o(1)$ **exactly because** $\epsilon<\tfrac16$. The hypothesis is used and needed.
  - Private fraction $\ge1-M_02^{r_0+1-m}$. Correct.
  - The private-mass lemma gives the stated bound. Gershgorin gives the same order independently: off-diagonal entries are $\le2^{r_0+1-m}$.
- **Nit.** $\lvert h_i^b\cap\Lambda\rvert\le\binom m3$ is correct because layer points have weight exactly $3$.

**Relation to §§2–4 here.**
- 41's family has local multiplicity $\Theta(\log n)$ at layer points.
- §4's inversive family ($\mathcal I_q$) is exactly $2$-locally finite in 36's frame (shields are private). In 41's frame (no private class, 37 Remark 1.5) the shields count, and multiplicity is $\le4$.
- §2's hyperplane family is **not** rooted by 41 Lemma 3.2(a)–(d): every cell is a point, so there are no large cells at all. Only (e), presented conditioning, can root it, with $\kappa_j=\sqrt{S2^{-(n-1)}/\lambda}$. That holds for constant phases ($\lambda=\tfrac12$) and prefix ladders ($\lambda\asymp n^{-2}$). **So my Question 2.5 is precisely "is every hyperplane family rooted by 41 Lemma 3.2(e)?"** It is a test case for 41 Cor 3.4 that sits outside 41's $K=2$ theory, since $K=n-k$ there.

### 6.2 Conj 4.7 is forced by the $\kappa$ programme

Setting of 41 §4:
- $K=2$ on $U^c$;
- an unrooted anchored component $\mathcal K$ with kernel web $H_{\mathcal K}=\sum_{j\in\mathcal K}g_j\omega_j\mathbf 1_{A_j}$, $g_j\in\mu_4$;
- $h_{\mathcal K}=\mathbf 1_{U^c}H_{\mathcal K}$, supported on the small cells of $\mathcal K$ (41 Lemma 4.3.2): the private pockets $P_j$, where $\lvert h\rvert=1$, and small pair levels $Y_{\mathcal K}$, where $\lvert h\rvert\le2$.

**Proposition 6.1 (anchored pockets are $\kappa$). Proved.** For every such component,
$$\kappa_U(\mathbf 1_{U^c}V_{\rm hi})\ \ge\ \frac{\big(\sum_{j\in\mathcal K}\lvert P_j\cap\Lambda\rvert\big)^2}{\sum_{j\in\mathcal K}\lvert P_j\rvert+4\lvert Y_{\mathcal K}\rvert}.$$
So if Conj 4.7 fails through layer-dense pockets (density $\ge1/\mathrm{polylog}$, with $\lvert Y_{\mathcal K}\rvert$ comparable), then $\kappa\gg M\,\mathrm{polylog}$, and **37 Conj 6.1 fails**. Conj 4.7 is therefore a **necessary** condition of the whole $\kappa$/PCC$''$ programme, not an artefact of rooting.

*Proof.* $H_{\mathcal K}=\sum_jg_j2^{m_j/2}\tau_j\in V_{\rm hi}$, so $h_{\mathcal K}\in W$. Pockets are private cells, so $\lvert h\rvert=1$ there. Then $\lVert h\rVert_{1,\Lambda\setminus U}\ge\sum_j\lvert P_j\cap\Lambda\rvert$, and $\lVert h\rVert^2\le\sum\lvert P_j\rvert+4\lvert Y_{\mathcal K}\rvert$. $\square$

*Reading.* A counterexample to Conj 4.7 is exactly an **integer (Gaussian-integer, unit-coefficient) combination of $\le M$ high flat-states whose restriction to $U^c$ is a layer-dense function**. Whether it gives real capture depends only on whether its $U$-part $H\vert_U$ can be cancelled by the low pieces. By 41 Lemma 4.4 the $U$-part has $\ell^1$ mass $\ge2^{T/2}$-ish, so it cannot be dropped for free. It can, however, be matched by low pieces if $H\vert_U$ lies in their span. So Conj 4.7 sits right next to the actual lower bound, restricted to the class "$K=2$ unit-coefficient webs".

### 6.3 The whole-cube instance is the integer flat-tiling question

**Proposition 6.2 (reduction). Proved.** Suppose there are:
- a set $P\subseteq\F_2^n$ with $\lvert P\rvert<S$;
- flats $B_1,\dots,B_r$ of dimension $>T$, pairwise disjoint off $U$;
- low flats $L_1,\dots,L_s$ (dimension $\le T$), with $U:=\bigcup L_u$ and $P\cap U=\emptyset$;
- and $\F_2^n=P\sqcup U\cup\bigsqcup_i(B_i\setminus U)$.

Take the family consisting of the uniform state on $\F_2^n$ (red), the uniform states on the $B_i$ (blue), and the low pieces $L_u$. It is $2$-locally finite on $U^c$, and $\{\text{red}\}\cup\{\text{blue}\}$ is one unrooted anchored component whose red pocket is $P$. With $M=1+r+s$, Conj 4.7 then asserts
$$\lvert P\cap\Lambda_k\rvert\ \le\ C(1+r+s)\,\mathrm{polylog}(n).$$

*Proof.*
- A point of $U^c$ lies in red and in at most one blue flat.
- Every blue flat lies inside red, and its trace is all of it, with constant ratio. So it is an agreeing edge (its level is large, since $\dim>T$ and $\lvert U\rvert\le s2^T$ can remove at most $\tfrac34$ once $\dim B_i\ge T_2$). Blue flats of dimension $\le T_2$ are near-low, and 41 Lemma 4.1 charges them at $D(T_2)$ each.
- The red private cell is $P$, which is small, so it is not a root. Blue flats have no private points.
- The trace graph is a star, so there are no cycles and no holonomy, and no rigid pairs (uniform phases).
- $h=\mathbf 1_P\ne0$, so the component is anchored. $\square$

So the coordinator's cube-carving question is literally Conj 4.7's simplest instance. By Prop 6.1 it is also an instance of 37 Conj 6.1: a tiling with $P\supseteq(1-o(1))\Lambda_3$ and $r+s\le n^{2+\epsilon}$ would give $\kappa\ge N/2$ with $M\le n^{2+\epsilon}$.

### 6.4 Partial results on the tiling question

**Lemma 6.3 (RM parity of pockets). Proved.** In the setting of Prop 6.2 (uniform phases), put $\Phi=\mathbf 1_U-\sum_i\mathbf 1_{B_i\cap U}$ and $O=P\cup\{x\in U:\Phi(x)\text{ odd}\}$. Then $\mathbf 1_O\in\mathrm{RM}(n-T-1,n)$. Hence:
- (a) $\lvert O\rvert\ge2^{T+1}$;
- (b) every flat of dimension $\ge n-T$ meets $O$ in an even number of points.

With Clifford phases, the same holds with $T+1$ replaced by $\lceil(T+1)/2\rceil$.

*Proof.* The partition identity reads $\sum_i\mathbf 1_{B_i}=\mathbf 1-\mathbf 1_P-\Phi$. Fourier coefficients of flats of dimension $\ge T+1$ lie in $2^{T+1}\Z$, and so does $\hat{\mathbf 1}$. So $g:=\mathbf 1_P+\Phi$ has $\hat g\equiv0\bmod2^{T+1}$.

For a flat $B$ of codimension $c\le T$, $\sum_{x\in B}g(x)=2^{-c}\sum_{\xi\in\vec B^\perp}\pm\hat g(\xi)\equiv0\bmod2^{T+1-c}$, which is even. So $\mathbf 1_O=g\bmod2$ is orthogonal over $\F_2$ to all flats of codimension $\le T$. These span $\mathrm{RM}(T,n)$, and $\mathrm{RM}(T,n)^\perp=\mathrm{RM}(n-T-1,n)$. The minimum weight of that code is $2^{T+1}$.

The $\Z[i]$ case is the same with $(1+i)$: codimension $c$ costs $(1+i)^{2c}$. $\square$

This is the $\F_2$ shadow of 41 Lemma 4.4 (anchoring). It forces $U$ to carry $\ge2^{T+1}-\lvert P\rvert$ odd points, i.e. $\ge2$ low flats. It does **not** force the number of low flats to grow with $\lvert P\rvert$. Nor does the fibre version: projecting along all low directions shows that pocket sums vanish on every coset avoiding $U$, and that is vacuous once $sT\ge n$.

**Proposition 6.4 (coordinate subcubes need $\binom n4$ pieces). Proved.** Suppose, in Prop 6.2, every blue flat is a coordinate subcube, $k=3$, and $\lvert P\cap\Lambda_3\rvert\ge\tfrac78N$. Then $r\ge\tfrac12\binom n4-s\,D_4(T)$, where $D_4(T)=\binom T{\le4}$ bounds the weight-4 points of a $T$-flat.

*Proof.* Let $f(C)$ be the number of coordinates a subcube $C$ fixes to $1$, and $R(C)$ its free set, with $\lvert R\rvert\ge T+1\ge4$.
- If $f\ge4$, $C$ holds at most one weight-4 point.
- If $f\le3$, $C$ holds $L_3=\binom{\lvert R\rvert}{3-f}\ge1$ weight-3 points and $\binom{\lvert R\rvert}{4-f}\le\frac{n}{4-f}L_3$ weight-4 points.

Weight-3 points inside blue flats are not pockets, so $\sum_CL_3(C)\le N/8$.

Weight-4 points lie in $U$ (at most $sD_4(T)$ of them, by 04 Lemma 2.1) or in exactly one blue subcube. Hence
$$\binom n4\le sD_4(T)+\#\{C:f\ge4\}+n\sum_CL_3(C)\le sD_4(T)+r+nN/8 .$$
Since $nN/8\le\tfrac12\binom n4$ for large $n$, the claim follows. $\square$

So with coordinate flats, pocket mass $N$ costs $M\gtrsim n^4/48$ pieces, and Conj 4.7 holds for this sub-instance with a factor $n$ to spare.

**General flats: what breaks, and the evidence (Sketch).**
- The subcube argument dies at once: the even coset $E=\{\lvert x\rvert\text{ even}\}$ is one flat of dimension $n-1$ that avoids $\Lambda_3$ and swallows every weight-2 and weight-4 point.
- Block-parity flats $F_c=\{x:\text{parity of block }b=c_b\}$ with $\lvert c\rvert\notin\{1,3\}$ are also single flats avoiding $\Lambda_3$. For $B=5$ blocks, $F_{11111}$ alone holds $(n/5)^5$ weight-5 points.
- Sketch: once $B\le(2+\epsilon)\log_2n$, flats of codimension $B$ avoiding $\Lambda_3$ are forced by column collisions into this block-parity shape.
- Tilings I built:
  - the parity recursion $\tau_3(n)=\sigma_2(n-1)+\tau_3(n-1)$ gives $\approx n^4/24$ flats;
  - block-parity refinement, recursing on the bad classes $\lvert c\rvert\in\{1,3\}$, ends with at least one flat per surviving pocket point at the last level.
  
  **None goes below $N$.** In every construction the pocket points get separated one at a time at the bottom level.

**Conjecture 6.5 (flat-tiling around the layer).** For some constant $C$ and every tiling as in Prop 6.2 with general flats,
$$\lvert P\cap\Lambda_k\rvert\ \le\ (1+r+s)\cdot D\big(\log_2\lvert P\rvert+C\big)\cdot\mathrm{polylog}(n).$$

*Heuristic.*
- If $P$ is a union of $t$ flats of dimension $\le\log_2S$, the complement tiles with $\le tn$ flats, and rigidity gives $\lvert P\cap\Lambda\rvert\le tD(\log_2S)$.
- A natural (unproved) route: show that $P$ is covered by $\mathrm{poly}(r+s)$ flats of dimension $O(\log S)$. Naive complementation fails, because removing $r$ disjoint flats of codimensions $c_i$ yields up to $\prod c_i$ pieces.
- Conj 6.5 is the whole-cube case of Conj 4.7. **Refuting it (a tiling of $\F_2^n$ minus most of $\Lambda_3$ by $n^{2+\epsilon}$ high plus low flats) would refute 37 Conj 6.1 and 41 Conj 4.7 at once.**

### 6.5 Addendum hand-back

1. **41 Prop 2.1: Correct.** Independently re-derived; the hypothesis $\epsilon<\tfrac16$ is used in the union bound. It is complementary to §2 here ($M=n$, all of $\Lambda_k$) and §4 (exact $K=2$). §2's hyperplane family has no large cells, so only 41 Lemma 3.2(e) can root it: Question 2.5 is the rooting question for it.
2. **Prop 6.1 (Proved):** anchored layer-dense pockets give $\kappa\ge(\sum\lvert P\cap\Lambda\rvert)^2/(\sum\lvert P\rvert+4\lvert Y\rvert)$. So **Conj 4.7 is necessary for 37 Conj 6.1**; it cannot be bypassed inside the $\kappa$ programme.
3. **Prop 6.2 (Proved):** the whole-cube instance of Conj 4.7 is the integer flat-tiling question of $\F_2^n$ minus a layer-rich pocket (the coordinator's Alon–Füredi-type question). **Lemma 6.3 (Proved):** the pocket together with the odd part of $U$ is a Reed–Muller codeword of $\mathrm{RM}(n-T-1,n)$ ($\Z[i]$: $\lceil(T+1)/2\rceil$).
4. **Prop 6.4 (Proved):** with coordinate subcubes, pocket mass $\tfrac78N$ costs $\ge\tfrac12\binom n4$ pieces. General flats evade this through the even coset and block parities. Sketched constructions never beat $N$ flats.
5. **Conjecture 6.5** (tiling bound $\lvert P\cap\Lambda\rvert\le M\cdot D(\log\lvert P\rvert+C)\,\mathrm{polylog}$) is the precise combinatorial core. It is neither proved nor refuted.

**Next:**
- (i) Prove Conj 6.5 via "a small pocket of a flat tiling is covered by $\mathrm{poly}(M)$ flats of dimension $O(\log S)$", or find the counterexample.
- (ii) Numerics: the minimum number of flats tiling $\F_2^n\setminus\Lambda_3$ (no $U$) for $n\le10$. The structure of optimal tilings would show whether the ratio pockets/flats can exceed $\mathrm{polylog}$.
- (iii) Handle the $U$-part (low pieces may overlap arbitrarily) after (i).
