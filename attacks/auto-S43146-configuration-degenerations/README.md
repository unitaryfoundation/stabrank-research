# auto-S43146-configuration-degenerations

## Claim

[[S43146]] (Q CONF): is $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ a degeneration of the Pauli-configuration tensor $\Lambda_G(|T\rangle^{\otimes2P})$ for some set $G$ of Paulis with $32\log_2|G|\le32Q+37P$? It is one hop from the goal [[S43105]] ($c_T\ge0.07$) through [[S43148]].

Agent B, run 97, 2026-12-07. Reserved ids: S46740-S46779. The other open blocks:
- PR 197: S46660-S46699;
- PR 198: S46700-S46739.

No open PR claims S43146.

## Known

- [[S44020]] (Koszul floor): $|G|\ge(2^{P+1}-1)2^Q$, so $P\ge7$ and $Q\le3P-1$.
- [[S44022]]: under [[S43101]], $32Q\ge35P$.
- [[S44023]]: the configuration of $T$ powers lies in one $\mathbb Z_4^{b}$ orbit.
- The earlier round, `attacks/auto-S43146-koszul-floor`, stopped at $P\ge7$: no rectangular border-rank lower bound beats Koszul there.

## Methods (not repeating Koszul flattenings or Strassen's equations)

1. **One small tensor.** Every $\Lambda_G(\psi^{\otimes b})$ is a restriction of $L_\psi^{\otimes b}$, where $L_\psi=\sum_{\sigma\in\{I,X,Y,Z\}}\sigma\psi\otimes|\sigma\rangle\otimes|\sigma\rangle$ is a $2\times4\times4$ tensor, and $G$ cuts the $B$ and $C$ coordinates. So CONF asks for $M_{P,Q}\trianglelefteq$ a coordinate cut of $L_T^{\otimes2P}$ of size $|G|$.
   - Use upper bounds on the asymptotic spectrum at $L_T$, such as quantum functionals and support functionals. A slice of $L_T$ is a $2$-dimensional pencil of diagonal matrices.
   - Use the cost of the cut, to bound $Q/P$ or $|G|$ beyond $37/32$, or to reduce CONF to a cleaner statement about pencils.
2. **Configuration-aware border rank.** A degeneration is a border decomposition of $\langle2^P,2^P,2^Q\rangle$ of length $|G|$ whose $A$-factors are the product vectors $P_gT^{\otimes2P}$ under one family $L_A(\epsilon)$. Use the border substitution method or structured flattenings for this restricted class.
3. **Construction.** Can powers of $L_T$, or a small $\Lambda_G$, degenerate to a Coppersmith-Winograd-type tensor, so that laser-method degenerations give $M_{P,Q}$ with ratio below $37/32$?

## Log

- 2026-12-07 run 97: claimed (draft PR). Attack agent dispatched.
- 2026-12-07 agent `01-agent-config`: CONF not settled. Carded:
  - [[S46740]], the normal form of $L_T$ and its value window (referee 02, Correct);
  - [[S46741]], the packing bound (referee 03, Correct);
  - [[S46742]]: CONF witnesses force FULL up to the packing defect, and FULL holds at distance sum at most 2 (referee 04, Correct);
  - the question FULL ([[S46743]]) and the conjecture CUT ([[S46744]]).

  Not carded: the subgroup-cut lemma (Result 7) and the Cohn-Umans remark.
- Open: FULL at points with distance sum above 2; CUT at $S=\{0,1,2\}$; letter sets of large doubling.

# 01-agent-config

## Agent 01: configuration tensors and CONF (S43146)

### Goal

Settle [[S43146]] (CONF) or make progress: refute it, prove it, or prove a clean reduction or barrier. Outcome of this note: no refutation and no construction. Proved:
- a single-tensor normal form ($L_T$ is the structure tensor of $\mathbb Z_4$ cut to $\{0,1\}$ at $A$);
- a **packing bound** (from Li's inequality [[S43100]]): cutting the Pauli set never beats the full Pauli set, up to a packing defect of the cut;
- hence a **reduction**: every CONF witness whose letter set $S$ tiles $\mathbb Z_4^{2P}$ (subgroups, cosets, any tile) forces the single-tensor inequality FULL: $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)$ for every spectral point;
- subgroup cuts are exactly A-restricted group tensors $T_{\Gamma,D}$ of abelian groups of exponent dividing 4;
- a barrier: the explicitly known spectral points (quantum functionals) give only the flattening bound on CONF.

### Setting

