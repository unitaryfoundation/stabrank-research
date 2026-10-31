# Referee N49

Round 36, batch N49. Cards: S0341, S0342, S4200, S4201, S4202, S2143, S2365.

Card Histories were not read before these verdicts. `referee-N44.md` and `referee-N45.md` were opened only as proof pointers of S4200, S4201, S4202, after the S0342 and S2143 counterexamples were in hand. Private files were not opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0341 | Minor | yes | Every clause rechecked from Note 8b. Slip: $p_j$ and the unit-entry, expectation-norm convention are unstated. "Minimal" is safe here: Lemma 1 needs only independence of the terms. |
| S0342 | Wrong | no | Last clause false for Note 0's "minimal": the ten point masses of $\delta_{5,2}$ are minimal of depth $0$. True for optimal decompositions. All numerical values stand; every SAT lower bound rederived by hand. |
| S4200 | Correct | yes | Digit identity, unit lemma, (L0) to (L2), items 1 to 4, carry lemma and the optimal-depth clauses rechecked, for any nonzero $0/1$ target. |
| S4201 | Correct | yes | Six identities checked at each weight, term counts equal $L$, the cell list is complete, the fifteen cells slice to $(7,2)$. Strictness rests on S0328, which is in `uses`. |
| S4202 | Correct | yes | Clause 1 direct. Clause 2: S0100, S0101, S0420, plus the case $m=1$. Clause 3: Smith form over $R$, S0420's display, Hadamard. Independence enters only where stated. |
| S2143 | Wrong | no | Fails at $k=1$, which route and setting allow: a flat cell of dimension $3$ through $e_1$ with $a_T=0$, $e_T=3$, $d_{\mathrm{cap}}=2$. Every clause stands at $k\ge2$ via S3783. |
| S2365 | Wrong | no | Clause 1: $(|e_1\rangle+|e_2\rangle)/\sqrt2$ gives $\alpha=2/n>1/n$. Clause 2: three disjoint edges, $d_{\mathcal C}=4$, count $3>2$. Clause 3: $W_2$. Sealed text differs from route Prop 6.1, which holds. |

## 2. Clauses that stand

**S0342.**
- Every value: $\rho_2(\delta_{n,2})=2,2,3,4$ for $n=3,\dots,6$; $\rho_2(\delta_{7,2})\in\{6,7\}$; $\rho_2(\delta_{n,3})=3,3,5$ for $n=5,6,7$; all five values of $\kappa$.
- $\rho_2>\chi$ at the five cells, with the listed pairs.
- "Minimality does not force $\pi$-integrality", which is an existence claim.
- The clause "every minimal decomposition ... has a coefficient of negative valuation" stands with "minimal" replaced by "optimal ($r=\chi$)". S4200 already seals that form.

**S2143.**
- All three clauses at $k\ge2$.
- At $k=1$: all three clauses with $d_{\mathrm{cap}}(T)$ replaced by $a_T+2\rho_T+r_\lambda(T)+1$ (the polynomial branch needs no range on $k$).
- The construction of $F_{x^*}$ in clause 3, at every $k$.

**S2365.**
- Clause 1: the orthonormal stabilizer basis, $\alpha=\sum_i|\langle\sigma_i|D^n_k\rangle|^2$, and $\alpha\le dF_{\mathcal S}$. The further bound stands with the route's $C_k=\max_r2^{-r}D_k(r)^2$, $D_k$ the ball size.
- Clause 2: only $\alpha=|A_{\mathcal C}\cap\Lambda_k|/\binom nk$. The route's bound stands in its own form: $d_{\mathcal C}=\dim A_{\mathcal C}$, $\sigma$ the largest swap class, $D_{k-1}$ the ball size (S1640(b)).
- Clause 3: S2360(2),(3) with $\alpha$ itself, and the two outer right-hand sides with the route's $C_k$. The middle expressions with $\alpha_{\max}$ do not stand.

## 3. `uses` corrections

- **S0341.** None. The packing theorem reaches it through S0312.
- **S0342.** Invoked, not listed: "depth $\le0$ implies $r\ge\rho_2$" (Note 8b Prop 2). It is sealed only in S4200(1), and S4200 uses S0342, so a successor should prove it inline. S0371 is invoked for $\chi$. No listed card is idle.
- **S4200.** None. It takes only the values of S0342, so re-point it to S0342's successor. S0341 is invoked for Note 8b Lemma 1 and Prop 3, which that card holds in its Description only; the Note is in `proofs`.
- **S4201.** None.
- **S4202.** None. S2107 is a hypothesis of one clause and rightly in `related`.
- **S2143.** Listed, never invoked: S2102, S2141. The route's S0052 is correctly replaced by S3783.
- **S2365.** Listed, never invoked: S0303, S1641. Invoked, not listed: S4171(1), for the route's clause 1 (the card cites S0065, whose Lemma 2.1 is now S4171(1)).

