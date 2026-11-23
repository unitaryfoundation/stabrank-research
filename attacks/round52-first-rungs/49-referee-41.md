# Line 49: referee of line 41 (product milestone) (round 52, wave 4)

Status (2026-11-22, complete): every claim of line 41 checks; the fixes are cosmetic or front matter only. S33868 is settled negatively, so L5 holds and $P_0(4,5)=P_0(4,6)=6$ (PROVED here, Section 4.3; cards S34160, S34161). Everything is by hand; `ledger/` is untouched.

## 0 Inputs read

`00-brief.md`, `00-brief-wave4.md`; `41-product-milestone.md` (all) and `cards-41/S33860`–`S33870`; `cards-32/S33590`, `S33594`, `S33596`; `32-two-sided-products.md` (Lemma 1 (b), by search); `cards-26/S33440`; `cards-12/S33090`; `cards-06/S32941`; ledger `S0317`, `S0324`, `S0339`. Everything below is by hand. Notation as in line 41: $E=\{e_i\}$, $\bar E=\{\bar e_l\}$, $\bar e_l=1111+e_l$, $O_4=E\sqcup\bar E$, $B=\lceil b/2\rceil$.

## 1 S33865 (two-term decompositions of $W_4$) and S33866 ($P_0(4,b)\ge B+2$)

### 1.1 The affine facts

$O_4$ is a coset of the even-weight code, an affine $3$-space over $\mathbb F_2$; flats have $1,2,4,8$ points, any two points form a line, and four points form a plane iff they sum to $0$. Checked: $P_l$, $Q_{ij}$, $R_i$ each sum to $0$ ($\sum_{i\ne l}e_i+\bar e_l=0$; $e_i+e_j+\bar e_i+\bar e_j=0$; $e_i+\sum_{l\ne i}\bar e_l=e_i+1111+(1111+e_i)=0$), giving $4+6+4=14$ planes, which is all of them. $E$ and $\bar E$ sum to $1111\ne0$, so each is affinely independent with hull $O_4$. Flats inside $E$ have $\le2$ points.

Plane rule. The full-support stabilizer states on a $2$-flat are $c\,i^{l(x)}(-1)^{q(x)}$ with $l$ affine, so the number of values in $c\{\pm i\}$ is $|l^{-1}(1)|\in\{0,2,4\}$; conversely the functions $(1,a,b,c)$ with $a,b,c\in\mu_4$ and an even number in $\{\pm i\}$ number $8+24=32=4\cdot8$. So the rule is right. The product rule for real $\pm1$ functions on $O_4$ is right (the cubic coefficient of $g$ on $\mathrm{AG}(3,2)$ is $\sum_xg(x)$, and a real full-support stabilizer function has $l=0$).

### 1.2 Lemma 5 = S33865: verdict Correct

I rechecked every step. Off $E$ the terms cancel, so $F\cap\bar E=F'\cap\bar E=J$ and $E\subseteq F\cup F'$.
- (i) $J=\emptyset$: complementary frame pairs, (D1). Correct.
- (ii) $J=\bar E$: $F=F'=O_4$. The ratio $r=s'/s$ is the ratio of two full stabilizer states on each plane, so its $\{\pm i\}$-indicator relative to any base point is the sum of two even indicators. On $R_i$ three values equal $r_0$, so $r(e_i)=\pm r_0$; $r(e_i)=r_0$ would give $W_4(e_i)=0$. Hence $s(e_i)=\frac1{2\alpha}$; the plane $P_l$ forces $s(\bar e_l)=\pm s(e_i)$; the product rule gives $\prod\sigma_l=1$. Four unordered pairs $\{\sigma,-\sigma\}$. Correct.
- (iii) $F=P_l$: a flat through $e_l,\bar e_l$ other than the line is $Q_{lm}$ (it contains $x$ and $x+1111$) or $O_4$, and both meet $\bar E$ at least twice; so $F'=\{e_l,\bar e_l\}$ and (D3), $8$ pairs. $F=Q_{ij}$: $\bar e_i+\bar e_j+e_k=e_i+e_j+e_k=\bar e_l$ lies in the hull of $F'$, but $\bar e_l\notin J$. $F=R_i$: $|F'|\ge6$, so $F'=O_4$ and $J=\bar E$. Correct.
- (iv) supports of size $\le2$, each through a point of $J$, cover at most $2$ frame points. Correct.
- "No further states": (D1) combinations have support $E$; (D2) combinations $x\mathbf 1_E+y\,\sigma\mathbf 1_{\bar E}$ restricted to $P_l$ force $y=\pm x$, and $\mathbf 1_E$, $\sigma\mathbf 1_{\bar E}$ alone have non-flat supports $E$, $\bar E$; (D3) combinations have support $E$ or $E\cup\{\bar e_l\}$. Correct.
- Last sentence: a plane $U\ni W_4$ with two non-proportional states is their span, and $\alpha\beta\ne0$ because $W_4$ is not a stabilizer state. Correct.