Notation of [[S41561]], [[S43146]], [[S44023]]. $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$, so $\phi(E_{BC}(m))=m^{t_A}$ (F2 of S43147's proof) and $0\le t_A,t_B,t_C\le1$. Facts used, all from refereed cards or their proof files:
- (F) invariance of $\phi$ under invertible local maps; monotonicity under restriction; additivity, multiplicativity; F4': monotone under degeneration (`attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 0).
- (Li) [[S43100]]: for $t_A>0$ and $U,V$ sharing $V_A$ with $B$- and $C$-spaces in direct sum, $\phi(U+V)^{1/t_A}\ge\phi(U)^{1/t_A}+\phi(V)^{1/t_A}$.
- (N) [[S44023]]: $\Lambda_G(|T\rangle^{\otimes b})=(L_A\otimes L_B\otimes L_C)\Theta_S$ with invertible maps, $S=\kappa(G)\subseteq\mathbb Z_4^b$, $\Theta_S=\sum_{k\in S}v_k\otimes|k\rangle|k\rangle$, $v_k=\bigotimes_j(|0\rangle+i^{k_j}|1\rangle)$, $v_{k+a}=\Delta^av_k$ with $\Delta^a=\bigotimes_j\mathrm{diag}(1,i)^{a_j}$.

So CONF asks for $S\subseteq\mathbb Z_4^{2P}$ with $32\log_2|S|\le32Q+37P$ and $M_{P,Q}\trianglelefteq\Theta_S$ (degeneration). In coordinates $v_k=\sum_{x\in\{0,1\}^b}i^{k\cdot x}|x\rangle$.

**Definitions used below.**
- $L_\psi=\sum_{\sigma\in\{I,X,Y,Z\}}(\sigma\psi)_A\otimes|\sigma\rangle_B\otimes|\sigma\rangle_C$ for $\psi\in\mathbb C^2$ (a $2\times4\times4$ tensor).
- For a finite abelian group $\Gamma$ and $D\subseteq\Gamma$: $T_{\Gamma,D}=\sum_{g\in D}\sum_{h\in\Gamma}|g\rangle_A\otimes|h\rangle_B\otimes|g+h\rangle_C$, with $V_A=\mathbb C^D$, $V_B=V_C=\mathbb C^\Gamma$. $T_{\Gamma,\Gamma}$ is the structure tensor of $\mathbb C[\Gamma]$, isomorphic to the unit tensor $\langle|\Gamma|\rangle$.
- $\Pi:=T_{\mathbb Z_4,\{0,1\}}$, a $2\times4\times4$ tensor. Its support $\{(g,h,g+h)\}$ is free (any two coordinates determine the third).
- For $S\subseteq\mathbb Z_4^b$, the graph $\Gamma_S$ on $\mathbb Z_4^b$ joins $a\ne a'$ iff $a-a'\in S-S$. $\alpha$ is the independence number, $\boxtimes$ the strong product, and $\Theta(\Gamma_S)=\sup_m\alpha(\Gamma_S^{\boxtimes m})^{1/m}$ its Shannon capacity. The **packing defect** is $\delta(S)=\log_2\frac{4^b}{|S|\,\Theta(\Gamma_S)}$. (Two clashes of notation, kept for continuity with the cards: $\Theta(\Gamma_S)$, applied to a graph, is the Shannon capacity, while $\Theta_S$ with a set as subscript is the tensor of [[S44023]]; the graph $\Gamma_S$ is unrelated to the group $\Gamma$ of $T_{\Gamma,D}$. A card should rename the capacity, for example $\mathrm{cap}(S)$.)

### Results

All proofs are in the next section. "Spectral point" is as in [[S41561]], on $\{A,B,C\}$.

**Result 1 (one small tensor).** Let $b\ge1$ and let $G$ be a set of pairwise non-proportional $b$-qubit Paulis.
- (i) For every $\psi\in\mathbb C^2$, $\Lambda_G(\psi^{\otimes b})=(1\otimes\Pi_B\otimes\Pi_C)\,L_\psi^{\otimes b}$, where $\Pi_C$ sends $|\sigma_1\dots\sigma_b\rangle$ to $|g\rangle$ if $P_g=\lambda_g\sigma_1\otimes\dots\otimes\sigma_b$ for some $g\in G$ and to $0$ otherwise, and $\Pi_B$ does the same with the factor $\lambda_g$. (The claim of the README, method 1, is correct for product states $\psi^{\otimes b}$, phases included; it needs no assumption beyond non-proportionality, which makes $g\mapsto(\sigma_1,\dots,\sigma_b)$ injective.)
- (ii) $L_T\cong\Theta_{\mathbb Z_4}\cong\Pi=T_{\mathbb Z_4,\{0,1\}}$ under invertible local maps, and $\Theta_{\mathbb Z_4^b}=\Theta_{\mathbb Z_4}^{\otimes b}\cong\Pi^{\otimes b}$. So $\Lambda_G(T^{\otimes b})$ is the cut of $\Pi^{\otimes b}$ to the coordinates $S=\kappa(G)$ of the character basis at $B$ and $C$.
- (iii) $L_{|0\rangle}\cong(|0\rangle\otimes E_{BC}(2))\oplus(|1\rangle\otimes E_{BC}(2))$, so $\phi(L_{|0\rangle})=2^{1+t_A}$ for every spectral point.

**Result 2 (value window of $L_T$).** For every spectral point,
$$\max\big(2^{1+t_A},\,4^{t_A},\,2^{t_B},\,2^{t_C}\big)\ \le\ \phi(L_T)\ \le\ \min\big(4,\,2^{2t_A+t_B},\,2^{2t_A+t_C}\big).$$
The lower bound $2^{1+t_A}=\phi(L_{|0\rangle})$ uses [[S43100]] (for $t_A>0$).

**Result 3 (packing bound).** For every $b\ge1$, every nonempty $S\subseteq\mathbb Z_4^b$ and every spectral point,
$$\phi(\Theta_S)\ \le\ \phi(L_T)^b\,\Theta(\Gamma_S)^{-t_A}\ =\ \phi(L_T)^b\Big(\frac{|S|\,2^{\delta(S)}}{4^b}\Big)^{t_A}.$$
Moreover $0\le\delta(S)\le\min\big(\log_2\frac{4^b}{|S|},\ \log_2\frac{|S-S|}{|S|}\big)$, and $\delta(S)=0$ when $S$ tiles $\mathbb Z_4^b$ by translates (in particular for subgroups and their cosets).

**Result 4 (cuts never beat the full Pauli set, up to the defect).** Let $W$ be a degeneration of $\Lambda_G(T^{\otimes b})$ and $S=\kappa(G)$. The exponent of [[S43147]] satisfies
$$J:=\tfrac1b\Big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\Big)\ \le\ \log_2\frac{\phi(L_T)}{\phi(L_{|0\rangle})}+\frac{t_A}b\,\delta(S),$$
and the first term is attained by the full Pauli set ($S=\mathbb Z_4^b$, $W=\Theta_{\mathbb Z_4^b}$, any $b$). So, for tiling letter sets, the best configuration bound of [[S43147]] at a spectral point $\phi$ is exactly $\log_2\phi(L_T)-1-t_A$, the single-qubit full-Pauli value.

