# Round 20, angle 09: algebraic invariants beyond single projections (2026-09-19)

Pure math, no computation (brief rule).

## Plan
1. Re-read the framework (round 18 README), the descent cap (round 19, 09), round 7's flattening barrier.
2. (a) Stabilizer-relative flattenings: quotient by stabilizer structure so images $F(T^{\otimes m})$ have small rank while $T^{\otimes n}$ has large rank. Decide whether any such invariant can exist (barrier check first).
3. (b) Dimension count / constructible sets: parameter count of 4 images vs orbit dimension of $T^{\otimes n}$.
4. (c) Catalecticant / apolarity relative to stabilizer "monomials".
5. Test anything that survives on $\{4,5,6,6\}$, $\{5,5,5,6\}$, $\{6,6,6,6\}$.
6. Verdict.

## Entry 1 (2026-09-19): the monotone barrier. Every counting invariant needs a local exponential jump

Setup (round 18 README, round 19 route 09). A pattern $P=\{d_1,\dots,d_k\}$ is *realized at $n$* if $T^{\otimes n}=\sum_jF_j(T^{\otimes(n-d_j)})$ with stabilizer maps $F_j$. Realized at $n$ implies realized at every $n'\ge n$. So **$P$ is dead iff it is dead at infinitely many $n$.**

**Definition.** A *stabilizer monotone* is a function $\mu$ on vectors of all sizes with
- (M1) $\mu(u+v)\le\mu(u)+\mu(v)$ and $\mu(cv)=\mu(v)$ for $c\ne0$;
- (M2) $\mu(F(v))\le\mu(v)$ for every stabilizer map $F$ (any input and output sizes).

Put $g(N)=\mu(T^{\otimes N})$.

Examples:
- stabilizer rank $\chi$ and unit rank $\nu$;
- the *stabilizer-relative flattening* $\hat\mu_L(v)=\max_F\operatorname{rank}L(F(v))$ for any family of linear maps $L$ (matrices), the max over stabilizer maps $F$ into the size where $L$ lives. (M1): $\operatorname{rank}L(F(u+v))\le\operatorname{rank}L(Fu)+\operatorname{rank}L(Fv)$. (M2): $F\circ G$ is a stabilizer map.
- the catalecticant and Galois-projected variants of $\hat\mu_L$.

The max over $F$ is **forced**: a counting argument must bound $\operatorname{rank}L(A_j)$ for an unknown $A_j=F_j(T^{\otimes m_j})$, so it bounds $\hat\mu_L(T^{\otimes m_j})$ implicitly. A counting argument that also uses the checks of $A_j$ is no stronger: $A_j$ has $\ge d_j$ checks automatically, and $F_j\otimes I_N$ keeps them.

**Lemma 1.1 (jump lemma, Proved).** Let $\mu$ be a stabilizer monotone.
1. If $P$ is realized at $n_0$, then $g(N)\le\sum_jg(N-d_j)$ for all $N\ge n_0$.
2. Hence $\mu$ kills $P$ (by counting) iff $g(N)>\sum_jg(N-d_j)$ for infinitely many $N$.
3. $g$ is nondecreasing, since $T^{\otimes N}=\langle0\rvert T^{\otimes(N+1)}$.
4. $g(N+M)\le\chi(M)\,g(N)$, since $T^{\otimes(N+M)}=\sum_{i\le\chi(M)}T^{\otimes N}\otimes s_i$.
5. $g(N)\le\chi(N)\,g(0)$, since stabilizer states are images of the scalar $1$.

*Proof.* (1) Tensor the identity with $T^{\otimes(N-n_0)}$ and apply (M1), (M2). (2) is (1) plus upward closure. (3)–(5) are (M2) applied to the displayed identities. $\square$

**Corollary 1.2 (what a counting kill of the wall costs, Proved).** For $P=\{4,5,6,6\}$, a counting kill needs infinitely many $N$ with
$$g(N)>g(N-4)+g(N-5)+2g(N-6).$$
- If $g$ grows regularly, $g(N)\asymp\beta^N$, this says $\sum_j\beta^{-d_j}<1$, i.e. $\beta>\lambda_P=2^{0.388}$.
- Then $\chi(N)\ge g(N)/g(0)$ gives $\chi(T^{\otimes N})=\Omega(2^{0.388N})$.

