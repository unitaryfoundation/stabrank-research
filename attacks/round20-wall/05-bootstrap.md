# 05 — Bootstrap / self-consistency at large $N$ (round 20, 2026-09-19)

Plan: (1) fix the framework and what "iterating an identity" produces; (2) compute the structure of the iterated decomposition (tree, check groups, counts sharing a check); (3) apply projection bound / multi-kill / level separation to the iterated object; (4) look for a growth-rate clash; (5) check that any claimed clash does not prove an exponential lower bound (sanity); (6) verdict for $\{4,5,6,6\}$, $\{5,5,5,6\}$, $\{6,6,6,6\}$.

## Entry 1 (2026-09-19): the iterated object and its forced structure

Conventions: `attacks/round18-pure/README.md` (stabilizer maps in normal form $F(v)=C_{\rm out}((\bra{0^k}C_{\rm in}v)\otimes\ket{0^{n-m+k}})$), `attacks/round19-pure/09-descent-cap.md` (patterns, (M), (S), Lemma 1.1, Thm 1.2, Prop 2.4). Let $P=\{d_1,\dots,d_4\}$ be realized at $n_0$: $T^{\otimes n_0}=\sum_jF_j(T^{\otimes(n_0-d_j)})$. Write $x=\lambda_P^{-1}$ with $\sum_jx^{d_j}=1$. Hand values (no computer; bisection by hand):

| $P$ | $x$ | $\lambda_P$ | $\alpha$ | $x^2$ |
|---|---|---|---|---|
| $\{4,5,6,6\}$ | $0.7642$ | $1.3086$ | $0.388$ | $0.584$ |
| $\{5,5,5,6\}$ | $0.7670$ | $1.3038$ | $0.383$ | $0.588$ |
| $\{6,6,6,6\}$ | $4^{-1/6}=0.7937$ | $2^{1/3}$ | $1/3$ | $0.630$ |
| QPG $\{4,4,4\}$ | $3^{-1/4}=0.7598$ | $1.3161$ | $0.396$ | $0.577$ |

**P-trees.** A *P-tree* is a finite rooted tree in which every internal node has exactly 4 children labelled by $d_1,\dots,d_4$. The saving of a node $u$ is $d(u)=$ sum of labels on the root path. For $N\ge n_0+\max_u d(u)$ over internal $u$, the tree gives an identity (Proposition 1.1 of round 18, applied recursively, using upward closure at every internal node)
$$T^{\otimes N}=\sum_{\ell\ \text{leaf}}A_\ell,\qquad A_\ell=G_\ell\big(T^{\otimes(N-d(\ell))}\big),\quad G_\ell=(F_{j_1}\otimes I)\circ(F_{j_2}\otimes I)\circ\cdots$$
Expanding each leaf into an optimal decomposition gives the *iterated decomposition* $D_N$ of $T^{\otimes N}$; for the full tree of depth $s$ it has $R_P(N)\asymp\lambda_P^N$ terms. The *leaf pattern* $L(\text{tree})=\{d(\ell)\}$ is realized at $N$ (it is a heterogeneous identity). Its weight is $\sum_\ell x^{d(\ell)}=1$ exactly, for every tree (multiplicativity).

**Lemma 1.1 (forced check groups, Proved).** For each node $u$ let $\mathcal C_u$ be the code $C_{\rm out}(\mathbb C^{2^{\,\cdot}}\otimes\ket{0\cdots0})$ containing the image of $G_u$, and $U_u$ its signed stabilizer group. Then $\dim U_u\ge d(u)$; $U_u\supseteq U_{\rm parent}$ (as signed groups, after the $\otimes I$ padding); and every term of $D_N$ lying below $u$ is fixed by every element of $U_u$ with the **same** sign.

*Proof.* The image of a stabilizer map $F:(\mathbb C^2)^{\otimes m}\to(\mathbb C^2)^{\otimes n}$ in normal form lies in a stabilizer code with $n-m+k\ge n-m$ checks. Compositions of stabilizer maps are stabilizer maps, so $G_u$ is one, with input size $N-d(u)$. A child's image lies inside the parent's image, hence inside $\mathcal C_{\rm parent}$; so the child code's group contains the parent's. Every vector in a code is fixed by each signed stabilizer with the sign that defines the code. $\square$