## 4. Notes

**S0341.**
- Tile: on even-weight $x_S$, $\frac12(1-(-1)^{\binom{|x|}2})$ is $0,1,0,1$ at weights $0,2,4,6$, so the first two terms give $K_6$ plus $\mathbf 1_S$; the line term removes $\mathbf 1_S$ and adds the pendant edge. Three terms per sixteen edges, so $(3/32)n^2+o(n^2)$ with the near-perfect packing of Note 6 and leftover point masses of coefficient $1$.
- Lemma 1: Cramer, Hadamard, $2^{v(z)}\mid|z|^2$. It uses only independence, which Note 0's minimal gives, so the S0342 failure does not reach this clause.
- Clause "certifies no more than at depth 2" is a tautology: a bound $r\ge f(V)$ valid for all decompositions gives at most $f(2)$.
- Clause (2): third differences of $q$ vanish, recomputed from $(y\oplus h)_j=y_j+h_j-2y_jh_j$. The event has probability $2^{(j+1)(d-n)}$. At $j=3$, $\|\mathbf 1_S\|_{U^3}\le\|\mathbf 1_S\|_2$ by the four-free-points count.
- Minor slip: $p_j=2^j/(j+1)$ is undefined in the sealed text, and the formula needs unit entries and expectation norms. "Every inequality built from ..." is a route remark; the proved content is the triangle inequality for each $U^j$.

**S0342.**
- Direction one. The card does not define "minimal". Note 8c takes notation from Note 0, line 104: no proper subset of $T$ spans $\psi$. S0371's Description uses the same sense. Take $n=5$, $k=2$, $T=\{|x\rangle:|x|=2\}$: $\delta_{5,2}=\sum_{|x|=2}|x\rangle$, dropping any $x$ kills that amplitude, so $T$ is minimal, and every coefficient is $1$. No clash: $r=10\ge\rho_2=3$. Same at the other four cells. Note 8c Theorem 6(2) writes $\chi=r$; that is the slip.
- Direction two. Read as $r=\chi$, the clause is true: the terms are independent, so $c_i\in\mathbb Q(i)$, and depth $\le0$ gives $r\ge\rho_2>\chi$. The repair is one word, and S4200 has it.
- Tools for the values. Over $\mathbb F_2$ put $M_1(h)=\sum_xh(x)x$, $M_2(h)_{ab}=\sum_xh(x)x_ax_b$ ($a\ne b$), $T(u)=(u_au_b)_{a\ne b}$, $u\wedge v=uv^T+vu^T$, so $T(u+v)=T(u)+T(v)+u\wedge v$. A point, a line $\{s,s+v\}$, a plane $s+\langle v,w\rangle$ contribute $(p,T(p))$, $(v,T(v)+s\wedge v)$, $(0,v\wedge w)$. Flats of dimension $\ge3$ contribute $0$.
- $\rho_2(\delta_{7,2})\ge6$ by hand. Transport (Note 8c Prop 1) to $f=\mathbf 1_{1\le|y|\le2}$ on $\mathbb F_2^6$, support $21$, $M_1(f)=0$, $M_2(f)=\Omega=J+I$ of rank $6$. Take at most five flats, $t$ of them points, $t$ odd. Translating a point to $0$ gives $M_1=p$, $M_2=\Omega+T(p)$; eliminating $T(p)$ writes $\Omega$ as a sum of $L+P$ decomposables if $t=1$, of $L+P+1$ if $t=3$ ($L$ lines, $P$ planes). So $L+P\ge3$, resp. $2$. Weight then excludes $t=5$ ($\le5$), $t=3$ ($\le11$), and $t=1$ with no flat of dimension $\ge3$ ($\le17$). Left: $t=1$, $L+P=3$, one flat $A$ of dimension $d\in[3,6]$ with $|A\triangle\mathrm{supp}f|\le13$, so $|A\cap\mathrm{supp}f|\ge2^{d-1}+4=8,12,20,36$, against S4171(1) in $\mathbb F_2^7$: at most $D_2(d)=7,11,16,22$.
- Other lower bounds. Each target is a quadratic $q$ plus at most one point: $(5,2)$: $x_1x_2+x_3x_4+1$ on $\mathbb F_2^4$; $(6,2)$: $Q_5+\mathbf 1_{1^5}$; $(6,3)$: $e_2$ on $\mathbb F_2^5$, weight $20$; $(7,3)$: $e_2+\mathbf 1_{1^6}$ on $\mathbb F_2^6$, rank $6$, weight $36$; $\kappa(3,3)$: $[a\ne0][b\ne0]=1+\mathbf 1_{a=0}+\mathbf 1_{b=0}+\mathbf 1_{(0,0)}$ on $\mathbb F_2^4$. At $(6,2)$, $(7,3)$, $\kappa(3,3)$ odd weight forces one point flat. If it is not the distinguished point, a top-degree line term remains and forces a parallel line flat; the two merge to a plane, and weight kills each case. If it is, flats of codimension $\ge3$ pair by top form and parallel pairs merge; what is left fails on polar rank, or on Arf (three codimension-$2$ flats with independent forms have weight $28$, not $36$). At $(5,2)$, $(6,3)$ the size equation $|A|+|B|-2|A\cap B|=10$, resp. $20$, leaves only a hyperplane plus a disjoint line, resp. plane, of degree $3$.
- $\kappa(3,4)=\kappa(4,4)=4$ follow from $\kappa(3,3)\ge4$ by monotonicity and the product bound, no computation. Witness (w6) rechecked point by point, and $T(7)\le4+3$.