So a *regular* monotone that kills the wall proves an exponential lower bound on $\chi(T^{\otimes N})$ with rate above $0.383$ ($\{5,5,5,6\}$) or $0.388$ ($\{4,5,6,6\}$). The same holds for $\{6,6,6,6\}$ with rate $1/3$.

**Remark (why "regular" cannot be dropped, and why that does not help).** Lemma 1.1 only needs a jump at infinitely many scales. For $\{4,5,6,6\}$, with $r_d=g(N-d)/g(N)$, the jump reads $r_4+r_5+2r_6<1$. Parts (3)–(4) only force $r_d\ge1/\chi(d)$, and $1/4+1/6+2/6=3/4<1$, so an irregular $g$ is not ruled out a priori. But $r_5,r_6\ge1/\chi(6)=1/6$ by (3)–(4), so the jump forces $r_4<1/2$, i.e. **$g(N)>2g(N-4)$ at infinitely many large $N$**: a certified multiplicative gap of $2$ over 4 scales (QPG allows at most $3$). For $\{6,6,6,6\}$ it forces $g(N)>4g(N-6)$. No known lower-bound technique gives any constant-factor gap between $\chi(N-4)$ and $\chi(N)$ at large $N$. The best is route 11's additive $+1$ per 2 qubits, i.e. $r_2\ge1-O(1/g)$. (Heuristic.)

**Consequence.** Flattening, catalecticant or Galois-rank invariants, however stabilizer-relative, fall under Lemma 1.1 **if they are used by counting**. Round 7's barrier ("every flattening certifies at most tensor rank") is the special case $F=\mathrm{id}$. The stronger obstruction is that *every* scalar subadditive monotone is at the Theorem-U wall. Descent escapes this only because it is **not a scalar count**: it maps the whole identity to a new identity and uses a base fact ($T^{\otimes n}$ has no Pauli symmetry). So a new kill must be *functorial* (identity to identity) or *linear* (subspace membership), not a count.

## Entry 2 (2026-09-19): idea (b), dimension counts, is empty. Idea (c), apolarity, reduces to linear membership

**Proposition 2.1 (no dimension count exists, Proved).** Fix $n$ and $P$. The set $\mathcal R_P(n)$ of vectors with a pattern-$P$ decomposition is a **finite** union of linear spaces of dimension $\le k$, namely $\mathrm{span}\{F_j(T^{\otimes m_j})\}_j$, since there are finitely many stabilizer maps up to scalar. $T^{\otimes n}$ is one point, defined over $\mathbb Q(\omega)$.
- Over $\mathbb C$, dimension comparisons say only that a *generic* vector is not in $\mathcal R_P(n)$. That says nothing about the special point $T^{\otimes n}$.
- Deforming the target does not help. For $\psi_t=\ket0+t\ket1$, an identity $\psi_t^{\otimes n}=\sum_jF_j(\psi_t^{\otimes m_j})$ cannot hold on a curve of $t$: compare the $\ket{1^n}$-coefficient $t^n$ with the right side, which has degree $\le\max m_j<n$. So the locus of valid $t$ is finite, and QPG's identity is itself rigid at $t=\omega$. Any deformation or orbit-dimension argument would kill QPG too.
- The continuous stabilizer of $T^{\otimes n}$ inside the group generated by stabilizer maps is trivial (only finite Clifford symmetries: permutations and $K$). So "orbit dimension" is $0$ on both sides.

The only algebraic-geometry content left is **arithmetic**. Descend from $\mathbb Q(\omega)$ to $\mathbb Q(i)$: the Galois span lemma, and $T^{\otimes n}\in V$ iff $\mathrm{cat}_n,D_n\in V$ for every $\mathbb Q(i)$-rational $V$. That is angle 03's territory (labels, pencils). $\square$