So $D_N$ is massively clustered: the $\asymp\lambda_P^{N-D}$ terms below a node of saving $D$ share a signed isotropic group of dimension $\ge D$. This is the "self-generated structure" of the brief. Entries 2–3 show that this structure is inert for every tool on the list. Entry 4 extracts the one genuinely new family of constraints (cross-level separation).

## Entry 2 (2026-09-19): pattern level — forced descents of $D_N$ are inert (Proved)

Let $\mathcal M^*$ be the set of finite multisets of integers (savings, nonpositive allowed) with a *witness* $t\ge1$: $d_{(t)}\le2t-2$. This is exactly the complement of the dead set of Thm 1.2 (a nonpositive saving is its own witness, $t=1$).

**Lemma 2.1 (closure, Proved).** $\mathcal M^*$ is closed under
- (a) lowering savings; (b) adding terms;
- (c) *substitution*: $X,Y\in\mathcal M^*$, $e\in X$ $\Rightarrow$ $(X\setminus\{e\})\cup(e+Y)\in\mathcal M^*$;
- (d) *single descent*: $X\in\mathcal M^*$ with a witness $t\ge2$, $e\in X$ $\Rightarrow$ $(X\setminus\{e\})-2\in\mathcal M^*$.

*Proof.* (a), (b): the $t$ smallest entries only go down. (c): let $t$ witness $X$ (its $t$ smallest entries are $\le2t-2$) and $s$ witness $Y$. If $e$ is not among the $t$ smallest, they survive. Otherwise take the other $t-1$ of them plus the $s$ smallest of $e+Y$: that is $t+s-1$ entries, all $\le\max(2t-2,\ e+2s-2)\le2t+2s-4=2(t+s-1)-2$. (d): if $e$ is not among the $t$ smallest, those $t$ become $\le2t-4$; if it is, the other $t-1\ge1$ become $\le2t-4=2(t-1)-2$. $\square$

(All patterns below have $d_{(1)}\ge1$, so every witness has $t\ge2$; (d) is the "exactness" half of 09 Thm 1.2 and is recorded only for completeness.)

**Base facts.** $P\in\mathcal M^*$ with $t=4$ for all three targets ($d_{(4)}=6$). Each one-term descendant $P\setminus\{d_j\}-2$ has witness $t=3$ with all entries $\le4$: $\{3,4,4\},\{2,4,4\},\{2,3,4\}$; $\{3,3,4\},\{3,3,3\}$; $\{4,4,4\}$. By (c), the leaf pattern of every P-tree is in $\mathcal M^*$ (induction on internal nodes, substituting $P$ into a leaf), with witness $t\ge2$.

**Theorem 2.2 (forced descents stay alive, Proved).** Let $v\ne$ root be a node of a P-tree, and apply descent (09 Lemma 1.1) to the identity of the tree at size $N$ with a signed check $\sigma Q\in U_v$ (both cases $Q\ne Z^{\otimes N}$ and $Q=Z^{\otimes N}$). If the killed set is exactly the leaves below $v$ (the forced part; Lemma 1.1), the descendant's leaf pattern $X_v=(L\setminus L_v)-2$ lies in $\mathcal M^*$.