Count $3+4+8=15$ confirmed. Cosmetic: "both terms have the same weight-three support $J$" in the card's Description should say "the same set $J$ of weight-three points in their supports".

### 1.3 Proposition 6 = S33866: verdict Correct

Preliminary: projecting both sides by $\Pi^-_{Z_L}\otimes\Pi^-_{Z_R}$ fixes $W_4\otimes W_b$ and does not raise the number of terms (line 32, Lemma 1 (b)), so $u_j\in\mathcal O_4$ may be assumed, as Lemma 5 needs. (The file cites this as "[[S33590]] (b)"; the card S33590 has no part (b). Cosmetic: cite line 32, Lemma 1 (b), or the description of S33590.)

(a) Contracting $L$ by $\theta$ with $\theta|_H=0$, $\theta(W_4)=1$ leaves $\sum_jc_j\theta(u_j)v_j=W_b$, so at least $B$ terms have $u_j\notin H$. A subspace missing $W_4$ extends to such an $H$, so any $|T|-B+1$ terms have $L$-factors spanning a space through $W_4$. $|T|=B$: one stabilizer state would be $\propto W_4$. $|T|=B+1\ge3$: no factor repeats, and three distinct factors lie in $\operatorname{span}\{u_1,W_4\}$, against Lemma 5. So $|T|\ge B+2$. The proof needs only $|T|\ge3$, so it also gives $P_0(4,3),P_0(4,4)\ge4$, consistent with [[S33594]]. Correct. The comparison with [[S32941]] is right: $\lceil\frac{14}{11}B\rceil\ge B+2$ for every $B\ge4$ (check $B=4,\dots,7$ directly, and $\frac3{11}B\ge2$ for $B\ge8$), while at $B=3$ it gives $4$. The card's remark that the computation card [[S0324]] already gives $\gamma(4,5)\ge5$, hence $\gamma(4,6)\ge5$, is accurate; the new content at these two cells is a hand proof.

(b) With $|T|=5$, $B=3$: any three factors span $W_4$. A repeated factor forces three factors into $\operatorname{span}\{u_1,W_4\}$, which holds one state besides $u_1$, so a triple spans a line. A dependent triple of pairwise distinct factors spans a plane through $W_4$ with three states. All $c_j\ne0$ (else $|T|\le4$). Sylvester on $\Lambda DM^{\mathsf T}=W_4W_b^{\mathsf T}$ gives $\operatorname{rank}\Lambda+\operatorname{rank}M\le6$. Some basis drawn from the $v_j$ spans $W_b$, so $\operatorname{rank}M\ge\chi(W_b)=3$. Correct.

(c) Pair product $2\cdot3$ at $(4,6)$; $P_0(4,5)\le P_0(4,3)+P_0(4,2)=4+2$ by subadditivity and symmetry ([[S33590]] (1), [[S33594]]). Correct.


## 2 S33862 (robust rank) and S33864 (Q4 implies S33596)

S33862: verdict Correct.
- (a) Both directions are the standard duality: $\psi\notin\operatorname{span}(M\setminus X)$ iff some $\eta$ kills $M\setminus X$ with $\eta(\psi)\ne0$. Multisets are counted with multiplicity throughout, and the argument respects that.
- (b) $(\mathbb 1\otimes\eta)$ gives $\sum_jc_j\eta(v_j)u_j=\eta(W_b)W_a$, so at least $\chi(W_a)=A$ indices have $\eta(v_j)\ne0$ ([[S0030]]). Zero coefficients $c_j$ do not matter.
- (c) Lower bound: $|M|<A-1$ is impossible (delete everything), and otherwise the remainder spans $\psi$. Upper bound: $A$ copies. $\lceil(2A-1)/2\rceil=A$. The odd projector maps $\operatorname{span}(M\setminus X)$ onto $\operatorname{span}(\Pi M\setminus\Pi X)$, and dropping members that project to $0$ keeps admissibility. Frame coverage: take $\eta=\langle e_i|$. This holds for every admissible $M$, not only odd ones, so the card's "for such an $M$" is harmless but unnecessary.
- (d) Rechecked. $u=W_3+|111\rangle$ and $w=W_3-|111\rangle$ are stabilizer states (support the odd plane of $\mathbb F_2^3$, values $1,1,1,\pm1$), and any two of $u,w,|111\rangle$ span $W_3$. For $\{\pi_{12},\pi_{34},\pi_{13},\pi_{24}\}$, deleting one member leaves a complementary pairing intact. Lower bound: project into $\mathcal O_4$; then three states with $W_4$ in every pairwise span are pairwise non-proportional and lie in $\operatorname{span}\{s_1,W_4\}$, against S33865.
- Description, block-local estimate: right once the family is projected into $\mathcal O_b$. Without the projection a member could contain $|0^b\rangle$, which every block shares, and then the span is not a direct sum. The projection keeps block-locality, so the estimate stands. Cosmetic: say "odd" there.