**Proposition 2.2 (apolarity collapses, Proved).**
1. *Multilinear catalecticants.* For $A\subseteq[n]$, the span of $\{\langle s\rvert_Av : s \text{ a stabilizer state on }A\}$ equals the span of $\{\langle x\rvert_Av\}$, because stabilizer states span $(\mathbb C^2)^{\otimes A}$. This is the ordinary flattening image, of dimension $1$ for $T^{\otimes n}$. Round 7's barrier applies.
2. *Symmetric apolarity.* $T^{\otimes n}=(x_0+\omega x_1)^n$ has Waring rank $1$. Relative to the 18 symmetric stabilizer rays, round 15 already gives the mod-4 wall: $T^{\otimes m}$ lies in their span iff $m\le5$.
3. *Stabilizer-relative apolarity.* Take as "apolar ideal" the left ideal of operators killing a term. The natural relative statement is: $v\in\sum_jC_j$, for stabilizer codes $C_j$, iff $v\perp\bigcap_jC_j^{\perp}$. This is **linear membership in a sum of codes**, which Entry 3 studies. $\square$

So (b) is empty and (c) is either round 7, round 15, or the code relaxation below. The only non-counting algebraic object left is subspace membership.

## Entry 3 (2026-09-19): the code relaxation. Which tools only see checks

**Definition.** A pattern $P$ is *code-realized at $n$* if $T^{\otimes n}\in\sum_jC_j$, where each $C_j$ is a stabilizer code, i.e. the joint $+1$ space of a signed isotropic group $S_j$, with $\dim C_j\le2^{n-d_j}$. The components are arbitrary vectors of $C_j$; the requirement that they be images of $T^{\otimes m_j}$ is dropped.

**Lemma 3.1 (Proved).**
1. Realized at $n$ implies code-realized at $n$. In the normal form $F(v)=C_{\rm out}((\langle0^k\rvert C_{\rm in}v)\otimes\ket{0^{n-m+k}})$, the image lies in the code $C_{\rm out}\big((\mathbb C^2)^{\otimes(m-k)}\otimes\ket{0^{n-m+k}}\big)$, of dimension $\le2^{m}$.
2. Code-realized patterns are upward closed ($C_j\mapsto C_j\otimes(\mathbb C^2)^{\otimes N}$) and down-closed in the savings. Splitting (S) also holds.

**Lemma 3.2 (code descent, Proved).** Suppose $P$ is code-realized at $n$ and $j$ is any index. Then a sub-multiset of $\{d_i-2\}_{i\ne j}$ is code-realized at $n-2$ or $n-1$.

*Proof.* Pick $\sigma Q\in S_j\setminus\{\pm I\}$, which exists since $d_j\ge1$. Then $\Pi_{-\sigma Q}C_j=0$. For $i\ne j$, $\Pi_{-\sigma Q}C_i$ is one of:
- $0$ or $C_i$, if $Q\in\pm S_i$;
- the code of $\langle S_i,-\sigma Q\rangle$, if $Q$ commutes with $S_i$ but is not in it;
- the code of $\langle S_i\cap Q^{\perp},-\sigma Q\rangle$, of the same dimension, if $Q$ anticommutes with some element of $S_i$. (Standard: $\Pi_{-\sigma Q}$ is a scaled isometry on $C_i$.)

In every case this is a code of dimension $\le\dim C_i$.
- **$Q\ne Z^{\otimes n}$.** Apply route 05's gadget $\Gamma_Q$, which is a stabilizer map with $\Gamma_Q\Pi_{-\sigma Q}T^{\otimes n}\propto T^{\otimes(n-2)}$. A stabilizer map sends a code of dimension $D$ into a code of dimension $\le D$: compose it with the encoding isometry and use the normal form. So the image lies in a code on $n-2$ qubits of dimension $\le2^{n-d_i}$, i.e. codimension $\ge d_i-2$.
- **$Q=Z^{\otimes n}$.** Use the gluing $\langle\mathrm{cat}_2\rvert(T\otimes\cdot)$. Note $T\otimes C_i\subseteq(\mathbb C^2)\otimes C_i$, a code on $n+1$ qubits of dimension $2\dim C_i$. After the contraction the image lies on $n-1$ qubits in dimension $\le2^{n-d_i+1}$, i.e. codimension $\ge d_i-2$.

For the base case, $T^{\otimes n}$ lies in no proper code, since it has no Pauli symmetry. $\square$

**Corollary 3.3 (Proved).** Round 19's criterion ($d_{(t)}\ge2t-1$ for all $t$ implies dead) holds verbatim for code-realizability. Every descendant of $\{4,5,6,6\}$, $\{5,5,5,6\}$ and $\{6,6,6,6\}$ is code-realized, by 3.1(1) and route 09's Thm 3.2. So **the wall sits at exactly the same place at code level.**

