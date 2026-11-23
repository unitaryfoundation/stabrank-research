# Line 03: choice of the optimal decomposition (round 59)

Status: DONE. BK$^*$ not proved, in no regime. Choice of the optimal decomposition was analysed completely at the level of moves: **symmetries, admissible $\Phi$-fixing maps and exchange inside a span add no freedom** (S38680); the freedom is real (**no optimal span is CZ-invariant in a stall in the window, so the optimal span is never unique**, S38684), but the only other move, sub-web exchange, acts additively through the sub-sums (S38681). PROVED: an operator/intersection lemma (S38682) and the **rigidity profile of a collapse-free span**: every kill-type consequence of a stall holds for every basis of a span whose admissible kernels are $\le\kappa_0$, with $\Delta$ replaced by $\kappa_0$ (S38683). The one stall consequence that does not transfer is the size bound on slice decompositions. OPEN: the multi-block kernel form BK$^*_{\dim,\ell}$ (S38685), weaker than BK$^*$ (S38687), with proved reduction to TG$''$ and hence S0023 (S38686). Ids S38680–S38687; S38688–S38719 unused.

## 0 Inputs read

- `attacks/round59-bk-star/00-brief.md`; `attacks/round58-tower-growth/cards-08/S38501-…`, `S38502-…` (full).
- `attacks/round58-tower-growth/08-referee-03.md` (full: RB, exact product kill probability, BK/BK$^*$, §1.6).
- `attacks/round58-tower-growth/01-near-full-rigidity.md` (full: Lemma C, Theorem F, Theorem S, Prop B, Theorem R, IR$_m$).
- `attacks/round58-tower-growth/05-referee-01.md` §1.1–§3 and Hand-back (S38413, S38414); `02-tower-across-heights.md` §1.1–§2 (TG$''$ = S38297, S38298, summed descent); round-58 `README.md`.
- Ledger: `INDEX.md` rows S0001–S0318 and S0369–S0661; cards [[S0057]], [[S0380]], [[S0141]], [[S0142]], [[S0202]], [[S0316]], [[S0120]], [[S0122]], [[S0136]], [[S4221]]; `ledger/TEMPLATE.md`.
- Not read: the card files of S38190, S38191, S38297, S38298 (statements taken from S38502 and from `02-tower-across-heights.md` §1.6), round-57 line files, [[S0133]] and [[S0349]] beyond their INDEX titles. Nothing 2-adic is used: of the exchange cards only the term-counting statements S0141/S0142 and the genericity remark of S0380 enter.

## 1 Claims

### 1.0 Setting and notation

- $\Phi=W_m\otimes\Psi$ on $C\cup R$, $|C|=m\ge3$, $W_m=\sum_i|e_i\rangle$ (unnormalized), $\Psi\ne0$, $g=\chi(\Psi)$, $K=\chi(\Phi)$, $\Delta=K-g$. Tower: $\Psi=W_m^{\otimes j}$, $r_j=\chi(W_m^{\otimes j})$, nondecreasing in $j$ (contract a block with $\langle e_1|$).
- $\mathcal O(X)$: the **optimal spans** of $X$ (spans of optimal decompositions); $\Sigma(V)$: the stabilizer states in $V$.
- $\mathcal M$: admissible maps $F$ (stabilizer states $\mapsto$ stabilizer states or $0$) with $\chi(F\Phi)\ge g$. Examples: $\langle\sigma|_C$ with $\sigma$ stabilizer and $\langle\sigma|W_m\rangle\ne0$; line 01's $F_{i,x,Q,\alpha}$.
- $\kappa_V(F)=\dim(V\cap\ker F)$. A span is **collapse-free at level $\kappa_0$** if $\kappa_V(F)\le\kappa_0$ for all $F\in\mathcal M$.
- $r_s$: entanglement of $s$ across $C|R$ (Schmidt rank $2^{r_s}$); $p_s$: probability that a uniform stabilizer bra on $C$ kills $s$ ([[S38331]]).
- Two facts used throughout. **(E)** If $V\in\mathcal O(\Phi)$, every basis of $V$ drawn from $\Sigma(V)$ is an optimal decomposition of $\Phi$: a zero coefficient would put $\Phi$ in the span of $K-1$ stabilizer states. Sub-webs of optimal decompositions are optimal for their sums, and may be exchanged for any optimal decomposition of their sum ([[S0141]]). **(K)** For $V\ni\Phi$ spanned by stabilizer states and any admissible $F$: $F(V)$ is spanned by the stabilizer states $Ft$ and contains $F\Phi$, so $\chi(F\Phi)\le\dim F(V)$, i.e. $\kappa_V(F)\le\dim V-\chi(F\Phi)$.

### 1.1 Span form; symmetry and exchange add no freedom — PROVED (S38680)