**S4200.**
- Digits: $(\ell,B)=(1,0),(0,1),(1,1)$ give $i,-1,-i$. Units: $1,i,-1,-i$ are distinct mod $\pi^3$. $D\ge0$ because $f$ has a unit entry.
- (L0) to (L2) rederived, with $2=-i\pi^2$, $X_1=i\pi G-i\pi^2m$ and $\binom{2h}2\equiv h$. Test: $(u-v)/2$ at $(5,2)$ gives $H_1=H_2=A$, $Q_1=\emptyset$, $Q_2=\{|x|\equiv0\}$, and (L2) returns $\mathbf 1_{|x|\equiv2}$.
- Carry lemma rechecked: $\beta_b\in\mathfrak G_{\lfloor t/2\rfloor+b}\subseteq\mathfrak G_{\lfloor t'/2\rfloor}$ for $t'\ge t+2b$. Only integrality of the target is used.
- Item 4: $r(r+3)/2$ at $r=n/2+t$ matches. In $r_D$ the constant depends on $D$, as it must for fixed $D$. At $D=3$ the threshold $n/2$ is an upper bound, which is all the clause says.
- The $(7,2)$ clause needs $\rho_2(\delta_{7,2})\ge6$: proved by hand in the S0342 note, so it no longer rests on the private SAT run.

**S4201.** Evaluated all six identities by weight mod $4$. Cells with $k\ge2$, $k\le n-k$, $n-k\le4$ are exactly the six; for $n-k=5,6,7$ there are $4+5+6$. Slice: $k-2$ ones and $n-k-5$ zeros reach $(7,2)$. $L=3,4,4$. I checked the implication from S0328, not S0328.

**S4202.** $\psi(u\oplus v)=\psi(u)+\psi(v)-\psi(0)+2u^TG^TM^{(j)}Gv$ rederived, including the shift by $z_0$. $F_{B,k}$ has values in $\mathbb Z[i]$ and $\tilde c_j\in\mathbb Q(i)$, so $F_{B,k}|_W\in L_{V_W}$. Clause 2: $m\log_2m$ from S0420 at $m\ge2$, $a_{\max}=0$ at $m=1$, including $d=0$. Clause 3: a nonsingular row-submatrix has distinct rows, so it is a submatrix of S0420's $N$; then $v(\tilde c_j)\ge-v(d_{M'})$ and Hadamard.