**Which tools are code-level** (valid when components are arbitrary code vectors):
- descent and the gadgets;
- signed-check separation (route 09 Prop 2.4, since it is descent);
- the $\mathbb F_2$-symplectic data of the $S_j$ (angle 04);
- the Galois statement "$T^{\otimes n}\in V$ iff $\mathrm{cat}_n,D_n\in V$" (codes are $\mathbb Q(i)$-rational);
- the local covering lemma (Entry 4).

**Which tools are not code-level:** counting ($\chi$), unit accounting ($\nu$), the pencil theorem, multi-kill, and the cheap-set tests. All of these use the rank of the components, so all of them are stabilizer monotones used by counting, and Entry 1 caps them.

**Proposition 3.4 (dichotomy, Proved as a logical statement).** For each wall pattern $P$, exactly one of the following holds.
- (i) $P$ is code-realizable at some $n$. Then no check-only argument kills $P$. Every kill must use component ranks, and Entry 1 says a counting use needs certified jumps $g(N)>2g(N-4)$ at infinitely many $N$.
- (ii) $P$ is never code-realizable. Then the kill is pure linear algebra of stabilizer codes: $T^{\otimes n}\notin C_1+\dots+C_4$ for all $n$.

**The invariant $\rho_d$.** Let $\rho_d(n)$ be the least $k$ with $T^{\otimes n}\in\sum_{j\le k}C_j$ and $\dim C_j\le2^{n-d}$. It is nonincreasing in $n$ (tensor up); put $\rho_d^\infty=\lim_n\rho_d(n)$. Then (Proved):
- $\rho_d(d)=\chi(T^{\otimes d})$, since codes of dimension 1 are rays;
- descent gives $\rho_d^\infty\ge\rho_{d-2}^\infty+1$, with $\rho_1^\infty,\rho_2^\infty\ge2$;
- $\rho_2^\infty=2$ and $\rho_4^\infty=3$ (QPG);
- for $d=6$, $4\le\rho_6^\infty\le6$. The upper bound is QPG followed by $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$.

**$\{6,6,6,6\}$ dies at code level iff $\rho_6^\infty\ge5$.** Also $\chi(T^{\otimes d})\ge\rho_d^\infty$. So a proof that $\rho_d^\infty$ grows exponentially would already be an exponential lower bound on $\chi$. A proof that $\rho_{2t-2}^\infty\ge t+1$ for all $t$ is only a *linear* statement, yet it would kill the entire frontier family $\{(2t-2)^t\}$ of route 09. This is the one place where the wall question becomes linear instead of exponential.

Addendum to Entry 3 (Proved).
- $\{5,5,5,6\}$ code-realized forces $\rho_5^\infty\le4$, because a code of dimension $\le2^{n-6}$ has dimension $\le2^{n-5}$. So **$\rho_5^\infty\ge5$ kills $\{5,5,5,6\}$**.
- Known: $4\le\rho_5^\infty\le6$. The lower bound is descent, $\rho_5\ge\rho_3+1\ge\rho_1+2$. The upper bound splits QPG's codim-4 codes.
- Sanity check: code descent alone proves that $T^{\otimes6}$ is not in a sum of three 2-dimensional codes, i.e. not a sum of three *generalized* pairs $\alpha_ja_j+\beta_jP_ja_j$ with arbitrary coefficients. This reproves by hand, and strengthens, the "$T^{\otimes6}$ is not 3 pairs" fact of round 13.

## Entry 4 (2026-09-19): a new code-level constraint, the local covering lemma

Notation. For a product basis $b\in\{X,Y,Z\}^n$, let $D_b$ be the group of Paulis that are diagonal in $b$ (on qubit $i$ either $I$ or $b_i$), a Lagrangian. For the check group $S_j$ of term $j$, put $z_j(b)=\dim(S_j\cap\pm D_b)$.

**Lemma 4.1 (local covering, Proved).** If $T^{\otimes n}\in\sum_jC_j$ (in particular, for any heterogeneous identity), then for **every** product basis $b$,
$$\sum_j2^{-z_j(b)}\ \ge\ 1 .$$