**Theorem 1.1.** Let $V\in\mathcal O(\Phi)$ be spanned by an optimal $T$, and $F$ admissible.
1. (Span form.) The nonzero $Ft$ lie on at least $\dim F(V)$ rays, and $\dim F(V)\ge\chi(F\Phi)$. Hence BK$^*$ $\Rightarrow$ BK$^*_{\dim}$ ($\exists V\in\mathcal O(\Phi),F\in\mathcal M$: $\kappa_V(F)\ge\delta'K$) $\Rightarrow$ TG$'$, and $\kappa_V(F)\le K-\chi(F\Phi)\le\Delta$ for $F\in\mathcal M$.
2. (Near-optimal spans.) If $V'\ni\Phi$ is spanned by stabilizer states, $\dim V'\le(1+\eta)K$, and $\kappa_{V'}(F)\ge\delta'\dim V'$ for some $F\in\mathcal M$, then $K\ge g/((1-\delta')(1+\eta))$. This is growth iff $\eta<\delta=\frac{\delta'}{1-\delta'}$; remark 1's $\eta<\delta'$ is sufficient. Enlarging a span never helps: $V\subseteq V'$ gives $\dim F(V')\ge\dim F(V)$.
3. (Exchange.) Every basis $T'\subseteq\Sigma(V)$ is an optimal decomposition with span $V$ (fact (E)), so $\kappa$ does not see it. Exchange matters only for the ray count of BK$^*$: if $|\Sigma(F(V))|\le(1-\delta')K$, every basis of $V$ satisfies BK$^*$.
4. (Admissible $\Phi$-fixing maps.) Let $A$ be admissible with $A\Phi=\lambda\Phi\ne0$. Then $A$ is injective on $V$, $AV\in\mathcal O(\Phi)$, and $\kappa_{AV}(F)=\kappa_V(FA)$ with $FA\in\mathcal M$ whenever $F\in\mathcal M$. So $\max_{F\in\mathcal M}\kappa_{AV}(F)\le\max_{F\in\mathcal M}\kappa_V(F)$, with equality when $A$ is an invertible Clifford symmetry.
   Examples of such $A$: qubit permutations inside a block, block permutations, diagonal Cliffords constant on the unit vectors of each block (CZ networks, $S^{\otimes m}$), and the block-parity projectors.
5. (Two optimal spans.) If $V_1\ne V_2$ are in $\mathcal O(\Phi)$, then $\Phi\notin\mathrm{span}\,\Sigma(V_1\cap V_2)$.

*Proof.* (1) A ray basis of $F(V)$ can be taken among the nonzero $Ft$, so the number of rays is at least $\dim F(V)$. With (K), $\dim F(V)\ge\chi(F\Phi)\ge g$. If $\kappa_V(F)\ge\delta'K$ then $g\le(1-\delta')K$, which is $K\ge(1+\delta)g$. (2) By (K), $g\le\dim V'-\kappa_{V'}(F)\le(1-\delta')(1+\eta)K$. (4) $A(V)$ is spanned by the stabilizer states $At$ (or $0$) and contains $\lambda\Phi$, so $K=\chi(\Phi)\le\dim AV\le K$. Hence $A|_V$ is an isomorphism onto an optimal span. Then $v\in V$, $FAv=0$ iff $Av\in AV\cap\ker F$. $FA$ is admissible, and $FA\Phi=\lambda F\Phi$ has the same rank. (5) $U=\mathrm{span}\,\Sigma(V_1\cap V_2)\ni\Phi$ would give $K\le\dim U\le\dim(V_1\cap V_2)\le K$, hence $V_1=V_1\cap V_2=V_2$. $\square$

**Reading.** All the freedom the brief lists under symmetries (remark 3), and every non-unitary $\Phi$-fixing admissible map, is absorbed into the choice of $F$: an image span is never better than the original. Exchange inside a span is invisible to BK$^*_{\dim}$. What remains is the set $\mathcal O(\Phi)$ modulo these moves, explored by sub-web exchange (§1.2).

*$T\otimes T$ check.* $\Phi=T\otimes T$, $C$ = qubit 1, $\Psi=T$, $K=g=2$. (1) gives $\kappa_V(F)=0$ for every $F$ with $\chi(F\Phi)\ge2$: no collapse, as BK$^*$ must fail there.

### 1.2 Sub-web calculus: collapse and rank drop are superadditive — PROVED (S38681)

For a vector $X$ and a linear map $F$ put
$$\mathrm{cd}_F(X)=\max_{V\in\mathcal O(X)}\kappa_V(F),\qquad \mathrm{rd}_F(X)=\chi(X)-\chi(FX).$$
Here $\mathrm{cd}_F$ is the best collapse over optimal spans and $\mathrm{rd}_F$ the rank drop. By (K), $\mathrm{cd}_F(X)\le\mathrm{rd}_F(X)$ for admissible $F$.

**Theorem 1.2.** Let $T$ be an optimal decomposition of $\Phi$, $T=W_1\sqcup\dots\sqcup W_r$ a partition into sub-webs with sums $w_i$, and $F$ admissible.
1. For any $V_i'\in\mathcal O(w_i)$, $V'=V_1'\oplus\dots\oplus V_r'\in\mathcal O(\Phi)$, and $\kappa_{V'}(F)\ge\sum_i\kappa_{V_i'}(F)$.
2. $\mathrm{cd}_F(\Phi)\ge\sum_i\mathrm{cd}_F(w_i)$ and $\mathrm{rd}_F(\Phi)\ge\sum_i\mathrm{rd}_F(w_i)\ge\sum_i\mathrm{cd}_F(w_i)$.
3. (Hierarchy.) For $F\in\mathcal M$:
$$|\mathrm{Kill}_T(F)|\ =\ \sum_{t\in T}\mathrm{rd}_F(t)\ \le\ \sum_i\mathrm{rd}_F(w_i)\ \le\ \mathrm{rd}_F(\Phi)\ \le\ \Delta,$$
where the middle sum may be over any partition. If BK$^*$ holds with $(T,F,\delta')$, then some partition of $T$ into sub-webs of size $\le2$ has $\sum_i\mathrm{rd}_F(w_i)\ge\frac{\delta'}2K$. Moreover $\max_{F\in\mathcal M}\mathrm{rd}_F(\Phi)\ge\delta'K$ iff $K\ge(1+\delta)g$ (TG$'$ at this step).
4. (Heredity.) If $\Phi$ is collapse-free at level $\kappa_0$ on every optimal span, then for every optimal $T$, every partition and every $F\in\mathcal M$: $\sum_i\mathrm{cd}_F(w_i)\le\kappa_0$.