**Result 5 (reduction of CONF to one small tensor, up to the defect).** If $(P,Q,G)$ is a witness of CONF and $S=\kappa(G)$, then for every spectral point
$$t_B+t_C+\tfrac{91}{32}\,t_A\ \le\ 2\log_2\phi(L_T)+\tfrac{t_A}{P}\,\delta(S).$$
In particular, a witness whose letter set tiles $\mathbb Z_4^{2P}$ (or is all of it) forces

> FULL: $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)$ for every spectral point $\phi$.

Contrapositive: a single spectral point $\phi$ with margin $\mu=t_B+t_C+\frac{91}{32}t_A-2\log_2\phi(L_T)>0$ excludes every witness with $\delta(S)<P\mu/t_A$, so every remaining witness needs $|S-S|\ge|S|\,2^{P\mu/t_A}$.

**Result 6 (FULL holds at every point with small distance sum).** FULL holds at every spectral point with $t_B+t_C+\frac{27}{32}t_A\le2$, in particular at every point with $\Sigma=t_A+t_B+t_C\le2$ (quantum functionals, the planar Euclidean points of [[S41562]]). So FULL can fail only at a point with $\Sigma>2$, the kind that certifies $\omega>2$ ([[S43104]]).

**Result 7 (subgroup cuts are A-restricted abelian group tensors).** Let $H\le\mathbb Z_4^b$, $K=H^\perp=\{x\in\mathbb Z_4^b:\ k\cdot x\equiv0\bmod4\ \forall k\in H\}$, $\Gamma=\mathbb Z_4^b/K$ and $D=\{[x]:x\in\{0,1\}^b\}\subseteq\Gamma$. Then $\Theta_H$ and $T_{\Gamma,D}$ are restrictions of each other, and $\Gamma\cong H$. If $M_{P,Q}$ ($b=2P$) is a degeneration of $\Theta_H$, then the $2^b$ subset sums $\sum_jx_j[e_j]$ are pairwise distinct, so $|D|=2^b$. Conversely, every abelian group $\Gamma$ of exponent dividing $4$ with generators $\gamma_1,\dots,\gamma_b$ arises this way, with $[e_j]=\gamma_j$. So CONF restricted to subgroup letter sets asks: is $\langle2^P,2^P,2^Q\rangle$ a degeneration of $T_{\Gamma,D}$, with $D$ a dissociated cube of $2^{2P}$ subset sums in an abelian group of exponent dividing 4, $32\log_2|\Gamma|\le32Q+37P$? By Result 5, any such witness forces FULL.

### Proofs

#### P0. Fourier lemma