*Proof.* In the product eigenbasis $\{e_x\}_{x\in\mathbb F_2^n}$ of $b$, the coefficients are $\langle e_x\vert T^{\otimes n}\rangle=\prod_i\langle e_{x_i}\vert T\rangle\ne0$, since all six one-qubit stabilizer states overlap $T$ (round 18 Lemma 2.2). So $T^{\otimes n}$ has full support $2^n$. An element of $S_j\cap\pm D_b$ acts on $e_x$ by a sign $(-1)^{\ell(x)+c}$, with $\ell$ linear. Independent elements give independent $\ell$. So every vector of $C_j$ is supported on an affine subspace $A_j(b)$ of codimension $z_j(b)$. Full support forces $\mathbb F_2^n=\bigcup_jA_j(b)$, hence $2^n\le\sum_j2^{n-z_j(b)}$. $\square$

**What it says.** In every heterogeneous identity, and for every one of the $3^n$ product bases, the terms cannot all be "locally aligned". Since $\sum_j2^{-d_j}\le1/8$ for every 4-term winner (checked: $\{4,5,6,6\}$ gives exactly $1/8$, $\{5,5,5,6\}$ gives $7/64$, $\{6^4\}$ gives $1/16$), the covering must come from the **gap** $d_j-z_j(b)$. For every $b$, the profile $(z_j(b))_j$ must be one of the following, up to order:
- some $z_j=0$;
- two entries $\le1$;
- $(1,2,2,*)$;
- $(2,2,2,2)$.

Examples (Proved):
- *Z-aligned configurations are dead.* If every $S_j$ contains $\ge3$ independent $Z$-type elements, take $b=Z^n$. The sum is $\le4/8<1$.
- For route 19/02's A2 at $n=7$, $S_A$ and $S_B$ are of type $Z$, $X$ or GHZ. If both are $Z$- or GHZ-type, then $z_A(Z^n)\ge3$ and $z_B(Z^n)\ge4$. So one of the two pair units must have **no** $Z$-type check at all, or both must have $z\le1$. This is a new necessary condition on A2, but not a kill: pairs with spread groups satisfy it easily.
- It is not implied by descent. It constrains alignment, not savings. Even the realized $\{2,2\}$ identity $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$ is tight: $z=1$ for both terms at $b=Z^2$, so $1/2+1/2=1$.

**Why it cannot kill a pattern wholesale (Heuristic, strong).** Each $g\in S_j$ is $b$-diagonal only for $3^{n-\lvert g\rvert}$ of the $3^n$ bases. A group all of whose nonidentity elements have weight $\ge w$, and in which no two independent elements agree wherever both act, has $z(b)\le1$ for every $b$. Such groups of dimension 6 exist in abundance for $n\gg6$ (spread codes). Four of them satisfy Lemma 4.1 for every $b$. So the lemma kills only configurations aligned with some product basis. The adversary avoids those by spreading, exactly as QPG's pair units must: QPG's three 5-qubit pairs satisfy $\sum_j2^{-z_j(b)}\ge1$ with dimension-4 groups.

**Rank-level strengthening (Proved, weak).** Applied to a stabilizer decomposition $\{s\}$ of $T^{\otimes n}$, the lemma says $\sum_s2^{-z_s(b)}\ge1$ for every $b$. This is a clean necessary condition on optimal decompositions, but it yields only $\chi\ge1$-type bounds, because one GHZ-like $s$ per basis direction can carry the covering.

## Entry 5 (2026-09-19): what is left for an algebraic kill (leads)

By Entries 1–4, an argument that can go past the wall must be **functorial** (map the identity to another identity), and it must use the ranks of the components through something other than a scalar count. Three concrete shapes are left.