S33864: verdict Correct. It is one line: Fekete ([[S33590]] (2)) and S33862 (b) give $\lambda_0(2A-1)\ge\liminf_b\chi^{(A)}(W_b)/b$. The side claim in S33863 (a bound $\chi^{(A)}(W_b)\ge cAb$ gives Q18 at $j=0$ with constant $c/2$) is also right: $c\lceil a/2\rceil b\ge\frac c2ab$.

Format, for both reduction cards S33864 and S33870: `kind: reduction` is not a kind that `ledger/build.py` accepts. Its KINDS are definition, lemma, proposition, theorem, computation, conjecture, question, and the README says a reduction is "a theorem-kind card". On adoption use `kind: theorem`. The same slip occurs in other lines' cards (cards-11, -17, -30, -46).

On Q4 itself (no verdict, OPEN). In the analogous question for $A=2$, a family of size $B+2$, namely the pairs $\pi_k$ together with two stabilizer states that have the same junk part and frames differing on every pair, would give $\chi^{(2)}(W_b)\le B+2$. At $b=4$ such a family exists: $(\varepsilon,\sigma\odot\varepsilon)$ and $(-\varepsilon,\sigma\odot\varepsilon)$ with $\varepsilon=(1,1,-1,-1)$ give a second witness for $\chi^{(2)}(W_4)=4$. For $b\ge5$ it does not, at least with full support. The ratio $s'/s$ would be a full stabilizer function equal to $1$ on all odd strings of weight $\ge3$. But $e_i+\operatorname{span}\{e_j+e_k,e_l+e_m,e_j+e_l\}$ is a $3$-flat whose other seven points have weight $3$ or $5$. The plane rule on its planes through $e_i$ makes the ratio real at $e_i$, and the product rule then makes it $1$ there. So $s'\propto s$. So whether $\chi^{(A)}(W_b)-B$ stays bounded is already unclear at $A=2$.

## 3 S33860 (grouped form) and S33861 (barrier)

S33860: verdict Correct.
- (a) Regrouping is exact, $\chi(r_k)\le m_k$, the converse is right, and $p\le N_{a-1}$ holds after the odd projection (same citation fix as in 1.3).
- (b) $\alpha$ exists by contracting $R$ with $\eta(W_b)=1$. The columns of $\mathsf R-\alpha W_b^{\mathsf T}$ lie in $K$, and the rebasing into $H$ is right. $q+1\le\dim K+1\le p$ because $\operatorname{rank}\Lambda\ge1$.
- (c) First part: contract $L$ with $\theta$. Converse: independence of $W_b,\sigma_m$ gives $c\cdot\alpha'=1$ and $c\perp\kappa'_m$. If the $\kappa'_m$ span $K$, then $c\in K^\perp=\operatorname{im}\Lambda^{\mathsf T}$, so $c_k=\theta(\lambda_k)$ and $\theta(W_a)=c\cdot\alpha'=1$.
- Both examples check: $K=\mathbb C(1,-1,-2)$; $\frac14u+\frac34w+\frac12|111\rangle=W_3$; the rows $\frac12(W_b\pm Y),-Y$ follow from $\alpha=(\frac12,\frac12,0)$; for generic $Y$ any two of the three rows span $W_b$ and no single row does, so the LP value is $\frac32B$.

S33861: verdict Correct.
- $x_k=\chi(r_k)$ is a certificate by subadditivity.
- For the uniform generic configuration the constraints are exactly the $L$-hyperplane constraints, by S33860 (c).
- [[S33440]] (2) is the second-moment count $\#\{\lambda:\langle\beta|\lambda\rangle\ne0\}\ge(N_n/2^n)^2\big/\bigl(2N_n/(2^n(2^n+1))\bigr)=\frac{(2^n+1)N_n}{2^{n+1}}$, which I rederived.
- The constant certificate gives $\mathrm{LP}\le\frac{2^{n+1}}{2^n+1}B$.
- Scope (accurate as written): the barrier is for certificates that use the rank of $W_b$ alone. Ranks of other subspaces of $V_R$ escape it. For generic rows, $\chi(\operatorname{span}\{r_k:k\in S\})$ is huge, and the fake would be excluded at once by a bound of the form $\sum_{k\in S}\chi(r_k)\ge\chi(\operatorname{span}r_S)$. The card lists this escape ("actual ranks ... beyond subadditivity"), so no fix is needed.

## 4 S33867 (L5 outside one case), S33868, S33869, S33870

### 4.1 Lemma 7 = S33867: verdict Correct

Tools.
- (F1): the kernel of a nonzero evaluation is a plane of $V$, and three states in it would be dependent.
- (F2): $\lambda,\mu,W_4$ are independent, so they span $V$.
- (F3): a state in two w-pairs puts three states in $\operatorname{span}\{\lambda,W_4\}$. A common junk zero passes from $\lambda$ to $\mu\in\operatorname{span}\{\lambda,W_4\}$.