**S2143.**
- Counterexample, repeatable. $k=1$, $n=7$, $\alpha=(1-i)/2$, $\beta=(1+i)/2$, so $\alpha+\beta i^u=\mathbf 1_{u=0}$ on $\mathbb F_2$ and $v_\varpi(\alpha)=v_\varpi(\beta)=-1$. Let $A=e_1+\langle e_2+e_3,e_4+e_5,e_6+e_7\rangle$, with coordinates $u_j=x_{2j}$. Its weights are $1,3,5,7$, so $A\cap\Lambda_1=\{e_1\}$. Expanding $\prod_{j\le3}(\alpha+\beta i^{u_j})$ gives eight stabilizer terms on $A$ of valuation $-3$ summing to $\mathbf 1_{\{e_1\}}$. Add the six point masses $|e_2\rangle,\dots,|e_7\rangle$, which miss $A$. This is an exact decomposition of $\mathbf 1_{\Lambda_1}$.
- Let $T$ be the eight terms. $A_T=C_T=A$, $U_T=\emptyset$, $a_T=0$, $\rho_T=8$, $r_\lambda=3$. Sealed $e_T=\frac32+\frac32=3$. So $d_{\mathrm{cap}}=\min(20,\lceil3\rceil-1)=2<3=\dim A_T$. Clause 1 would give $e_1\in\mathrm{cl}_1(\emptyset)=\emptyset$ and $1\le0$; clause 2 reads $3\le2$; clause 3 has $J_T=\emptyset$ and reads $3\le2$.
- Attack. The route has $n\ge k\ge1$ and $e_T\le3$ here, so it fails the same way. Only one reading escapes: the Evidence note's $\varpi$-units applied to both terms of the sealed $e_T$, which gives $e_T=6$, twice the depth, not in the route. Under it the card holds at $k=1$ by a direct Gauss-sum argument, and the verdict would be Minor. The sealed text says $v_2$. Cause: S3783 and S4170(1) need $k\ge2$, since at $k=1$ a Gauss sum has valuation $d'$, not $2d'$. This is the $k=1$ failure of S0052.
- $k\ge2$. If $C_T$ meets $\Lambda_k$ then $\min_lv(c_l)\le0$, and literal $e_T$ equals the $\varpi$-depth $D$ on $T$; a negative $e_T$ means the cell misses the layer and all is trivial. S3783 with $F=A_T$, $S=C_T\cap\Lambda_k$, $E=U_T$, $a=a_T$: $d-a\ge\lceil\frac k2(e_T+3)\rceil$ gives the hypothesis. The polynomial branch is S2142 plus S0047.
- Clause 3: the route "applies (2) to $F_{x^*}$", which is no intersection flat. Rerun the two branches directly on $F_{x^*}\subseteq C_T$ with $E=\emptyset$ and $|F_{x^*}\cap\Lambda_k|\le|C_T\cap\Lambda_k|$; the bound is unchanged.
- Loose ends, none fatal: $a_N$ and $r_{\mathrm{cut}}$ are undefined in the sealed text; $D_k(\dim\emptyset)$ needs the convention $0$; S3783 is stated for $\mathbb Q(i)$ while the setting allows $\mathbb Q(\zeta_8)$, where the same pairing works with the extended valuation.

**S2365.**
- Clause 1. $n\ge2$, $k=1$, $d=1$, $\mathcal C$ spanned by $\sigma=(|e_1\rangle+|e_2\rangle)/\sqrt2$: $\alpha=2/n$, sealed bound $1/n$. For every $k\le n/2$, $k$ disjoint pairs give $F_{\mathcal S}\ge2^k/\binom nk$ and $C_k<2^k$, so the second inequality fails at every cell. The route itself records $F_{\mathcal S}(W_n)=9/(4n)$.
- Sealed side claims on $C_k$: $C_1=1$ contradicts "$C_k<1$ for $k=1$"; $C_3=3/2$ contradicts "$\le1$". The card's formula is not the route's $C_k$.
- Clause 2. $n=6$, $k=2$, $A=\{12,34,56,1^6\}=12+\langle1234,1256\rangle$, $d_{\mathcal C}=4$, $\sigma=0$, $|A\cap\Lambda_2|=3$. The display gives $\le D_1(4)=1$ (a code of length $\le1$), the "in particular" gives $\le2$. The affine span of $m$ disjoint edges has $m$ layer points and $d_{\mathcal C}=4$, so no bound independent of the dimension exists. Reading $D_1$ as a ball changes nothing: $D_1(4)=5$, take $m=6$.
- Cause: the card replaced S1640(b)'s $d=\dim A$ by the minimum weight and its $\sigma$ by the number of weight-$2$ vectors. Neither is in the route.
- Clause 3 is not in the route. $n=2$, $k=1$, $\mathcal C=\mathrm{span}\,W_2$, $d=1$, $m=2$. All $Q_gW_2=0$, so $b=0$ is admissible ($b$ is undefined in the card). $\alpha_{\max}=\frac12$, and the bullets claim $\Lambda_S(W_2)\le\sqrt{1/2}$, but $\Lambda_S(W_2)=1$.
- Independent flaw: replacing $1-\alpha$ by $1-\alpha_{\max}$ goes the wrong way when $\alpha<\alpha_{\max}$.
- The last sentence of clause 3 rests on the false $C_k$. For fixed $k$ it survives with the route's $C_k$. For $k$ growing with $n$ it has no proof, and I have no counterexample.

## 5. Flags outside the batch

- Note 8c Theorem 6(2), its abstract and its closing section carry the "minimal" slip; Note 8f Corollary 5 too (N44).
- Users of S0342: S0347, S0721 to S0724, S0761, S0762, S0766, S1623, S4200. Check whether any takes the "every minimal" clause rather than the values. Not chased.
- Users of S2143: S2144, S2145, S2483. Check $k\ge2$ and whether they copy the sealed $e_T$ with $v_2$ and the gcd term. Not chased.
- S0328 is `proved`, unrefereed, private computation; S4201's strictness and S0371 rest on it.
- Route 04 Prop 6.1 quotes exact $F_{\mathcal S}$ values from S0032, S0345, S0063. Not checked.
