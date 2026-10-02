# Route 21 (round 21, phase 2): towards slope $>1/2$ for $\chi(D^n_2)$

Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Pure reasoning, no computation. Notation as in `02-many-terms.md`, `07-recursion.md`: for a stabilizer state $s$, $L_s$ its Lagrangian, $U_s=\pi_X(L_s)$ its direction space (X-part), $B_s=U_s^\perp=\{c:(0,c)\in L_s\}$. $D^m=D^m_2$.

## Plan
1. Work in the $\delta_0$-closed class $f(m):=\min_\gamma\chi(D^m+\gamma\delta_0)$ (which has $\chi(D^m)-1\le f(m)\le\chi(D^m)$), where weight-2 X-parts cost no junk beyond $\delta_0$.
2. Group kills: construct *commuting* killers by using the Z-freedom $B_s$ (route 7 only used T-rich terms, where this freedom vanishes).
3. Consequence: a "cherry" (two terms with weight-2 X-vectors sharing one vertex in different classes) gives $f(m)\ge2+f(m-3)$ (rate $2/3$). Test against the matched, Bell and GHZ$_4$ adversaries.
4. Identify the residual adversary (laminar class families) and what remains to prove.
5. Short remarks on options (b), (c).

## 1. The $\delta_0$-class and group kills with origin junk

Put $\psi_\gamma=D^m+\gamma\delta_0$ and $f(m)=\min_{\gamma\in\mathbb C}\chi(\psi_\gamma)$. Facts (all **Proved**, from the repo): $f(m)\le\chi(D^m)\le f(m)+1$ (5.1 of route 2: $\gamma$-drift $\le1$); $f(m)\ge\lceil(m-1)/2\rceil$ (restrict $x_1=1$: $W_{m-1}$); every optimal decomposition of $\psi_\gamma$ may be taken with all terms even ($Z^{\otimes m}\psi_\gamma=\psi_\gamma$, Lemma 2.1 of route 7), so all $U_s$ are even codes and $\mathbf 1\in B_s$.