*Proof.* Let $j$ be the root child above (or equal to) $v$. $X_v$ contains, for every root child $i\ne j$, the subtree pattern of $i$ shifted by $d_i-2$, and possibly more leaves (from the part of $j$'s subtree not below $v$). Start from $P\setminus\{d_j\}-2\in\mathcal M^*$ (witness 3, entries $\le4$); substitute each entry $d_i-2$ by $d_i-2+(\text{subtree pattern of }i\text{ relative to }i)$, which is a P-tree pattern or $\{0\}$ — in $\mathcal M^*$ either way; then add the remaining leaves. Use (c) and (b). $\square$

**Reading.** The forced clusters of $D_N$ are exactly subtrees, and killing a subtree is P-level descent followed by re-expansion. The calculus {Thm 1.2 base, descent, (M), (S), substitution/upward closure} has the model $\mathcal M^*$, which contains $P$, all P-trees and all their forced descendants, and none of the base-dead patterns. **So no argument using only patterns plus tree-forced sharing can kill any of the three targets** (it would equally have to fail in $\mathcal M^*$). Pattern-level bootstrap is inert. The same model also contains QPG and its trees, so there is no inconsistency with the realized world either.

## Entry 3 (2026-09-19): rank level — the projection tools are automatically satisfied by $D_N$

**Proposition 3.1 (projection-closure, Proved; tautological but decisive).** Let $\sigma Q\ne\pm I$ be any signed Pauli, $Q\ne Z^{\otimes N}$, and let $K$ be the set of terms of $D_N$ fixed by $\sigma Q$ (these are exactly the terms killed by $\Pi_{-\sigma Q}$). Then $\Gamma_Q\Pi_{-\sigma Q}D_N$ is a decomposition of $T^{\otimes(N-2)}$ with $\le R_P(N)-\lvert K\rvert$ terms. Hence every inequality of the form
$$r\ \ge\ \chi(N-2)+\#\{\text{terms killed by one signed Pauli}\}$$
(level-$e$ separation, multi-kill Prop 1.2 and Cor 1.3–1.4 of round 19 route 11, 09 Prop 2.4 in rank form), when applied to $D_N$, is *implied by* the existence of $D_N$ itself. The same holds for the pencil version (route 03 Lemma 3.1) and for unit accounting (stabilizer maps send units to units).

*Proof.* Route 05 Thm 2.4 (round 18): $\Gamma_Q\Pi_{-\sigma Q}T^{\otimes N}=T^{\otimes(N-2)}$ up to Clifford; stabilizer terms go to stabilizer terms or $0$. $\square$

So $D_N$ can only clash with such a tool through an **external** lower bound on $\chi(N-2)$ (or $\nu$, $c_n$, $F_n(\lambda)$) that exceeds what $D_{N-2}$-type objects provide. Every external bound we have is either at small $N$ (exact values up to 7) or polynomial ($c_{N+1}$, Mehraban–Tahmasbi $\tilde\Omega(N^2)$). Since P can first appear at an arbitrarily large $n_0$ and iteration only goes up, small-$N$ values never reach it.

**Proposition 3.2 (fake-world test, Proved at leading order).** Suppose, as the most hostile hypothesis, that the tree decompositions were optimal: $\chi(M)=R_P(M)$ for all large $M$. Level-$e$ separation (route 11 Lemma 1.1) applied to the forced cluster below a root child of saving $d$ requires $R_P(N-d)\le R_P(N)-R_P(N-2)$, i.e. at leading order
$$x^{d}+x^{2}\ \le\ 1\qquad(x=\lambda_P^{-1}),$$
worst at $d=d_{\min}$ (deeper clusters are smaller). Values: $\{4,5,6,6\}$: $0.341+0.584=0.925$; $\{5,5,5,6\}$: $0.265+0.588=0.853$; $\{6,6,6,6\}$: $0.250+0.630=0.880$; QPG: $0.333+0.577=0.910$. **All pass.** Multi-kill on forced clusters is weaker (it only certifies $\dim U_u-1$ kills). Fibonacci $\{2,4\}$ fails ($0.618+0.618>1$), and so does any pattern with $d_{\min}=1$ and $\lambda<\varphi$: the test is a potential-form shadow of descent and reproduces exactly the kills descent already has.

**Corollary 3.3 (Sketch; the obstruction, precisely).** A contradiction from $D_N$ via projection-type tools needs, for some $d\in P$, a proven bound $\chi(N-2)>R_P(N)-R_P(N-d)\asymp(1-x^d)\lambda_P^N$, i.e. an exponential lower bound at rate $\lambda_P$ — too strong, and exactly Theorem U. Iteration converts the *restricted* 4-term question into a statement about decompositions with $\asymp\lambda_P^N$ terms, which is the unrestricted regime. **The bootstrap goes the wrong way**: it throws away the "only 4 terms" information, which is the one thing a 4-term cap can exploit.

**Margin heuristic.** QPG trees are realized and have the same forced-cluster geometry, with $\lambda_{\rm QPG}/\lambda_P=1.006$ ($\{4,5,6,6\}$) and $1.009$ ($\{5,5,5,6\}$). Every forced-structure inequality above is continuous in $\lambda$ and holds with margin $\ge7\%$ for QPG. Such inequalities cannot separate $\lambda_P$ from $\lambda_{\rm QPG}$. **Heuristic.**

## Entry 4 (2026-09-19): the one new ingredient — unforced cross-level kills

Entries 2–3 treat only the *forced* sharing (subtrees). The tree also offers configurations whose simultaneous kill would be fatal. That gives true constraints that exist only because the identity can be iterated.

**Theorem 4.1 (cross-level separation, Proved).** Let $P$ be realized at size $M$ with terms $A_1,\dots,A_4$, and suppose $M-d_j\ge n_0$ for some $j$. Expand $A_j=F_j(T^{\otimes(M-d_j)})$ by *any* realization $T^{\otimes(M-d_j)}=\sum_xB_x$ of $P$, so $A_j=\sum_xA_{j,x}$ with $A_{j,x}=F_j(B_x)$. For $i\ne j$, if a signed Pauli $\sigma Q$ fixes both $A_i$ and $A_{j,x}$, then descent (09 Lemma 1.1; the $Z^{\otimes M}$ case by gluing) produces at size $M-2$ (or $M-1$) a sub-multiset of
$$Y_{i,j,x}=\big(P\setminus\{d_i,d_j\}\big)-2\ \cup\ \big(d_j+P\setminus\{d_x\}\big)-2 .$$
Whenever $Y_{i,j,x}$ is dead (Thm 1.2; the dead set is closed under deleting terms), such a $\sigma Q$ cannot exist.

Dead cases (order statistics need $\ge1,3,5,7,9$; the two "root" entries are always $\le4$ and pass, so the test is on the three grandchild entries $d_j-2+(P\setminus\{d_x\})$ against $5,7,9$):

| $P$ | $d_j$ | grandchild entries | dead? |
|---|---|---|---|
| $\{4,5,6,6\}$ | 4 | $\{7,8,8\},\{6,8,8\},\{6,7,8\}$ | no (third entry $<9$) |
| $\{4,5,6,6\}$ | 5 | $\{8,9,9\},\{7,9,9\},\{7,8,9\}$ | **yes**, all $x$ |
| $\{4,5,6,6\}$ | 6 | $\{9,10,10\},\{8,10,10\},\{8,9,10\}$ | **yes**, all $x$ |
| $\{5,5,5,6\}$ | 5 | $x=5$: $\{8,8,9\}$; $x=6$: $\{8,8,8\}$ | **yes** / no |
| $\{5,5,5,6\}$ | 6 | $\{9,9,10\},\{9,9,9\}$ | **yes** |
| $\{6,6,6,6\}$ | 6 | $\{10,10,10\}$ | **yes** |
| QPG $\{4,4,4\}$ | 4 | $\{6,6\}$ (with root $\{2\}$) | **yes** |

**Sanity.** The QPG row is also dead. So Theorem 4.1 is a structural *theorem about realized identities too*: in every QPG-type $\{4,4,4\}$ identity, no signed Pauli fixes a root term together with a grandchild of another branch. Being true for a realized pattern, the constraint cannot by itself kill the targets; it becomes a kill only if some mechanism *forces* such a shared check. Longer "caterpillars" (root $i$ plus a node deep along a chain of 6-labels in branch $j$) are also dead; chains along 4-labels are not (3 extra terms per level against saving growth 4 per level beats $2t-1$ only for labels $\ge6$).

**Lemma 4.2 (no weight-1 checks, Proved).** In a realization of $\{4,5,6,6\}$ or $\{6,6,6,6\}$, no term is fixed by a signed weight-1 Pauli. In $\{5,5,5,6\}$ only the $d=6$ term can be.

*Proof.* If $\sigma P_a$ fixes term $x$, then $\Pi_{-\sigma P_a}T^{\otimes n}=\ket{p}\otimes T^{\otimes(n-1)}$ up to a nonzero scalar ($\langle p\vert T\rangle\ne0$ for every Pauli eigenstate $p$). Contracting with $\bra p_a$ gives an identity at $n-1$ in which term $x$ dies and the others keep their inputs, so their savings drop by only 1. The descendants $P\setminus\{d_x\}-1$ are $\{4,5,5\},\{3,5,5\},\{3,4,5\}$; $\{4,4,5\}$ (and $\{4,4,4\}$ when $d_x=6$ in $\{5,5,5,6\}$); $\{5,5,5\}$. All are dead by 09 Thm 3.1 (3 terms, $d_{(2)}\ge3$, $d_{(3)}=5$), except $\{4,4,4\}$. $\square$

This is the heterogeneous analogue of route 11 Cor 1.5, and it is sharper than 2-qubit descent for these patterns.

### Entry 4b: can the iteration *force* a cross-level shared check? (the symmetry-orbit test)

The only freedom that iteration adds is the choice of the inner realization $\{B_x\}$, and in particular its placement by the symmetry group $G_m=\langle K\rangle^{m}\rtimes S_m$ of $T^{\otimes m}$, where $K=SX$.

**Lemma 4.3 (Proved).** $K\ket T=\omega\ket T$, and $KXK^\dagger=Y$, $KYK^\dagger=X$, $KZK^\dagger=-Z$. Hence the $G_m$-orbit of a Pauli $\varepsilon\bigotimes_ap_a$ is every Pauli with the same numbers $(\#Z,\#\{X,Y\})$; both signs occur if $\#Z\ge1$, and only the sign $\varepsilon$ if $\#Z=0$.

*Proof.* $X\ket T=\omega\ket0+\ket1$, then $S$ gives $\omega\ket0+i\ket1=\omega(\ket0+\omega\ket1)$. The conjugations are $SXS^\dagger=Y$, $S(XZX)S^\dagger=-Z$, $S(XYX)S^\dagger=-SYS^\dagger=X$. $\square$

**Criterion 4.4 (conditional kill, Proved as an implication).** Fix a realization at $n_0$ with terms $A_i=F_i(T^{\otimes m_i})$. Suppose that for some dead triple $(i,j,x)$ of the table there are:
1. a signed check $\sigma Q$ of $A_i$ that normalizes the code of $F_j$ and is not in $\pm U_j$. In normal form this gives an input Pauli $L'_Q$ on the $m_j$ inputs with $QF_j=c\,F_jL'_Q$, $c=\pm1$ (take $L'_Q=C_{\rm in}^\dagger(I_k\otimes L'')C_{\rm in}$, where $C_{\rm out}^\dagger QC_{\rm out}=L''\otimes(\text{$Z$-type on ancillas})$);
2. a signed check $sP'$ of $B_x$ (term $x$ of the same realization) with the same type $(\#Z,\#\{X,Y\})$ as $L'_Q$, and with $c\,s=\sigma$ achievable (automatic if $L'_Q$ contains a $Z$).

Then $P$ is not realized at $n_0$.

*Proof.* Work at $M=n_0+d_j+n_0$, where everything is tensored with $T$'s. Expand $A_j\otimes T^{\otimes(M-n_0)}$ using the size-$(M-d_j)$ realization $g\cdot(\text{the }n_0\text{ identity}\otimes T^{\otimes\cdots})$, with $g\in G_{M-d_j}$ chosen by Lemma 4.3 so that $g(sP'\otimes I)g^{-1}=(\sigma c)\,L'_Q\otimes I$. Then $Q\otimes I$ fixes $A_i\otimes T^{\otimes\cdots}$ with sign $\sigma$, and fixes $F_j(gB_x)$ with sign $c\cdot\sigma c=\sigma$. Now apply Theorem 4.1. $\square$

**Why this does not close (Heuristic, but sharp for the method).**
- Condition 1 can fail outright: $U_j$ has dimension $\ge5$ or $6$, and nothing forces a check of $A_i$ to commute with it. Route 11 Prop 2.2 (spreads) shows that Lagrangian-level data never forces sharing.
- Condition 2 is a clash between two finite *type spectra*: pull-back types versus check types of the $B_x$. Lemma 4.2 removes weight 1 from the check spectrum of every term of $\{4,5,6,6\}$ and $\{6,6,6,6\}$, which makes collisions *rarer*, not forced.
- The QPG row of Theorem 4.1 is dead too. So every QPG-type $\{4,4,4\}$ identity satisfies the same type-avoidance. This includes the $d=4$ term of $\{4,5,6,6\}$, which is why the table's $d_j=4$ row carries no constraint there. A forcing argument that does not use the sizes 5 and 6 of the check groups would also kill QPG, which is realized.

**Net.** Cross-level separation is a genuine new *necessary condition*, available only because the identity can be iterated. It is a joint condition on (checks of $A_i$) × (logical structure of $F_j$) × (checks of $B_x$). It becomes useful as a finite filter for any future candidate construction (e.g. route 02's A2 at $n=7$: add "no dead cross-level coincidence" to the lookup). It is not a kill by itself.

## Entry 5 (2026-09-19): the three targets separately, and "does anything grow too fast?"

**What grows in $D_N$.** Forced quantities are of two kinds.
- *Cluster sizes* ($\#$ terms sharing $U_u$): $\asymp x^{d(u)}R_P(N)$. They are a fixed fraction of the total, so they grow at exactly the recursion's rate. They cannot outgrow it.
- *Cluster dimensions* $\dim U_u\ge d(u)$: linear in the depth. Multi-kill converts dimension into kills at most one-for-one, so it gives only $O(N)$ increments.

Neither beats $\lambda_P^N$, and Prop 3.2 checks the only competition between them (cluster size against $R(N)-R(N-2)$), which passes with margin. **Heuristic but, I think, exhaustive for the listed tools.** No forced quantity outgrows the recursion.

**$\{4,5,6,6\}$.**
- Pattern bootstrap inert (Thm 2.2).
- New necessary conditions: no weight-1 checks in any term (Lemma 4.2); no signed check shared by any $A_i$ and a grandchild through the $d=5$ or $d=6$ branches (Thm 4.1).
- At $n=7$ (route 02's A2) these add to route 02's forced structure. Terms: $F(T^{\otimes3})$, $F'(T^{\otimes2})$, two units. Lemma 4.2 says the two $d=6$ units (rays or Pauli pairs) have **no weight-1 stabilizer**, so no unit contains a product factor $\ket p$. That is a hand-checkable restriction for the lookup.

**$\{5,5,5,6\}$.**
- Same inertness.
- Lemma 4.2 applies to the three $d=5$ terms.
- Cross-level separation holds except for the pairs ($d_j=5$, $d_x=6$).
- At $n=7$ (B6) the three $d=5$ terms are images $F(T^{\otimes2})$ (two units each), and **none of them factors as $\ket p_a\otimes(\cdot)$** on any qubit (Proved via Lemma 4.2). Only the $d=6$ unit may.

**$\{6,6,6,6\}$.**
- Every forced descendant is a tree over the extremal $\{4,4,4\}$.
- Cross-level separation holds for all triples, and there are no weight-1 checks.
- The bootstrap adds nothing to route 09's suggestion (rigidity of $\{4,4,4\}$ identities). The strongest constraints come from depth 1, i.e. from $P$ itself: every check of every term yields a QPG-type identity.
- Iteration only dilutes this. Deeper forced descendants are patterns like $\{10^{15}\}$, whose weights are no longer extremal ($15\cdot3^{-5/2}=0.96$), so no rigidity statement applies to them.

## Verdict

- **Proved:**
  - Lemma 1.1 (forced check groups).
  - Theorem 2.2 with Lemma 2.1: the non-dead set $\mathcal M^*$ is a model of the pattern calculus closed under iteration (substitution) and all forced descents. **Bootstrapping at the pattern level cannot kill $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$.**
  - Prop 3.1: every projection-type rank inequality applied to $D_N$ is witnessed by $D_N$'s own projection, so a clash needs an external exponential lower bound at rate $\lambda_P$. This is Theorem U; iteration discards exactly the "4 terms" information.
  - Prop 3.2: the hostile fake world $\chi=R_P$ passes level-$e$ separation for all three targets (margins $0.925$, $0.853$, $0.880$ against $1$), while it reproduces the known Fibonacci kill.
- **New constraints (Proved):**
  - Lemma 4.2: no weight-1 checks (except the $d=6$ term of $\{5,5,5,6\}$).
  - Theorem 4.1, cross-level separation, whose dead-triple table also holds for QPG.
  - Criterion 4.4, an implication: a matching (logical pull-back type, check type, sign) yields a kill. Its conditions are not forced.
- **Not achieved:** no contradiction and no construction. The bootstrap route is closed for the listed tools.
- **Confidence:**
  - Thm 2.2 / Prop 3.1: 95%.
  - Lemma 4.2: 95%.
  - Thm 4.1: 90% (inherits 09 Lemma 1.1).
  - Criterion 4.4: 85% (sign bookkeeping).
  - Chance that some bootstrap variant kills a target without new external input: under 5%.