**L1. Loss accounting in descent (Sketch).** Route 09 charges every surviving term a loss of 2. The charge can be smaller. Write the descended term as $\Gamma_Q\Pi_{-\sigma Q}F_i(T^{\otimes m_i})$. Suppose $\Pi_{-\sigma Q}F_i=F_i\Pi_{\tau Q'}$ for an input Pauli $Q'$, which happens when $Q$ pulls back through $F_i$.
- If $Q'$ is, up to local $K$, a weight-2 $Z$-type check, then $\Pi_{\pm Z_aZ_b}T^{\otimes m_i}=(\text{stabilizer})\otimes T^{\otimes(m_i-2)}$. The term then keeps its saving at size $n-2$.
- If $Q'=Z_a$, it loses only 1.

In $\{4,5,6,6\}$, delete the $d=4$ term. The default descendant is $\{3,4,4\}$.
- If a $d=6$ survivor loses $\le1$, the descendant is $\{3,4,5\}$, which the descent criterion kills.
- If the $d=5$ survivor loses $0$, the descendant is $\{4,4,5\}$, also killed.
- If the $d=5$ survivor loses exactly 1, the descendant is $\{4,4,4\}$, which is alive. So this case does not help.

So **a wall identity must avoid, for every $\sigma Q$ in every $S_j$, all cheap pull-backs into every other term.** This is a joint condition on 4 groups and 4 maps, and it is the natural next thing to formalise. Angles 02 and 04 are close to it.

**L2. The code question (Entry 3).** Decide whether $\rho_6^\infty\ge5$ and $\rho_5^\infty\ge5$.
- A proof kills $\{6^4\}$ and $\{5,5,5,6\}$ by linear algebra alone.
- A code realization at some $n$ proves that checks alone can never kill them, which redirects all effort to rank-sensitive functorial tools.

I could not decide it by hand, and I have no confident estimate. The code relaxation is strictly weaker (it already gives $\rho_4^\infty=3<\chi(4)$), but only by as much as QPG saves.

**L3. Functorial covering.** Apply Lemma 4.1 at every node of the descent tree: at $n$, at $n-2$ after each deletion, and at $n-4$ where the $\{2,2\}$ leaves sit. Track how $\Gamma_Q\Pi_{-\sigma Q}$ transforms each $S_i$ (Entry 3's three cases, then the gadget).
- At the $\{2,2\}$ leaves the covering is tight ($1/2+1/2$).
- Route 11's Thm 3.4 forces both leaf groups to be exactly 2-dimensional.

A classification of code-level $\{2,2\}$ identities $T^{\otimes N}\in C'+C''$ (a rigidity statement, like angle 01's) would propagate upward through the tree. This is the most promising purely algebraic route I see. It is not attempted here.

## Verdict

- **No kill of $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$.** No construction either.
- **Proved (about 90%): the barrier.** Every stabilizer-relative flattening, catalecticant or Galois-rank invariant used by counting is a *stabilizer monotone*. A counting kill of the wall then needs certified jumps $g(N)>2g(N-4)$ (for $\{4,5,6,6\}$; $g(N)>4g(N-6)$ for $\{6^4\}$) at infinitely many $N$. For a regularly growing monotone that is an exponential lower bound $\chi(T^{\otimes N})=\Omega(2^{0.383N})$. This generalises round 7's flattening barrier from $F=\mathrm{id}$ to all stabilizer maps.
- **Proved (95%): ideas (b) and (c) are empty.** $\mathcal R_P(n)$ is a finite union of $\le4$-dimensional spaces, and the identities are rigid in $t$, so no dimension count exists. Stabilizer-bra apolarity is the ordinary flattening. Stabilizer-relative apolarity is linear membership in a sum of codes.
- **New framework (Proved, 90%): the code relaxation.**
  - Descent and its criterion hold verbatim at code level, and the wall sits at the same place.
  - The new invariant $\rho_d^\infty$ has $\rho_2^\infty=2$, $\rho_4^\infty=3$, $4\le\rho_5^\infty,\rho_6^\infty\le6$.
  - $\rho_6^\infty\ge5$ kills $\{6^4\}$, and $\rho_5^\infty\ge5$ kills $\{5,5,5,6\}$. These are *linear* questions; the full frontier family needs only $\rho_{2t-2}^\infty\ge t+1$.
  - Byproduct: "$T^{\otimes6}$ is not three generalized pairs", by hand.
- **New lemma (Proved, 95%): local covering.** $\sum_j2^{-z_j(b)}\ge1$ for every product basis $b$. It kills aligned configurations and adds a condition on A2, but not the patterns (Heuristic: spread groups evade it).
- **Leads:** L1 (loss accounting), L2 ($\rho_5^\infty,\rho_6^\infty$), L3 (functorial covering / code-level $\{2,2\}$ rigidity).
- **Confidence that some algebraic invariant of the kinds (a)–(c) kills the wall without an exponential-type input: under 5%.**