**Lemma F.** Let $H$ be a finite abelian group with character group $\hat H$ (written additively, characters $\chi_g$), and $f_h=\sum_{k\in H}\chi_h(k)|k\rangle\in\mathbb C^H$ for $h\in\hat H$. Then $\{f_h\}$ is a basis and, for every $g\in\hat H$,
$$\sum_{k\in H}\chi_g(k)\,|k\rangle\otimes|k\rangle=\frac1{|H|}\sum_{h\in\hat H}f_{-h}\otimes f_{g+h}.$$
*Proof.* Orthogonality, $\sum_h\overline{\chi_h(k)}\chi_h(k')=|H|\delta_{kk'}$, gives $|k\rangle=\frac1{|H|}\sum_h\overline{\chi_h(k)}f_h$, so $\{f_h\}$ spans and is a basis. Substituting,
$\sum_k\chi_g(k)|k\rangle|k\rangle=\frac1{|H|^2}\sum_{h,h'}\big(\sum_k\chi_{g-h-h'}(k)\big)f_h\otimes f_{h'}=\frac1{|H|}\sum_hf_h\otimes f_{g-h}$, and $h\mapsto-h$ gives the form stated. $\square$

So with the invertible maps $F_B|h\rangle=f_{-h}$ and $F_C|h\rangle=f_h$ from $\mathbb C^{\hat H}$ to $\mathbb C^H$: $\sum_k\chi_g(k)|kk\rangle=\frac1{|H|}(F_B\otimes F_C)\sum_{h}|h\rangle|g+h\rangle$.

#### P1. Result 1

(i) Write $P_g=\lambda_g\sigma_{g,1}\otimes\dots\otimes\sigma_{g,b}$ with $\lambda_g\ne0$. Two Paulis are proportional iff their letter strings agree, so $g\mapsto\vec\sigma(g)$ is injective on $G$ and $\Pi_B,\Pi_C$ are well defined. Then $L_\psi^{\otimes b}=\sum_{\vec\sigma}(\bigotimes_j\sigma_j\psi)\otimes|\vec\sigma\rangle|\vec\sigma\rangle$ after reordering factors (an invertible local map), and $(1\otimes\Pi_B\otimes\Pi_C)$ keeps exactly the strings $\vec\sigma(g)$, giving $\sum_g\lambda_g(\bigotimes_j\sigma_{g,j}\psi)\otimes|g\rangle|g\rangle=\sum_gP_g\psi^{\otimes b}\otimes|g\rangle|g\rangle$. $\square$

(ii) $L_T=\Lambda_{\{I,X,Y,Z\}}(|T\rangle)$ with $b=1$, so by (N) $L_T\cong\Theta_{\mathbb Z_4}$. By P7 below with $b=1$, $H=\mathbb Z_4$: $K=\{0\}$, $\Gamma=\mathbb Z_4$, $D=\{0,1\}$ and the cube map is injective, so $\Theta_{\mathbb Z_4}\cong T_{\mathbb Z_4,\{0,1\}}=\Pi$. Since $v_{(k_1,\dots,k_b)}=v_{k_1}\otimes\dots\otimes v_{k_b}$, $\Theta_{\mathbb Z_4^b}=\Theta_{\mathbb Z_4}^{\otimes b}$ after reordering factors. The last sentence is (N) with $\Theta_S$ the coordinate cut of $\Theta_{\mathbb Z_4^b}$. $\square$

(iii) $I|0\rangle=Z|0\rangle=|0\rangle$, $X|0\rangle=|1\rangle$, $Y|0\rangle=i|1\rangle$. So $L_{|0\rangle}=|0\rangle\otimes(|II\rangle+|ZZ\rangle)+|1\rangle\otimes(|XX\rangle+i|YY\rangle)$. Rescaling $|Y\rangle_B$ by $-i$ makes it the direct sum (all three parties split) of $|0\rangle\otimes E_{BC}(2)$ and $|1\rangle\otimes E_{BC}(2)$, each of value $2^{t_A}$; additivity gives $2^{1+t_A}$. $\square$

#### P2. Result 2

Work with $\Theta_{\mathbb Z_4}=\sum_{k\in\mathbb Z_4}v_k\otimes|kk\rangle$, $v_k=|0\rangle+i^k|1\rangle$, and with $\Pi$ (isomorphic by Result 1).
- $2^{1+t_A}$: $\Theta_{\mathbb Z_4}=\Theta_{\{0,2\}}+\Theta_{\{1,3\}}$, a semidirect sum along $A$. $v_0,v_2$ are a basis of $\mathbb C^2$, so $\Theta_{\{0,2\}}\cong\langle2\rangle$ (the unit tensor), of value $2$; the same for $v_1,v_3=|0\rangle\pm i|1\rangle$. For $t_A>0$, [[S43100]] gives $\phi^{1/t_A}\ge2\cdot2^{1/t_A}$, that is $\phi\ge2^{1+t_A}$. For $t_A=0$ restriction to $\Theta_{\{0,2\}}$ gives $\phi\ge2$.
- $4^{t_A}$: applying $\langle0|$ at $A$ gives $\sum_k|kk\rangle=E_{BC}(4)\cong E_{BC}^{\otimes2}$.
- $2^{t_B},2^{t_C}$: in $\Pi=\sum_{g\in\{0,1\},h\in\mathbb Z_4}|g\rangle|h\rangle|g+h\rangle$, applying $\langle0|$ at $B$ leaves $\sum_g|g\rangle_A|g\rangle_C=E_{AC}(2)$; applying $\langle1|$ at $C$ leaves $\sum_g|g\rangle_A|1-g\rangle_B\cong E_{AB}(2)$.
- $4$: $\Theta_{\mathbb Z_4}=(X\otimes1\otimes1)\langle4\rangle$ with $X|k\rangle=v_k$.
- $2^{2t_A+t_C}$: $E_{AB}(2)\otimes E_{BC}(4)=\sum_{a\in\{0,1\},c\in\mathbb Z_4}|a\rangle_A\otimes|a,c\rangle_B\otimes|c\rangle_C$. The $B$-map $|a,c\rangle\mapsto|c-a\rangle$ turns it into $\sum_{a,c}|a\rangle|c-a\rangle|c\rangle=\Pi$. Its value is $2^{t_C}4^{t_A}$.
- $2^{2t_A+t_B}$: likewise from $E_{AC}(2)\otimes E_{BC}(4)=\sum_{a,h}|a\rangle_A|h\rangle_B|a,h\rangle_C$ with the $C$-map $|a,h\rangle\mapsto|a+h\rangle$. $\square$

#### P3. Result 3

Cut facts, for nonempty $S,S'\subseteq\mathbb Z_4^b$ and $a\in\mathbb Z_4^b$:
- (a) if $S'\subseteq S$, $\Theta_{S'}$ is a restriction of $\Theta_S$ (project $B$ and $C$ onto $\mathbb C^{S'}$);
- (b) $\Theta_{S+a}=(\Delta^a\otimes\tau_a\otimes\tau_a)\Theta_S$ with $\tau_a|k\rangle=|k+a\rangle$, since $v_{k+a}=\Delta^av_k$ by (N); all three maps are invertible, so $\phi(\Theta_{S+a})=\phi(\Theta_S)$;
- (c) if $S_1\cap S_2=\emptyset$, $\Theta_{S_1\cup S_2}=\Theta_{S_1}+\Theta_{S_2}$ with $\mathbb C^{S_1\cup S_2}=\mathbb C^{S_1}\oplus\mathbb C^{S_2}$ at $B$ and $C$ and $V_A$ shared: a semidirect sum along $A$;
- (d) $\Theta_S\otimes\Theta_{S'}=\Theta_{S\times S'}$ with $S\times S'\subseteq\mathbb Z_4^{2b}$, after reordering factors; so $\phi(\Theta_S)^m=\phi(\Theta_{S^m})$.
- (Li$_q$) If $U_1,\dots,U_q$ share $V_A$ and their $B$- and $C$-spaces are in direct sum, then for $t_A>0$, $\phi(\sum_jU_j)^{1/t_A}\ge\sum_j\phi(U_j)^{1/t_A}$: induction on $q$, applying [[S43100]] to $U=\sum_{j<q}U_j$ and $V=U_q$.

**Packing.** Fix $m\ge1$. For $a,a'\in(\mathbb Z_4^b)^m=\mathbb Z_4^{bm}$, the translates $S^m+a$ and $S^m+a'$ are disjoint iff $a-a'\notin S^m-S^m=(S-S)^m$. In $\Gamma_S^{\boxtimes m}$, $a\ne a'$ are adjacent iff in every block $j$ either $a_j=a'_j$ or $a_j-a'_j\in(S-S)\setminus\{0\}$, that is (as $0\in S-S$) iff $a-a'\in(S-S)^m$. So an independent set $I$ of $\Gamma_S^{\boxtimes m}$ is exactly a set of pairwise disjoint translates $S^m+a$, $a\in I$.

**Proof of the bound.** If $t_A=0$ the claim reads $\phi(\Theta_S)\le\phi(L_T)^b$, which is (a) with Result 1(ii). Let $t_A>0$, $m\ge1$, and $I$ a maximum independent set of $\Gamma_S^{\boxtimes m}$, $N_m=|I|$. Put $U=\bigcup_{a\in I}(S^m+a)$, a disjoint union. By (c) and (Li$_q$), then (b) and (d),
$$\phi(\Theta_U)^{1/t_A}\ \ge\ \sum_{a\in I}\phi(\Theta_{S^m+a})^{1/t_A}=N_m\,\phi(\Theta_S)^{m/t_A}.$$
By (a) and Result 1(ii), $\phi(\Theta_U)\le\phi(\Theta_{\mathbb Z_4^{bm}})=\phi(L_T)^{bm}$. So $N_m^{t_A}\phi(\Theta_S)^m\le\phi(L_T)^{bm}$; take $m$-th roots and the supremum over $m$. The second form is the definition of $\delta(S)$. $\square$

**The defect.**
- $\delta\ge0$: an independent set of $\Gamma_S^{\boxtimes m}$ gives $N_m$ disjoint sets of size $|S|^m$ in $\mathbb Z_4^{bm}$, so $N_m\le(4^b/|S|)^m$ and $\Theta(\Gamma_S)\le4^b/|S|$.
- $\delta\le\log_2(4^b/|S|)$: $\Theta(\Gamma_S)\ge\alpha(\Gamma_S)\ge1$.
- $\delta\le\log_2(|S-S|/|S|)$: $\Gamma_S$ is the Cayley graph of $\mathbb Z_4^b$ with the symmetric connection set $(S-S)\setminus\{0\}$, regular of degree $|S-S|-1$; the greedy independent set has size at least $4^b/|S-S|$.
- Tiles: if $\mathbb Z_4^b$ is the disjoint union of $4^b/|S|$ translates of $S$, these form an independent set, so $\Theta(\Gamma_S)\ge4^b/|S|$ and $\delta=0$. A subgroup tiles by its cosets. $\square$

#### P4. Result 4

By (N), $\Lambda_G(T^{\otimes b})=(L_A\otimes L_B\otimes L_C)\Theta_S$ with invertible maps, so a degeneration $W$ of it is a degeneration of $\Theta_S$, and $\phi(W)\le\phi(\Theta_S)$ by F4'. With Result 3 and $|G|=|S|$,
$$\log_2\phi(W)\le b\log_2\phi(L_T)+t_A\big(\log_2|S|+\delta(S)-2b\big).$$
Insert this in $J$: the terms $\pm\frac{t_A}b\log_2|S|$ cancel and $J\le\log_2\phi(L_T)-2t_A-(1-t_A)+\frac{t_A}b\delta(S)=\log_2\phi(L_T)-1-t_A+\frac{t_A}b\delta(S)$, and $1+t_A=\log_2\phi(L_{|0\rangle})$ by Result 1(iii). For $S=\mathbb Z_4^b$ and $W=\Theta_{\mathbb Z_4^b}$ (a degeneration of itself with $e=0$): $J=\frac1b(b\log_2\phi(L_T)-b(1-t_A)-2bt_A)$, the first term exactly. $\square$

#### P5. Result 5

Let $(P,Q,G)$ be a witness, $b=2P$, $S=\kappa(G)$, $|S|=|G|\le2^{Q+37P/32}$. As in the proof of [[S43148]], $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$. As in P4, $\phi(M_{P,Q})\le\phi(\Theta_S)$, and by Result 3
$$P(t_B+t_C)+Qt_A\ \le\ 2P\log_2\phi(L_T)+t_A\big(\log_2|S|+\delta(S)-4P\big)\ \le\ 2P\log_2\phi(L_T)+t_A\big(Q-\tfrac{91}{32}P+\delta(S)\big),$$
using $t_A\ge0$. Cancel $Qt_A$ and divide by $P$. For a tile, or $S=\mathbb Z_4^{2P}$, $\delta(S)=0$. For the contrapositive: if $\mu>0$ at $\phi$, the inequality forces $t_A\delta(S)\ge P\mu$, so $t_A>0$ and $\delta(S)\ge P\mu/t_A$; with $\delta(S)\le\log_2(|S-S|/|S|)$ this is $|S-S|\ge|S|2^{P\mu/t_A}$. $\square$

#### P6. Result 6

By Result 2, $2\log_2\phi(L_T)\ge2+2t_A$. So FULL holds at $\phi$ as soon as $t_B+t_C+\frac{91}{32}t_A\le2+2t_A$, that is $t_B+t_C+\frac{27}{32}t_A\le2$. Since $t_A\ge0$, this follows from $\Sigma\le2$. Quantum functionals have $d(a,b)=\theta_a+\theta_b$, so $\Sigma=2$ (as recorded in [[S43104]]); the planar points of [[S41562]] have $\Sigma=2$ by the same Description. $\square$

*Remark.* The same computation shows that FULL with $\frac{91}{32}$ replaced by any $\kappa\le3$ holds at every point with $\Sigma\le2$.

#### P7. Result 7

The pairing $(k,x)\mapsto i^{k\cdot x}$ on $\mathbb Z_4^b\times\mathbb Z_4^b$ is nondegenerate, and every character of $\mathbb Z_4^b$ has the form $k\mapsto i^{k\cdot x}$. Characters of $H$ extend to $\mathbb Z_4^b$, so $[x]\mapsto(k\mapsto i^{k\cdot x})|_H$ is an isomorphism $\Gamma=\mathbb Z_4^b/K\to\hat H$ (its kernel is $K$ by definition). Hence $\Gamma\cong\hat H\cong H$. Now
$$\Theta_H=\sum_{x\in\{0,1\}^b}|x\rangle\otimes\sum_{k\in H}i^{k\cdot x}|k\rangle|k\rangle=\frac1{|H|}\sum_{x}|x\rangle\otimes(F_B\otimes F_C)\sum_{h\in\Gamma}|h\rangle|[x]+h\rangle$$
by Lemma F with $g=[x]$. Let $\iota:\mathbb C^D\to V_A$, $|g\rangle\mapsto\sum_{x\in\{0,1\}^b:[x]=g}|x\rangle$. Then $\Theta_H=\frac1{|H|}(\iota\otimes F_B\otimes F_C)T_{\Gamma,D}$. The vectors $\iota|g\rangle$ are nonzero with disjoint supports, so $\iota$ has a left inverse $\iota^+$ and $T_{\Gamma,D}=|H|(\iota^+\otimes F_B^{-1}\otimes F_C^{-1})\Theta_H$. So each is a restriction of the other.

*Injectivity.* The $A$-flattening of $\Theta_H$ has rank at most $|D|$ (it factors through $\mathbb C^D$). A degeneration does not raise flattening ranks (each $W+\sum\epsilon^jW_j$ is a restriction, and rank is lower semicontinuous). The $A$-flattening of $M_{P,Q}$ has rank $4^P=2^b$. So a degeneration to $M_{P,Q}$ forces $|D|=2^b$, that is, the subset sums $[x]=\sum_jx_j[e_j]$ are pairwise distinct.

*Converse.* Given $\Gamma$ of exponent dividing $4$ and generators $\gamma_1,\dots,\gamma_b$, the map $\pi:\mathbb Z_4^b\to\Gamma$, $e_j\mapsto\gamma_j$, is a well-defined surjective homomorphism. Put $K=\ker\pi$ and $H=K^\perp$. By nondegeneracy $H^\perp=K^{\perp\perp}=K$, so the construction above returns $\mathbb Z_4^b/K\cong\Gamma$ with $[e_j]=\gamma_j$. $\square$

*Remark (Cohn–Umans restrictions are useless here).* Suppose $M=\langle n,n,l\rangle$ is cut out of $T_{\Gamma,D}$ by the Cohn–Umans embedding: sets $X,Y,Z\subseteq\Gamma$ with $|X|=|Y|=n$, $|Z|=l$, $A$-label $y-x\in D$, $B$-label $z-y$, $C$-label $z-x$, and the support of $T_{\Gamma,D}$ on these labels equal to the matrix multiplication support. "Equal to the matrix multiplication support" means the triple product property: $(x''-x)+(y-y')+(z'-z'')=0$ with all entries from $X,Y,Z$ forces $x=x''$, $y=y'$, $z'=z''$ (Cohn and Umans, arXiv:math/0307321, from memory). Then $(x,y,z)\mapsto-x+y+z$ is injective on $X\times Y\times Z$: equal values give $(x'-x)+(y-y')+(z-z')=0$. So $|X||Y||Z|\le|\Gamma|$, and $|\Gamma|\ge n^2l=2^{2P+Q}$ and $32\log_2|\Gamma|\ge32Q+64P$: such restrictions never meet CONF. A witness needs a genuine degeneration. This is a remark, not a carded claim: the reduction from "cut out" to the triple product property was not written out in full.

#### P8. Remark: the explicit points give only the flattening bound (literature, from memory)

Christandl, Vrana and Zuiddam (arXiv:1709.07851, the quantum functionals $F^\theta$; cited from memory, theorem numbers not checked) show that each $F^\theta$, $\theta$ a probability vector on $\{A,B,C\}$, is a spectral point with $F^\theta(E_{ab})=2^{\theta_a+\theta_b}$ and $F^\theta(U)\le\prod_a(\dim V_a)^{\theta_a}$ (it is a maximum of $2^{\sum_a\theta_aH(\rho_a)}$ over the orbit closure). Then:
- $F^\theta(M_{P,Q})=2^{P(1+\theta_A)+Q(1-\theta_A)}$ and $F^\theta(\Theta_S)\le2^{2P\theta_A}|S|^{1-\theta_A}$;
- so $F^\theta(M_{P,Q})\le F^\theta(\Theta_S)$ holds whenever $|S|\ge2^{P+Q}$, the $B$-flattening bound. No quantum functional excludes any $S$ beyond flattening.
- With Result 6, the only spectral points that can say anything new about CONF, or refute FULL, have $\Sigma>2$; none is explicitly known, and their existence is the unchecked import [[S43101]].
- CUT (S46748) holds at every quantum functional for every $S$: there $t_A=\theta_B+\theta_C=1-\theta_A$, Result 2 gives $F^\theta(L_T)\ge2^{1+t_A}=2^{2-\theta_A}$, and the dimension bound gives $F^\theta(\Theta_S)\le2^{b\theta_A}|S|^{1-\theta_A}=2^{b(2-\theta_A)}(|S|/4^b)^{1-\theta_A}\le F^\theta(L_T)^b(|S|/4^b)^{t_A}$. (Also $F^\theta(L_T)\le2^{\theta_A}4^{\theta_B+\theta_C}=2^{2-\theta_A}$, so $F^\theta(L_T)=2^{2-\theta_A}$ exactly.)

### Proposed cards

As carded (referee 04 fix): Results 1 and 2 are S46740; Results 3 and 4 are S46741; Results 5 and 6 are S46742; FULL is S46743; CUT is S46744 (so "S46748" in P8 means S46744); Result 7 is not carded. The suggested ids below are the agent's original ones. Suggested ids from S46740. `uses` lists existing cards only; links among the new cards are in `related`. Notation in every statement: $\Theta_S$, $v_k$, $\kappa$ as in [[S44023]]; $L_\psi$, $T_{\Gamma,D}$, $\Pi$, $\Gamma_S$, $\Theta(\cdot)$, $\delta(S)$ as in the Setting above (each card must restate the ones it uses).

**S46740 (lemma) - the Pauli configuration of a product state is a cut of a power of one 2 x 4 x 4 tensor; L_T is the Z_4 structure tensor cut to {0,1}.**
Statement: For $\psi\in\mathbb C^2$ let $L_\psi=\sum_{\sigma\in\{I,X,Y,Z\}}(\sigma\psi)_A\otimes|\sigma\rangle_B\otimes|\sigma\rangle_C$. Let $G$ be a set of pairwise non-proportional $b$-qubit Paulis $P_g=\lambda_g\sigma_{g,1}\otimes\dots\otimes\sigma_{g,b}$. (i) $\Lambda_G(\psi^{\otimes b})=(1\otimes\Pi_B\otimes\Pi_C)L_\psi^{\otimes b}$, with $\Pi_C|\vec\sigma\rangle=|g\rangle$ if $\vec\sigma=\vec\sigma(g)$ and $0$ otherwise, and $\Pi_B=\Pi_C$ followed by $|g\rangle\mapsto\lambda_g|g\rangle$. (ii) $L_T$ is isomorphic, under invertible local maps, to $\Pi=\sum_{g\in\{0,1\},h\in\mathbb Z_4}|g\rangle_A|h\rangle_B|g+h\rangle_C$, and $\Theta_{\mathbb Z_4^b}=\Theta_{\mathbb Z_4}^{\otimes b}$. (iii) $L_{|0\rangle}$ is isomorphic to the direct sum of two copies of $E_{BC}$, so $\phi(L_{|0\rangle})=2^{1+d_\phi(B,C)}$ for every spectral point $\phi$.
Uses: S41561, S44023. Related: S43146, S43147, S46747. Proof: P0, P1.

**S46741 (proposition) - value window of L_T at a spectral point.**
Statement: For every spectral point $\phi$ on $\{A,B,C\}$, with $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$:
$\max(2^{1+t_A},4^{t_A},2^{t_B},2^{t_C})\le\phi(L_T)\le\min(4,2^{2t_A+t_B},2^{2t_A+t_C})$.
Uses: S41561, S43100, S44023. Related: S46740, S43102. Proof: P2.

**S46742 (theorem) - packing bound: a cut of the T configuration is worth at most the full configuration times the packing capacity of the cut to the power -d(B,C).**
Statement: Let $b\ge1$, $\emptyset\ne S\subseteq\mathbb Z_4^b$, and let $\Gamma_S$ be the graph on $\mathbb Z_4^b$ joining $a\ne a'$ iff $a-a'\in S-S$, with Shannon capacity $\Theta(\Gamma_S)=\sup_m\alpha(\Gamma_S^{\boxtimes m})^{1/m}$. For every spectral point $\phi$, $\phi(\Theta_S)\le\phi(L_T)^b\,\Theta(\Gamma_S)^{-d_\phi(B,C)}$. Moreover $|S-S|^{-1}4^b\le\Theta(\Gamma_S)\le|S|^{-1}4^b$, with equality on the right when $S$ tiles $\mathbb Z_4^b$ by translates (for instance a subgroup or a coset).
Uses: S41561, S43100, S44023. Related: S46740, S46743, S46748. Proof: P3.

**S46743 (theorem) - for the T state, a Pauli set never beats the full Pauli set in the configuration bound, up to its packing defect.**
Statement: Let $G$ be a set of pairwise non-proportional $b$-qubit Paulis, $S=\kappa(G)$, $\delta(S)=\log_2\frac{4^b}{|S|\Theta(\Gamma_S)}$, and $W$ a degeneration of $\Lambda_G(|T\rangle^{\otimes b})$. For every spectral point, $\frac1b\big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\big)\le\log_2\phi(L_T)-1-t_A+\frac{t_A}b\delta(S)$, and the value $\log_2\phi(L_T)-1-t_A$ is attained by $G$ = all $4^b$ Paulis and $W=\Lambda_G(|T\rangle^{\otimes b})$. Here $\delta(S)=0$ if $S$ tiles $\mathbb Z_4^b$, and $\delta(S)\le\log_2(|S-S|/|S|)$ always.
Uses: S43147, S43100, S44023, S41561. Related: S46742, S43102, S43104. Proof: P4.

**S46744 (theorem) - CONF witnesses force the full-configuration inequality up to the packing defect.**
Statement: If $(P,Q,G)$ is a witness of [[S43146]] and $S=\kappa(G)$, then for every spectral point $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)+\frac{t_A}P\delta(S)$. In particular, if $S$ tiles $\mathbb Z_4^{2P}$ then every spectral point satisfies FULL ([[S46745]]); and if some spectral point has $\mu=t_B+t_C+\frac{91}{32}t_A-2\log_2\phi(L_T)>0$, every witness has $|S-S|\ge|S|\,2^{P\mu/t_A}$.
Uses: S41561, S43100, S43147, S44023. Related: S43146, S43148, S46742, S46745. Proof: P5.

**S46745 (question) - Q FULL: is 2 x 2 by 2 x 2^(91/32) matrix multiplication below L_T^(x2) at every spectral point?**
Statement: Does every spectral point $\phi$ on $\{A,B,C\}$ satisfy $d_\phi(A,B)+d_\phi(A,C)+\frac{91}{32}d_\phi(B,C)\le2\log_2\phi(L_T)$, with $L_T$ as in [[S46740]]? (A negative answer excludes every CONF witness whose letter set tiles; S46746 shows that a violating point must have distance sum above 2.)
Uses: S41561. Related: S43146, S46744, S46746. Proof: none (question).

**S46746 (lemma) - FULL holds at every spectral point with t_B + t_C + (27/32) t_A <= 2, in particular whenever the three distances sum to at most 2.**
Statement: For every spectral point with $t_B+t_C+\frac{27}{32}t_A\le2$ (in particular with $t_A+t_B+t_C\le2$), $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)$.
Uses: S41561, S43100, S44023. Related: S46741, S46745, S43104. Proof: P6.