Small $j$.
- $j=0,1,3$: the counts $10<12$, $14<15$ and $20<21$ are right. At $j=1$ the only plane inside $E\cup\{\bar e_l\}$ is $P_l$, which misses $e_l$.
- $j=2$: the planes in $X$ are exactly $P_l,P_m,Q_{lm}$. The miss count $2p+4\ell+5q\le12$ with $p+\ell+q=5$ forces $p\ge4$. No w-pair type has both members inside $P_l$. The forced configuration (one state each on $P_l$ and $P_m$, two on $Q_{lm}$, one line $\{e_i,e_{i'}\}$) is right, and so is the final use of (F2).

$j=4$, $\dim K=2$.
- Full states share the junk vector $j_0$. Their ratio is real on $E$ by the plane rule on $R_i$, and has product $1$, because the ratio of two full stabilizer functions is again one (a product of $i^{l}$'s is $i^{l\oplus l'}(-1)^{ll'}$).
- So $\varepsilon\in\{\pm h_0,\dots,\pm h_3\}$. A dependent triple is a collinear triple of $\varepsilon$'s. An affine plane holds at most four of the $\varepsilon$'s.
- Four full states: $K=\varphi_0\odot\operatorname{span}\{h_j,h_k\}$, and its only short vectors are $\propto\varphi_0\odot(h_j\pm h_k)$.
- Three full states and a (D1) pair: a difference of two $\varepsilon$'s on two coordinates must sit on $\{a,b\}$ or $\{c,d\}$.
- All steps check.

$j=4$, $\dim K=1$.
- The type table of $(|N|,\text{misses})$ is right.
- (D3) case:
  - The other three states have $N\subseteq\{\bar e_4\}$. Two $R_4$-states would have to be a w-pair, and no w-pair type has $R$-supports.
  - In the sub-case with $R_4$: $y\in\{0,2\}$, and $|2+w|=1=|w|$ forces $w=-1$.
  - In the sub-case with three full states: the translation lemma holds. A translate of a right isosceles $3$-subset of $\mu_4$ lying in $\mu_4$ determines the square, so the translation is $0$. After it, the plane rule on $P_1$ and pigeonhole give the dependent triple.
- No (D3) pair: $|N|+\text{misses}\ge4$ for every non-full type, so there are at most three non-full states. Three would force $\{R_a,R_b,Q_{ab}\}$, and then $e_c$ is missed three times.

No gaps found. One remark that the file does not use: in the open case every plane $V_l=\{v:v(\bar e_l)=0\}$ through $W_4$ holds at most one state, because two states there would form a (D1) or (D3) pair. This is the cleanest form of "non-full states have disjoint junk zeros".

### 4.2 Well-posedness of S33868, S33869 and S33870

S33868 is well posed. By Lemma 7 a counterexample to L5 satisfies its three conditions, and a $V$ satisfying them is a counterexample. So "S33868 has a negative answer" is exactly L5. S33869 is well posed, and its Description is right: $P_0(4,6)=5$ would give $\lambda_0(4)\le\frac56$ and $\gamma(4,6)\le5<6$, against [[S0339]]; $P_0(4,5)=5$ gives only $\lambda_0(4)\le1$.

S33870: verdict Correct with fixes. The Statement is mathematically right: L5 together with S33866 (b) excludes a $5$-term decomposition, and S33866 (a), (c) supply $5\le P_0\le6$. But the front matter has the wrong polarity. The ledger README says that in `assumes` "a question means its positive answer", and the positive answer to S33868 is the existence of $V$, the opposite of the hypothesis. With `assumes: [S33868]` the graph records "existence of $V$ implies $P_0=6$", which is not what is proved. The fix: S33868 is now settled negatively (4.3 below). So S33870 should be deprecated with `superseded_by: S34161`, the unconditional theorem $P_0(4,5)=P_0(4,6)=6$ in `cards-49/`. Its History should note that the polarity of `assumes` was wrong. If the coordinator prefers to keep S33870, two repairs work: drop `assumes`/`concludes` and turn it into a plain theorem whose hypothesis sits inside its Statement (the Statement is already phrased that way), or point `assumes` at a positive-polarity question. Also `kind: reduction` becomes `kind: theorem` (Section 2).

### 4.3 S33868 settled: no such $V$ (PROVED), hence L5 in full

Theorem L5 (PROVED). No $3$-dimensional $V\subseteq\mathcal O_4$ with $W_4\in V$ contains five stabilizer states any three of which are linearly independent.

By S33867 (4.1) it suffices to treat the open case: $K:=V\cap\mathbb C^E=\mathbb CW_4$, $V$ vanishes at no point, at least $F\ge3$ states are full, w-pairs are only of type (D2), and each plane $V_l=\{v:v(\bar e_l)=0\}$ holds at most one state.

Step 0 (full states with given junk). Normalise a full state $\lambda$ to values in $\mu_4=\{\pm1,\pm i\}$ and write $\lambda=i^h$. It is a stabilizer state iff $h\bmod2$ is affine and $h-(h\bmod2)$ is twice a quadratic function, i.e. iff (a) on each $P_l$, $\lambda(\bar e_l)\big/\prod_{i\ne l}\lambda(e_i)\in\{\pm1\}$ (the plane rule; the $e_i$ are an affine basis, so these four rules say that $h\bmod2$ is affine), and (b) $\prod_{x\in O_4}\lambda(x)=1$ (the sum of a quadratic function over $\mathrm{AG}(3,2)$ is even, and an affine $0/1$ function has $0$, $4$ or $8$ ones). Put $p=\prod_i\lambda(e_i)$, $r_l=\lambda(\bar e_l)$, $R=\prod_lr_l$. Then (a) says $\lambda(e_l)=\varepsilon_l\,p/r_l$ with $\varepsilon_l=\pm1$. Taking the product, $p=(\prod\varepsilon_l)/R$, while (b) says $pR=1$. Hence:

(0) The full stabilizer states with junk part exactly $r\in\mu_4^{\bar E}$ are the vectors with frame $\varepsilon\odot\omega_r$, where $\omega_r(l)=1/(R\,r_l)$ and $\varepsilon$ ranges over the $8$ sign vectors with $\prod\varepsilon_l=1$.

(Check: $r=\mathbf 1$ gives the real states $(\varepsilon,\mathbf 1)$ with $\prod\varepsilon_l=1$, as the product rule requires.)

Step 1 (lines through $w=[W_4]$). The junk map $v\mapsto v|_{\bar E}$ has kernel $K=\mathbb CW_4$, so its image $J_V$ is $2$-dimensional, and the lines of $\mathbb P(V)$ through $w$ correspond to the points of $\mathbb P(J_V)$.
- Each line through $w$ holds at most two states, and two only as a (D2) pair (S33865).
- A state is full iff its junk part has full support (a flat containing $\bar E$ is $O_4$), and then the junk part is a *phase vector*: all entries nonzero, in one coset $c\mu_4$.
- A non-full state lies on a line whose junk vector vanishes somewhere.

Step 2 (shape of $J_V$). Lemma A (PROVED). If a $2$-dimensional $J\subseteq\mathbb C^4$ holds three pairwise non-proportional phase vectors, then $J=\operatorname{span}\{g\odot\mathbf 1_S,g\odot\mathbf 1_{S^c}\}$ for a phase vector $g\in\mu_4^4$ and some $\emptyset\ne S\subsetneq[4]$. Its phase vectors are then exactly $g\odot(\mathbf 1_S+\beta\mathbf 1_{S^c})$ with $\beta\in\mu_4$, up to scale.

Proof. Let $g,g'$ be two of the three, scaled into $\mu_4^4$, and $q=g'/g\in\mu_4^4$, which is not constant. A third is $xg+yg'$ with $xy\ne0$, so $x+yq_l\in c\mu_4$ for all $l$. Suppose $q$ took three values. Then the similarity $z\mapsto x+yz$ would map three vertices of the square $\mu_4$ into the square $c\mu_4$. Three vertices determine a square (the fourth vertex is $v_1+v_3-v_2$, with $v_2$ the right-angle vertex), so the similarity maps $\mu_4$ onto $c\mu_4$ and centre to centre, giving $x=0$. So $q$ takes exactly two values, on $S$ and on $S^c$, and $J$ is as claimed. A vector $ag\odot\mathbf 1_S+bg\odot\mathbf 1_{S^c}$ with $ab\ne0$ is a phase vector iff $b/a\in\mu_4$. $\square$

Lemma B (PROVED). In the open case, $J_V$ has the form of Lemma A.

Proof. The $F\ge3$ full states occupy at least two lines through $w$.
- If they occupy three or more lines, their junk parts give three pairwise non-proportional phase vectors in $J_V$: apply Lemma A.
- Otherwise they occupy exactly two lines, and at least one of them carries a (D2) pair. A diagonal Clifford $(-1)^q$ fixing $W_4$ moves that pair to $\{\mathbf 1_{O_4},\ \mathbf 1_E-\mathbf 1_{\bar E}\}$ (S33868 Description), so $\mathbf 1_E,\mathbf 1_{\bar E}\in V$.
  - Two (D2) pairs and one non-full state. The second pair is $\{\mathbf 1_E\pm\sigma'\}$ with $\sigma'$ an even sign vector, $\sigma'\ne\pm\mathbf 1$. So $V=\mathbb C\mathbf 1_E\oplus\operatorname{span}\{\mathbf 1_{\bar E},\sigma'\}$ and every state of $V$ has constant frame. The non-full state therefore has frame $0$: a nonzero constant frame would put $E$ in its support, and the hull of $E$ is $O_4$. It lies in $\operatorname{span}\{\mathbf 1_{T},\mathbf 1_{T^c}\}$, where $\sigma'=\mathbf 1-2\mathbf 1_T$ and $|T|=2$, so it is $\propto\mathbf 1_T$ or $\propto\mathbf 1_{T^c}$. But $\mathbf 1_{O_4}-(\mathbf 1_E+\sigma')=2\mathbf 1_T$ and $\mathbf 1_{O_4}-(\mathbf 1_E-\sigma')=2\mathbf 1_{T^c}$: a dependent triple.
  - One pair, one more full state $\lambda=(f,r)$ with $r\in\mu_4^4$, and two non-full states $\nu_k=\lambda+x_k\mathbf 1_E+y_k\mathbf 1_{\bar E}$. The coefficient of $\lambda$ is nonzero, since $\operatorname{span}\{\mathbf 1_E,\mathbf 1_{\bar E}\}$ holds only the pair. Then $N(\nu_k)=r^{-1}(\zeta_k)$ with $\zeta_k=-y_k\in\mu_4$, and $\zeta_1\ne\zeta_2$. The nonzero junk values $r_l-\zeta_k$ of $\nu_k$ share one modulus. Among $\zeta(i-1)$, $-2\zeta$, $\zeta(-i-1)$ that means either all $r_l\in\{\pm i\zeta_k\}$ off $N(\nu_k)$, or all $r_l=-\zeta_k$ there. The two possible relations between $\zeta_1$ and $\zeta_2$ both give $N(\nu_1)\sqcup N(\nu_2)=\bar E$:
    - $\zeta_2=-\zeta_1$: the value $r=\zeta_2$ on $N(\nu_2)$ forces the second option for $\nu_1$, so $r=\zeta_2$ on all of $\bar E\setminus N(\nu_1)$.
    - $\zeta_2=\pm i\zeta_1$: the value $r=\zeta_2$ on $N(\nu_2)$ rules out the second option for $\nu_1$, and symmetrically for $\nu_2$. So off $N(\nu_1)$ we have $r\in\{\pm i\zeta_1\}$, and off $N(\nu_2)$ we have $r\in\{\pm i\zeta_2\}=\{\pm\zeta_1\}$, and no $l$ lies off both.

  So $r$ is two-valued and $J_V=\operatorname{span}\{\mathbf 1_{\bar E},r\}=\operatorname{span}\{\mathbf 1_{N(\nu_1)},\mathbf 1_{N(\nu_2)}\}$, which is the form of Lemma A with $g=\mathbf 1$. $\square$

Step 3 (coordinates and pictures). Fix $g\in\mu_4^4$ and $S$ as in Lemma B. Put $g_S=g\odot\mathbf 1_S$ and $s'=|S^c|$. Choose frames $\varphi_S,\varphi_{S^c}$ with $(\varphi_S,g_S),(\varphi_{S^c},g_{S^c})\in V$, and write $[t,a,b]=tW_4+a(\varphi_S,g_S)+b(\varphi_{S^c},g_{S^c})$.

The states then take three forms.
- A full state is $[t_\beta,1,\beta]$ with $\beta\in\mu_4$ (Lemma A). Its junk is exactly $r^\beta=g\odot(\mathbf 1_S+\beta\mathbf 1_{S^c})\in\mu_4^4$, with $R=G\beta^{s'}$ where $G=\prod g$. By (0) its frame is $\varepsilon_\beta\odot\omega_\beta$, where $$\omega_\beta(l)=u_l\,\beta^{-m_l},\qquad u_l=\frac1{Gg_l}\in\mu_4,\qquad m_l=s'+[l\in S^c].$$
- A non-full state has junk vanishing somewhere, so it is $\nu_0=[t_0,1,0]$ (junk $g_S$, $N=S^c$) or $\nu_\infty=[t_\infty,0,1]$ (junk $g_{S^c}$, $N=S$).
- There is at most one state of each non-full kind, by the $V_l$ rule.

Dependence. Send $[t,1,\beta]\mapsto(\beta,t)\in\mathbb C^2$, and send $\nu_\infty$ to the direction of slope $t_\infty$.
- Three states are dependent iff the corresponding points are collinear: $\det$ of the rows $(t_k,1,\beta_k)$, and for $\nu_\infty$ the row $(t_\infty,0,1)$ gives $t_1-t_2=t_\infty(\beta_1-\beta_2)$.
- A (D2) pair is two states with the same $\beta$. Their frames differ by $(t-t')\mathbf 1_E$, which has no zero entry, so $\varepsilon'_\beta=-\varepsilon_\beta$.

Picture $l$. The shear $(\beta,t)\mapsto(\beta,t+\varphi_S(l)+\beta\varphi_{S^c}(l))$ sends each state $[t,1,\beta]$ to $(\beta,v(e_l))$ and the slope $t_\infty$ to $\nu_\infty(e_l)$. In picture $l$, therefore:
- the full state at $\beta$ sits at $\bigl(\beta,\ \varepsilon_\beta(l)u_l\beta^{-m_l}\bigr)$, and the members of a (D2) pair sit at opposite heights;
- $\nu_0$ sits at $(0,\nu_0(e_l))$;
- $\nu_\infty$ is the slope $\nu_\infty(e_l)$.

Dependence is collinearity in any one picture.

Symmetry. Since $g\odot(\mathbf 1_S+\beta\mathbf 1_{S^c})=\beta\,g\odot(\mathbf 1_{S^c}+\beta^{-1}\mathbf 1_S)$, exchanging $S\leftrightarrow S^c$ (with $\beta\leftrightarrow\beta^{-1}$, $\nu_0\leftrightarrow\nu_\infty$, $s'\leftrightarrow4-s'$) changes nothing. So assume $s'\in\{1,2\}$.

Step 4 (the count).

(4a) There is a frame index with $m_l=2$: $l\in S^c$ if $s'=1$, and $l\in S$ if $s'=2$. There the full states sit at heights $\pm u_l$, because $\beta^{-2}=\pm1$. Three at one height are collinear, and a (D2) pair takes both heights. So $F\le4$, and at least one of $\nu_0,\nu_\infty$ is present.

(4b) Supports, from the list of flats. A flat meeting $\bar E$ in exactly three points $\{\bar e_i:i\ne l\}$ is $R_l$. One meeting it in exactly $\{\bar e_i,\bar e_j\}$ is that line or $Q_{ij}$. One meeting it in exactly $\{\bar e_l\}$ is the point $\bar e_l$, a line $\{e_i,\bar e_l\}$, or $P_l$. So the frame support of $\nu_0$ lies in $\{e_i:i\in S\}$ when $|S|=2$, and is $\{e_l\}$ when $S^c=\{l\}$. The same holds for $\nu_\infty$ with $S,S^c$ exchanged.

(4c) $s'=2$.
- In picture $l\in S^c$ ($m_l=3$, so $\beta^{-3}=\beta$) the full states lie on the two lines $y=\pm u_l\beta$ through the origin, and the members of a (D2) pair lie on different lines. If $\nu_0$ is present, then $\nu_0(e_l)=0$ by (4b), so it sits at the origin. Since $F\ge3$, two full states at distinct $\beta$ share a line, and with $\nu_0$ they form a dependent triple.
- In picture $l\in S$ ($m_l=2$), if $\nu_\infty$ is present then $\nu_\infty(e_l)=0$, so its slope is horizontal. Two full states share a height, and with $\nu_\infty$ they form a dependent triple.
- So neither non-full state exists, against (4a).

(4d) $s'=1$, say $S^c=\{4\}$, so $m_1=m_2=m_3=1$ and $m_4=2$.

$\nu_0$ is absent. It is supported on $R_4$, so $\nu_0(e_l)=0$ for $l\le3$ and in picture $l\le3$ it sits at the origin. Full states at $\beta_1\ne\beta_2$ lie on a line through the origin iff $\varepsilon_{\beta_1}(l)\beta_1^{-2}=\varepsilon_{\beta_2}(l)\beta_2^{-2}$. The sign $\varepsilon_\beta(l)\beta^2\in\{\pm1\}$ is opposite on the two members of a (D2) pair, so among $F\ge3$ full states two at distinct $\beta$ share it. Hence $F=4$ and $\nu_\infty$ is present (4a).

$\nu_\infty$ is the line state on $\{e_4,\bar e_4\}$. In picture $4$ two full states sit at each height $\pm u_4$, so $\nu_\infty(e_4)\ne0$ (a horizontal slope would complete a collinear triple). By (4b), $\nu_\infty$ is then supported on $\{e_4,\bar e_4\}$, so $\nu_\infty(e_l)=0$ for $l\le3$.

Consequence for pictures $l\le3$: $\nu_\infty$ is horizontal there and the heights are $\varepsilon_\beta(l)u_l/\beta$. Two full states at distinct $\beta$ have equal height iff they sit at $\beta$ and $-\beta$ with opposite signs. This gives two constraints:
- (i) No (D2) pair sits opposite another full state. The pair takes both heights $\pm u_l/\beta$, and the full state at $-\beta$ takes one of them.
- (ii) If singles sit at $\beta$ and $-\beta$, then $\varepsilon_{-\beta}(l)=\varepsilon_\beta(l)$ for $l\le3$, hence also for $l=4$ (the product is $1$).

The four full states are one of: two (D2) pairs (excluded in Lemma B), a pair and two singles, or four singles at $B=\mu_4$.
- Pair at $\beta_0$, singles at $\beta_1,\beta_2$. Three points of $\mu_4$ contain an antipodal pair, which by (i) avoids $\beta_0$, so $\beta_2=-\beta_1$. By (ii) the two singles have equal heights $\varepsilon(4)u_4\beta_1^{2}$ in picture $4$, and one member of the pair has that height too. That is three collinear states.
- $B=\mu_4$. By (ii), $\varepsilon_\beta=\varepsilon_{-\beta}$ for all $\beta$. In picture $4$ the heights are $u_4\varepsilon_1(4)$ at $\beta=\pm1$ and $-u_4\varepsilon_i(4)$ at $\beta=\pm i$. To avoid four at one height, $\varepsilon_i(4)=\varepsilon_1(4)=:e$, so $\varepsilon_\beta(4)\beta^{-2}=e\beta^2$ on $\mu_4$. Now use affineness. For each $l$, $\varepsilon_\beta(l)u_l\beta^{-m_l}-t_\beta=\varphi_S(l)+\beta\varphi_{S^c}(l)$ is affine in $\beta$, so $D(\beta)=u_1\varepsilon_\beta(1)\beta^{-1}-u_4\varepsilon_\beta(4)\beta^{-2}$ is affine on $\mu_4$. Its components at $\beta^2$ and $\beta^3$ therefore vanish. But $\varepsilon_\beta(1)=a+b\beta^2$ is even, so the first term is $u_1(a\beta^3+b\beta)$, and the second is $u_4e\beta^2$. The $\beta^2$-component of $D$ is $-u_4e\ne0$, a contradiction.

(4e) $s'=3$ is $s'=1$ after the symmetry of Step 3. All cases are excluded, so L5 holds. $\square$

Corollary (PROVED). $P_0(4,5)=P_0(4,6)=6$. A $5$-term product decomposition at $b\in\{5,6\}$ would give a counterexample to L5 by S33866 (b); then use S33866 (a) and (c). So S33869 has answer yes, and S33868 has answer no. In the product class, the cell $(4,6)$ satisfies S0339 with equality ($P_0=ab/4=6$). $\gamma(4,6)$ itself stays open in $\{5,6\}$.

Consistency checks.
- Line 41's calibration space $\{(p,p,q,q;r,r,s,s):p-q+i(r-s)=0\}$ has $J_V=\operatorname{span}\{\mathbf 1_{12},\mathbf 1_{34}\}$ and $s'=2$. It carries a (D2) pair at $\beta=1$, singles at $\beta=\pm i$, and both $\nu_0$ ($Q_{12}$) and $\nu_\infty$ ($Q_{34}$).
- (4c) predicts dependent triples through $\nu_0$ and $\nu_\infty$. Directly: $i\mathbf 1_{O_4}+(1,1,-i,-i;-1,-1,-i,-i)=(1+i)(1,1,0,0;i,i,0,0)$ and $\mathbf 1_{O_4}-(1,1,i,i;1,1,-i,-i)=(1-i)(0,0,1,1;0,0,i,i)$, as predicted.
- The example in (0), $(-i,-i,-i,-1;1,1,1,i)$ (junk $r^{i}$ with $g=\mathbf 1$, $S=\{1,2,3\}$), satisfies the plane rule on all four $P_l$ and has product $1$.

## Hand-back

Referee line 49 on line 41. Everything is by hand; `ledger/` is untouched. Fix ids used: S34160 and S34161 (S34162–S34189 free).

Verdicts:
- S33865 ($15$ two-term decompositions of $W_4$; a plane through $W_4$ holds at most $2$ states): Correct. Every case was rechecked, including "no further states". Cosmetic: in the Description, "same weight-three support $J$" should read "same weight-three points $J$ in the supports".
- S33866 ($P_0(4,b)\ge B+2$; general position at $b=5,6$; $\le6$): Correct. Cosmetic: the odd-sector reduction cited as "[[S33590]] (b)" is line 32, Lemma 1 (b); the card S33590 has no part (b).
- S33862 (robust rank; $\chi^{(2)}(W_3)=3$, $\chi^{(2)}(W_4)=4$): Correct. Cosmetic: the block-local estimate needs the family projected to odd states (with $|0^b\rangle$ in a support the span is not a direct sum).
- S33864 (Q4 implies S33596): Correct. Format: `kind: reduction` is not a valid kind in `build.py`; use `kind: theorem`. The same holds for S33870.
- S33860 (grouped form, Gale duality for generic rows): Correct.
- S33861 (LP barrier $<\frac{2^a}{2^{a-1}+1}B$): Correct, scope as stated.
- S33867 (L5 outside one case): Correct.
- S33868: well posed, and its answer is no. PROVED in 49, Section 4.3, now card S34160. Suggest `status: refuted` (its positive answer is false), with Evidence pointing to S34160.
- S33869: well posed; answered yes by S34161.
- S33870: Correct with fixes. The Statement is right, but `assumes: [S33868]` has the wrong polarity, since the README reads a question in `assumes` as its positive answer. Deprecate it with `superseded_by: S34161`.

Fix cards (`cards-49/`):
- S34160 (theorem, proved): L5. No $3$-dimensional $V\ni W_4$ in $\mathcal O_4$ holds five stabilizer states in general position.
- S34161 (theorem, proved): $P_0(4,5)=P_0(4,6)=6$. This is S0339 in the product class at the open cell $(4,6)$; $\gamma(4,6)$ stays in $\{5,6\}$.

Q4/S33863 remains OPEN. Even for $A=2$ it is unclear whether $\chi^{(2)}(W_b)-B$ stays bounded (Section 2).