*Proof.* (1) The family of all terms of the chosen optimal decompositions of the $w_i$ has $\sum_i\chi(w_i)=\sum_i|W_i|=K$ members ([[S0141]]: sub-webs are optimal) and sums to $\Phi$. So it is optimal, hence independent, and its span is the direct sum. For subspaces in direct sum, $\dim F(\bigoplus V_i')\le\sum\dim F(V_i')$, so $K-\dim F(V')\ge\sum_i(\dim V_i'-\dim F(V_i'))$.
(2) The first inequality is (1) with maximizing $V_i'$. For the second, $F\Phi=\sum_iFw_i$ gives $\chi(F\Phi)\le\sum_i\chi(Fw_i)$, and $\chi(\Phi)=\sum_i\chi(w_i)$. The last step is (K) on each $w_i$.
(3) Singletons: $\chi(c_tFt)=0$ iff $Ft=0$. Rank drop is monotone under coarsening: apply (2) to each $w_i$ with its optimal decomposition $W_i$. For the size-2 bound, group the terms by the ray of $Ft$ (killed terms apart). A class of $k\ge2$ terms on one ray, cut into $\lfloor k/2\rfloor$ pairs (plus one singleton if $k$ is odd), contributes at least $\lfloor k/2\rfloor\ge\frac{k-1}2$, since each such pair has $\chi(Fw)\le1$. A killed singleton contributes $1$. BK$^*$ says $\sum(\text{killed})+\sum_{\rm classes}(k-1)\ge\delta'K$. The last claim: $\mathrm{rd}_{\langle e_1|_C}(\Phi)=K-g$, and $\mathrm{rd}_F(\Phi)\le K-g$ for $F\in\mathcal M$.
(4) By (1), $\kappa_{V'}(F)\ge\sum\mathrm{cd}_F(w_i)$ for the best $V'$. $\square$

**Reading.** BK$^*$ is the fine end (sub-webs of size $\le2$ already capture it up to a factor $2$) and TG$'$ is the coarse end (the trivial partition) of one hierarchy of witnesses. Pairs count beyond merges: $\{t,t'\}$ counts when $c_tFt+c_{t'}Ft'$ is a single stabilizer state. By (1), the only way a choice of $T$ can raise the collapse is through sub-sums: **some optimal decomposition must have sub-webs whose sums admit optimal spans with large $F$-kernel**. A counterexample to BK$^*_{\dim}$ is hereditarily collapse-free in the sense of (4).

*$T\otimes T$ check.* $V=\mathrm{span}\{|00\rangle+i|11\rangle,\ |01\rangle+|10\rangle\}$; $\Delta=0$, so every sum in (3) vanishes. Directly, $\langle\sigma|_1$ maps the two terms to $\bar\sigma_0|0\rangle+i\bar\sigma_1|1\rangle$ and $\bar\sigma_1|0\rangle+\bar\sigma_0|1\rangle$. These are never $0$ and are parallel iff $\bar\sigma_0^2=i\bar\sigma_1^2$, i.e. $\sigma\propto|0\rangle\pm e^{i\pi/4}|1\rangle$: only magic bras merge. No stabilizer bra kills or merges, as required.

### 1.3 Operator lemma: intersections with symmetric images, Pauli pairs — PROVED (S38682)

**Lemma 1.3.** Let $V$ be a subspace, $F$ a linear map and $A$ a linear operator on the same space with $FA=\mu F$ for a scalar $\mu$. Put $Y_A(V)=\{v\in V:Av\in V\}$, a subspace. Then
$$(A-\mu)Y_A(V)\subseteq V\cap\ker F,\qquad\text{so}\qquad\kappa_V(F)\ \ge\ \dim Y_A(V)-\dim\big(Y_A(V)\cap\ker(A-\mu)\big).$$
*Proof.* For $y\in Y_A$, $(A-\mu)y=Ay-\mu y\in V$ and $F(A-\mu)y=\mu Fy-\mu Fy=0$. $\square$

Conversely, every kernel arises this way: if $F=\langle\sigma|_C$ and $|a\rangle$ satisfies $\langle\sigma|a\rangle=1$, then $A=I-|a\rangle\langle\sigma|_C$ has $FA=0$ and $Y_A\supseteq V\cap\ker F$. So the lemma is a reformulation of the kernel. Its use is that **structured $A$ give kernels from structure of $V$**. Instances for $\Phi=W_m\otimes\Psi$, all with $F\in\mathcal M$:

1. **Intersections with symmetric images.** $A$ an involutive Clifford symmetry of $\Phi$ and $F\in\mathcal M$ with $FA=F$. Then $Y_A=V\cap AV$ (both optimal spans) is $A$-invariant, and $\kappa_V(F)\ge\dim(V\cap AV)^{A,-}$, the $(-1)$-eigenspace. Cases:
   - $A=(ab)$, a transposition inside $C$, with $F=\langle\sigma|_C$ for $\sigma$ symmetric in $a,b$ (e.g. $|e_c\rangle$, $c\ne a,b$, or $|{+}\rangle^{\otimes m}$);
   - $A=D_G$, a CZ network on $C$, with $F=\langle e_i|_C$ ($\langle e_i|D_G=\langle e_i|$): $\kappa_V(\langle e_i|)\ge\dim$ of the part of $V\cap D_GV$ supported on $\{x:\ \sum_{ab\in G}x_ax_b=1\}$;
   - $A$ a swap of two blocks with a swap-symmetric two-block contraction (image $W_m^{\otimes(j-1)}$: this feeds the $\ell=2$ form of §2).
2. **Pauli pairs.** $A=P=P_C\otimes P_R$ a Hermitian Pauli, $\sigma$ a stabilizer state in the $\epsilon'$-eigenspace of $P_C$ with $\langle\sigma|W_m\rangle\ne0$, and $F=\Pi^{\eta}_{P_R}\circ\langle\sigma|_C$, so $FP=\epsilon'\eta F$. Then $F$ kills $\Pi^{-\epsilon'\eta}_PY_P(V)$. Here $Y_P(V)\supseteq\mathrm{span}\{s\in\Sigma(V):Ps\in V\}$, and the killed space is spanned by the stabilizer states $\Pi^{\mp}_Ps\in V$. By (E) these can be exchanged into an optimal decomposition as **kills** (BK in kill form for admissible $F$). $F\in\mathcal M$ in each of the following cases:
   - (a) $P_R=I$, or $P_R\in\mathcal G_\Psi$ with $\eta$ its eigenvalue on $\Psi$, provided $\Pi^{\epsilon'}_{P_C}W_m\ne0$;
   - (b) $P_R$ anticommutes with some element of $\mathcal G_\Psi$: then $\chi(\Pi^\eta_{P_R}\Psi)=g$ for both $\eta$, by [[S0316]].
   If both eigenspaces of $P_C$ meet $W_m$ (i.e. $P_C\notin\langle iI,Z_C^{\otimes m}\rangle$), or case (b) holds, both signs are available. Then the larger half gives $\kappa_V(F)\ge\frac12\dim Y_P(V)$.
3. **No $C$-local invariance in a stall.** With $Y_P=V$ in 2(a): an optimal span invariant under a $C$-local Pauli $P_C\notin\langle iI,Z^{\otimes m}_C\rangle$ has $\kappa\ge K/2$, so $K\ge2g$. This is also [[S4221]]'s additivity: $K=\chi(\Pi^+\Phi)+\chi(\Pi^-\Phi)\ge2g$.

The existence claims in 2 hold because an eigenspace of a Pauli is a stabilizer code, spanned by stabilizer states, and $W_m$ is not orthogonal to it when its projection is nonzero.

*$T\otimes T$ check (the lemma separates $W$ from magic).* Write $v=a(|00\rangle+i|11\rangle)+b(|01\rangle+|10\rangle)$ as the matrix $M_v=\begin{psmallmatrix}a&b\\b&ia\end{psmallmatrix}$ (rows: qubit 1). The $C$-local operators preserving $V$ are exactly $\{pI+qJ\}$ with $J=\begin{psmallmatrix}0&1\\i&0\end{psmallmatrix}$, $J^2=iI$. The left eigenvectors of $J$ are the bras of $|0\rangle\pm e^{i\pi/4}|1\rangle$, magic states. So no non-scalar operator preserving the optimal span of $T^{\otimes2}$ has a stabilizer eigenbra. For product decompositions of the $W$ tower the same algebra contains every operator preserving the $C$-factor span, with stabilizer eigenbras in abundance.

### 1.4 Rigidity profile of a collapse-free span — PROVED (S38683)

**Theorem 1.4.** Let $m\ge3$, $\Psi\ne0$, and let $V\ni\Phi=W_m\otimes\Psi$ be spanned by stabilizer states, $K=\dim V$, and collapse-free at level $\kappa_0$. Always $\kappa_0\le K-g$ by (K). Then:
1. (Line-01 structure, every basis.) For every basis $T\subseteq\Sigma(V)$:
   - $\sum_t(m-n_t)\le m\kappa_0$;
   - the untwisted unit-slice triple count is $\le4\kappa_0$;
   - twist incoherence: no Pauli $Q$ on $R$ realizes $t_{e_k}\parallel Qt_{e_j}$ on more than $5\kappa_0$ terms;
   - $\kappa_0\ge\frac17\sum_{t\in T}2^{-r_t}-\frac{3K}{7(m-1)}$, which is [[S38251]](a),(c),(d) and [[S38252]] with $\Delta\to\kappa_0$;
   - $\kappa_0\ge\sum_{t\in T}p_t-\frac{40}mK$ (RB, [[S38332]], with $\Delta\to\kappa_0$).
2. (Entanglement content.) For $0\le r\le m-1$: $\dim\mathrm{span}\{s\in\Sigma(V):r_s\le r\}\le12\cdot2^r(\kappa_0+\frac{40}mK)$. Products span at most $\frac{3}{1-2^{-m}}(\kappa_0+\frac{40}mK)$.
3. (Product content in every frame.) For every Clifford $U$ on $C$: $\sum_{x\in\mathbb F_2^m}\dim\big(V\cap(U|x\rangle\otimes\mathbb C^R)\big)\le\frac3{1-2^{-m}}(\kappa_0+\frac{40}mK)$. Here the $R$-parts are arbitrary vectors, not only stabilizer states.
4. (Operator content.) For every $(A,F,\mu)$ of Lemma 1.3 with $F\in\mathcal M$: $\dim(A-\mu)Y_A(V)\le\kappa_0$. In particular:
   - $\dim(V\cap AV)^{A,-}\le\kappa_0$ for the involutive symmetries of 1.3(1);
   - $\dim Y_P(V)\le2\kappa_0$ for every Pauli $P$ with both signs available in 1.3(2).

*Proof.* (1) The cited proofs use $\Delta$ only through $|\mathrm{Kill}_T(F)|\le\Delta$ for maps $F\in\mathcal M$: unit bras, two-point twisted contractions, random stabilizer bras with $\langle\sigma|W_m\rangle\ne0$. Killed basis vectors are independent elements of $V\cap\ker F$, so $|\mathrm{Kill}_T(F)|\le\kappa_V(F)\le\kappa_0$. For RB the survivors' images span $F(V)$, of dimension $K-\kappa_V(\sigma)\ge K-\kappa_0$ when $\langle\sigma|W_m\rangle\ne0$. So
$$\textstyle\sum_t(1-p_t)\ \ge\ (K-\kappa_0)\big(1-\frac{40}m\big),$$
using $\Pr[\langle\sigma|W_m\rangle=0]\le\frac{40}m$ ([[S38331]](iii)).
(2) Take independent $s_1,\dots,s_\rho\in\Sigma(V)$ with $r_{s_k}\le r$. Killed $s_k$ are independent in $V\cap\ker\langle\sigma|_C$, so $\kappa_V(\sigma)\ge\#\{k:\langle\sigma|_Cs_k=0\}$. Averaging, with $p_s\ge2^{-r_s}/12$ for $r_s\le m-1$ and $p_s=\frac13(1-2^{-m})$ for products ([[S38331]](ii), [[S38500]]):
$$\rho\,2^{-r}/12\ \le\ \mathbb E\,\kappa_V(\sigma)\ \le\ \kappa_0+K\Pr[\langle\sigma|W_m\rangle=0].$$
(3) The spaces $V_x=V\cap(U|x\rangle\otimes\mathbb C^R)$ are independent, and $\langle\sigma|_C$ kills $V_x$ whenever $\langle\sigma|U|x\rangle=0$. By Clifford invariance this has probability $p^{\rm prod}=\frac13(1-2^{-m})$ for each $x$. Average as in (2). (4) Lemma 1.3. $\square$

**Transfer principle (the barrier).** A stall ($K<(1+\delta)g$) gives collapse-freeness at level $\kappa_0\le\Delta<\delta g$. A failure of BK$^*_{\dim}$ gives it at level $\kappa_0<\delta'K$ on *every* optimal span. Theorem 1.4 holds in both cases with the same form. So **every kill-type consequence of a stall proved in rounds 57–58 describes a BK$^*_{\dim}$ counterexample equally well**, on every optimal span and every basis of it: near-full, twisted, incoherent, entangled at level $\gtrsim\log_2(K/\kappa_0)$ across every block cut, with little product, Pauli-pair or symmetric-intersection content.

What does **not** transfer is the size bound $|T^{(i)}|<(1+\delta)g$ on slice decompositions (S38251(b), the re-signing families of S38255/IR$_m$). When TG$'$ holds and BK$^*_{\dim}$ fails, every contraction of every optimal span is a decomposition of $\Psi$ with $\ge(1-\delta')K$ terms. This can exceed $(1+\delta)g$ by any factor: the **wasteful-slice regime**. A proof of TG$'$ may use the size bound, since TG$'$ failing is a stall. A proof of BK$^*_{\dim}$ may not: the IR-type arguments of line 01, which rest on it, can give at most TG$'$, never a collapse witness.

*$T\otimes T$ check.* With $\phi=T$ on $C$ in place of $W_m$, $\Pr[\langle\sigma|T\rangle=0]=0$ and $\kappa_0=0$. Then:
- (2): every stabilizer state of $V$ is maximally entangled; true, since $\Sigma(V)$ is the two Bell-type terms (rigid by [[S0122]]: orthogonal, not Pauli-related);
- (3): the only product vectors in $V$ are multiples of $T\otimes T$ and $(|0\rangle-e^{i\pi/4}|1\rangle)^{\otimes2}$, neither in a stabilizer frame;
- (4): §1.3.

### 1.5 No CZ-invariant collapse-free span in the window; the optimal span is not unique — PROVED (S38684)

Let $\mathcal D_C=\{D_G\}$, $D_G=\mathrm{diag}\big((-1)^{\sum_{ab\in G}x_ax_b}\big)$ on $C$, $G$ ranging over graphs on $C$. These are Clifford symmetries of $\Phi$ ($D_G|e_i\rangle=|e_i\rangle$).

**Theorem 1.5.** Let $V\ni\Phi$ be spanned by stabilizer states, $K=\dim V$, with $\kappa_V(\langle e_i|_C)\le\kappa_0$ for all $i\in C$. If $D_GV=V$ for every graph $G$ on $C$, then
$$K\ \ge\ \binom{n}{3},\qquad n=\big\lceil m(1-\kappa_0/K)\big\rceil.$$
Consequently, if $0<\epsilon<1$, $m\ge\max(12,88^{1/(1-\epsilon)})$, $K<m^{2+\epsilon}$ and $\kappa_0\le K/2$, then no such $V$ is $\mathcal D_C$-invariant. This covers every optimal span in a stall with $\delta\le1$ (there $\kappa_0\le\Delta<\frac\delta{1+\delta}K$), and every optimal span on which BK$^*_{\dim}$ fails with $\delta'\le\frac12$. In both cases the optimal span of $\Phi$ is not unique: a unique one would be fixed by every Clifford symmetry.

*Proof.* Choose a basis $T\subseteq\Sigma(V)$. Since $\langle e_i|_CV$ is spanned by the $t_{e_i}$ with $e_i\in P_t$, $|T^{(i)}|\ge K-\kappa_0$. Summing over $i$, $\sum_tn_t\ge m(K-\kappa_0)$, so some $t$ has $n_t\ge n$. For distinct $a,b,c\in S_t$, $x=e_a+e_b+e_c\in P_t$ (an affine flat contains the sum of any three of its points), so $\langle x|_CV\ne0$.
The group $\mathcal D_C\cong\mathbb F_2^{\binom m2}$ is abelian, so the invariant $V$ is the direct sum of its isotypic parts $\Pi_\chi V\subseteq V$, $\Pi_\chi=2^{-\binom m2}\sum_G\chi(G)D_G$. The character of $|x\rangle$ is $G\mapsto(-1)^{|G\cap\binom{\mathrm{supp}\,x}2|}$, which determines $\mathrm{supp}\,x$ when $|x|\ge2$. So for $|x|\ge2$, $\Pi_{\chi_x}=|x\rangle\langle x|_C\otimes I_R$, and $|x\rangle\otimes\langle x|_CV\subseteq V$. These subspaces are independent for distinct $x$, so $K\ge\#\{x:|x|=3,\langle x|_CV\ne0\}\ge\binom n3$.
Numbers: $\kappa_0\le K/2$ gives $n\ge m/2$. For $m\ge12$, $\binom{\lceil m/2\rceil}3\ge\frac m2\cdot\frac{5m}{12}\cdot\frac m3\cdot\frac16\ge\frac{m^3}{87}$, which is $>m^{2+\epsilon}$ once $m^{1-\epsilon}>87$. In a stall the hypothesis holds with $\kappa_0=K-g$ ($\langle e_i|_C\in\mathcal M$), and $\frac{K-g}K<\frac{\delta}{1+\delta}\le\frac12$. $\square$

**Remarks.**
- The same count shows: if $V$ is invariant under all CZ networks on a subset $A\subseteq C$, then $K\ge\binom{|A\cap S_t|}3$ for every $t$. So the CZ-stabilizer of a collapse-free optimal span in the window contains full CZ groups only on sets of size $\le m-n_t+(6K)^{1/3}+2$.
- The freedom in the choice of $T$ is therefore real: $\mathcal O(\Phi)$ has nontrivial CZ-orbits. But by Theorem 1.1(4) these orbits carry no new collapse. Their intersections carry exactly the kernel of Lemma 1.3(1), and Theorem 1.4(4) bounds it by $\kappa_0$.

*$T\otimes T$ check.* $m=1$: there is no CZ network, so the theorem is vacuous. It is $W$-specific through the unit-vector count $\sum_tn_t\ge m(K-\kappa_0)$ and the weight-$3$ points of near-full flats.

### 1.6 Verdict: what the choice of $T$ can and cannot do

1. **Averaging needs no choice** (PROVED, immediate). If some distribution $\mu$ on $\mathcal M$ (it may depend on $T$) has $\mathbb E_\mu|\mathrm{Kill}_T(F)|\ge\delta'K$, or $\mathbb E_\mu\kappa_V(F)\ge\delta'K$, then BK$^*_{\dim}$ holds on that span. Every kill-counting proof of growth is a proof of BK$^*_{\dim}$ for every optimal span at once. Choice of $T$ can matter only for an $F$ chosen *after* $V$.
2. **The moves** (all PROVED above).
   - Symmetries and $\Phi$-fixing admissible maps never increase the best collapse (1.1(4)).
   - Exchange inside a span is invisible (1.1(3)).
   - Enlarging a span never helps (1.1(2)).
   - Distinct optimal spans share no stabilizer-spanned subspace containing $\Phi$ (1.1(5)).
   - Sub-web exchange is additive through the sub-sums (1.2(1)).
   - Intersections with symmetric images give kernel (1.3(1)), but a counterexample caps it at $\kappa_0$ (1.4(4)).
   - The freedom is nontrivial (1.5).
   So the choice of $T$ produces BK$^*_{\dim}$ iff some optimal decomposition has sub-webs whose sums admit optimal spans with large kernel for one common $F$ (1.2(2)). No move reduces this to a smaller object.
3. **Split of BK$^*_{\dim}$ into growth and witness** (PROVED, immediate). Let LC$_\eta$ say: some $V\in\mathcal O(\Phi)$ and $F\in\mathcal M$ have $\kappa_V(F)\ge\eta(K-g)$, i.e. a contraction realizing an $\eta$ fraction of the largest possible kernel $K-g$.
   - BK$^*_{\dim}(\delta')$ implies TG$'$ and LC$_{\delta'}$ (as $K-g\le K$).
   - TG$'(\delta)$ gives $K-g\ge\frac\delta{1+\delta}K=\delta'K$, so with LC$_\eta$ it implies BK$^*_{\dim}(\eta\delta')$.
   So BK$^*_{\dim}$ is TG$'$ plus a lossless-up-to-constants witness. LC alone gives no growth (it holds trivially when $K=g$). Choice of $T$ acts only on LC.
4. **No regime.** I found no regime of the window, not $j=1$ and not below $m^{4/3}$, where a choice of $T$ provably gives collapse. The obstacle is item 2: every lever reduces to a sub-sum or to a kernel already capped by $\kappa_0$.

## 2 Obstruction

### 2.1 The weakest kernel form that still finishes: BK$^*_{\dim,\ell}$ (OPEN, S38685)

The brief lists "other blocks as the contracted block". Contracting $\ell$ blocks at once leaves the image only $\ell$ steps of rank to keep, and lets the kernel absorb $\ell$ steps of growth. TG$''$ ([[S38297]]) is exactly the growth statement this feeds.

> **BK$^*_{\dim,\ell}$.** There are $\delta'\in(0,1)$, $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$ and $m_0$ such that, with $\delta=\frac{\delta'}{1-\delta'}$, $\ell=\lceil m^\theta\rceil$ and $s=\lceil\frac{3\log_2m}{\log_2(1+\delta)}\rceil$: for all $m\ge m_0$ and $1\le j\le\ell s$ with $r_{j+\ell}<m^{2+\epsilon}$, there are an optimal decomposition $T$ of $W_m^{\otimes(j+\ell)}$ and an admissible $F$ with
> $$\chi\big(F\,W_m^{\otimes(j+\ell)}\big)\ \ge\ r_j\qquad\text{and}\qquad\dim\mathrm{span}\{Ft:t\in T\}\ \le\ (1-\delta')|T|.$$

Natural witnesses: $\ell$-block product bras $\bigotimes_{b\le\ell}\langle\sigma_b|_{B_b}$ with every $\langle\sigma_b|W_m\rangle\ne0$, whose image is a multiple of $W_m^{\otimes j}$; and swap-symmetric multi-block contractions (Lemma 1.3(1)).

**Reductions (PROVED).**
- S38686: BK$^*_{\dim,\ell}$ $\Rightarrow$ TG$''$ ([[S38297]]) with the same $\delta,\epsilon,\theta,m_0$, hence [[S0023]] by [[S38298]](ii). At $\theta=0$ ($\ell=1$) it is BK$^*_{\dim}$ and gives TG$'$ directly.
  *Proof.* If $r_{j+\ell}\ge m^{2+\epsilon}$ the minimum in TG$''$ is at most $r_{j+\ell}$. Otherwise $F\Phi$ lies in $\mathrm{span}\{Ft\}$, which is spanned by stabilizer states. So $r_j\le\chi(F\Phi)\le\dim\mathrm{span}\{Ft\}\le(1-\delta')r_{j+\ell}$, i.e. $r_{j+\ell}\ge(1+\delta)r_j$. $\square$
- S38687: BK$^*$ ([[S38501]]) with $(\delta',\epsilon,m_0)$ $\Rightarrow$ BK$^*_{\dim,\ell}$ with $(\delta',\epsilon,\theta,\max(m_0,\lceil2(1+\delta)\rceil))$ for every $\theta\in[0,\frac\epsilon2)$. So BK$^*_{\dim,\ell}$ is weaker than BK$^*$ and than BK$^*_{\dim}$.
  *Proof.* By [[S38502]], TG$'$ holds with $\delta$. Put $J_0=\frac{3\log_2m}{\log_2(1+\delta)}$. Induction with TG$'$ at heights $1,\dots,\lfloor J_0\rfloor$ gives $r_{1+i}\ge\min\{(1+\delta)^ir_1,m^{2+\epsilon}\}$ for $0\le i\le\lfloor J_0\rfloor$. At $i=\lfloor J_0\rfloor$:
  $$(1+\delta)^ir_1\ \ge\ (1+\delta)^{J_0-1}\,\frac m2\ =\ \frac{m^4}{2(1+\delta)}\ \ge\ m^{2+\epsilon}\qquad(m^{2-\epsilon}\ge m\ge2(1+\delta)).$$
  So $r_J\ge m^{2+\epsilon}$ for all $J\ge1+\lfloor J_0\rfloor$ (monotonicity). Hence $r_{j+\ell}<m^{2+\epsilon}$ forces $j':=j+\ell-1\in[1,J_0]$ with $r_{j'+1}<m^{2+\epsilon}$. BK$^*$ at $j'$ gives $T,F$ with $\chi(F\Phi)\ge r_{j'}\ge r_j$ and at most $(1-\delta')|T|$ rays, hence $\dim\mathrm{span}\{Ft\}\le(1-\delta')|T|$ (Theorem 1.1(1)). $\square$

### 2.2 Restatement checks for BK$^*_{\dim,\ell}$

1. **Not TG$''$ in disguise.** It asks for a witness map with a large kernel on an optimal span. TG$''\Rightarrow$ BK$^*_{\dim,\ell}$ is unknown: it is the lossless-contraction question LC of §1.6(3), across $\ell$ steps. If TG$''$ holds and BK$^*_{\dim,\ell}$ fails, every optimal span of the tower in the window has only wasteful multi-block contractions.
2. **Weaker than the earlier targets** (strictness unknown). BK $\Rightarrow$ BK$^*$ $\Rightarrow$ BK$^*_{\dim}$ $\Rightarrow$ BK$^*_{\dim,\ell}$ (S38503, Theorem 1.1(1), S38687). At $\theta=0$ it is BK$^*_{\dim}$ on the range $j\le s$.
3. **The $T$-analogue fails where it must.** At $\ell=1$ with blocks $T$: $\chi(T^{\otimes2})=\chi(T)=2$, and no admissible $F$ with $\chi(F\,T^{\otimes2})\ge2$ loses dimension on a $2$-dimensional span. For $\ell\ge2$ the $T$-analogue would be a TG$''$-type law for magic blocks; that is circular (brief, risks), and I claim nothing about it.
4. **Uniform version too strong.** With an arbitrary base $\Psi$ in place of $W_m^{\otimes j}$ and no cap, it would give uniform growth. Through $\chi(W_3^{\otimes k})\le\chi(T^{\otimes12k})$ that means $\chi(T^{\otimes N})\ge2^{\Omega(N)}$ (S38190 check (5)). The statement uses the tower and the cap.
5. **Sanity.** For product decompositions (tensor products of per-block decompositions; not known to be optimal), an $\ell$-block bra with every $\langle\sigma_b|W_m\rangle\ne0$ merges all terms sharing the uncontracted factor. That is a fraction $\ge1-\lceil m/2\rceil^{-1}$ of collapse, so the conclusion holds.
6. **What a refutation needs.** Decompositions proved optimal, as for BK$^*$. Since one-block contractions are admissible witnesses ($\chi=r_{j+\ell-1}\ge r_j$), every optimal span of $W_m^{\otimes(j+\ell)}$ must then be collapse-free at level $\delta'K$ for every block. So it has the full profile of Theorem 1.4 with $\kappa_0<\delta'K$, and it is not CZ-invariant on any block (Theorem 1.5).

### 2.3 What a proof must do, and sufficient conditions (PROVED as reductions)

From §1, a proof of BK$^*_{\dim}$ (or of its $\ell$-block form) must do all of the following.
- Choose $F$ after $V$, or prove growth by kill counting (§1.6(1)): fixed bra families on one block are per-term sharp (S38334), and their averages prove BK$^*_{\dim}$ exactly when they prove growth.
- Use structure that $W$ has and magic states lack: for $T^{\otimes2}$ every $C$-local operator preserving the optimal span has only magic eigenbras (§1.3).
- Work in the wasteful-slice regime, where the line-01 size bounds do not apply (§1.4, transfer principle).

Each of the following, on **some** optimal span $V$ of $W_m^{\otimes(j+1)}$ in the window, implies BK$^*_{\dim}$ at that step (the contrapositives of Theorem 1.4 and Lemma 1.3, PROVED):
- (S1) $\dim Y_P(V)\ge2\delta'K$ for a Pauli $P$ of class 1.3(2) with both signs available. This even gives BK in kill form for an admissible $F$, by exchanging the killed stabilizer states $\Pi^\mp_Ps$ into the basis.
- (S2) $\dim(V\cap AV)^{A,-}\ge\delta'K$ for an involutive Clifford symmetry $A$ and an $A$-fixed $F\in\mathcal M$. Examples: a transposition in a block with $\langle e_c|$ or $\langle{+}^{m}|$; a CZ network with $\langle e_i|$.
- (S3) Product content $\sum_x\dim(V\cap U|x\rangle\otimes\mathbb C^R)>\frac{3}{1-2^{-m}}(\delta'+\frac{40}m)K$ in some Clifford frame $U$ of a block.
- (S4) $\dim\mathrm{span}\{s\in\Sigma(V):r_s\le r\}>12\cdot2^r(\delta'+\frac{40}m)K$ for some $r$ and block.

By the transfer principle a stall forbids the same four properties, with $\delta'K$ replaced by $\Delta<\delta g$. So none is known to hold in the window, and proving one is a proof of growth with a witness. **The smallest precise open statement isolated here is BK$^*_{\dim,\ell}$ (S38685), with the proved reduction S38686 to TG$''$ and hence to [[S0023]]. The most concrete route to it is any one of (S1)–(S3) for one optimal span.**

## Hand-back

Line 03 (choice of decomposition), file `attacks/round59-bk-star/03-choice-of-decomposition.md`. BK$^*$ not proved; no regime of the window found. No NORM-BASED claims; nothing 2-adic.
- PROVED (S38680): BK$^*\Rightarrow$ BK$^*_{\dim}\Rightarrow$ TG$'$; $\kappa_V(F)\le K-\chi(F\Phi)$; remark 1 checked (near-optimal spans work iff $\eta<\delta$; $\eta<\delta'$ suffices). Every admissible $\Phi$-fixing map $A$ (all Clifford symmetries, block-parity projectors) maps optimal spans to optimal spans with $\kappa_{AV}(F)=\kappa_V(FA)$, so it never raises the best collapse. Exchange inside a span is invisible. Distinct optimal spans share no stabilizer-spanned subspace containing $\Phi$.
- PROVED (S38681): collapse and rank drop are superadditive over sub-web partitions, and sub-web exchange is additive through the sub-sums. Witness hierarchy: kills $\le$ any partition's rank-drop sum $\le\chi(\Phi)-\chi(F\Phi)$; BK$^*$ gives a size-$\le2$ partition with drop $\ge\frac{\delta'}2K$; the trivial partition is TG$'$. $T\otimes T$: no stabilizer bra kills or merges.
- PROVED (S38682): operator lemma. $FA=\mu F$ gives $(A-\mu)\{v\in V:Av\in V\}\subseteq V\cap\ker F$. Instances: intersections $V\cap AV$ with symmetric images (transpositions, CZ networks, block swaps), and Pauli pairs, which give kills. $T\otimes T$: the $C$-local operators preserving its optimal span have only magic eigenbras.
- PROVED (S38683), the barrier: rigidity profile of a span collapse-free at level $\kappa_0$, for every basis. It contains line 01's near-full/incoherent structure and the S38252 and RB laws with $\Delta\to\kappa_0$, plus bounds on low-entanglement stabilizer content, product content in every Clifford frame, Pauli-pair content ($\le2\kappa_0$ per Pauli) and symmetric-intersection content. Transfer principle: every kill-type stall consequence also describes a BK$^*_{\dim}$ counterexample. Only the slice-size bound (IR-type) does not transfer: the wasteful-slice regime.
- PROVED (S38684): in a stall in the window ($\delta\le1$, $\epsilon<1$, $m$ large), no optimal span is invariant under the CZ networks of a block. So the optimal span is never unique, but the orbits carry no new collapse.
- OPEN (S38685, Conj BK$^*_{\dim,\ell}$): some optimal span of $W_m^{\otimes(j+\ell)}$ and admissible $F$ with $\chi(F\Phi)\ge r_j$ lose a $\delta'$ fraction of dimension, $\ell=\lceil m^\theta\rceil$. Restatement-checked.
- PROVED reductions: S38686, BK$^*_{\dim,\ell}\Rightarrow$ TG$''$ (S38297), hence S0023 (S38298); S38687, BK$^*\Rightarrow$ BK$^*_{\dim,\ell}$ (weaker target).
- Concrete sufficient conditions, any one on one optimal span (PROVED, §2.3): (S1) Pauli-pair content $\ge2\delta'K$, which gives even BK; (S2) antisymmetric part of $V\cap AV$ $\ge\delta'K$; (S3) product content in one frame $\gtrsim3\delta'K$; (S4) low-entanglement content.
Cards in `attacks/round59-bk-star/cards-03/`:
- `S38680-span-form-of-BK-star-symmetries-exchange-and-phi-fixing-maps-add-no-freedom.md`
- `S38681-sub-web-calculus-collapse-and-rank-drop-superadditive-witness-hierarchy.md`
- `S38682-operator-lemma-F-eigen-operators-give-kernel-on-a-span.md`
- `S38683-rigidity-profile-of-collapse-free-spans-kill-type-stall-consequences-transfer.md`
- `S38684-no-CZ-invariant-collapse-free-span-in-the-window-optimal-span-not-unique.md`
- `S38685-Conj-BK-star-dim-ell-multi-block-kernel-form.md`
- `S38686-BK-star-dim-ell-implies-TG-double-prime.md`
- `S38687-BK-star-implies-BK-star-dim-ell.md`
Ids S38688–S38719 unused.
