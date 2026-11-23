# Referee 13: line 11 (higher layers), round 54

Status: DONE. **No counterexample; all five cards hold.** S36130, S36131, S36133, S36134 Correct (one citation fix, one wording fix, one route-file fix). S36132 Correct with fixes (Description and route-file wording only). The layer-$k$ results stand: $\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ge|a|-\frac12\max a-E_k(m)$, $\chi(D^n_k)\ge(1-\frac1{2k})n-O(k+\sqrt{n\log n})$, $\chi(D^n_k)\ge\max(k,n-k)-582\sqrt{n\log_2(32n)}$ for $\sqrt n\le k\le n-\sqrt n$; all NORM-BASED through [[S2303]](2). The method-limit claim holds only in a precise form (F3). No corrected card needed; ids S36210-S36239 unused.

Referee of `11-higher-layers.md` and cards S36130-S36134 (`cards-11/`). I did not write the work. Pure reasoning, no Bash, no numerics beyond hand arithmetic. Every verdict below rests on a line-by-line re-derivation written out here.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave2.md`; `02-exact-cancellation.md` in full; referees `06-referee-02.md` and `07-referee-02b.md` in full; `11-higher-layers.md` in full; the five cards in `cards-11/`.
- [[S2303]] (statement: (2) needs a nonzero $g$ that is a combination of $s\ge1$ phases $i^{m_j\cdot x+2q_j}$; $\mathcal B$ nondecreasing); `round53-pg/cards-09/S35500`; [[S34250]], [[S0373]] (cards); INDEX rows of [[S0030]], [[S0311]], [[S0314]], [[S0316]], [[S0304]], [[S33065]], [[S33280]], [[S33282]], [[S33530]], [[S33534]], [[S33801]], [[S34130]], [[S4103]].

## 1 Verdicts per card

### S36130 (Lemma A, the $k$-block move): Correct, one citation fix

Conventions: $Q=\alpha X^vZ^w$ Hermitian, $Q|x\rangle=\alpha(-1)^{w\cdot x}|x+v\rangle$, so $Q\Psi_a$ lives on $O_a+v$. $\Pi=\frac12(I-\lambda Q)$; for $t\in T_{Q,\lambda}$, $\Pi t=\frac12(t-\lambda^2t)=0$. Pauli projectors and computational bras send stabilizer states to stabilizer states or $0$.

(a) Signs checked. For $x\in O_a$, $|(x+v)_{B_j}|\equiv1+|v\cap B_j|\equiv0\pmod2$, so $Z_{B_j}Q\Psi_a=+Q\Psi_a$ and $(I-Z_{B_j})Q\Psi_a=0$; $Z_{B_j}\Psi_a=-\Psi_a$, so $\frac12(I-Z_{B_j})\Psi_a=\Psi_a$. Hence $\frac12(I-Z_{B_j})\Pi\Psi_a=\frac12\Psi_a-\frac\lambda4(I-Z_{B_j})Q\Psi_a=\frac12\Psi_a$: the target is kept up to the scalar $\frac12$. $Z_{B_j}$ need not commute with $Q$, and the argument does not need it to. The map kills $T_{Q,\lambda}$ and sends the rest to $\le|T|-|T_{Q,\lambda}|$ stabilizer states spanning $\Psi_a$. With $\lambda=1$ and $Q$ a common stabilizer, this is the brief's $\frac12(I-Z_B)\frac12(I-Q)$, and it kills $t$ (and $u$). Correct.

(b) $S'\subseteq v\cap B_j$, $|S'|=2$: $|x_{S'}|\le1$ for $x\in O_a$, so $(x+v)_{S'}=x_{S'}+11\ne00$ and $\langle0_{S'}|Q\Psi_a=0$; $\langle0_{S'}|\Psi_a=\Psi_{a-2e_j}$ (block $j$ loses two qubits, weight one stays in the rest; $0$ if $a_j=2$). So $\langle0_{S'}|\Pi\Psi_a=\frac12\Psi_{a-2e_j}$. Correct, with $\Gamma=0$ at a zero entry.

(c) [[S34250]](a) gives, for $v\in\mathrm{Inv}\,\psi_{tu}\setminus0$, a signed Pauli $Q$ with $X$-part $v$, $Qt=t$, $Qu=u$; $Q^2t=t$ forces $Q^2=I$, so $Q$ is Hermitian. If $v$ had an odd block, (a) with $t\in T_{Q,1}$ gives $\Gamma_k(a)=|T|\ge1+\Gamma_k(a)$: impossible. So $v$ is block-even and nonzero, some $|v\cap B_j|\ge2$ (hence $a_j\ge2$), and (b) with $\{t,u\}\subseteq T_{Q,1}$ gives $\Gamma_k(a)\ge2+\Gamma_k(a-2e_j)$. Correct. Independent route: [[S0316]] makes every term a $Z_{B_j}$-eigenvector, so $V_t$ is block-even and $v\in\mathrm{Inv}\subseteq V_t$ is block-even; the two arguments agree.

(d) $\langle e_i|_{B_j}\Psi_a=\Psi_{a_{-j}}$. Correct.

Cross-checks. At $k=1$, (c) says no two terms of an optimal decomposition of $W_m$ share a signed non-diagonal stabilizer with the same sign. This is exactly [[S33065]] at excess $K=0$ (refereed), and is consistent with [[S33530]], [[S33534]]. Pairing decompositions have pairwise disjoint supports (no partners). In $W_4=\frac12(u+f)$, $D_v(f/u)=i^{|v|}(-1)^{x\cdot v}$ on odd $x$ is constant only for $v\in\{0,1111\}$, with value $i^4(-1)^{1}=-1$: $\mathrm{Inv}=0$. Re-checked: $X^{1111}f=-f$ ($i^{4-|x|}=-i^{|x|}$ for odd $|x|$), so in $W_4^{\otimes3}$ the move reads $8\ge4+\Gamma_3(2,4,4)=4+\gamma(4,4)=8$, tight. $\gamma(3,3)=3<4=2+\gamma(1,3)=2+\gamma(3,1)$ forces $\mathrm{Inv}=0$ for every pair, which referee 07 verified on both optimal decompositions. $\gamma(3,6)=5$ predicts that every partner pair of an optimal decomposition of $W_3\otimes W_6$ has $v\cap B_2=\emptyset$ ($2+\gamma(3,4)=6>5$), sharper than referee 07's "$|v\cap B_2|\le1$" and consistent with [[S0365]] (drop on the right equal to 1).

Threshold claim ($k=2$, $32(K-1)\to8(K-1)$). Line 02 used "no common Pauli of $X$-weight $\ge3$", i.e. $r=2$ and $s=2^{c+3}(K-1)=32(K-1)$ at $c=2$. With "lonely" meaning $\mathrm{Inv}\,\psi_{tu}=0$ for all $u$ with $F_{tu}\ne\emptyset$, $r=0$ and $s=2^{c+1}(K-1)=8(K-1)$. That is a valid bound for any decomposition. It replaces line 02's threshold in the induction because, in an optimal decomposition, every pair with $\mathrm{Inv}\ne0$ gives a move by (c). Correct as stated in S36131's Description.

Fix F1 (citation). The route file cites [[S0373]] item 1 for "Pauli projectors ... map stabilizer states to stabilizer states or 0". S0373 item 1 covers computational slices only. The Pauli-projector fact is standard (it is the mechanism of [[S0316]]; referee 06, Section 1.4, re-proves it). Cite it as such.

### S36131 (Lemma B, Lemma C; block and Dicke forms): Correct, one wording fix

**Lemma B** ($w\ge2$, all vectors of $U$ of weight $\le w$ $\Rightarrow\dim U\le2w-2$). Let $d=\dim U$ and $m$ = support size. Each support coordinate is a nonzero functional on $U$, equal to $1$ on $2^{d-1}$ vectors, so $m2^{d-1}=\sum_{v\in U}|v|\le w(2^d-1)<w2^d$, i.e. $m\le2w-1$. Always $d\le m$ ($U$ embeds in $\mathbb F_2^{\mathrm{supp}}$). If $d=m$, $U$ is all of $\mathbb F_2^{\mathrm{supp}}$, contains $\mathbf 1$, so $m\le w$ and $d\le w\le2w-2$. Otherwise $d\le m-1\le2w-2$. Correct; sharp at $w=2$ ($\mathrm{span}(e_1,e_2)$). At $w=2$ it is line 02's Lemma 1.

**Lemma C** (invariance bound $r$ as a parameter). I re-derived each step against line 02's Theorem 4 (confirmed by both referees) with $r$ in place of $2$.
- Division. $t$ is nowhere zero on $A_t\supseteq W$, so $c_t+\sum_{u\ne t}c_u\psi_{tu}\mathbf 1_{P_u}=0$ on $W$, $P_u=A_u\cap W=F_{tu}\cap W$. $K\ge2$ since $c_t\ne0$, $W\ne\emptyset$. $P_u$ is cut out of $F_{tu}$ by the $c$ equations cutting $W$ out of $A_t$, so its codimension in $F_{tu}$ is $c_u\le c$.
- Piece invariance. For $v\in\mathrm{Inv}(\psi|_P)$ with base point $p\in P$: $\kappa_v=1$ and $\beta(v,\cdot)|_{V_P}=0$; the map $v\mapsto\beta(v,\cdot)|_{V_F}\in\mathrm{Ann}(V_P)$ (dimension $c_u$) has kernel in $\mathrm{Inv}\,\psi$. So $\dim\mathrm{Inv}(\psi|_P)\le r+c$. Then $\kappa$ is a $\pm1$ character on $\mathrm{rad}(\psi|_P)$ with kernel $\mathrm{Inv}(\psi|_P)$, so $\dim\mathrm{rad}\le r+c+1$.
- Transform. $|\hat g_u(\xi)|^2=2^{\dim P}\sum_{v\in\mathrm{rad}}\kappa_v(-1)^{\xi\cdot v}$ vanishes off a coset of $\mathrm{rad}^\perp$. So $\hat g_u$ is a stabilizer function of support codimension $\dim\mathrm{rad}\le r+c+1$, i.e. a combination of $\le2^{r+c+1}$ full-support $\mathbb Z_4$-quadratic phases.
- Count. $-c_t2^D\delta_0\ne0$ is a combination of $\le s=2^{c+r+1}(K-1)$ such phases on $\mathbb F_2^D$: the hypothesis of [[S2303]](2) exactly (fewer phases are fine, $\mathcal B$ nondecreasing). So $1\ge2^D/\mathcal B(s)$ and $D\le12\sqrt{s\log_2(2s)}$.

Correct. Referee 07's test (iv) carries over unchanged: inverting the transform of a full-support decomposition of $\delta_0$ gives a lonely term with $\mathrm{rad}=0$ on every piece. So Lemma C is sharp in form at every $r$ and fails only if S2303(2) fails.

**(a) Block form.** An information set $I$ with $|I|=d_t\ge k+1$ has two coordinates $c_1,c_2$ in one block (pigeonhole over $k$ blocks). $W=A_t\cap\{x_{c_1}=x_{c_2}=1\}$ is nonempty of codimension exactly $2$ (the projection to $\mathbb F_2^I$ is bijective). It carries block weight $\ge2$, so $\Psi_a|_W=0$. "No partner" gives $r=0$, $s=8(K-1)$, and $d_t\le2+12\sqrt{8(K-1)\log_2(16(K-1))}\le D(K)$ (monotone in $K$). At $K=1$ no such term exists (Lemma C forces $K\ge2$), matching the card's $\max(k,\cdot)$: a one-term $\Psi_a$ has all $a_j\le2$ and $d_t\le k$. Optimality is indeed not used, only $c_t\ne0$. Correct.

**(b) Dicke form.** $|\tau|=k+1$, $\tau\subseteq I$; $W=A_t\cap\{x_\tau=\mathbf 1\}$ has codimension $k+1$ and weights $\ge k+1$, so $\delta_{n,k}|_W=0$. By [[S34250]](a), "no shared signed Pauli of $X$-weight $\ge k+1$" means every vector of $\mathrm{Inv}\,\psi_{tu}$ has weight $\le k$, and Lemma B ($w=k\ge2$) gives $r=2k-2$. Then $s=2^{(k+1)+(2k-2)+1}(K-1)=2^{3k}(K-1)$ and $2s=2^{3k+1}(K-1)$, so $d_t\le k+1+12\sqrt{2^{3k}K\log_2(2^{3k+1}K)}$. At $k=2$ this is $3+12\sqrt{64K\log_2(128K)}=D_2(K)$ of line 02. Correct. Only the SKETCH of 1.8 uses (b).

Fix F2 (Statement wording, before adoption). Define $\mathrm{Inv}_{tu}$ with $v\in V_{F_{tu}}$, the direction space. The present "$\{v:(u/t)(y+v)=(u/t)(y)\ \forall y\in F_{tu}\}$" only implies it, through the requirement that the left side be defined.

### Lemma D (reach with $k-1$ blocks fixed; no card): Correct

$\beta_\iota=\bigotimes_{j\ne w}\langle e_{i_j}|_{B_j}$ sends $\Psi_a$ to $W_{a_w}$ (it selects $x_{B_j}=e_{i_j}$, $j\ne w$; weight one remains on $B_w$). It sends each term to a stabilizer state or $0$, nonzero only if $A_t$ realises $\iota$. So at least $\chi(W_{a_w})=\lceil a_w/2\rceil$ terms realise each $\iota$ ([[S0030]]). Double counting gives $\lceil a_w/2\rceil\prod_{j\ne w}a_j\le\sum_tP(t)$. Spanning suffices; optimality is not used.

AM-GM count, induction on $r$. $r=1$: the $e_i$ are affinely independent ($e_i+e_1$, $i\ne1$, are linearly independent), so a flat of dimension $\le d$ holds at most $d+1$ of them. $r\ge2$: let $e=\dim\pi(A)\le d$ for $\pi$ the projection to $C_r$. At most $e+1$ of the $e_i$ lie in $\pi(A)$. Each fibre over such a point has dimension $\le d-e$, and its projection to the other $r-1$ blocks realises $\le(\frac{d-e+r-1}{r-1})^{r-1}$ tuples (induction; monotone in the dimension). The $r$ numbers $e+1$ and $r-1$ copies of $\frac{d-e+r-1}{r-1}$ sum to $d+r$, so AM-GM gives the product $\le(\frac{d+r}r)^r$. With $r=k-1$, the projection of $A_t$ to $\bigcup_{j\ne w}B_j$ has dimension $\le d_t$. Correct. It equals [[S35500]](a),(b) specialised to $\Psi_a$, reproved in full, so S36132 does not depend on the unrefereed S35500.

### S36132 (Theorem E): Correct with fixes (Description and route-file wording only)

Induction structure. Fix $m$. $P(k)$: $\Gamma_k(a)\ge\Phi_k(a)$ for all $a\in\{1..m\}^k$. $P(1)$ is $\lceil a/2\rceil\ge a/2$. For $k\ge2$, assume $P(k-1)$ and run strong induction on $|a|$. Case A uses only $P(k-1)$ at the same $m$. Case B uses $P(k)$ at $|a'|=|a|-2$ with $a'\in\{1..m\}^k$. No base case is missing: all-ones $a$ falls in Case A ($1\le\theta_k$). Sound.

Case A ($a_{j_0}\le\theta_k$, $j_0\ne j^*$). $M(a_{-j_0})=M$ because $j^*$ is kept. $\Gamma_k(a)\ge\Gamma_{k-1}(a_{-j_0})\ge|a|-a_{j_0}-\frac12M-E_{k-1}=\Phi_k(a)+\theta_k-a_{j_0}\ge\Phi_k(a)$. Correct. Ties for the maximum are harmless.

Case B, the threshold chain. $T$ is optimal: $K=\Gamma_k(a)$ terms, non-proportional, nonzero coefficients. Assume $K<\Phi_k(a)$.
- $\Phi_k\le kM-\frac12M$ (as $E_k\ge0$), so $K<(k-\frac12)M\le(k-\frac12)m$.
- If every $d_t\le\max(k,D(K))\le k+D(K)-1$ (true since $D\ge1$, $k\ge1$), then $\frac{d_t+k-1}{k-1}\le2+\frac{D(K)}{k-1}$.
- Lemma D with $w=j^*$ gives $\frac12M\prod_{j\ne j^*}a_j\le\lceil M/2\rceil\prod\le K(2+\frac{D(K)}{k-1})^{k-1}$.
- $D$ is increasing and $1\le K<(k-\frac12)m$, so the right side is $<(k-\frac12)M(2+\frac{D((k-\frac12)m)}{k-1})^{k-1}$. Hence $\prod_{j\ne j^*}a_j<(2k-1)(\cdots)^{k-1}=\theta_k^{k-1}$.
- This contradicts $a_j>\theta_k$ for the $k-1$ indices $j\ne j^*$.
So some term has $d_t>\max(k,D(K))$, i.e. $d_t\ge k+1$ and $d_t>D(K)$, and Lemma C(a) (contrapositive) gives a partner. Every inequality goes the stated way.

Case B, the move. Lemma A(c) needs $T$ optimal; it is. The block $j$ is dictated by $v$ and may be $j^*$. Then $a_j>\theta_k>2$, so $a_j\ge3$ and $a'\in\{1..m\}^k$. Also $M(a')\le M(a)$ gives $\Phi_k(a')\ge\Phi_k(a)-2$ in all cases (for $j=j^*$, $\Phi$ drops by $2-\frac12(M-M(a'))\le2$). So $K\ge2+\Phi_k(a)-2$, a contradiction. Correct; line 02's three-case step check is subsumed.

Constants.
- $\theta_2=3(2+D(\frac32m))=12+36\sqrt{12m\log_2(24m)}=E_2$.
- $\theta_3=\sqrt5(3+6\sqrt{20m\log_2(40m)})$.
- $E_3\le19+185\sqrt{m\log_2(40m)}$: $12+3\sqrt5=18.71$, $36\sqrt{12}+6\sqrt5\sqrt{20}=124.71+60$.
- $c_j=(2j-1)^{1/(j-1)}$ is decreasing: with $y=2j-1$, $\frac d{dj}\frac{\ln(2j-1)}{j-1}$ has the sign of $1-\frac1y-\ln y<0$. So $c_j\le3$, and $c_j(2+\frac2{j-1})\le12$.
- $c_j\cdot\frac{12}{j-1}\sqrt{(8j-4)m\log_2((16j-8)m)}\le\frac{36\sqrt j}{j-1}\sqrt{8m\log_2(16km)}$ ($j\le k$).
- $\frac{\sqrt j}{j-1}\le\frac2{\sqrt j}$ iff $j\ge2$, and $\sum_{j=2}^kj^{-1/2}\le\int_1^kx^{-1/2}dx<2\sqrt k$.
- So $E_k\le12(k-1)+144\sqrt{8km\log_2(16km)}$. Correct.

Comparison with line 02: $E_2(1)\approx279$ against $649$, and the new $E_2$ is smaller for every $m$. Correct.

**Method limit (route file 1.8, card Description).** Let $h_k(a)=|a|-\frac12M(a)$.
- (ii) holds for every $j$. Deleting a non-unique-largest block lowers $h$ by $a_j$. Deleting the unique largest lowers it by $\frac12(M+M')$.
- (i) holds with equality when the move is on a block that is not the unique largest.
- (i) fails on the unique largest block: $h$ drops by $2-\frac12(M-\max(M-2,M'))\in\{1,\frac32\}$.
- So $h$ is feasible only when the adversary has another block of size $\ge2$ to move on. The route file's "the decomposition can always choose such a $j$ when $k\ge2$" is false as worded. For $a=(M,1,\dots,1)$ every block-even $v$ lies in $B_{j^*}$.
- It does hold where the proof uses (i): in Case B every block exceeds $\theta_k>2$.
- Precise feasible point: $f_1=\lceil a/2\rceil$ and $f_k=h_k+\frac12$ ($k\ge2$), with $f=0$ at a zero entry.
- With these, (iii) holds exactly, (ii) holds for all $j$ (at $k=2$, $j=j^*$: $h_2+\frac12-\lceil M'/2\rceil\ge0$), and (i) holds with equality whenever $a$ has a non-unique-largest block of size $\ge2$. At $a_j=2$ the condition is $f(a)\ge2$, which holds.
So the ceiling claim is PROVED in this precise form: no derivation from (i) restricted to all blocks $\ge3$, (ii), (iii) beats $h_k+\frac12$.

Other method-limit items.
- "Beating it needs more than two terms per move, a move costing fewer than two coordinates, or a better base" is a remark, not a theorem. Its parenthetical only shows that the two single-coordinate restrictions $\langle0_i|$, $\langle1_i|$ fail.
- $\Gamma_k(2,\dots,2)=1$ ($W_2$ is a stabilizer state) forces $E_k\ge2k-2$. Correct.
- $\Gamma_k(M,2,\dots,2)=\lceil M/2\rceil$. Correct.
- $\Gamma_3(4,4,4)\le8<10=h_3(4,4,4)$ by expanding $\frac18(u+f)^{\otimes3}$. Correct.

Fixes to S36132 and its proof file (no Statement change):
- F3 (route file 1.8, card Description). Replace "the decomposition can always choose such a $j$" by the precise form above: feasibility on the inequality system with (i) restricted to all blocks $\ge3$ and the adversary choosing $j$. Label the list of escape routes a remark.
- F4 (route file 1.5). "the error is $O(k+\sqrt{km\log(km)})$, of the order of the square root of the number $km$ of qubits" is false when $k\gtrsim m\log(km)$. There the term $12(k-1)$ dominates, and it is necessary up to the constant ($E_k\ge2k-2$).
- F5 (card Description). "forces a term of dimension $>\max(k,D(K))$ when $|T|<(k-\frac12)\max a$" needs the Case B hypothesis: every block other than a largest one exceeds $\theta_k(m)$.
- F6 (card `related`; route file Section 2, hand-back item 9). [[S35824]] (BM) is refuted for every $r\ge1$ by referee 06 (card `cards-06/S35970`). The sentence "BM transported to blocks would give ..." rests on a false hypothesis. Add S35970 to `related` or note the refutation.

### S36133 (Corollary F): Correct; one route-file fix

- Balanced blocks of sizes $\lfloor n/k\rfloor,\lceil n/k\rceil\ge1$ ($k\le n$). [[S34130]] (refereed) gives $\chi(D^n_k)\ge\Gamma_k(a)$, and Theorem E with $m=M(a)=\lceil n/k\rceil$ gives the first bound.
- $\frac12\lceil n/k\rceil\le\frac n{2k}+\frac{k-1}{2k}<\frac n{2k}+\frac12$.
- $km\le n+k-1\le2n-1$ gives $8km<16n$, $16km<32n$, and $144\sqrt{16n\log_2(32n)}=576\sqrt{n\log_2(32n)}$.
- $k=1$: $E_1=0$, and the bound is the W law. The card title's $-12k$ is weaker than $-\frac12-12(k-1)$, so it is fine.
- $k=3$: $\frac12\lceil n/3\rceil\le\frac n6+\frac13$, and $\frac13+19\le\frac{39}2$. Correct.

Sizes (route file 1.6), recomputed with the exact $E_3$, $E_2$.
- The $k=3$ bound exceeds $\lceil n/2\rceil$ once $m\gtrsim E_3(m)$, i.e. $m\approx8.4\cdot10^5$, $n\approx2.5\cdot10^6$ ($E_3(8.4\cdot10^5)\approx8.38\cdot10^5$). The route file's $2.6\cdot10^6$ is fine.
- The layer-2 route exceeds $\lceil n/2\rceil$ from $n\approx3.1\cdot10^6$.
- The $k=3$ bound overtakes the layer-2 route at $n\approx1.2\cdot10^6$ (at $n=1.2\cdot10^6$: $4.345\cdot10^5$ against $4.289\cdot10^5$). Both are still below $\lceil n/2\rceil$ there.

Fix F7 (route file 1.6). "and the $k=3$ bound exceeds it from $n\approx1.2\cdot10^6$" contradicts the previous sentence ("it" $=\lceil n/2\rceil$, threshold $\approx2.5\cdot10^6$). It should read "exceeds the layer-2 route from $n\approx1.2\cdot10^6$". The conclusion "best known for $\chi(D^n_3)$ from a few million on" holds from $n\approx2.5\cdot10^6$, relative to the ledger ([[S33280]], S35823).

### S36134 (Corollary G): Correct

Slicing direction $k\to k_0$. $\langle1_i|\delta_{n,k}=\delta_{n-1,k-1}$, and bras keep stabilizer states, so $\chi(D^n_k)\ge\chi(D^{n-1}_{k-1})$ ([[S0314]]). Applying it $k-k_0$ times gives $\chi(D^N_{k_0})$ with $N=n-k+k_0$. Here $k_0\le N\le n$ (from $k\le n$ and $k_0\le k$), so Corollary F applies at $(N,k_0)$.

Constants.
- $N(1-\frac1{2k_0})=N-\frac N{2k_0}\ge(n-k)-\frac n{2k_0}\ge(n-k)-\frac12\sqrt n$, using $N\ge n-k$, $N\le n$, $k_0\ge\sqrt n$.
- $12(k_0-1)<12\sqrt n$ and $\sqrt{N\log_2(32N)}\le\sqrt{n\log_2(32n)}$.
- $\frac12\sqrt n+\frac12+12\sqrt n\le13\sqrt n$ for $n\ge1$.
- $13\le6\sqrt5\le6\sqrt{\log_2(32n)}$, since $\log_2(32n)\ge5$ and $6\sqrt5=13.42$.
- Total loss $\le582\sqrt{n\log_2(32n)}$. Correct.

Other direction. $X^{\otimes n}$ is Clifford and maps $D^n_k$ to $D^n_{n-k}$, so $\chi$ is equal; $n-k\in[k_0,n-k_0]$ allows the same argument. Equivalently, restrict $n-k-k_0$ coordinates to $0$ ($\langle0_i|\delta_{n,k}=\delta_{n-1,k}$) to reach $D^{k+k_0}_k$. That state is flip-equivalent to $D^{k+k_0}_{k_0}$, where F applies with the same constants. The flip is needed in either form, because F's additive $12(k-1)$ forbids applying it at the large layer. Both directions are valid.

Last sentence. With $n-k\ge k$ (else flip) and $k_0\to\infty$, $k_0=o(n)$, $k_0\le\min(k,n-k)$, the loss is $\frac{n-k}{2k_0}+12k_0+O(\sqrt{n\log n})=o(n-k)$, since $n-k\ge n/2$. Correct.

Comparison.
- At $k=\lfloor n/2\rfloor$: $\frac n2-O(\sqrt{n\log n})$ against $\approx\frac n4$ ([[S0311]], [[S33280]]) and $\frac38n$ (S33280 plus S35823). Correct.
- No ledger bound is stronger: [[S0304]] with the published $\Omega(m^2/\log m)$ for $\chi(T^m)$ gives only $\Omega(m/\log m)$ for $D^{2m}_m$, and [[S4103]] concerns full-support rank.
- No conflict with upper bounds: $\chi(D^n_{n-1})=\lceil n/2\rceil$ lies outside the range $k\le n-\sqrt n$.
- Slicing to $k_0\approx\sqrt n$ is optimal up to constants inside the $O(\sqrt{n\log n})$ error.

### PROVED-label audit

| item | label in file | verdict |
|---|---|---|
| Lemma A (a)-(d) | PROVED | full proof in file; confirmed |
| Lemma B | PROVED | full proof; confirmed |
| Lemma C, (a), (b) | PROVED, NORM-BASED | full proof (Lemma 3 of line 02 re-derived inside); confirmed |
| Lemma D | PROVED | full proof including the AM-GM induction; confirmed |
| Theorem E, explicit $E_2$, $E_3$, $E_k$ | PROVED, NORM-BASED | full proof; confirmed |
| Corollaries F, G | PROVED, NORM-BASED | full proofs; confirmed |
| 1.8 "potential is the value of the move game" | PROVED | PROVED only in the precise form of F3; "the decomposition can always choose such a $j$" is false as worded; the list of escape routes is a remark (downgrade to SKETCH/remark) |
| 1.8 error necessity, tests 1-3 | PROVED | confirmed by hand |
| 1.8 direct route $\frac2{k+1}$ | SKETCH | correctly labelled |
| 1.6 sizes | unlabelled | order of magnitude; one sentence wrong (F7) |

No counterexample found. I tried three attacks: (1) a partner pair whose shared Pauli has an odd block, excluded by Lemma A(a); (2) many terms of dimension $\le k$, which have no codimension-2 face, absorbed because Step 1's count already charges them $(\frac{2k-1}{k-1})^{k-1}\le(2+\frac{D}{k-1})^{k-1}$ each; (3) a move on the largest block, where $\Phi$ drops by $\le2$. None breaks the induction. Lemma A(c) at $k=1$ is [[S33065]] at excess $0$, an independent refereed confirmation of the new partner notion.

## 2 Fixes

- F1 (route file 1.1). The Pauli-projector fact is not [[S0373]] item 1, which covers computational slices only; cite it as standard ([[S0316]] mechanism; referee 06, Section 1.4).
- F2 (S36131 Statement wording, before adoption). $\mathrm{Inv}_{tu}\subseteq V_{F_{tu}}$ explicitly.
- F3 (route file 1.8; S36132 Description). Method limit in its precise form:
  - $f_1=\lceil a/2\rceil$, $f_k=h_k+\frac12$ satisfy (ii) for every $j$ and (iii) exactly;
  - they satisfy (i) whenever some block other than a unique largest has size $\ge2$, in particular in Case B;
  - (i) fails for $h$ on a unique largest block ($h$ drops by $1$ or $\frac32$);
  - replace "the decomposition can always choose such a $j$", and call the escape-route list a remark.
- F4 (route file 1.5). The error $O(k+\sqrt{km\log km})$ is not "of the order of the square root of the number of qubits" when $k\gtrsim m\log(km)$; the $12(k-1)$ term is then dominant and necessary.
- F5 (S36132 Description). Add the Case B hypothesis (all blocks but a largest exceed $\theta_k(m)$) to "forces a term of dimension $>\max(k,D(K))$".
- F6 (S36132 `related`; route file Section 2 and hand-back item 9). BM [[S35824]] is refuted for $r\ge1$ (`cards-06/S35970`); mark the "BM transported to blocks" sentence accordingly.
- F7 (route file 1.6). "the $k=3$ bound exceeds it from $n\approx1.2\cdot10^6$" should read "exceeds the layer-2 route from $n\approx1.2\cdot10^6$". It beats $\lceil n/2\rceil$ from $n\approx2.5\cdot10^6$; the layer-2 route beats $\lceil n/2\rceil$ from $n\approx3.1\cdot10^6$.

## Hand-back

Referee 13 of line 11, file `attacks/round54-second-layer/13-referee-11.md`. No Bash, pure reasoning. **No counterexample, no gap in any proof; no new card (S36210-S36239 unused).**
1. **S36130 Correct.** Signs: $\frac12(I-Z_{B_j})\frac12(I-\lambda Q)\Psi_a=\frac12\Psi_a$ when $|v\cap B_j|$ is odd, and it kills $T_{Q,\lambda}\ni t$. So shared non-diagonal Paulis of an optimal decomposition are block-even and give $\Gamma_k(a)\ge2+\Gamma_k(a-2e_j)$. At $k=1$ this is [[S33065]] at excess 0 (independent check). The $k=2$ threshold $32(K-1)\to8(K-1)$ is right. Fix F1: cite the Pauli-projector fact correctly (not S0373 item 1).
2. **S36131 Correct.** Lemma C re-derived with $r$ general: $s=2^{c+r+1}(K-1)$. The block form ($c=2$, $r=0$, $d_t\ge k+1$) and the Dicke form ($c=k+1$, $r=2k-2$ via Lemma B) check. Lemma B ($\dim\le2w-2$) checks and is sharp at $w=2$. Fix F2: write $v\in V_{F_{tu}}$ in the definition of $\mathrm{Inv}$.
3. **S36132 Correct with fixes.** Checked: the two-level induction, Case A ($P(k-1)$, same $m$), Case B, the Step-1 chain giving $\prod_{j\ne j^*}a_j<\theta_k^{k-1}$, a move on $j^*$ (drop $\le2$), $E_2=12+36\sqrt{12m\log_2(24m)}$, $E_3\le19+185\sqrt{m\log_2(40m)}$, and the $E_k$ sum ($(2j-1)^{1/(j-1)}$ decreasing, $\sum j^{-1/2}<2\sqrt k$). Lemma D (AM-GM reach) is proved in full.
   Fixes F3-F6, none to the Statement:
   - F3: the method limit holds only in a precise form. $h_k+\frac12$ is feasible when (i) is restricted to all blocks $\ge3$. The file's "the decomposition can always choose such a $j$" fails at $(M,1,\dots,1)$, and its list of escape routes is a remark.
   - F4: the error is not $\sim\sqrt{\#\text{qubits}}$ when $k\gtrsim m\log(km)$.
   - F5: add the Case B hypothesis to the Description.
   - F6: BM (S35824) is refuted (S35970).
4. **S36133 Correct.** $\chi(D^n_k)\ge(1-\frac1{2k})n-\frac12-12(k-1)-576\sqrt{n\log_2(32n)}$ and the $k=3$ form $\frac56n-\frac{39}2-185\sqrt{m\log_2(40m)}$ check. Fix F7 (route file 1.6): the $k=3$ bound beats $\lceil n/2\rceil$ from $n\approx2.5\cdot10^6$ and beats the layer-2 route from $n\approx1.2\cdot10^6$; the file says $1.2\cdot10^6$ for the first.
5. **S36134 Correct.** Slicing $\langle1_i|$ down to layer $\lceil\sqrt n\rceil$ is valid; the $n-k$ side needs the bit flip (or $\langle0_i|$ plus the flip). The constants check: $\frac12\sqrt n+\frac12+12\sqrt n\le13\sqrt n\le6\sqrt{n\log_2(32n)}$. The middle layer $\frac n2-O(\sqrt{n\log n})$ beats every ledger bound, including S0304 with $\Omega(m^2/\log m)$ for $T^m$.
6. PROVED labels: all justified except the 1.8 method-limit sentence, which should be downgraded as in F3. The SKETCH label on the direct $\frac2{k+1}$ route is right.
Recommendation: adopt S36130-S36134 as `refereed` after F1-F7. They still depend on [[S2303]](2), as line 02 does.