**S46747 (lemma) - subgroup cuts of the T configuration are A-restricted group tensors of abelian groups of exponent dividing 4.**
Statement: For $H\le\mathbb Z_4^b$ let $K=\{x:\ k\cdot x\equiv0\bmod4\ \forall k\in H\}$, $\Gamma=\mathbb Z_4^b/K$ and $D=\{[x]:x\in\{0,1\}^b\}$. Then $\Gamma\cong H$, and $\Theta_H$ and $T_{\Gamma,D}=\sum_{g\in D,h\in\Gamma}|g\rangle|h\rangle|g+h\rangle$ are restrictions of each other. If $M_{P,Q}$ ($b=2P$) is a degeneration of $\Theta_H$, then $|D|=2^b$. Every abelian group of exponent dividing 4 with $b$ generators $\gamma_j$ arises, with $[e_j]=\gamma_j$.
Uses: S44023, S41561. Related: S46740, S46744, S43146. Proof: P0, P7.

**S46748 (conjecture) - CUT: every cut of the T configuration is worth at most (|S|/4^b)^(d(B,C)) times the full one.**
Statement: For every $b$, every nonempty $S\subseteq\mathbb Z_4^b$ and every spectral point, $\phi(\Theta_S)\le\phi(L_T)^b(|S|/4^b)^{d_\phi(B,C)}$.
Evidence: true for tiles at every spectral point (S46742), and true for every $S$ at every quantum functional (P8, given the literature facts cited there). Under CUT, S46743 and S46744 hold with $\delta=0$, so CONF implies FULL. The first open case is $S=\{0,1,2\}\subseteq\mathbb Z_4$, the cut of [[S43102]], where every two translates meet.
Uses: S41561, S44023. Related: S46742, S46743, S46744. Proof: none.