**Lemma 1.1 (group kill in the $\delta_0$-class; Proved).** Let $\psi_\gamma=\sum_{l\le r}c_ls_l$ be a decomposition with even terms. Let $Q_1,\dots,Q_t$ be pairwise commuting Hermitian Paulis with $Q_ks_k=s_k$ ($k\le t$, distinct terms), whose X-parts $a_1,\dots,a_t$ are linearly independent and supported in a set $T$, $\lvert T\rvert=\tau$. Then
$$r-t\ \ge\ \chi\big(D^{m-\tau}+\gamma'\delta_0\big)\ \text{ for some }\gamma',\qquad\text{hence}\qquad f(m)\ge t+f(m-\tau)\ \text{ (for an optimal decomposition)}.$$

*Proof.* $\Pi:=\prod_{k\le t}\tfrac12(1-Q_k)$ is a product of commuting projectors; it kills $s_1..s_t$ and maps every other term to a stabilizer state or $0$. Restriction to $x_T=0$ is stabilizer-preserving. Expand $\Pi=2^{-t}\sum_{S\subseteq[t]}(-1)^{\lvert S\rvert}Q_S$, $Q_S=\prod_{k\in S}Q_k$; $Q_S$ is a Pauli with X-part $a_S=\sum_{k\in S}a_k$, nonzero for $S\ne\emptyset$ (independence) and supported in $T$. By P4, $(Q_S\psi_\gamma)(x)=\text{unit}\cdot\psi_\gamma(x+a_S)$. For $x_T=0$ the point $x+a_S$ has T-part $a_S\ne0$, so it is not $0$ and it lies in $\Lambda_2$ only if $\lvert a_S\rvert=2$ and $x=0$. Hence $(\Pi\psi_\gamma)\vert_{x_T=0}=2^{-t}\big(D^{m-\tau}+\gamma'\delta_0\big)$ with $\gamma'=\gamma+\sum_{S:\lvert a_S\rvert=2}(\text{unit})$. $\square$

Compare route 7 Lemma 4.2: there the span had to have minimum weight $4$ to avoid junk; in the $\delta_0$-class **weight-2 vectors are free**, because their only junk is at the origin. Compare route 2 §5.2 (multi-kill costs $j$ qubits for $j$ kills): consistent, since here $t$ kills cost $t$ slice qubits plus $\tau-t$ restrictions; the gain is that $\tau-t$ can be $O(1)$.

## 2. Commutation for free: the Z-freedom lemma

Every $q=(a,b)\in L_s$ gives a Hermitian Pauli $\pm i^{a\cdot b}X^aZ^b$ fixing $s$ (one sign). The elements of $L_s$ with X-part $a\in U_s$ form the coset $(a,b_a)+(0,B_s)$, $B_s=U_s^\perp$.

**Lemma 2.1 (commuting killers; Proved).** Let $s_1,\dots,s_t$ be stabilizer states and $a_k\in U_{s_k}$ such that
$$(\ast)\qquad a_1,\dots,a_t\ \text{are linearly independent and}\ U_{s_k}\cap\mathrm{span}(a_1,\dots,a_t)=\langle a_k\rangle\ \text{for every }k.$$
Then there are $q_k\in L_{s_k}$ with X-part $a_k$ that pairwise commute. With Lemma 1.1: if $s_1..s_t$ are terms of an optimal decomposition of $\psi_\gamma$ and all $a_k$ are supported in $T$, then $f(m)\ge t+f(m-\lvert T\rvert)$.

*Proof.* Write $q_k=(a_k,b_k+c_k)$ with $b_k$ fixed and $c_k\in B_k:=B_{s_k}$ free. The symplectic form is $\omega(q_i,q_j)=a_i\cdot(b_j+c_j)+a_j\cdot(b_i+c_i)$. 
*Claim:* for each $k$ the functionals $c\mapsto a_j\cdot c$ ($j\ne k$) on $B_k$ are linearly independent. Indeed a dependency means $\sum_{j\in J}a_j\in B_k^\perp=U_{s_k}$ for some nonempty $J\not\ni k$; by $(\ast)$ this sum is $0$ or $a_k$, both excluded by independence. 
So each $c_k$ can be chosen with prescribed values $a_j\cdot c_k$ for all $j\ne k$. Prescribe $a_i\cdot c_j=0$ for $i<j$, and then for $i<j$ prescribe $a_j\cdot c_i:=a_i\cdot b_j+a_j\cdot b_i$. Then $\omega(q_i,q_j)=0$ for all $i<j$. $\square$

**Remark 2.2.** This is exactly the regime route 7 did not consider. Route 7's Thm 4.3 used $T$-rich terms ($U_s\supseteq\mathrm{Even}(T)$); for those $B_s$ is constant on $T$, all the functionals $a_j\cdot c$ vanish, the Z-freedom is zero and commutation becomes the Hessian condition $a_i^{\mathsf T}(\beta_i+\beta_j)a_j=0$ (Witt-index cap $1/2$). Condition $(\ast)$ is the opposite regime: each term sees *only its own* killer vector inside the span. Then commutation costs nothing.

## 3. Classes, cherries and the rate-$2/3$ step

For an even code $U\le\mathbb F_2^m$ the relation $u\sim v\iff e_u+e_v\in U$ (or $u=v$) is an equivalence relation (sum of $e_u+e_v$ and $e_v+e_w$). Its classes of size $\ge2$ are the **classes** of $U$; the weight-2 vectors of $U$ are exactly the pairs inside classes, and $\mathrm{Even}(C)\subseteq U$ for each class $C$. For a term $s$ write $C_s(u)$ for the class of $u$ in $U_s$ (or $\{u\}$).

**Definition.** A **cherry** in a decomposition is a pair of distinct terms $k,l$ and vertices $u,v,w$, $v\ne w$, with $v\in C_k(u)$, $w\in C_l(u)$, $w\notin C_k(u)$, $v\notin C_l(u)$.

**Theorem 3.1 (cherry kill; Proved).** If some optimal decomposition of some $\psi_\gamma$ with $\chi(\psi_\gamma)=f(m)$ contains a cherry, then $f(m)\ge2+f(m-3)$.

*Proof.* $a_k=e_u+e_v\in U_k$, $a_l=e_u+e_w\in U_l$, independent, $\mathrm{span}=\{0,a_k,a_l,e_v+e_w\}$. $a_l\notin U_k$ and $e_v+e_w\notin U_k$ since $w\notin C_k(u)=C_k(v)$; symmetrically for $U_l$. So $(\ast)$ holds; Lemma 2.1 and Lemma 1.1 with $T=\{u,v,w\}$. $\square$

Hand check of the proof on one instance. Two Bell terms $s_k=\tfrac1{\sqrt2}(\lvert00\rangle+\lvert11\rangle)_{12}\lvert0\cdots\rangle$, $s_l=\tfrac1{\sqrt2}(\lvert00\rangle+\lvert11\rangle)_{23}\lvert0\cdots\rangle$. Pure $X_1X_2$ and $X_2X_3$ commute already; $\Pi=\tfrac14(1-X_1X_2)(1-X_2X_3)$. On $x_1=x_2=x_3=0$: $X_1X_2D^m$ contributes $D^m(e_1+e_2)=1$ at $x=0$, same for $X_2X_3$ and $X_1X_3$ (with sign $+$ from the product), so the restriction is $\tfrac14(D^{m-3}+(\gamma-1-1+1)\delta_0)$. Two terms killed, three coordinates. (Compare route 2's Bell move: one kill per two coordinates.)

**Proposition 3.2 (no cherry $\iff$ laminar; Proved).** A decomposition has no cherry iff the family of all classes of all terms is laminar (any two classes of *different* terms are disjoint or nested; classes of one term are disjoint anyway).

*Proof.* If $A=C_k(u)$ and $B=C_l(u)$ are not nested, pick $v\in A\setminus B$, $w\in B\setminus A$: a cherry. Conversely if $A\subseteq B$ then every $v\in A$ lies in $B=C_l(u)$, so no cherry at $u$ between $k,l$. $\square$

**Proposition 3.3 (forest kill; Proved).** Let $f_k\in U_{s_k}$ be pairs from distinct terms forming a forest $F$ with $c$ components on the vertex set $T$, and assume $(\ast)$. Then $f(m)\ge(\lvert T\rvert-c)+f(m-\lvert T\rvert)$; a spanning tree gives rate $(\tau-1)/\tau$. In a laminar family, $(\ast)$ forces $F$ to be a matching (rate $1/2$).

*Proof.* The first part is Lemmas 2.1 and 1.1. For the second, if $f_k=\{u,v\}$ and $f_l=\{u,w\}$ share $u$, then $C_k(u)$ and $C_l(u)$ are nested, say $C_k(u)\subseteq C_l(u)$, so $f_k\in U_{s_l}$, violating $(\ast)$ for $l$. $\square$

## 4. Testing against the known adversaries

**4.1 Matched adversary (route 2, Thm 3.2): defeated.** For $s_{J-I}$ with pairing $\pi$, the weight-2 vectors of $U_s$ are exactly the pairs $f_p$ (Prop 3.1(1) of route 2), so its classes are the pairs of $\pi$. Two matched terms with pairings $\pi\ne\pi'$ have a vertex $u$ with $\pi(u)\ne\pi'(u)$: a cherry $v=\pi(u)$, $w=\pi'(u)$. So $f(m)\ge2+f(m-3)$ at that step. If all matched terms share one pairing, the sector lemma (route 2, Cor 4.2) gives $r\ge\binom{m/2}2+1$. **Either way the matched adversary no longer caps the slope at $1/2$.** The reason Thm 3.2 does not apply: it is a *single-kill* cap in the class $\mathcal K_m$; the cherry kill is a double kill whose only damage is at the origin.

**4.2 Bell terms: defeated.** Bell pairs $\beta_{uv}\otimes\lvert\cdot\rangle$ on two overlapping pairs $\{u,v\},\{u,w\}$ form a cherry (hand check in §3). Bell pairs that are pairwise disjoint or equal form a laminar family (see §5).

**4.3 GHZ$_4$ adversary (route 2, Thm 8.2): no weight-2 vectors, but covered by counting.** A GHZ$_4$-type term has no classes. The next lemma shows that classless terms are cheap in coverage.

**Lemma 4.4 (edges on a flat; Proved).** Let $V=p+U$ be an affine flat in $\mathbb F_2^m$ with $U$ even, and let $\mathcal P$ be the partition of $[m]$ into the classes of $U$ and singletons. Then the set $E_V$ of weight-2 points of $V$ is either
- (i) $\bigcup_{C}\binom C2$, all within-class pairs of all classes (this happens iff $p\in U$ and then $E_V=E_U$), or
- (ii) a disjoint union $\bigsqcup_i A_i\times B_i$ of complete bipartite blocks over a **matching** $\{A_i,B_i\}$ of parts of $\mathcal P$ (no part used twice).

In particular $\lvert E_V\rvert\le\max\big(\sum_C\binom{\lvert C\rvert}2,\ \max_{\text{matchings}}\sum_i\lvert A_i\rvert\lvert B_i\rvert\big)$, and **if $U$ has no weight-2 vector then $E_V$ is a matching, $\lvert E_V\rvert\le m/2$.**

*Proof.* Let $U_0=\bigoplus_C\mathrm{Even}(C)\subseteq U$ and $\rho:\mathbb F_2^m\to\mathbb F_2^{\mathcal P}$ the class-parity map; $\ker\rho=U_0$. $\bar U=\rho(U)$ has minimum weight $\ge3$: a weight-1 image $\epsilon_A$ would put an odd vector in $U+U_0=U$; a weight-2 image $\epsilon_A+\epsilon_B$ ($A\ne B$) would give $e_a+e_b\in U$, so $a\sim b$. A pair $\{a,b\}$ maps to $0$ if $a,b$ lie in one class and to $\epsilon_A+\epsilon_B$ otherwise. Since $V\supseteq V+U_0$, $E_V$ is a union of full fibres: all within-class pairs if $0\in\rho(V)$, and full blocks $A\times B$ for the points $\epsilon_A+\epsilon_B\in\rho(V)$. Distinct points of the coset $\rho(V)$ of weight $\le2$ differ by a nonzero element of $\bar U$, so by weight $\ge3$. This excludes $0$ together with any $\epsilon_A+\epsilon_B$ (distance 2), and two blocks sharing a part (distance 2). Finally $0\in\rho(V)$ iff $p\in U+U_0=U$. $\square$

**Corollary 4.5 (Proved).** If no term of a decomposition of $\psi_\gamma$ has a weight-2 X-vector, then $r\ge\binom m2/(m/2)=m-1$ (every edge is covered, each term covers $\le m/2$). So **a decomposition built only from GHZ$_4$-like terms has slope $1$**, and the GHZ$_4$ adversary of Thm 8.2 only works as one ingredient in a mixture.

**4.6 Consistency checks (hand).**
- $f(2)=1$ and $f(5)\le\chi(D^5)=2$. A cherry at $m=5$ would give $f(5)\ge2+f(2)=3$, so **every optimal decomposition of every $D^5+\gamma\delta_0$ attaining $f(5)$ is laminar.** The sieve pair $\tfrac12(\mathbf 1_E\mp(-1)^{e_2}\mathbf 1_E)$ has both classes equal to $[5]$, which is laminar. Consistent.
- $f(3)=1$ ($D^3+\delta_0=\mathbf 1_{\mathrm{Even}(3)}$) and $f(6)=3$ (by $\ge\lceil5/2\rceil$ and $\le\chi(D^6)$). The cherry bound gives $f(6)\ge3$; tight, no contradiction.
- $f(7)\ge2+f(4)\ge4$ and $f(8)\ge2+f(5)\ge4$, both against upper bounds $6$: no contradiction with any construction. The cherry step is linear, so it can never clash with the quadratic upper bounds.

## 5. The residual adversary: laminar decompositions

**Theorem 5.1 (reduction; Proved).** Let $\lambda(m)$ be the minimum length of a *laminar* decomposition (no cherry) of some $\psi_\gamma$ on $m$ qubits. Then
$$f(m)\ \ge\ \min\big\{\,2+f(m-3),\ \lambda(m)\,\big\}.$$
Hence, if $\lambda(m)\ge(\tfrac12+\epsilon)m-C$ for all $m$ with some $\epsilon\le\tfrac16$, then $\chi(D^n_2)\ge f(n)\ge(\tfrac12+\epsilon)n-C'$.

*Proof.* Take an optimal decomposition of $\psi_\gamma$ with $\chi(\psi_\gamma)=f(m)$. It has a cherry (Thm 3.1) or it is laminar (Prop 3.2). Induct on $m$: $2+f(m-3)\ge2+(\tfrac12+\epsilon)(m-3)-C'\ge(\tfrac12+\epsilon)m-C'$ because $3(\tfrac12+\epsilon)\le2$. $\square$

**Conjecture L (laminar lemma).** $\lambda(m)\ge(\tfrac12+\epsilon)m-C$ for some $\epsilon>0$.

What the laminar case looks like (Proved statements):
- (L1) In a laminar decomposition, commuting killers from Lemma 2.1 with weight-2 X-parts exist only along matchings (Prop 3.3): rate $1/2$.
- (L2) If two terms have nested classes $A\subseteq B$ at a vertex, then every weight-2 killer of the smaller one lies in $U$ of the larger one, so $(\ast)$ fails. A double kill must then satisfy route 7's Hessian condition $a_i^{\mathsf T}(\beta_i+\beta_j)a_j=0$ (with $B_s$ constant on $B$).
- (L3) In a 4-set $T$, any three independent even vectors contain two weight-2 vectors sharing a vertex (a basis of $\mathrm{Even}(4)$ containing $\mathbf 1_T$ has two weight-2 vectors meeting; otherwise it is a spanning tree of $K_4$). So in the laminar case no group kill of rate $3/4$ on four coordinates can come from Lemma 2.1 alone.

So the laminar case is precisely **route 7's Hessian-clustering problem** (Conj 4.6 there), and the most extreme laminar decompositions are the *Hessian families*: many terms with one common big class (e.g. full-support terms $i^{q_k}\mathbf 1_E$), where Z-freedom vanishes. The cherry theorem removes everything else that was known to cap the slope.

**Remark 5.2 (Conj L is strictly weaker than the target; Proved).** $\lambda(m)\ge f(m)$, so Conj L follows from the target. Thm 5.1 says the converse holds up to $\epsilon\le1/6$: **it suffices to lower-bound laminar decompositions.**

**Proposition 5.3 (laminar structure; Proved).**
- (a) If every term of a laminar decomposition has $0$ in its support (type (i) of Lemma 4.4 for every term), then some term has class $[m]$, i.e. $U_s=\mathrm{Even}(m)$, a full-support term. *Proof.* Type (i) terms cover only within-class pairs, so every pair $\{a,b\}$ lies in a class. The classes containing $a$ form a chain (laminarity), and their union is a class containing every $b$. $\square$
- (b) Classless terms cover at most $m/2$ edges each (Lemma 4.4). So if the laminar decomposition has $r\le(\tfrac12+\epsilon)m$ terms, the terms with a class cover at least $\binom m2-\tfrac m2(\tfrac12+\epsilon)m\approx(\tfrac14-\tfrac\epsilon2)m^2$ edges.

Test of Conj L against the adversaries: matched terms with $\ge2$ pairings are not laminar (§4.1); a single common pairing is quadratic (sector lemma); GHZ$_4$-only is slope $1$ (Cor 4.5). Hessian families of full-support terms are laminar. For them the only known tool is route 7's greedy isotropic kill. In the $\delta_0$-class it improves to $t\approx(\tau-1)/2$ (the weight-2 exclusion of route 7 Thm 4.3 is no longer needed), so the rate is again $1/2$. **Conj L is open exactly at Hessian families**, which is route 7's Conj 4.6 restricted to laminar decompositions.

## 6. Remarks on options (b) and (c)

**(b) Global argument via big terms.** By Lemma 4.4, a term covering $\gg m$ edges has either a class of size $\gg\sqrt m$ (type (i)) or a product block $A\times B$ with large classes (type (ii)). Two big classes of different terms that meet without nesting form a cherry. So option (b) turns into the same dichotomy: either many big classes cross (cherry, rate $2/3$ step) or they are laminar. The "one projection kills several terms with $O(1)$ damage" of the brief is exactly Lemma 2.1: $t$ kills at $\tau-t$ restrictions, with damage only at $\delta_0$.

**(c) Blocks.** An all-blocks direct sum is weak: $K_6\sqcup K_6$ has rank $\le5$ (two sieves plus one line through $1_{S_1},1_{S_2}$, route 4). So $\chi(\bigoplus_{j\le2k}D^{B_j}_2)\le5k$ for 6-blocks, slope $5/12<1/2$. Option (c) must therefore keep one growing block (route 2 Thm 7.4 form) and needs DS(2) plus $\chi(D^s_2)\ge\lfloor s/2\rfloor+3$. The known upper bounds already rule out $s=8$ ($\chi(D^8)\le6<7$). $s=7$ needs $\chi(D^7)=6$, equal to the upper bound. $s=9$ needs $\ge7$ (upper bound $8$). DS(2) has neither a proof nor a mechanism. I did not pursue (c) further, since (a) via Thm 5.1 is strictly more promising.

## Summary

**No unconditional $\epsilon>0$ was obtained.** The slope problem is reduced to one class of decompositions, and both known slope-$1/2$ adversaries are defeated.

**Proved.**
1. **$\delta_0$-class group kill (Lemma 1.1).** Let $f(m)=\min_\gamma\chi(D^m+\gamma\delta_0)$, so $\chi(D^m)\ge f(m)\ge\chi(D^m)-1$. Take $t$ commuting killers of distinct terms whose X-parts are independent and supported in $T$. Then $f(m)\ge t+f(m-\lvert T\rvert)$. Weight-2 X-parts are allowed: their only junk is at $\delta_0$, which the class absorbs. This drops route 7's min-weight-4 condition.
2. **Commutation for free (Lemma 2.1).** Suppose $(\ast)$ holds: $U_{s_k}\cap\mathrm{span}(a_1..a_t)=\langle a_k\rangle$ for each $k$, with the $a_k$ independent. Then the Z-freedom $B_{s_k}=U_{s_k}^\perp$ can always be used to make the killers pairwise commute. Route 7's Witt-index cap lives only in the opposite regime (T-rich terms, zero Z-freedom).
3. **Cherry theorem (Thm 3.1).** Suppose some optimal decomposition has two terms whose weight-2 classes at a common vertex are not nested. Then $f(m)\ge2+f(m-3)$, a rate-$2/3$ step. Hand-checked on two overlapping Bell pairs. Forest version (Prop 3.3): rate up to $(\tau-1)/\tau$.
4. **No cherry $\iff$ the classes of all terms form a laminar family (Prop 3.2).** Reduction (Thm 5.1): $f(m)\ge\min\{2+f(m-3),\lambda(m)\}$, where $\lambda$ is the minimal length of a laminar decomposition. So $\lambda(m)\ge(\tfrac12+\epsilon)m-C$ with $\epsilon\le1/6$ implies $\chi(D^n_2)\ge(\tfrac12+\epsilon)n-C'$.
5. **Edges on a flat (Lemma 4.4).** The weight-2 points of $p+U$ are either all within-class pairs ($p\in U$) or a disjoint union of complete bipartite blocks over a matching of classes. Hence classless terms (GHZ$_4$ type) cover $\le m/2$ edges, and decompositions made only of such terms have $r\ge m-1$ (Cor 4.5).
6. **Adversary tests.**
   - Matched terms with $\ge2$ pairings always contain a cherry. With one pairing, the sector lemma gives quadratic rank.
   - Overlapping Bell pairs form a cherry.
   - GHZ$_4$-only decompositions have slope 1.
   - Optimal decompositions of $D^5+\gamma\delta_0$ must be laminar (consistency check).
7. **Option (c) is weak as an all-blocks sum:** $\chi(2K_6)\le5$ gives slope $5/12$. With one growing block, $s=8$ is already excluded by $\chi(D^8)\le6$.

**Conjecture L (laminar lemma):** $\lambda(m)\ge(\tfrac12+\epsilon)m-C$. It is strictly weaker than the target and would give it. Its hard core is the **Hessian family**: many terms sharing one big class (e.g. full-support terms $i^{q_k}\mathbf 1_E$). There the Z-freedom vanishes and double kills need route 7's Hessian condition $a_i^{\mathsf T}(\beta_i+\beta_j)a_j=0$. Nested classes force exactly this regime (L2).

**Most promising next step.** Prove Conj L for laminar decompositions. Suggested order:
1. The pair-laminar case: all classes have size 2, so their union is one matching $M$. Combine the sector lemma with Lemma 4.4 block counting.
2. Hessian families: the full-support terms $\sum_kc_ki^{q_k}\mathbf 1_E=\psi_\gamma$. Show either many $q_k$ agree on some $\mathrm{Even}(T)$ (so the greedy kill has rate $\to1$), or a support or degree count (route 6, Lemma 5.1) forces $r\gg m$.
3. Mixtures of the two, via the nested-chain structure (Prop 5.3(a): a laminar decomposition all of whose terms pass through $0$ has a full-support term).

---

# Part II (coordinator follow-up): combining with route 23, Hessian families, pair-laminar case

## 7. Route 23 and the cherry theorem are complementary, and they combine

**7.1 Bounded-$\gamma$ bookkeeping (Proved).** Route 23's lemmas are stated for $D^n_2$. To run them inside the $\delta_0$-class, put $f_K(m)=\min_{\lvert\gamma\rvert\le K}\chi(\psi_\gamma)$. Each step changes $\gamma$ as follows:
- **Cherry step (Lemma 1.1 with $t=2$).** $\gamma'=\gamma+(\text{at most }3\text{ units})$, since the only $S$ with $\lvert a_S\rvert=2$ are $\{k\},\{l\},\{k,l\}$. So $f_K(m)\ge2+f_{K+3}(m-3)$.
- **Route 23 Lemma 1.2** (one killer with X-weight $\ge3$, restrict 3 coordinates of its support). $\gamma$ is unchanged: at $x_T=0$ the point $x+a$ has weight $\ge3$, so both $D$ and $\delta_0$ vanish there. So $f_K(m)\ge2+f_K(m-3)$ when two terms share it (route 23 Lemma 6.1), and $\ge1+f_K(m-3)$ always.
- **Route 23 Lemma 6.4** (confined term, restrict $x_i=0$). $\gamma$ is unchanged.

Starting from $\gamma=0$ (the target $\chi(D^n_2)$), $K\le3n$ throughout.

**7.2 Fidelity with $\gamma$ (Proved).** Let $\psi_\gamma=\sum_kc_k\hat s_k$ with $\lvert\gamma\rvert\le K$ and $\lambda_{\min}(G)\ge\lambda$. Pair with $\mathbf 1_{\Lambda_2}$ instead of $\psi_\gamma$. Then $N=\langle\mathbf 1_{\Lambda_2}|\psi_\gamma\rangle\le\lVert c\rVert\sqrt{r\cdot225/32}$ by route 23 Cor 3.2, and $N+\lvert\gamma\rvert^2=\lVert\psi_\gamma\rVert^2\ge\lambda\lVert c\rVert^2$. Hence
$$r\ \ge\ \lambda\,\tfrac{32}{225}\,\frac{N^2}{N+K^2}\ \ge\ \lambda\,\tfrac{32}{225}\,\tfrac{N}{19}\qquad(K\le3m,\ K^2\le9m^2\le18N\text{ for }m\ge19).$$
So route 23's fidelity branch (R3) stays quadratic in the class. Its Thms 7.1 and 7.4 go through the same way (**Sketch**): add the point $0$ to the set $U$, and replace $\lVert f\rVert^2\le N$ off $U$ by the same bound, since $\delta_0$ lives on $U$. The constants change by $O(1)$ factors.

**Theorem 7.3 (combined dichotomy; Proved, with 7.2 at the Sketch level for Thms 7.1/7.4).** For every $m$ and $K\le3n$, take an optimal decomposition of some $\psi_\gamma$, $\lvert\gamma\rvert\le K$, attaining $f_K(m)$. Then one of the following holds:
- (R1) $f_K(m)\ge1+f_K(m-1)$ (confined term);
- (R2) $f_K(m)\ge2+f_K(m-3)$ (close pair with a common killer of X-weight $\ge3$);
- (C) $f_K(m)\ge2+f_{K+3}(m-3)$ (cherry);
- (Q) $f_K(m)=\Omega(m^2/\log^2m)$ (route 23 R3/R4);
- **(Res$^\sharp$)** the decomposition is **laminar and** in route 23's residual (Res$^\ast$).

If every decomposition in (Res$^\sharp$) has $r\ge\rho m-C$, then $\chi(D^n_2)\ge\min(\rho,\tfrac23)n-O(1)$. *Proof:* route 23 Thm 7.2/7.4 plus Thm 3.1 and Prop 3.2, with the $\gamma$ bookkeeping of 7.1; the induction is as in Thm 5.1. $\square$

**7.4 The two obstructions are not the same: they are complementary.**
- **Our laminar residual contains the Hessian families.** These are full-support or high-dimensional terms sharing one big class, with generic Hessians. For them the Z-freedom vanishes and cherries do not exist. **Route 23 kills exactly these:** such terms are pairwise far ($\delta_{kl}\ge n-O(1)$), so fidelity gives (R3) (route 23 §4.4–5).
- **Route 23's residual (Res$^\ast$) is low-dimensional.** It lives at dimension $\le4\log_2r+6$: close clusters cancelling the mass of far low-dimensional terms. There route 23 has only single-Pauli double kills, which need a *common* stabilizer. **The cherry kill needs no common stabilizer**, only crossing classes. So any cherry inside the low-dimensional web is killed at rate $2/3$.

So the joint residual (Res$^\sharp$) is strictly smaller than either one. It is a low-dimensional ($O(\log r)$), phase-coherent cancellation web in which:
- all weight-2 classes of all terms form a laminar family;
- close pairs have common X-directions only of weight $\le2$ (route 23 Lemma 6.2(ii)), i.e. inside shared classes.

## 8. Conjecture L, part by part

**Proposition 8.1 (Hessian families are done; Proved from route 23 plus 7.2).** Let $D_0=2\log_2(2r)+2$. If every term of a decomposition of $\psi_\gamma$ ($\lvert\gamma\rvert\le K$) has dimension $>D_0$, then (R2) or (Q) holds. In particular this covers every family of full-support terms $i^{q_k}\mathbf 1_E$, and more generally every laminar decomposition all of whose terms have a class of size $>D_0+1$.

*Proof.* If some pair is $\theta$-close ($\theta=1/2r$), route 23 Cor 6.3 gives (R2) or $d_k\le D_0$; the latter is excluded. If no pair is close, Gershgorin gives $\lambda_{\min}\ge1/2$, and 7.2 gives $r\ge\tfrac{16}{225}\cdot\tfrac{N}{19}$. A class $C$ forces $\mathrm{Even}(C)\subseteq U$, so $d\ge\lvert C\rvert-1$. $\square$

So route 18's support bound and route 26's cluster inequality are **not needed for Hessian families**. They only become relevant at dimension $\le D_0$, which is inside (Res$^\sharp$); see 8.4.

**Proposition 8.2 (pair-laminar coverage structure; Proved).** Suppose a decomposition is *pair-laminar*: every class of every term has size 2. Then all classes lie in one matching $M$ (laminarity: two distinct pairs meeting at a vertex are not nested). Let $c_k$ be the number of classes of term $k$.
- (a) Term $k$ covers at most $\tfrac m2+2c_k$ edges.
- (b) If $r\le(\tfrac12+\epsilon)m$, then $\sum_kc_k\ge(\tfrac18-\tfrac\epsilon4)m^2-O(m)$.
- (c) At least $(\tfrac3{16}-\epsilon)m-O(1)$ terms have $c_k\ge m/16$, hence dimension $\ge m/16$.
- (d) Some pair $P\in M$ is a class of at least $(\tfrac3{128}-O(\epsilon))m$ terms.

*Proof.* (a) Use Lemma 4.4 with parts of size $\le2$:
- type (i) covers $c_k$ edges;
- in type (ii), a $2\times2$ block has 4 edges and uses 2 classes; a $2\times1$ block has 2 edges and uses 1 class; a $1\times1$ block has 1 edge and uses 2 singletons.

So the edge count is $\le2c_k+\tfrac12\#\{\text{singletons}\}\le2c_k+\tfrac m2$.
(b) Summing (a) over terms covers all $N$ edges, so $\tfrac m2r+2\sum c_k\ge N$.
(c) Each $c_k\le m/2$. Let $h$ be the number of terms with $c_k\ge m/16$. Then $\sum c_k\le h\tfrac m2+r\tfrac m{16}$; compare with (b).
(d) Count incidences $(k,P)$ from (c) against $\lvert M\rvert\le m/2$ pairs. $\square$

With 8.1, all the terms in (c) have dimension $\ge m/16>D_0$, so they are handled unless they interact with low terms. Hence **a pair-laminar decomposition in (Res$^\sharp$) needs about $3m/16$ high-dimensional terms, and these are far.** The residual then has to occur in the low part, which Prop 8.2 says covers little.

**8.3 Where the pair-laminar proof stops (Sketch of the obstacle).** To finish, I would need Thm 7.4 of route 23 to use the high terms' *coverage* rather than their mass. Coverage says the high far terms cover $N(1-o(1))$ edges. But (Res$^\ast$)(b) is a statement about the mass of low far terms on close supports, and with $r=O(m)$ nothing prevents a small number of low terms from carrying a large $\lVert c_F\rVert^2$. I could not turn the shared class $P$ of (d) into a kill. The terms sharing $e_P\in U_k$ have killers $(e_P,\beta_ke_P+w)$, so a common killer needs $(\beta_k+\beta_l)e_P\in L_k^\perp+L_l^\perp$: the Hessian condition again. Z-type projections $\Pi_{\pm Z_uZ_v}$ do not kill them, since $e_P\in U_k$ does not put $Z^{e_P}$ in the stabilizer group. **Pair-laminar is not closed.**

**8.4 The joint residual, restated (Conjecture L$^\sharp$).** In a decomposition in (Res$^\sharp$):
- all weight-2 classes form a laminar family;
- the close clusters have dimension $\le D_0=O(\log r)$, and all their common X-directions lie inside shared classes;
- those clusters cancel $\gtrsim N^2/r$ of far coefficient mass on a set of size $\le16r^3$.

*Conjecture L$^\sharp$:* such decompositions have $r\ge(\tfrac12+\epsilon)m$ (or do not exist). Two tools apply here: route 18 Thm 2.1 (a sum of $k$ full-support terms on a common $p$-flat has support $\ge2^{p-3(k-1)}$), and route 26's cluster inequality $e_K\le6\lvert K\rvert+3j_K$. Route 18 says a close cluster of $k$ terms on a common $p$-flat can cancel down to $2^{p-3(k-1)}$ points only if $k\ge(p-\log_2\lvert\text{target}\rvert)/3+1$. Laminarity adds that crossing classes inside the web are forbidden. I have not combined these into a proof.

## Summary 2

**Still no unconditional $\epsilon>0$.** The residual is now smaller: it has to satisfy both my laminar condition and route 23's residual (Res$^\ast$).

**Proved.**
1. **The two residuals are complementary, and they combine (Thm 7.3).** My laminar residual contains the Hessian families, and route 23's fidelity branch kills those. Route 23's residual (Res$^\ast$) is a low-dimensional web of close clusters; the cherry kill works there because it needs no common stabilizer. Combined: every optimal decomposition in the bounded-$\gamma$ class gives one of
   - (R1) $+1$ per vertex;
   - (R2) or cherry (C): $+2$ per 3 vertices;
   - (Q) $\Omega(m^2/\log^2m)$;
   - (Res$^\sharp$) = laminar $\cap$ (Res$^\ast$).

   If (Res$^\sharp$) forces $r\ge\rho m$, then $\chi(D^n_2)\ge\min(\rho,2/3)n-O(1)$.
2. **$\gamma$ bookkeeping (7.1, 7.2).** Cherry steps raise $\lvert\gamma\rvert$ by at most 3, route 23's weight-$\ge3$ and confined steps leave it unchanged, so $K\le3n$. Fidelity with $\delta_0$ becomes $r\ge\lambda\tfrac{32}{225}N^2/(N+K^2)$, still quadratic. Porting Thms 7.1/7.4 to the class is a Sketch (add $0$ to $U$).
3. **Hessian families are done (Prop 8.1).** If every term has dimension $>2\log_2(2r)+2$ (e.g. all full-support, or all with a class larger than that), then (R2) or (Q) holds. Route 18's and route 26's inputs are not needed here.
4. **Pair-laminar structure (Prop 8.2).** If all classes have size 2 (so they lie in one matching $M$), then each term covers $\le m/2+2c_k$ edges. So $r\le(\tfrac12+\epsilon)m$ forces:
   - $\sum c_k\ge(\tfrac18-\tfrac\epsilon4)m^2$;
   - about $3m/16$ terms of dimension $\ge m/16$, which are far or give (R2);
   - some pair of $M$ that is a class of $\Omega(m)$ terms.

**Not closed.**
- The pair-laminar case: the shared class $e_P$ leads back to the Hessian condition, and route 23's mass argument does not use the high terms' coverage (8.3).
- Conjecture L$^\sharp$ (8.4): a laminar, $O(\log r)$-dimensional, phase-coherent cancellation web.

**Next step.** Prove route 23's local no-cancellation conjecture (their 8.4) under the extra hypothesis that the classes are laminar, the clusters have dimension $O(\log r)$, and there are no crossing classes. Route 18 Thm 2.1 bounds how few terms of a close cluster on a common $p$-flat can cancel; laminarity should make the clusters' supports nested flats, which is the natural setting for an induction on the chain.

---

# Part III: an independent path to slope $>1/2$

## 9. $\gamma$ bookkeeping: use the reset (correction to §7.1)

Route 39 found that §7.1's bound $\lvert\gamma\rvert\le3n$ is in terms of $n$, not the current $m$. That makes the fidelity branch $r\gtrsim N_m^2/(N_m+K^2)$ weak once $m\ll n$. **Fix (route 39's reset):** $\chi(D^m_2+\gamma\delta_0)\ge\chi(D^m_2)-1$ for every $\gamma$, so the induction may restart from $\gamma=0$ at a cost of 1 whenever $m$ has shrunk by a constant factor. Over the whole recursion this costs $O(\log n)$. All statements below are in the class $\psi_\gamma=D^m_2+\gamma\delta_0$ with $\lvert\gamma\rvert=O(m)$, maintained by resets.

## 10. The cross kill: nested classes are killable too (Proved)

Theorem 3.1 needed $(\ast)$ for **both** terms. For two terms, one direction is enough.

**Lemma 10.1 (two-term commutation).** Let $s_k,s_l$ be stabilizer states and $a_k\in U_{s_k}$, $a_l\in U_{s_l}$ with $a_l\notin U_{s_k}$. Then there are commuting $q_k\in L_{s_k}$, $q_l\in L_{s_l}$ with $X$-parts $a_k,a_l$.

*Proof.* Take $q_k=(a_k,b_k+c)$, $c\in B_{s_k}=U_{s_k}^\perp$, and $q_l=(a_l,b_l)$. Then $\omega(q_k,q_l)=a_k\cdot b_l+a_l\cdot b_k+a_l\cdot c$. Since $a_l\notin U_{s_k}=B_{s_k}^\perp$, the functional $c\mapsto a_l\cdot c$ is nonzero on $B_{s_k}$, so $c$ can be chosen to make $\omega=0$. $\square$

**Theorem 10.2 (cross kill).** Take an optimal decomposition of $\psi_\gamma$. Suppose two distinct terms $k,l$ and a vertex $u$ have nontrivial classes $C_k(u)\ne C_l(u)$. Then $f(m)\ge2+f(m-3)$.

*Proof.* WLOG some $w\in C_l(u)\setminus C_k(u)$ exists. Pick any $v\in C_k(u)\setminus\{u\}$; then $v\ne w$. Put $a_k=e_u+e_v\in U_{s_k}$ and $a_l=e_u+e_w\in U_{s_l}$. We have $a_l\notin U_{s_k}$ because $w\notin C_k(u)$. Lemma 10.1 gives commuting killers with independent $X$-parts in $T=\{u,v,w\}$. Lemma 1.1 (refereed, `33` §7) gives $f(m)\ge2+f(m-3)$, with $\gamma$ moving by $\le3$ units. $\square$

**Definition.** A decomposition is **block-coherent** if there is a family $\mathcal B$ of pairwise disjoint blocks $B\subseteq[m]$, $\lvert B\rvert\ge2$, such that every nontrivial class of every term is a block of $\mathcal B$. Equivalently, two nontrivial classes of different terms are either equal or disjoint.

**Corollary 10.3 (new reduction).** $f(m)\ge\min\{2+f(m-3),\ \beta(m)\}$, where $\beta(m)$ is the least length of a block-coherent decomposition of some $\psi_\gamma$.
- This strictly improves Thm 5.1: laminar families with **strictly nested** classes are now killed.
- **Conjecture B:** $\beta(m)\ge(\tfrac12+\epsilon)m-C$. It implies slope $\tfrac12+\epsilon$ ($\epsilon\le\tfrac16$), via the induction of Thm 5.1 with resets.

(Check against small cases: $f(5)\le2$ and $2+f(2)=3$, so optimal decompositions of $D^5_2$ must be block-coherent. The sieve pair has both classes equal to $[5]$ ✓.)

## 11. Route 40's ill-conditioned families under the cross kill (Proved)

Route 40's families are abstract point/flat configurations. Inside a decomposition of $\psi_\gamma$ they sit in coordinates $[m]$, and what matters is which of their direction vectors have weight 2.

**11.1 The dyadic (nested) chain.** $\delta_0$ plus $\hat s_j\propto\mathbf 1_{A_j}$ with $A_1\subset\dots\subset A_t$, so $L_1\subset\dots\subset L_t$.
- The classes of $L_j$ at any vertex grow with $j$. As soon as some class grows strictly between two terms, the cross kill applies.
- So in a block-coherent decomposition, the weight-2 part of the chain is **constant**: all growth must come from direction vectors of weight $\ge4$.
- Independently, route 23's R5 kills the chain whenever a shared $X^u$ has equal signs.
- **Verdict:** the dyadic chain survives only as "same blocks, growth in weight $\ge4$, alternating signs".

**11.2 The plane chain** $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$ (route 40, Entry 8). Its direction spaces are $D_k=\{0,u_{k-1},u_k,u_{k-1}+u_k\}$, where $u_k=z_{k+1}+z_{k+2}$ is the line shared by $P_k$ and $P_{k+1}$. Also $D_k\cap D_{k+1}=\{0,u_k\}$ and $D_k\cap D_l=0$ for $\lvert k-l\rvert\ge2$ (route 40, Entry 9).
- **If two nonzero vectors of $D_k$ have weight 2 and share a vertex**, then $P_k$ has a class $\{a,b,c\}$ and $\mathrm{Even}\{a,b,c\}=D_k$. So $u_k$ has weight 2 (the case via $u_{k-1}$ and $P_{k-1}$ is symmetric).
  - $P_{k+1}$ has $u_k\in D_{k+1}$, so its class at $b$ contains $\{b,c\}$.
  - Block-coherence would force it to equal $\{a,b,c\}$, i.e. $\mathrm{Even}\{a,b,c\}\subseteq D_{k+1}$, hence $u_{k-1}\in D_{k+1}\cap D_{k-1}=0$. Contradiction.
  - So the cross kill applies.
- **Hence in a block-coherent embedding the weight-2 vectors of each $D_k$ are pairwise disjoint pairs.** A 2-dimensional $D_k$ holds at most two such vectors, and if there are two, their sum has weight 4. So the chain's weight-2 structure is a matching of pair-blocks. Consecutive planes share the pair-block $u_k$ and do not cross.
- **Verdict:** the plane chain survives the cross kill only in "pair-block" form. It has dimension 2 and covers $\le e(2)=4$ edges per plane, so it is paid for by coverage whenever it carries a large part of the edges.

**11.3 General lesson.** Any cluster in which weight-2 directions chain through shared vertices with different class sizes is killed at rate $2/3$. The ill-conditioned mechanisms found so far (Fibonacci recurrences, nested chains) need **either** heavy directions (weight $\ge4$) **or** a pair-block structure.

## 12. Structure of block-coherent decompositions

Let $\mathcal B$ be the block family and $s=\max_{B\in\mathcal B}\lvert B\rvert$ (put $s=1$ if $\mathcal B=\emptyset$).

**Lemma 12.1 (coverage; Proved).** In a block-coherent decomposition every term covers $\le s\,m/2$ edges. Hence $r\ge(m-1)/s$.

*Proof.* By Lemma 4.4 the parts of a term are its active blocks and singletons, all of size $\le s$.
- Type (i) covers $\sum\binom{\lvert B\rvert}2\le(s-1)m/2$ edges.
- Type (ii) covers $\sum_i\lvert A_i\rvert\lvert B_i\rvert\le\sum_i\tfrac s2(\lvert A_i\rvert+\lvert B_i\rvert)\le sm/2$ over a matching of parts. $\square$

So:
- $s=1$ (no weight-2 directions at all) gives slope 1, as in Cor 4.5;
- **$s=2$ (pair-blocks) gives exactly slope $1/2$**, which is the critical case;
- $s\ge3$ puts large blocks in the game, i.e. Hessian families on $\mathrm{Even}(B)$.

**Proposition 12.2 (near-tight pair-block structure; Proved).** Let the decomposition be block-coherent with $s=2$ (blocks form a matching $M$) and $r\le(\tfrac12+\epsilon)m$. Let $c_k$ be the number of active pair-blocks of term $k$. Then:
- (a) term $k$ covers $\le c_k+m/2$ edges;
- (b) at least $(\tfrac12-2\sqrt\epsilon)m-O(1)$ terms have $c_k\ge(\tfrac12-\sqrt\epsilon)m$, hence dimension $\ge(\tfrac12-\sqrt\epsilon)m$, since $\mathrm{Even}(B)\subseteq U_k$ for each active block;
- (c) for these terms, almost all covered edges lie in $2\times2$ blocks $P\times P'$ over a near-perfect matching $\mu_k$ of $M$, and the $\mu_k$ nearly partition $\binom M2$ (a near 1-factorisation of $K_{m/2}$).

*Proof.*
- (a) As in Prop 8.2, now with type (ii) blocks $2\times2$ (4 edges, 2 active blocks), $2\times1$ (2 edges, 1 block and 1 singleton) and $1\times1$ (1 edge, 2 singletons). The singletons of term $k$ number $m-2c_k$. So $e_k\le2c_k+\tfrac12(m-2c_k)=c_k+m/2$.
- (b) Summing, $\sum c_k\ge N-\tfrac m2r\ge(\tfrac14-\tfrac\epsilon2)m^2-\tfrac m2$. With $c_k\le m/2$, if $h$ terms have $c_k\ge(\tfrac12-\delta)m$ then $\sum c_k\le h\tfrac m2+r(\tfrac12-\delta)m$. Take $\delta=\sqrt\epsilon$ and compare.
- (c) This is the counting slack. $\square$

**Consequence (Proved, using route 23 Cor 6.3).** The $\ge(\tfrac12-2\sqrt\epsilon)m$ terms of (b) have dimension $\gg D_0=2\log_2(2r)+2$. So each of them is in **no $\theta$-close pair**, unless an (R2) kill (rate $2/3$) applies. Their Gram rows have off-diagonal sums $<\tfrac12$. So, in the only critical case for Conjecture B, **almost all terms form a Gershgorin-well-conditioned, high-dimensional family**. At most $O(\sqrt\epsilon\,m)$ terms are low- or middle-dimensional.

## 13. The critical case reduces to a low-rank projection statement

Setting: the pair-block, near-tight case of Prop 12.2, with $H$ the high family of (b) and $L$ the rest, $\lvert L\rvert=O(\sqrt\epsilon\,m)$.
- Let $P$ be the orthogonal projector onto $\mathrm{span}\{\hat s_l:l\in L\}$.
- Let $U_L=\bigcup_{l\in L}A_l$ and $E'=\Lambda_2\setminus U_L$.
- Write $f=\psi_\gamma=f_H+f_L$.

**Lemma 13.1 (all but $\lvert L\rvert$ directions are controlled; Proved).** Let $G'$ be the Gram matrix of $\{P^\perp\hat s_k\}_{k\in H}$. Then $G'=G_H-M$ with $M\succeq0$ of rank $\le\lvert L\rvert$. So by interlacing $\lambda_{j+\lvert L\rvert}(G')\ge\lambda_j(G_H)\ge\tfrac12$ for all $j$.

Split $c_H=c_{\rm good}+c_{\rm bad}$ along the eigenspaces of $G'$ (eigenvalue $\ge\tfrac12$, resp. the $\le\lvert L\rvert$ smallest). Then:
- $\lVert P^\perp f\rVert^2=c_{\rm good}^\ast G'c_{\rm good}+c_{\rm bad}^\ast G'c_{\rm bad}\le N+\lvert\gamma\rvert^2$, since $P^\perp f=P^\perp f_H$;
- hence $\lVert c_{\rm good}\rVert^2\le2(N+\lvert\gamma\rvert^2)$;
- and, since $\mathbf 1_{E'}\perp\mathrm{span}\,L$,
$$\lvert E'\rvert=\langle\mathbf 1_{E'},f_H\rangle\le\sqrt{2(N+\lvert\gamma\rvert^2)\cdot\tfrac{225}{32}\lvert H\rvert}+\big\lvert\langle\mathbf 1_{E'},g_{\rm bad}\rangle\big\rvert,$$
  where $g_{\rm bad}=\sum_k(c_{\rm bad})_k\hat s_k$.

*Proof.* Interlacing for a rank-$\lvert L\rvert$ PSD perturbation. The first term uses route 23's Cor 3.2 ($\lvert\langle\mathbf 1_{E'},\hat s\rangle\rvert^2\le\tfrac{225}{32}$ for every edge subset). $\square$

**So Conjecture B in the critical case reduces to (PC$_L$):** $\lvert\langle\mathbf 1_{E'},g_{\rm bad}\rangle\rvert\le\tfrac12\lvert E'\rvert$. If it holds, then $\lvert E'\rvert\ge N-\lvert L\rvert\cdot m\ge N/2$ for small $\epsilon$. That forces $\lvert H\rvert=\Omega(N)$, contradicting $r=O(m)$. So the pair-block near-tight case is impossible for small $\epsilon$.

(PC$_L$) is route 40's projection conjecture, but in a **low-rank** form: only $\lvert L\rvert=O(\sqrt\epsilon m)$ bad directions, all living in the span of $O(\sqrt\epsilon m)$ low/middle terms. The general bounds I have lose a factor $\sqrt{\lvert L\rvert}$, which is fatal. Route 40's Bessel lemma says that representing a high flat by lower terms costs $2^d$ members **if** those lower terms are well-conditioned. Here the $L$-family may be ill-conditioned (Fibonacci chains live at dimension 2). But by §11.2 its pair structure is forced, and its coverage is tiny.

**Route 38's tight-piece theorem** does not transfer directly. It needs all relations to have length $\ge8$, while $\Lambda_2$ has relations of length 3 and 4 (triangles and 4-cycles). Its role is taken here by Lemma 4.4 and Lemma 12.1.

## Summary 3

**New, Proved.**
1. **Cross kill (Lemma 10.1, Thm 10.2).** Two terms whose nontrivial classes at a common vertex **differ** give $f(m)\ge2+f(m-3)$. For two terms, the Z-freedom of only *one* term is needed: it requires $a_l\notin U_k$, not the full condition $(\ast)$. This strictly strengthens the cherry theorem. **Nested classes are now killed too.**
2. **New residual: block-coherent decompositions** (Cor 10.3). Nontrivial classes of different terms are equal or disjoint, i.e. all classes are blocks of one disjoint family $\mathcal B$. Conjecture B, $\beta(m)\ge(\tfrac12+\epsilon)m$, implies slope $\tfrac12+\epsilon$, with route 39's reset handling $\gamma$ (§9 corrects §7.1).
3. **Route 40's families.**
   - The dyadic (nested) chain survives only with constant weight-2 part and heavy growth, and is also R5-killable.
   - The Fibonacci plane chain survives only with pairwise disjoint pair classes (a matching of pair-blocks). Otherwise consecutive planes cross-kill.
4. **Coverage in block-coherent decompositions (Lemma 12.1).** $r\ge(m-1)/s$ with $s$ the largest block size. So $s=1$ gives slope 1, and **$s=2$ is exactly the critical slope-$\tfrac12$ case**.
5. **Near-tight pair-block structure (Prop 12.2).** $r\le(\tfrac12+\epsilon)m$ forces $\ge(\tfrac12-2\sqrt\epsilon)m$ terms of dimension $\ge(\tfrac12-\sqrt\epsilon)m$, arranged like a near 1-factorisation of the pair-blocks. These terms are Gershgorin-well-conditioned (route 23 Cor 6.3, or else an (R2) kill), and only $O(\sqrt\epsilon m)$ terms remain.
6. **Reduction of the critical case (Lemma 13.1).** Interlacing controls all but $O(\sqrt\epsilon m)$ coefficient directions. The critical case is closed by a low-rank projection statement (PC$_L$).

**Still open.**
- (PC$_L$), i.e. route 40's (PC) restricted to $O(\sqrt\epsilon m)$ bad directions.
- Blocks of size $\ge3$ with Hessian-family terms, where both the X-direction and the Z-freedom are shared inside the block.

**Status of the two paths.** Route 23's path needs (PC). Route 21's path needs (PC$_L$) for pair-blocks plus the large-block case. So they have partly converged. But route 21's version is low-rank, and it sits in a regime where almost all terms are high-dimensional and well-conditioned. That is the most favourable setting for (PC) that I know of, and the natural next target.

---

# Part IV: the pair-block case without (PC$_L$)

## 14. A dimension window replaces (PC$_L$) (Proved)

The $\sqrt{\lvert L\rvert}$ loss of §13 came from projecting onto $\mathrm{span}\,L$ with an ill-conditioned $L$. It disappears if $L$ is instead defined by a **dimension window**: then $H$'s mass on the *supports* of $L$ is tiny, with no Gram information about $L$ needed. This is route 23's gap theorem (their 7.1), which failed there only because a window need not be empty. In the near-tight pair-block case, almost all terms sit at dimension $\ge(\tfrac12-\sqrt\epsilon)m$ (Prop 12.2), so few dimensions are occupied and an empty window exists.

**Setting.** An optimal decomposition of $\psi_\gamma=D^m_2+\gamma\delta_0$ with $\lvert\gamma\rvert\le C_\gamma m$ (resets, §9). It has $r$ terms and admits none of the moves R1, R2, R2$'$ (route 23 Lemma 9.1) or the cross kill (Thm 10.2). So it is block-coherent. Put $\theta=1/(2r)$, $D_0=2\log_2(2r)$ and $g=\lceil2\log_2r\rceil+6$.

**Fact (route 23 Lemma 9.2 / Cor 9.3).** With no R2 and no R2$'$ move, every non-orthogonal pair is pure-$Z$ with overlap $2^{-\dim(L_k+L_l)/2}\le2^{-\max(d_k,d_l)/2}$. So **every term of dimension $>D_0$ overlaps every other term by $<\theta$.**

**Theorem 14.1.** There are constants $c,m_0>0$ such that for $m\ge m_0$: if the decomposition is block-coherent with all blocks of size $\le2$, then
$$r\ \ge\ \Big(\tfrac12+\frac{c}{\log^2m}\Big)m .$$

*Proof.* Suppose $r\le(\tfrac12+\epsilon)m$ with $\epsilon=1/(36g^2)$.

1. **Structure.** By Prop 12.2(b), all but $\le2\sqrt\epsilon\,m$ terms (for $m\ge m_0$) have dimension $\ge(\tfrac12-\sqrt\epsilon)m$. Call the rest *others*.
2. **Empty window.** The intervals $I_j=(D_0+jg,\ D_0+(j+1)g]$ with $D_0+(j+1)g\le(\tfrac12-\sqrt\epsilon)m$ number $J\ge m/(3g)$ for large $m$. Only *others* can have dimension in $\bigcup I_j$, and $2\sqrt\epsilon m=m/(3g)\le J$. With a strict margin (take $\epsilon$ slightly smaller), some $I_j$ contains no term's dimension. Put $T_0=D_0+jg$. Let $L=\{k:d_k\le T_0\}$ and $H=\{k:d_k>T_0+g\}$; every term is in exactly one of them.
3. **$H$ is well-conditioned.** Every $k\in H$ has $d_k>D_0$, so by the Fact all off-diagonal entries in row $k$ are $<\theta$. Row sums are $<r\theta=\tfrac12$, so $\lambda_{\min}(G_{HH})\ge\tfrac12$.
4. **$H$ has little mass on $L$'s supports.** With $U_L=\bigcup_{l\in L}A_l$,
$$\mu_H:=\sum_{k\in H}\lVert\Pi_{U_L}\hat s_k\rVert^2\le\sum_{k\in H}\sum_{l\in L}\lvert A_k\cap A_l\rvert\,2^{-d_k}\le r^2\,2^{T_0}2^{-T_0-g}\le\tfrac1{64}.$$
5. **Coefficient bound.** Write $f=\psi_\gamma=f_H+f_L$, where $f_L$ vanishes off $U_L$. Then
$$\tfrac12\lVert c_H\rVert^2\le\lVert f_H\rVert^2=\lVert\Pi_{U_L^c}f\rVert^2+\lVert\Pi_{U_L}f_H\rVert^2\le(N+\lvert\gamma\rvert^2)+\mu_H\lVert c_H\rVert^2 .$$
   The last step is Cauchy–Schwarz on $\Pi_{U_L}\sum c_k\hat s_k$. Hence $\lVert c_H\rVert^2\le2.07(N+\lvert\gamma\rvert^2)$.
6. **Many edges avoid $U_L$.** $L\subseteq$ others, so $\lvert L\rvert\le2\sqrt\epsilon m$. Each term covers $\le m$ edges (Lemma 12.1, $s=2$). So $E':=\Lambda_2\setminus U_L$ has $\lvert E'\rvert\ge N-2\sqrt\epsilon m^2\ge N/2$.
7. **Fidelity on $E'$.** There $f_H=f=1$, so
$$\lvert E'\rvert=\langle\mathbf 1_{E'},f_H\rangle\le\lVert c_H\rVert\Big(\tfrac{225}{32}\lvert H\rvert\Big)^{1/2}$$
   by route 23 Cor 3.2. Hence $\lvert H\rvert\ge\dfrac{N^2/4}{2.07\cdot\tfrac{225}{32}(N+C_\gamma^2m^2)}=\Omega(m^2)$, contradicting $\lvert H\rvert\le r=O(m)$ for $m\ge m_0$.

So $r>(\tfrac12+\epsilon)m$ with $\epsilon=\Theta(1/\log^2m)$. $\square$

**Remarks.**
- No condition-number or projection hypothesis is used. The low family $L$ may be arbitrarily ill-conditioned (Fibonacci chains, flat+points): its **supports** are all that matter, and $H$ barely sees them. This is the Cauchy–Schwarz-against-supports idea the coordinator suggested, made to work by the dimension window.
- The loss $1/\log^2m$ comes from needing $\#\text{others}<\#\text{windows}\approx m/(3g)$.

**Corollary 14.2 (conditional super-half bound; Proved as an implication).** Let $\beta_{\ge3}(m)$ be the least length of a block-coherent decomposition of some $\psi_\gamma$ that admits no move and has a block of size $\ge3$. If $\beta_{\ge3}(m)\ge(\tfrac12+c/\log^2m)m$, then
$$\chi(D^n_2)\ \ge\ \frac n2+\Omega\Big(\frac n{\log^2n}\Big).$$

*Proof.* Every optimal decomposition admits a move or is block-coherent. The moves and their rates are:
- R1: 1 per vertex;
- R2$'$: 2 per 2 vertices;
- R2 and the cross kill: 2 per 3 vertices.

If there is no move, Theorem 14.1 applies (all blocks of size $\le2$) or the hypothesis does. Induct with target $(\tfrac12+c/\log^2m)m-C\log m$. The per-step margin is as in Thm 5.1, since $c/\log^2$ is decreasing. Each reset costs 1, and there are $O(\log n)$ resets. $\square$

## 15. Blocks of size $\ge3$: at most two terms, and they form a sieve pair (Proved)

For terms $k,l$ both active on a block $B$, the $Z$-parts of their stabilizers with $X$-part $a\in\mathrm{Even}(B)$ are $b_k(a)$ mod $U_{s_k}^\perp$. By isotropy, $B_k(a,a'):=a'\cdot b_k(a)$ is a well-defined symmetric bilinear form on $\mathrm{Even}(B)$. The $Z$-freedom is invisible there, since $a'\cdot c=0$ for $c\in U^\perp$. So killers with $X$-parts $a$ (for $k$) and $a'$ (for $l$) commute iff
$$a^{\mathsf T}M_{kl}\,a'=0,\qquad M_{kl}:=B_k+B_l,$$
and these forms satisfy the **cocycle rule** $M_{kl}+M_{lj}=M_{kj}$.

**Lemma 15.1.** In a decomposition admitting no move, every block $B$ with $\lvert B\rvert\ge3$ is active in **at most two** terms. If it is active in exactly two, $k$ and $l$, then $a^{\mathsf T}M_{kl}a'=1$ for every two weight-2 vectors $a,a'\in\mathrm{Even}(B)$ sharing exactly one vertex.

*Proof.* Take distinct $u,v,w\in B$, $a=e_u+e_v$, $a'=e_u+e_w$. If $k,l,j$ are all active on $B$, then
$$a^{\mathsf T}M_{kl}a'+a^{\mathsf T}M_{lj}a'=a^{\mathsf T}M_{kj}a',$$
so the three values cannot all be 1. For a pair with value $0$, Lemma 1.1 gives a double kill on $T=\{u,v,w\}$ (rate $2/3$): a move. The second statement is the same observation for one pair. $\square$

**What the surviving pairs are.** Write $\beta:=M_{kl}$ for the surviving pair. The condition "$a^{\mathsf T}\beta a'=1$ whenever $\lvert a\cap a'\rvert=1$" is met by the dot product $\beta(a,a')=a\cdot a'$. Here $\lvert a\cap a'\rvert\in\{0,1,2\}$, giving $0,1,0$, and the dot product is bilinear on $\mathrm{Even}(B)$.

Conversely, for $\lvert B\rvert\ge4$ the condition forces:
- $\beta(e_{12},e_{12})=0$ (from $\beta(e_{12},e_{23})=\beta(e_{12},e_{12})+\beta(e_{12},e_{13})=1$);
- and then $\beta$ agrees with the dot product on the basis $e_{1j}$.

So **$M_{kl}$ is the dot product on $\mathrm{Even}(B)$**, which is the relative Hessian of the sieve pair $\tfrac12(\mathbf 1\pm(-1)^{e_2})$ ($e_2(x+y)=e_2(x)+e_2(y)+x\cdot y$). For $\lvert B\rvert=3$ the same computation, with pairs $(e_{12},e_{23})$ and $(e_{13},e_{23})$, forces the diagonal to vanish too. **Every large block is carried by a single term or by a sieve-type pair.**

**Where this leaves the large-block case.** The move-free residual now consists of:
- pair-blocks, which Theorem 14.1 handles;
- large blocks, each carried by $\le2$ terms forming a sieve-type pair.

The latter are exactly the objects whose cost sits in **junk cancellation**. Examples are the full $V_{\rm even}$ sieve and the $K_6$ tilings, i.e. routes 22, 26, 36 and 38. A large block $B$ active in a sieve pair has dimension $\ge\lvert B\rvert-1$. Once $\lvert B\rvert>D_0+1$ it is far from everything (Fact), and its junk must then be cancelled by the remaining terms. The window argument of Thm 14.1 fails here only because the number of terms at intermediate dimensions is not forced to be small.

(Shared with routes 23/40/52: a note is appended at the end of `40-scnc-adversary.md`. `52-w6-band.md` does not exist yet.)

## Summary 4

**(PC$_L$) is no longer needed: the pair-block case is closed with a $1/\log^2$ gain (Theorem 14.1, Proved).** Suppose a decomposition of $D^m_2+\gamma\delta_0$ admits no move (R1, R2, R2$'$, cross kill) and all of its classes are pairs. Then
$$r\ \ge\ \Big(\tfrac12+\frac{c}{\log^2m}\Big)m .$$
- **How.** Near-tightness forces all but $2\sqrt\epsilon m$ terms to dimension $\ge(\tfrac12-\sqrt\epsilon)m$ (Prop 12.2). For $\epsilon=\Theta(1/\log^2m)$ some dimension window of width $g=2\log_2r+6$ is then empty. Split the terms at that window.
  - The upper family $H$ is Gershgorin-well-conditioned, since terms of dimension $>2\log_2(2r)$ are far from everything once R2/R2$'$ are excluded (route 23, 9.2).
  - $H$ has mass $\le1/64$ on the supports of the lower family $L$, by Cauchy–Schwarz against supports.
  - Fidelity on the $\ge N/2$ edges outside those supports forces $\lvert H\rvert=\Omega(m^2)$.
- **The low family's conditioning never enters.** This is the "count supports and edges, not Gram norms" idea, and the dimension window is what removes the $\sqrt{\lvert L\rvert}$ loss.

**Corollary 14.2 (Proved as an implication).** If every move-free block-coherent decomposition that has a block of size $\ge3$ also has length $\ge(\tfrac12+c/\log^2m)m$, then
$$\chi(D^n_2)\ge\frac n2+\Omega\Big(\frac n{\log^2n}\Big).$$

**Large blocks (Lemma 15.1, Proved).** The commutator of killers inside a shared block is governed by a cocycle $M_{kl}=B_k+B_l$. So:
- a block of size $\ge3$ is active in at most **two** terms, since among three, two have commuting killers (rate $2/3$);
- a surviving pair has $M_{kl}$ equal to the dot product on $\mathrm{Even}(B)$, i.e. it is a **sieve pair**.

The move-free residual is therefore: pair-blocks (closed by Thm 14.1) plus large blocks carried by single terms or sieve pairs. The latter are exactly where the cost is junk cancellation, i.e. the sieve self-similarity of routes 22, 26, 36 and 38.

**Open.** The large-block (sieve) residual. There the dimension window fails, because the number of terms of intermediate dimension is not forced to be small. This is the same "gapless" obstruction as route 23 Thm 7.1, now isolated to sieve-pair structures. It is the natural meeting point of the slope question and the junk-cost question.

---

# Part V: large blocks

## 16. Blocks up to size $cm/\log^2m$ are harmless (Proved)

The key point is Lemma 15.1: a block of size $\ge3$ is active in at most two terms. In every other term its vertices are **singletons**. So large blocks can inflate coverage only inside $\le2$ terms each.

**Lemma 16.1 (coverage with large blocks).** In a move-free block-coherent decomposition, let the large blocks (size $\ge3$) have sizes $\le s_0$ and total size $m_L$. Then
$$\sum_ke_k\ \le\ \sum_k\Big(c_k+\frac m2\Big)+3s_0m_L,$$
where $c_k$ is the number of active **pair**-blocks of term $k$.

*Proof.* By Lemma 4.4, a term's edges are either within-class edges (type i) or products $A\times B$ over a matching of its parts (type ii).
- Pieces whose parts are pair-blocks or singletons contribute $\le c_k+m/2$, as in Prop 12.2(a).
- A piece with a large part $A$ contributes $\lvert A\rvert\lvert B\rvert\le s_0\lvert A\rvert$.
- Type (i) contributes $\binom{\lvert A\rvert}2\le s_0\lvert A\rvert/2$ per active large block.
- Each large block is active in $\le2$ terms (Lemma 15.1).

Summing gives the extra term $\le2s_0m_L+s_0m_L$. $\square$

**Theorem 16.2.** There are $c,c'>0$ such that for large $m$: every move-free block-coherent decomposition of $\psi_\gamma$ whose blocks all have size $\le c\,m/\log^2m$ has
$$r\ge\Big(\tfrac12+\frac{c'}{\log^2m}\Big)m .$$

*Proof.* Run the proof of Theorem 14.1 with Lemma 16.1 in place of Prop 12.2(a). With $s_0\le cm/\log^2m$ and $m_L\le m$, the extra term is $\le3cm^2/\log^2m$.
- Step 1 becomes $\sum c_k\ge(\tfrac14-\tfrac\epsilon2-\tfrac{3c}{\log^2m})m^2-O(m)$. Structure holds with $\epsilon'=\epsilon+6c/\log^2m$ in place of $\epsilon$: all but $2\sqrt{\epsilon'}m$ terms have $\ge(\tfrac12-\sqrt{\epsilon'})m$ active pair-blocks, hence that dimension.
- Step 6: each $L$-term covers $\le m+$ (its share of the extra). So $\sum_{L}e_k\le\lvert L\rvert m+3cm^2/\log^2m\le N/2$.
- Steps 2–5 and 7 are unchanged; they use only dimensions, supports and the Fact.

Choosing $c$ and $\epsilon$ as small constants over $\log^2m$ gives the window and the contradiction. $\square$

**Corollary 16.3 (reduction).** The only move-free residual left for Cor 14.2 contains a **huge block**: a block $B$ with $\lvert B\rvert>cm/\log^2m$, carried by one term or by a sieve-type pair.
- There are at most $\log^2m/c$ huge blocks, hence at most $2\log^2m/c$ huge-block terms.
- Each huge-block term has dimension $\ge cm/\log^2m$, so it is far from everything (Fact).
- The optimal decompositions of $D^5_2$ and $D^6_2$ are of this type: block $[m]$, carried by the sieve pair.

## 17. The huge-block residual

**Lemma 17.1 (restriction to a huge block; Proved).** Let $B$ be a huge block with carriers $K_B$ (1 or 2 terms). Restrict the decomposition to $F_B=\{x_{[m]\setminus B}=0\}$. The target becomes $D^B_2+\gamma\delta_0$. Every non-carrier term restricts to a term **with no weight-2 direction inside $B$**, because its classes on $B$ are singletons and restricting only shrinks the direction space. So by Lemma 4.4 each non-carrier covers $\le\lvert B\rvert/2$ edges of $K_B$, forming a matching. The carriers restrict to a sieve-type pair with relative Hessian equal to the dot product (Lemma 15.1).

So inside each huge block, the picture is exactly "**one sieve pair plus classless correctors**". Each classless corrector is a flat whose direction space inside $B$ is a code of minimum distance $\ge4$. Two ways to finish, neither closed:
1. **Coverage.** If the carriers do not cover most of $K_B$, the non-carriers need $\ge(\lvert B\rvert-1)(1-o(1))$ terms on $B$ (matchings covering $\binom{\lvert B\rvert}2$ edges). That is slope-1 cost on $B$, which beats $\tfrac12$. So the carriers must cover almost all of $K_B$.
2. **Junk.** If the carriers cover almost all of $K_B$ and are a $\le2$-term cluster on one flat, the refereed cluster inequality (route 26 Thm 2.2) gives junk $j\ge(\binom{\lvert B\rvert}2-12)/3=\Theta(\lvert B\rvert^2)$ points of weight $\ge6$ inside $V_{\rm even}(B)$. These must be cancelled by the classless correctors.
   - Coverage cannot bound that cost: a corrector of dimension $d$ may contain up to $2^d$ junk points.
   - Its true cost is route 26's circular junk rank: for $B=[m]$, $\chi(g_m)=\chi(D^m_2)\pm2$.

**What would close Cor 14.2 (Conjecture 17.2, huge-sieve cost).** In a near-optimal decomposition of $\psi_\gamma$, a huge block $B$ ($\lvert B\rvert>cm/\log^2m$) carried by a sieve pair forces at least $(\tfrac12+c/\log^2\lvert B\rvert)\lvert B\rvert-2$ classless correctors on $B$.
- This is self-similar: it is the slope statement for $B$'s junk, i.e. route 26/38's "junk rate" at linear scale with a $1/\log^2$ gain.
- By Lemma 17.1 it would follow from Theorem 16.2 applied inside $B$, **if** the corrector family restricted to $F_B$, together with the carriers, were itself move-free and block-coherent. The obstruction: after restriction, correctors may acquire new crossings or moves, and then the induction does not apply as stated.

**A cheap partial result (Proved).** At most $2\log^2m/c$ terms carry huge blocks. So in the residual, all but $O(\log^2m)$ terms are classless on every huge block and have only pair classes elsewhere. The residual is therefore "a few huge sieves plus a pair-block decomposition that also cancels their junk". Theorem 16.2's argument handles the pair-block part **whenever the huge sieves' junk is cancelled by $o(m/\log^2m)$ extra terms**. It fails exactly when the junk cancellation is what makes the decomposition cheap, as in $D^5_2$ and $D^6_2$.

## Summary 5

**Proved.**
1. **Lemma 16.1 / Theorem 16.2.** Large blocks are carried by $\le2$ terms each (Lemma 15.1) and are singletons everywhere else. So blocks of size $\le s_0$ add at most $3s_0m$ to the total coverage.
   - For $s_0\le cm/\log^2m$ this is negligible. Theorem 14.1's window argument goes through unchanged: **every move-free block-coherent decomposition with all blocks of size $\le cm/\log^2m$ has $r\ge(\tfrac12+c'/\log^2m)m$.**
   - This extends Part IV from pair-blocks to all but huge blocks.
2. **Cor 16.3.** The only residual left for $\chi(D^n_2)\ge n/2+\Omega(n/\log^2n)$ contains a **huge block** ($>cm/\log^2m$ vertices), carried by one term or a sieve pair.
   - There are at most $O(\log^2m)$ such terms, all high-dimensional and far.
   - The optimal decompositions of $D^5_2$ and $D^6_2$ are exactly of this type.
3. **Lemma 17.1.** Restricted to a huge block, the residual is one sieve pair plus classless correctors (direction codes of distance $\ge4$ inside $B$). By coverage, the carriers must cover almost all of $K_B$. By the refereed cluster inequality, they then leave $\Theta(\lvert B\rvert^2)$ junk points of weight $\ge6$ for the correctors.

**Open (Conjecture 17.2).** The huge-sieve cost: a huge sieve's junk costs $\ge(\tfrac12+c/\log^2)\lvert B\rvert$ correctors. It is self-similar, being the slope statement for the junk at linear scale. It would follow from Theorem 16.2 inside $B$, if moves could be controlled under restriction to $F_B$. **The slope question and the junk-cost question are now literally the same question, and only for $O(\log^2m)$ huge sieves.**

**Tools checked.**
- Route 26's cluster inequality supplies the junk count (Lemma 17.1).
- Route 36's efficiency inequality and route 38's tight-piece theorem bound junk *rate* only in the length-$\ge8$ regime, whereas junk inside $V_{\rm even}(B)$ has short relations.
- Route 51's shadow dichotomy concerns $W_a\otimes W_b$ products. They occur here only as type-(ii) pieces between two huge blocks, of which there are $O(\log^4m)$ pairs, so they do not enter the count.

---

# Part VI: induction on $m$ for huge sieves

## 17$'$. Referee fixes and the $1/\log m$ improvement (route 56, `56-referee-pairblock.md`)

Route 56 refereed Thm 14.1 and its supporting lemmas as **correct**, with these changes, adopted here:
- **Prop 12.2(b).** The additive error is $O(\log m)$, not $O(1)$.
- **Windows.** They must end strictly below the dimension floor of the structured terms.
- **Prop 12.2(c)** (near 1-factorisation) is dropped. It is not used.
- **Move list.** It now includes the **block double kill** of Lemma 15.1: three terms active on one block of size $\ge3$ give a pair with commuting killers on a 3-set.
- **Improvement (route 56, verified).** Take $\delta=\tfrac14$ in Prop 12.2(b).
  - Then all but $4\epsilon m+O(\log m)$ terms have $\ge m/4$ active pair-blocks, hence dimension $\ge m/4$.
  - The windows lie in $[D_0,m/4)$, and there are $\approx m/(4g)$ of them. So $\epsilon=\Theta(1/\log m)$ suffices, and **Thm 14.1 holds with $r\ge(\tfrac12+0.02/\ln m)m$.**
  - Step 6 is unchanged: $\lvert L\rvert\le4\epsilon m$ and $\lvert E'\rvert\ge N/2$ for $\epsilon\le\tfrac1{16}$.
- **Thm 16.2 in the same form.** The extra coverage $3s_0m$ must be $O(\epsilon m^2)$, so the admissible block size becomes **$s_0\le cm/\log m$**, and the conclusion is $r\ge(\tfrac12+c'/\log m)m$. **"Huge" now means $>cm/\log m$**, and there are at most $\log m/c$ huge blocks.

Below, all bounds use $1/\log m$.

## 18. The induction, with explicit constants (Proved as an implication)

Let $\varphi(x)=\tfrac x2+\tfrac{cx}{\log_2x}$ and target $g(m)=\varphi(m)-C_1$ for $m\ge m_0$. Here $f(m)$ is the $\delta_0$-class rank. The $\gamma$ growth is handled by route 39's resets, which cost $O(\log n)$ along move chains; I do not re-derive that here. Take an optimal decomposition. The cases are:
- **(a) A move applies** (R1; R2$'$; R2 or cross kill or block double kill). These give $f(m)\ge1+f(m-1)$, $2+f(m-2)$ or $2+f(m-3)$. For $c\le\tfrac16$ and large $m$: $\varphi(m)-\varphi(m-j)\le j(\tfrac12+\tfrac c{\log m})+o(1)$, which is $<1,\ <2,\ <2$ for $j=1,2,3$. ✓
- **(b) Move-free, no huge block.** Thm 16.2 ($1/\log$ form) gives $r\ge(\tfrac12+\tfrac{c'}{\log m})m\ge g(m)$ for $c\le c'$. ✓
- **(c) Move-free, huge block $B$ with $s:=\min(b,m-b)\ge C_\kappa\log_2^2m$.** Needs:

  > **(SL$_\kappa$) split lemma:** $r\ge f(b)+f(m-b)-\kappa$.

  *Arithmetic.* With $s\le m/2$, $\log_2s\le\log_2m-1$, so
  $$\varphi(b)+\varphi(m-b)-\varphi(m)\ \ge\ cs\Big(\tfrac1{\log_2s}-\tfrac1{\log_2m}\Big)\ \ge\ \frac{cs}{\log_2^2m}\ \ge\ cC_\kappa .$$
  So $g(b)+g(m-b)-\kappa\ge g(m)+cC_\kappa-C_1-\kappa\ge g(m)$ once **$C_\kappa=(\kappa+C_1)/c$**. ✓
- **(d) Move-free, huge block with $m-b<C_\kappa\log_2^2m$** (near-global, including $B=[m]$). Needs:

  > **(GS$'$) near-global sieve lemma:** for $m\ge m_1$, no move-free optimal decomposition of $\psi_\gamma$ has a block $B$ with $\lvert B\rvert\ge m-C_\kappa\log^2m$.

  (Case $b<C_\kappa\log^2m$ cannot occur, since huge means $b>cm/\log m$.)

**Theorem 18.1 (conditional; arithmetic Proved).** Assume (SL$_\kappa$) for move-free block-coherent decompositions with a huge block and $\min(b,m-b)\ge C_\kappa\log^2m$, and assume (GS$'$). Then with $c=\min(c',\tfrac16)$ and $C_\kappa=(\kappa+C_1)/c$,
$$\chi(D^n_2)\ \ge\ \Big(\tfrac12+\frac{c}{\log_2n}\Big)n-O(\log n).$$

Division of labour (coordinator): route 56 takes (G2) = (SL) for proper huge blocks; **I take (G1)**, the global and near-global sieve. §19 proves (GS$'$) in a stronger form, covering all $B$ with $m-\lvert B\rvert\le c_3m/\log m$.

## 19. (G1) closed: global and near-global sieves are never cheap (Proved)

**The slice trick.** Let $T\subseteq B$ with $\lvert T\rvert=4$, and let $F_{T}=\{x_T=1_T,\ x_{[m]\setminus B}=0\}$. Identify $F_T$ with $y\in\mathbb F_2^{B\setminus T}$ via $x=1_T+y$. Every point of $F_T$ has weight $\ge4$, so **$\psi_\gamma\vert_{F_T}=0$**. Hence on $F_T$ the non-carrier terms (the *correctors*) must sum exactly to $-h\vert_{F_T}$, where $h$ is the carriers' contribution.

**Lemma 19.1 (correctors are matchings on the slice).** Every corrector restricts to $F_T$ as a flat with no weight-2 direction inside $B\setminus T$: its classes on $B$ are singletons, and restriction shrinks the direction space. So by Lemma 4.4 its weight-2 points in $y$ (the "$y$-edges" $\{i,j\}\subseteq B\setminus T$) form a matching: $\le(b-4)/2$ of them. Moreover, a corrector covering $p$ such $y$-edges has dimension $\ge p-1$ (route 23 Lemma 3.1(b), since the pieces are $1\times1$).

**Lemma 19.2 (what the carriers leave on the slice).** Restricted to $F_B=\{x_{[m]\setminus B}=0\}$, the carriers live on a coset of $\mathrm{Even}(B)$ (Lemma 17.1).
- *Odd coset.* The carriers vanish on all edges inside $B$. So correctors alone cover $\binom b2$ edges, $\le b/2$ each, and $r\ge b-1$.
- *One carrier, or two with $\lvert\alpha\rvert\ne\lvert\beta\rvert$.* Here $h\ne0$ on all of $V_{\rm even}(B)$, so every $y$-edge must be covered, and $r-2\ge\binom{b-4}2/\tfrac{b-4}2=b-5$.
- *Two carriers with $\lvert\alpha\rvert=\lvert\beta\rvert$.* By Lemma 15.1, $h=s\,(\alpha+\beta(-1)^{e_2+\ell})$ with $\ell$ affine, so $h(x)=0$ iff $e_2(x)+\ell(x)=c_0$. For $x=1_T+y$: $e_2(x)=\binom{4+\lvert y\rvert}2\equiv e_2(y)$ and $\ell(x)=\ell(1_T)+\ell(y)$. So a $y$-edge ($e_2=1$) must be covered **iff $\ell(y)=c_T:=c_0+\ell(1_T)$**.
  - The $y$-edges split into two classes by $\ell(y)=\ell_i+\ell_j$: a cut and its complement.
  - If $\ell\vert_B$ is not constant (so not $0$ or $1_B$ on $\mathrm{Even}(B)$), the parity of $\ell(1_T)$ can be chosen by choosing $T$. So **$T$ can be chosen so that the larger class must be covered**: at least $\tfrac12\binom{b-4}2$ $y$-edges.
  - If $\ell\vert_B$ is constant, all edges of $B$ are in one class. Either all $y$-edges must be covered ($r-2\ge b-5$), or the carriers vanish on all edges of $B$ ($r\ge b-1$).

(This agrees with route 57's Prop 2.1: $\ell$ is their colouring $\eta$. The constant-$\ell$ cases are their "monochromatic" slope-1 case, and the non-constant one is "bichromatic".)

**Theorem 19.3 (G1, including near-global blocks).** There are $c_3,c_4>0$ such that for large $m$ the following holds. Suppose a move-free optimal decomposition of $\psi_\gamma$ ($\lvert\gamma\rvert=O(m)$) has a block $B$ with $b=\lvert B\rvert\ge m-c_3m/\log m$. Then
$$r\ \ge\ \Big(\tfrac12+\frac{c_4}{\log m}\Big)m .$$

*Proof.* Suppose $r\le(\tfrac12+\epsilon)m$ with $\epsilon=c_4/\log m$. By Lemma 19.2 all cases except "bichromatic" give $r\ge b-5$, which is more. In the bichromatic case choose $T$ as in Lemma 19.2.
1. **Tightness forces near-perfect slice matchings.** Let $\mathrm{cov}_j\le(b-4)/2$ be the number of required $y$-edges covered by corrector $j$. There are $\le r-2$ correctors. With $E_c\ge\tfrac12\binom{b-4}2$,
$$\sum_j\Big(\tfrac{b-4}2-\mathrm{cov}_j\Big)\le(r-2)\tfrac{b-4}2-E_c\le(b-4)\Big(\tfrac{m-b}4+\tfrac{\epsilon m}2+\tfrac14\Big).$$
   So at most $(m-b)+2\epsilon m+1$ correctors have $\mathrm{cov}_j<(b-4)/4$. All the others have dimension $\ge(b-4)/4-1\ge m/5$ (Lemma 19.1). The carriers have dimension $\ge b-1$.
2. **Few low terms.** At most $(m-b)+2\epsilon m+1\le(c_3+2c_4)m/\log m+1$ terms have dimension $<m/5$.
3. **Empty window.** There are $\ge(m/5-D_0)/g-1\ge m/(11\log_2m)$ disjoint windows of width $g=2\log_2r+6$ in $[D_0,m/5)$. For $c_3+2c_4<1/12$ one of them is empty. Split at it into $H$ (above) and $L$ (below), as in Thm 14.1.
4. **$H$ well-conditioned; $\mu_H\le1/64$.** As in Thm 14.1 steps 3–5, via the Fact (move-free) and support Cauchy–Schwarz. So $\lVert c_H\rVert^2\le2.07(N+\lvert\gamma\rvert^2)$.
5. **Many edges avoid $U_L$.** Each $L$-term covers $\le b/2$ edges inside $B$ (it is not active on $B$; Lemma 1.1(b) of route 57). Edges touching $[m]\setminus B$ number $\le(m-b)m$. So $\lvert E'\rvert\ge N-\lvert L\rvert\tfrac m2-(m-b)m\ge N/2$ for small $c_3,c_4$.
6. **Fidelity.** On $E'$, $f_H=1$, so $\lvert E'\rvert\le\lVert c_H\rVert\big(\tfrac{225}{32}\lvert H\rvert\big)^{1/2}$ and $\lvert H\rvert=\Omega(m^2)$. This contradicts $\lvert H\rvert\le r$. $\square$

**Why route 57's model obstruction does not survive.** For a bichromatic giant sieve plus classless matching-covering correctors, counting alone gives exactly $\tfrac m2$ (route 57 §5.3), and that remains true. The extra ingredient is step 1: **counting-tightness forces the correctors to carry near-perfect matchings on a slice, hence dimension $\Omega(m)$.** High dimension makes them far from everything (Fact). Fidelity then rules out the configuration. Junk cancellation is never evaluated. Route 57's Lemma P is not needed for (G1).

**Remark 19.4 (the same tightness trick for the middle regime; for route 56).** For a proper huge block $B$, Lemma 19.2 applies on $F_T\subseteq R_B$ with $b$ in place of $m$. Only $\ge\lceil b/2\rceil-5$ correctors are forced, and tightness is **not** forced when $r\approx m/2\gg b/2$. So the trick handles exactly the near-global range $m-b=O(m/\log m)$, and (G2) for $cm/\log m<b<m-cm/\log m$ remains route 56's.
- One route I see: combine the $B$-slice (which forces $\ge b/2$ correctors) with a slice on $O=[m]\setminus B$ or its blocks, to force the correctors of **both** regions to be near-perfect.
- This works if the two families are shared. If they are disjoint, the counts add, giving $\tfrac b2+\tfrac{m-b}2$ plus losses.

That is the structured superadditivity (G2) asks for.

## Summary 6

**(G1) is closed (Theorem 19.3, Proved, not yet refereed), including near-global blocks.** Suppose a move-free optimal decomposition of $D^m_2+\gamma\delta_0$ has a block of size $\ge m-c_3m/\log m$: the full $V_{\rm even}(m)$ sieve, a twisted/bichromatic version, or a near-global one. Then $r\ge(\tfrac12+c_4/\log m)m$.
- **Slice trick (Lemmas 19.1, 19.2).** On $F_T=\{x_T=1_T,\ x_{O}=0\}$ ($\lvert T\rvert=4$) the target vanishes, so the correctors must reproduce the carriers' values there exactly.
  - The carriers' zero rule is $e_2+\ell=c_0$ (route 57's colouring), and $T$ can be chosen so that the larger edge class must be covered.
  - Correctors cover only matchings on the slice.
  - Monochromatic, single-carrier, and odd-coset cases give $r\ge b-5$ (slope 1).
- **Bichromatic case.** Counting gives only $\tfrac m2$, but **tightness forces all but $O(\epsilon m+(m-b))$ correctors to carry near-perfect slice matchings, hence dimension $\ge m/5$.** Thm 14.1's window-plus-fidelity argument then applies verbatim: far high terms, $\mu_H\le1/64$, $\ge N/2$ uncovered edges. This gives a contradiction, and resolves route 57's model obstruction without any junk accounting.

**Updates adopted from route 56.** Thm 14.1 is refereed correct. The $\delta=\tfrac14$ improvement gives $1/\log m$ gains everywhere: pair-blocks $(\tfrac12+0.02/\ln m)m$; "huge" $=>cm/\log m$. The block double kill is in the move list, and the other cosmetic fixes are in §17$'$.

**Conditional theorem (18.1, arithmetic Proved).** (G1) is now proved, via Thm 19.3 with $c_3$ matching the (c)/(d) boundary. So **$\chi(D^n_2)\ge(\tfrac12+c/\log n)n-O(\log n)$ follows from (G2) alone:** structured superadditivity (SL$_\kappa$) for proper huge blocks with both sides $\ge c_3m/\log m$. That is route 56's part. Remark 19.4 records the tightness idea as a possible tool for it.

**For the referee.** Check:
- Lemma 19.2's slice identity $e_2(1_T+y)\equiv e_2(y)$ for $\lvert T\rvert=4$, and the choice of $T$'s parity;
- the tightness count in step 1;
- step 5's edge accounting for near-global $B$.

---

# Part VII: middle-range huge blocks

(Status: (G1) = Thm 19.3 is refereed (route 62), and "(SL$_\kappa$) $\Rightarrow$ $\tfrac n2+\Omega(n/\log n)$" is refereed (routes 63/68). My assignment is monochromatic and single-carrier middle blocks with $b<(\tfrac12+c/\log m)m+4$. The argument below uses **neither** colour nor carrier count: it covers every configuration whose huge blocks have **total** size $\le(\tfrac12+c/\log m)m$.)

## 20. Edge counting against the union of huge blocks (Proved)

**Setting.** A move-free block-coherent optimal decomposition of $\psi_\gamma$, with $\lvert\gamma\rvert=O(m)$.
- Huge blocks $X_1,\dots,X_h$ have size $>c_1m/\log m$, total size $M_H$, and union $U_H$.
- Every other block has size $\le s_0:=c_1m/\log m$.
- $K$ is the set of carriers of huge blocks, $\lvert K\rvert\le2h\le2\log m/c_1$ (Lemma 15.1). All other terms are **non-carriers**.

**Lemma 20.1 (Proved).**
- (a) Every non-carrier has all vertices of $U_H$ as singletons. Its active pair-blocks lie in $[m]\setminus U_H$, so $c_k\le(m-M_H)/2$. It covers $e_k\le c_k+\tfrac m2+\mathrm{ex}_k$ edges, with $\sum_k\mathrm{ex}_k\le3s_0m$ (Lemma 16.1 for the non-huge large blocks).
- (b) The set $E_K$ of edges covered by carriers satisfies $\lvert E_K\rvert\le\binom{M_H}2+3ms_0+\lvert K\rvert m$.

*Proof of (b).* By Lemma 4.4, a carrier's edges are:
- within-class edges of its active blocks: inside $U_H$, or inside non-huge large blocks ($\le ms_0/2$ edges in total, as a set);
- products $X\times Y$ over a matching of its parts.
  - Both parts in $U_H$: inside $U_H$.
  - A huge part $X$ with a non-huge partner $Y$: $\le\lvert X\rvert s_0$. Each huge $X$ is a part only in its $\le2$ carriers, so the total is $\le2M_Hs_0$.
  - Both parts non-huge: $\le m$ per carrier. $\square$

**Theorem 20.2.** There are constants such that for large $m$: if a move-free block-coherent optimal decomposition has $M_H\le(\tfrac12+\tfrac c{\log m})m$, then $r\ge(\tfrac12+\tfrac{c}{\log m})m$.

*Proof.* Suppose $r\le(\tfrac12+\epsilon)m$ with $\epsilon=c/\log m$.
1. **Deficiency.** Non-carriers must cover all edges outside $E_K$. So by Lemma 20.1
$$\sum_{\rm nc}c_k\ \ge\ N-\lvert E_K\rvert-r\tfrac m2-3s_0m\ \ge\ \tfrac{m^2}4-\tfrac{M_H^2}2-\tfrac{\epsilon m^2}2-O(s_0m+m\log m).$$
   Also $\sum_{\rm nc}c_k\le\#\mathrm{nc}\cdot\tfrac{m-M_H}2\le(\tfrac12+\epsilon)m\tfrac{m-M_H}2$. Hence the total deficiency satisfies
$$\sum_{\rm nc}\Big(\tfrac{m-M_H}2-c_k\Big)\ \le\ \frac{M_H(2M_H-m)}4+O(\epsilon m^2+s_0m+m\log m)\ \le\ C_2\,(c+c_1)\frac{m^2}{\log m},$$
   using $M_H\le(\tfrac12+c/\log m)m$. For $M_H<m/2$ the first term is negative.
2. **Most terms are high-dimensional.** $m-M_H\ge m/3$, so at most $X:=12C_2(c+c_1)m/\log m$ non-carriers have $c_k<(m-M_H)/4$. All the others have dimension $\ge c_k\ge m/12$.
3. **Empty window, placed high.** The interval $[m/24,m/12)$ contains $\ge m/(50\log_2m)$ disjoint windows of width $g=2\log_2r+6$. It contains the dimensions of at most $X+\lvert K\rvert$ terms. For $c,c_1$ small this is fewer than the number of windows, so some window $(T_0,T_0+g]$ is empty. Split into $H$ (above) and $L$ (below).
4. **$H$.** Every term of $H$ has dimension $>m/24>D_0$, so it is far from every other term (the Fact; move-free). Hence $\lambda_{\min}(G_{HH})\ge\tfrac12$, $\mu_H\le r^22^{-g}\le\tfrac1{64}$, and $\lVert c_H\rVert^2\le2.07(N+\lvert\gamma\rvert^2)$, exactly as in Thm 14.1.
5. **$L$ leaves many edges uncovered.** $L$ consists of $\le X$ non-carriers, each covering $\le m+\mathrm{ex}_k$ edges, plus carriers of dimension $\le T_0<m/12$. Such a carrier has all active blocks and all product parts of total size $\le T_0+2$ (Lemma 3.1(b) of route 23). So the $L$-carriers cover at most:
   - $\sum_X\binom{\lvert X\rvert}2\le\tfrac m{12}\cdot\tfrac m2$ within-block edges;
   - $\le2\sum_X\lvert X\rvert(\tfrac m{12}+2)\le\tfrac{m^2}6+O(m)$ edges in products with a huge part;
   - $\le\lvert K\rvert m$ other edges.

   So $\lvert E'\rvert\ge N-\tfrac{m^2}{24}-\tfrac{m^2}6-Xm-3s_0m-O(m\log m)\ge\tfrac{m^2}{48}$ for small constants.
6. **Fidelity.** $\lvert E'\rvert\le\lVert c_H\rVert(\tfrac{225}{32}\lvert H\rvert)^{1/2}$ gives $\lvert H\rvert=\Omega(m^2)$. Contradiction. $\square$

**Why colour does not matter here.** The argument never looks at the carriers' values. It uses only:
- that huge-block vertices are singletons in all non-carriers, which caps their coverage at $\approx m-M_H/2$;
- that carriers cover at most $\binom{M_H}2$ edges plus lower-order terms.

When $M_H<m/2$ the non-carriers are over-demanded outright. When $M_H\approx m/2$ they are forced to be near capacity, hence high-dimensional, and the Thm 14.1 finish applies.

## 21. What this leaves

Combining Thm 20.2 with Cor 2.2 of route 57 ($r\ge b-3$ for a single-carrier or monochromatic block) and Thm 19.3 ((G1), $b\ge m-c_3m/\log m$):

**Corollary 21.1 (Proved, pending referee of §20).** Suppose some move-free block-coherent optimal decomposition has $r<(\tfrac12+c/\log m)m$. Then:
- (i) the huge blocks have total size $M_H>(\tfrac12+c/\log m)m$;
- (ii) every huge block of size $\ge(\tfrac12+c/\log m)m+3$ is **bichromatic** (else route 57 Cor 2.2);
- (iii) no block has size $\ge m-c_3m/\log m$ (else Thm 19.3).

**My assigned case is closed.** A monochromatic or single-carrier block with $b<(\tfrac12+c/\log m)m+4$ contradicts nothing by itself: Thm 20.2 covers every decomposition with $M_H\le(\tfrac12+c/\log m)m$. So the only escape is (i). There, either:
- several huge blocks together exceed $m/2$, a **multi-block** configuration; or
- one bichromatic block of size in $((\tfrac12+c/\log m)m,\ m-c_3m/\log m)$ exists, which is route 56's case.

**The multi-block case with all blocks monochromatic or single-carrier (Sketch of how Thm 20.2 extends).** If $M_H>m/2$ is made of several huge blocks, each monochromatic or single-carrier, apply route 57's slice bound to each block $X_i$: $\ge\lvert X_i\rvert-5$ correctors on $X_i$'s slice. The per-block corrector families can overlap. A term covers $\le1$ point per slice per block, but may serve several blocks.
- If they were disjoint, $r\ge\sum(\lvert X_i\rvert-5)\ge M_H-5h$, which is far more than needed.
- In general, route 57's three-family argument (their Thm 10.1) reduces the question to "triple terms". I did not close this sub-case.

## Summary 7

**Proved (Theorem 20.2, pending referee).** Every move-free block-coherent optimal decomposition whose huge blocks have **total size $M_H\le(\tfrac12+c/\log m)m$** has $r\ge(\tfrac12+c/\log m)m$. Monochromatic or bichromatic, one carrier or two: no colour argument is needed.
- Non-carriers see huge-block vertices only as singletons, so each covers $\le c_k+\tfrac m2$ edges with $c_k\le(m-M_H)/2$. Carriers cover $\le\binom{M_H}2+O(ms_0+m\log m)$ edges.
- The edge count gives a total deficiency $\le M_H(2M_H-m)/4+O(\epsilon m^2+s_0m)=O(m^2/\log m)$. So all but $O(m/\log m)$ non-carriers have $\Omega(m)$ active pair-blocks, hence dimension $\ge m/12$.
- An empty dimension window in $[m/24,m/12)$ then exists. Thm 14.1's finish (far high terms, $\mu_H\le1/64$, $\ge m^2/48$ edges outside the low supports, fidelity) gives the contradiction.

**Consequence.** My assigned case (monochromatic or single-carrier blocks with $b<(\tfrac12+c/\log m)m+4$) is closed whenever the huge blocks total $\le(\tfrac12+c/\log m)m$. With route 57's Cor 2.2 and my (G1) Thm 19.3, a counterexample to $\chi(D^n_2)\ge(\tfrac12+c/\log n)n-O(\log n)$ must have:
- huge blocks of **total** size $>(\tfrac12+c/\log m)m$;
- every single block of size $\ge(\tfrac12+c/\log m)m+3$ bichromatic;
- no near-global block.

The live cases are:
- (α) one bichromatic block in the upper middle range, route 56's;
- (β) several huge blocks whose total exceeds $m/2$. For monochromatic or single-carrier blocks this reduces to route 57's triple-term question; not closed here.

**For the referee.**
- Lemma 20.1(b): the carrier edge set $\binom{M_H}2+O(ms_0+m\log m)$ uses the fact that each huge block is a part only in its $\le2$ carriers.
- Step 5: the $L$-carrier coverage bound, via the dimension of low carriers.
- The constants: $X+\lvert K\rvert<m/(50\log_2m)$ requires $c,c_1\lesssim10^{-3}$.

---

# Part VIII: several huge blocks with total $>(\tfrac12+c/\log m)m$ (case β)

**Convention change.** "Huge" now means size $>s_0:=c_1m/\log^2m$. Everything earlier is unaffected:
- Thm 16.2 and Thm 20.2 only need $s_0\le c_1m/\log m$;
- the number of huge blocks becomes $\le\log^2m/c_1$, so $\lvert K\rvert=O(\log^2m)$, still far below the $\Theta(m/\log m)$ available windows.

Notation: huge blocks $X_1,\dots,X_h$ with union $U_H$, $M_H=\lvert U_H\rvert$; $R=[m]\setminus U_H$.

## 22. The rest $R$ pays for everything unless it is tiny (Proved)

**Lemma 22.1 ($R$-edge cap).** Every non-carrier covers at most $\lvert R\rvert$ edges between $R$ and $U_H$.

*Proof.* In a non-carrier all $U_H$-vertices are singletons. By Lemma 4.4 an $R$–$U_H$ edge lies in a piece $P\times\{x\}$ with $P$ a part inside $R$ and $x\in U_H$. Such a piece holds $\lvert P\rvert$ of these edges, and the parts $P$ are disjoint. Type (i) covers none. $\square$

A carrier covers $R$–$U_H$ edges through:
- pieces $X_i\times P$, at most $\lvert X_i\rvert s_0$ each, and $\le2$ carriers per $X_i$: at most $2M_Hs_0$ in total;
- singleton pieces: at most $\lvert R\rvert$ per carrier.

**Theorem 22.2.** In any move-free block-coherent optimal decomposition,
$$r\ \ge\ M_H\Big(1-\frac{2s_0}{\lvert R\rvert}\Big)-\lvert K\rvert .$$
In particular, if $M_H>(\tfrac12+\tfrac c{\log m})m$ and $\lvert R\rvert\ge\tfrac{8c_1}c\cdot\tfrac m{\log m}$, then $r\ge(\tfrac12+\tfrac c{2\log m})m-O(\log^2m)$.

*Proof.* All $\lvert R\rvert M_H$ edges between $R$ and $U_H$ have value 1, so they are covered. Hence
$$\#\mathrm{nc}\cdot\lvert R\rvert\ \ge\ \lvert R\rvert M_H-2M_Hs_0-\lvert K\rvert\lvert R\rvert .$$
For the second claim, $2s_0M_H/\lvert R\rvert\le\tfrac c4\cdot\tfrac m{\log m}$. $\square$

So case (β) is closed unless **$\lvert R\rvert<\delta'm/\log m$** with $\delta'=8c_1/c$: the huge blocks cover all but $O(m/\log m)$ vertices.

## 23. The near-cover regime $\lvert R\rvert<\delta'm/\log m$

Each huge block $X$ has $\le2$ carrier slots (Lemma 15.1). A slot is either:
- a **product** (type (ii), $X$ matched with a partner part): this carrier vanishes on the region $R_X=\{x_{[m]\setminus X}=0\}$, because the partner's parity is odd;
- or **region-live**: type (i), or type (ii) with $X$ unmatched.

**Lemma 23.1 (a block without a product slot pays for its cut; Proved).** Suppose huge block $X$ ($b=\lvert X\rvert$) is in no product piece. Then the $b(m-b)$ edges from $X$ to $[m]\setminus X$ are covered only by:
- non-carriers, each through a matching of $1\times1$ pieces, so $\le\min(b,m-b)$ edges each;
- carriers of other blocks, through pieces $Y\times\{x\}$, at most $2b$ edges per such block... in total $\le2\sum_Y\lvert Y\rvert\le2m$;
- singleton pieces in carriers, at most $\lvert K\rvert m$.

(A product $Y\times X$ would make $X$ active in it, i.e. it would be a product slot of $X$.) Hence
$$\#\mathrm{nc}\ \ge\ \frac{b(m-b)-O(m\log^2m)}{\min(b,m-b)}\ =\ \max(b,m-b)-o(m/\log m).$$

**Theorem 23.2 (near-cover regime, closed cases; Proved).** Assume $\lvert R\rvert<\delta'm/\log m$ and $r\le(\tfrac12+\epsilon)m$ with $\epsilon=c/\log m$, and put $\eta=C\epsilon$ for a suitable constant $C$. Then **every huge block $X$ lies in a product piece and has size $b<(\tfrac12-\eta)m$**, unless one of the following gives a contradiction.
- (a) **$X$ in no product, $b\le(\tfrac12-\eta)m$.** Lemma 23.1 gives $\#\mathrm{nc}\ge m-b-o(m/\log m)\ge(\tfrac12+\eta)m-o(\cdot)$. Contradiction.
- (b) **$X$ in no product, $b\ge(\tfrac12-\eta)m$.** Lemma 23.1 is near-tight. Every non-carrier has capacity $\le\min(b,m-b)\le(\tfrac12+\eta)m$, and the deficiency is $O(\eta m^2)$. So all but $O(\eta m)$ non-carriers carry matchings of $\ge\tfrac14\min(b,m-b)$ cut edges, hence have dimension $\ge m/9$ (a matching of $p$ edges in a $1\times1$ type-(ii) support forces dimension $\ge p-1$). Thm 20.2's finish then applies: an empty window in $[m/24,m/12)$, far $H$, $\mu_H\le\tfrac1{64}$, low terms covering $O(\eta m^2)$ edges, and fidelity.
- (c) **$X$ in a product and $b\ge(\tfrac12-\eta)m$.** The product slot vanishes on $R_X$, so $X$ is single-carrier or carrier-free on its region. Route 57 Prop 2.1(i) gives $\ge b-5$ slice correctors, and my Lemma 19.2 gives the slice form. So:
  - if $b\ge(\tfrac12+\epsilon)m+5$, then $r\ge b-3$ is already a contradiction;
  - otherwise the slice count is tight up to $O(\eta m)$, and Theorem 19.3's steps 1–6 apply. Step 5 changes: the $L$-terms are $O(\eta m)$ correctors covering $\le m$ edges each; carriers have dimension $\ge b-1$, so they lie in $H$. This is route 64's Prop 9.1, now with constants.

So the only surviving configurations are **product-saturated**:
- every huge block lies in at least one product piece;
- every huge block has size $<(\tfrac12-\eta)m$;
- the huge blocks cover all but $O(m/\log m)$ vertices.

**What the count still gives.** Let $t_i\in\{1,2\}$ be the number of product slots of $X_i$. The product graph on blocks has maximum degree 2 (paths and cycles). The edges not covered by carriers are:
- internal edges of blocks with $t_i=2$;
- cross edges between non-adjacent blocks.

Non-carriers cover $\le\tfrac m2+\lvert R\rvert$ edges each. Examples:
- a 4-cycle of blocks of size $\tfrac m4$ leaves exactly $\tfrac{m^2}4$ uncovered, so $r\ge\tfrac m2$. That is tight, and (b)'s tightness mechanism applies, which closes it;
- the **product triangle** (three blocks of size $\tfrac m3$, each in two products, no type-(i) carriers) leaves only $\approx\tfrac{m^2}6$ uncovered. The count gives $r\ge\tfrac m3$ only.

**The product triangle, and what it reduces to.** All carriers vanish on every region $R_{X_i}$. So on $\bigcup_iR_{X_i}$ the non-carriers alone must produce $D^{X_1}_2\oplus D^{X_2}_2\oplus D^{X_3}_2$ (plus $\gamma\delta_0$), and they are **classless on every block**.
- A single block's classless rank is $\ge b-1$, which is slope 1 per block (Lemma 19.2's first case, in rank form).
- The question is how much one classless term can serve several regions at once. Its traces on different regions have directions in disjoint coordinate sets. So a term carrying matchings $p_i$ on region $i$ has dimension $\ge\sum_i(p_i-1)$.
- Counting gives an average of $\sum_ip_i\approx\tfrac m3$ per term: high dimension on average, but up to $\approx m/5$ terms can be low. That is too many for the empty-window argument.

> **Conjecture 23.3 (classless direct sums).** A decomposition of $\bigoplus_{i\le h}D^{b_i}_2$ ($h\ge2$, $\sum b_i=M$) by terms without weight-2 directions inside any block has at least $(\tfrac12+c)M$ terms, or at least $(\tfrac12+c/\log M)M$ suffices here.

For $h=1$ this holds with slope 1. The product triangle needs $h=3$, $b_i=M/3$, where the trivial bound is $\max b_i=M/3$.

## Summary 8

**Proved.**
1. **Theorem 22.2 (the rest pays).** Non-carriers cover $\le\lvert R\rvert$ edges between $R=[m]\setminus U_H$ and the huge blocks, so $r\ge M_H(1-2s_0/\lvert R\rvert)-O(\log^2m)$. With the huge threshold lowered to $s_0=c_1m/\log^2m$ (harmless for all earlier results), **case (β) is closed whenever $\lvert R\rvert\ge\delta'm/\log m$.**
2. **Theorem 23.2 (near-cover regime).** When the huge blocks cover all but $O(m/\log m)$ vertices, three cases are closed:
   - a block with no product slot and size $\le(\tfrac12-\eta)m$: its cut needs $\ge m-b$ non-carriers;
   - a block with no product slot and size $\approx\tfrac m2$: cut tightness forces high dimension, then window plus fidelity;
   - a block with a product slot and size $\ge(\tfrac12-\eta)m$: the product vanishes on its region, and slice tightness gives route 64's Prop 9.1 with constants.

   This covers the split two-block sieve (route 64's model), in either orientation, and any configuration with a block of size $\approx\tfrac m2$.

**Residual.** Only **product-saturated** configurations remain: every huge block in a product piece, all blocks of size $<(\tfrac12-\eta)m$, and blocks covering almost all vertices. The model is the **product triangle** (three blocks of size $\tfrac m3$ pairwise joined by products). There all carriers vanish on all block regions, so the non-carriers must realise the direct sum $\bigoplus D^{X_i}_2$ with classless terms. **Conjecture 23.3** (classless direct sums need $(\tfrac12+c)M$ terms) would close it. The single-block case holds with slope 1; the multi-block case is a classless form of route 2's DS question.

**For the referee.**
- Lemma 22.1 (the $1\times1$-piece cap for $R$–$U_H$ edges).
- Lemma 23.1's claim that a block with no product slot has its cut covered only by non-carriers and $O(m\log^2m)$ carrier edges.
- The tightness constants in Theorem 23.2(b), which mirror Theorem 20.2.

---

# Part IX: the product triangle and Conjecture 23.3

Setting: three huge blocks $X_1,X_2,X_3$ of size $b\approx m/3$ covering all but $O(m/\log m)$ vertices. The carriers are three products $k_{12},k_{13},k_{23}$ ($k_{ij}$ active exactly on $X_i,X_j$, matching them). Everything else is a non-carrier.

## 24. Structure (Proved)

**Lemma 24.1 (non-carriers are globally classless on $U_H$).** A non-carrier has no weight-2 direction $e_u+e_v$ with $u,v\in U_H$.
- Inside a block this is block-coherence.
- A cross vector $e_u+e_v$ ($u\in X_i$, $v\in X_j$, $i\ne j$) would make $\{u,v\}$ part of a class, and classes are blocks of $\mathcal B$. That is impossible.

Consequences:
- every non-carrier's weight-2 points in $U_H$ form a **matching** (Lemma 4.4);
- on every region $R_{X_i}$, and on every product grid $J^{ij}_T=\{1_T+e_u+e_v\}$ ($T\subseteq X_i$, $\lvert T\rvert=2$, $u\in X_i\setminus T$, $v\in X_j$), its trace is a **partial matching** (route 64 Lemma 6.1).

**Lemma 24.2 (what must be covered).**
- **Regions.** On $R_{X_i}$ all three carriers vanish, since each needs two odd block parities. So non-carriers alone cover all $\binom b2$ edges of $K_{X_i}$.
- **Grids.** On $J^{ij}_T$ the target vanishes (weight 4). The product $k_{ij}$ is nonzero at all $(b-2)b$ points, and the other two carriers vanish there, since $x_{X_l}=0$ for the third block $X_l$. So non-carriers must cancel $k_{ij}$ on all of $J^{ij}_T$, covering every grid point.

So, per term:
- the demand is $\approx\tfrac32b^2$ region edges plus $\approx3b^2$ grid points (one $T$ per product), $\approx\tfrac92b^2=\tfrac{m^2}2$ in total;
- the capacity is $\le\tfrac32b$ region edges and $\le3b$ grid points, $\le\tfrac92b=\tfrac32m$ in total.

This gives $r\ge m/3$ only, **below** the known $\lceil(m-1)/2\rceil$.

**The direct-sum part of Conjecture 23.3 is too weak for the triangle.** Region demand alone gives only $r\ge b=m/3$. Conjecture 23.3, which asks $(\tfrac12+c)\cdot3b$ from regions alone, would need region sharing to be impossible, and I see no reason for that. The grids must be used.

## 25. Dimension accounting: where the triangle is decided

For a non-carrier with direction space $U$, let:
- $p_i$ be its matching size on region $R_{X_i}$;
- $q_{ij}$ its matching size on the grid $J^{ij}_{T_{ij}}$ (one fixed $T_{ij}$ per product);
- $U_i=U\cap\mathbb F_2^{X_i}$.

**Lemma 25.1 (Proved).**
- (a) $\dim U\ge\sum_i(p_i-1)$.
- (b) For each product $ij$ with third block $l$: $\dim U\ge(p_i-1)+(p_l-1)+\max(p_j-1,\ q_{ij}-1)$.

*Proof.* (a) Differences of a region-$i$ matching span a $(p_i-1)$-dimensional subspace of $U_i$, and the $U_i$ have disjoint supports. (b) $U_i\oplus U_l\subseteq U\cap\ker\pi_{X_j}$, so $\dim U\ge\dim U_i+\dim U_l+\dim\pi_{X_j}(U)$. Now $\pi_{X_j}(U)$ contains $U_j$ and the $X_j$-parts $e_v+e_{v'}$ of the grid differences $(e_u+e_{u'})+(e_v+e_{v'})$, which span dimension $q_{ij}-1$. $\square$

**What full additivity would give (Conditional, arithmetic Proved).** Suppose:

> **(DA) dimension additivity:** $\dim U\ge\sum_ip_i+\sum_{i<j}q_{ij}-C$ for every non-carrier.

Then each term uses at most $m+C$ units. The demand is $\approx\tfrac{m^2}2$, so $r\ge\tfrac m2-O(1)$, **tight**. Now suppose $r\le(\tfrac12+\epsilon)m$. Tightness forces all but $O(\epsilon m)$ terms to have $\dim\ge m/2$. Then:
- every such term is far from all others (the Fact);
- the $O(\epsilon m)$ low terms cover $O(\epsilon m^2)$ edges;
- the window-plus-fidelity finish (Thm 20.2 steps 3–6, windows in $[m/24,m/12)$, which contain only $O(\epsilon m)$ dimensions) gives $\lvert H\rvert=\Omega(m^2)$. Contradiction.

**So (DA) closes the product triangle with gain $c/\log m$.** Note that (DA) only ties at $\tfrac m2$; the gain comes from tightness plus fidelity, as in every earlier case.

**Why (DA) is not proved (the aligned-matching obstruction).** Lemma 25.1 adds one grid at a time: $\max(p_j,q_{ij})$, not $p_j+q_{ij}$. The saving comes from alignment.
- If a term's region-$X_j$ matching $\mu_j$ pairs up exactly the $X_j$-endpoints of its grid-$ij$ matching, then the grid differences $e_v+e_{v'}$, summed in pairs, lie in $U_j$.
- The grid then adds only about $q_{ij}/2$ new dimensions, not $q_{ij}$.

The same alignment can be repeated for each of the three grids at each block. A term can therefore carry near-full regions and near-full grids at total dimension roughly $\sum p_i+\tfrac12\sum q_{ij}$. With that capacity the count gives only $r\ge m/3$.

**Precise open statement.**

> **Conjecture 25.2 (aligned matchings are expensive).** In the product triangle, a non-carrier with aligned region and grid matchings of sizes $\approx b/2$ and $\approx b$ must also carry $\Omega(b)$ **junk** (points of weight 6 in the regions, i.e. odd unions of $\ge3$ matching edges) that no other non-carrier cancels cheaply. Equivalently, alignment converts dimension savings into junk that has to be paid for.

This is route 26's junk question again, localised to one term's aligned matchings.

## 26. Angles (a)–(c) from the brief

- **(a) Per-block Lemma A.** On $R_{X_i}$ non-carriers are classless, so the per-block bound is slope 1 ($\ge b-1$), stronger than $\lceil b/2\rceil$. The difficulty is only sharing across blocks and grids, which Lemma A per block does not see. A cross term via $\gamma(b,b)$: the sector $\{\lvert x_{X_i}\rvert,\lvert x_{X_j}\rvert\text{ odd}\}$ contains $k_{ij}$ and non-carriers. The target there is $W\otimes W$, but $k_{ij}$ alone covers all its edges, so the sector rank bound is met by $k_{ij}$ plus junk cancellers. That is the grid demand above; nothing new.
- **(b) Face-junk ranks** (route 64 Part 3). These are the grids of §24, and Lemma 24.2 is their counting form.
- **(c) Low-dimensional terms.** By Lemma 25.1(a) and the demand count, the average non-carrier has dimension $\ge m/3-3$. Counting still allows up to $\approx m/5$ low terms. Excluding them is exactly (DA), or the capture statement (NC$_1$) that route 64 is attacking.

## Summary 9

**Not closed; the triangle is reduced to one dimension-additivity statement.**

**Proved.**
- **Lemma 24.1.** In the product triangle, non-carriers are globally classless on the blocks. Their traces on block regions and on product grids are matchings.
- **Lemma 24.2.**
  - Regions ($\binom b2$ edges each) and grids ($(b-2)b$ points each) must be covered by non-carriers alone.
  - Plain counting gives $r\ge m/3$, below the known $m/2$.
  - **Conjecture 23.3 in its direct-sum-only form is too weak** for the triangle: regions alone give only $m/3$.
- **Lemma 25.1.** $\dim U\ge\sum_i(p_i-1)$, and per product $ij$, $\dim U\ge(p_i-1)+(p_l-1)+\max(p_j,q_{ij})-1$.

**Conditional (arithmetic Proved).** Full dimension additivity (DA), $\dim U\ge\sum p_i+\sum q_{ij}-C$, makes the count tight at $m/2$. Tightness then forces all but $O(\epsilon m)$ terms to dimension $\ge m/2$, and the window-plus-fidelity finish closes the triangle with gain $c/\log m$.

**Obstruction.** Aligned matchings: region matchings that pair the grid endpoints make the grid cost only half its size in dimension. Conjecture 25.2 says alignment forces paid-for junk. That is route 26's junk question localised to a single term, and it is what remains for the triangle.