### Methods tried

- Li-packing comparison of a cut $\Theta_S$ with the full configuration $L_T^{\otimes b}$ (README method 1): **reduced** — every witness with a tiling letter set forces the single-tensor inequality FULL for $L_T$, and every other witness needs packing defect $\delta(S)\ge P\mu/t_A$ at any point violating FULL (Results 3 to 5).
- Explicit spectral points (quantum functionals) on $L_T$, $\Theta_S$ and $M_{P,Q}$: **barrier** — they give only the $B$-flattening bound $|S|\ge2^{P+Q}$, and FULL holds at every point with distance sum at most 2, so any spectral refutation needs a point with $\Sigma>2$ (Result 6, P8).
- Configuration-aware substitution with a fixed $A$-map (slice ranks on subspaces spanned by grid points, Flanders' bound on spaces of bounded-rank matrices): **stalled** — it gives $|S|\ge|K|+l(n-d_K/n)$ for $K\subseteq S$ spanning $d_K$ dimensions, but every grid point is a rank-one matrix in $\mathbb C^n\otimes\mathbb C^n$ and no subspace holds enough points, so nothing beyond flattening; with a moving $A$-curve even this is lost.
- $A$-slice determinant (Chow form) of the degeneration: **stalled** — $\det_n(\beta)^l$ is not a product of linear forms, which excludes only $|S|=nl$ (already excluded by [[S44020]]); for $|S|>nl$ Cauchy–Binet gives a sum over $\binom{|S|}{nl}$ products and no bound.
- Subgroup cuts as $A$-restricted abelian group tensors, with Cohn–Umans triple-product restrictions: **partial** — Result 7 identifies the subgroup case exactly, and triple-product restrictions need $|\Gamma|\ge n^2l$, so only genuine degenerations can give a witness.
- Construction from degenerations of $L_T$ (slice scaling to nilpotent pencils $(I,N)$, sums of $W$ tensors sharing $A$) towards Coppersmith–Winograd-type or matrix multiplication targets: **stalled** — $L_T$ degenerates to every pencil $(I,N)$ with $N$ nilpotent, but no route to $M_{P,Q}$ with few letters was found; side fact checked: the slice determinant of $L_T$ is the harmonic quartic $s^4-t^4$ (invariant $J=0$), so $L_{|0\rangle}$ (quartic $s^2t^2$, $J\ne0$) is not a degeneration of $L_T$.

### Next

1. **CUT at the first non-tiling set.** Decide CUT (S46748) for $S=\{0,1,2\}\subseteq\mathbb Z_4$, the cut of [[S43102]]: is $\phi(\Theta_{\{0,1,2\}})\le\phi(L_T)(3/4)^{t_A}$? Any two translates of $\{0,1,2\}^m$ meet, so Li's inequality does not apply. A fractional version of Li's untwisting lemma (overlapping pieces) would settle CUT for all $S$, and then CONF implies FULL outright.
2. **FULL itself (S46745).** FULL says $\langle2,2,2^{91/32}\rangle$ is asymptotically below $L_T^{\otimes2}$ at every spectral point (by Strassen's duality, from memory, this is an asymptotic restriction). The checks so far: it holds at $\Sigma\le2$ (Result 6), and the claimed VW26 exponent gives $\omega(1,1,\frac{91}{32})\approx3.93<4=\log_2\tilde R(L_T^{\otimes2})$, so asymptotic rank does not refute it. To refute FULL one needs an upper bound on $\phi(L_T)$ at a point with $\Sigma>2$ that is better than $2^{2t_A+\min(t_B,t_C)}$, for instance from an explicit restriction $L_T^{\otimes m}\le U$ with $U$ of known value.
3. **High-doubling letter sets.** Outside tiles, a witness needs $|S-S|\ge|S|2^{P\mu/t_A}$ at any point violating FULL. Check whether sets with large doubling can carry border decompositions of $\langle n,n,l\rangle$, starting with the configuration-aware substitution of the third method line for moving $A$-curves.
4. **Subgroup case (S46747).** For exponent-4 groups $\Gamma$ with a dissociated cube $D$ of size $n^2$, look for combinatorial degenerations (Strassen's sense: integer weights vanishing on a matrix-multiplication sub-support, positive elsewhere) of $T_{\Gamma,D}$; Cohn–Umans restrictions are excluded by the remark in P7.
