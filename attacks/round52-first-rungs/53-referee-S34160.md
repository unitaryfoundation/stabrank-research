# Line 53: referee of S34160 (L5) and S34161 ($P_0(4,5)=P_0(4,6)=6$) (round 52)

Status (2026-11-22, complete): S34160 (L5) Correct with fixes (wording only: the "$V_l$ rule" holds for the five chosen states, not for all states of $V$); S34161 ($P_0(4,5)=P_0(4,6)=6$) Correct; S33870's polarity diagnosis confirmed. New and PROVED here from the same argument: $P_0(4,b)\ge\lceil b/2\rceil+3$ for all $b\ge5$ (card S34280), so $P_0(4,7),P_0(4,8)\in\{7,8\}$. Nothing changes for $\gamma(4,5),\gamma(4,6)\in\{5,6\}$. Everything is by hand; `ledger/` is untouched.

## 0 Inputs read

`00-brief.md`; `49-referee-41.md` (all; Section 4.3 line by line); `cards-49/S34160`, `S34161`; `41-product-milestone.md` (all); `cards-41/S33866`, `S33867`, `S33868`, `S33869`, `S33870`; `cards-32/S33590`, `S33594`; ledger `S0316`, `S0318`, `S0324`, `S0339`, `S0350` (Statement), `README.md` (reductions, statuses), `TEMPLATE.md`, `build.py` (KINDS, by search); a search of `ledger/cards/` for product-rank cards at $(4,5)$, $(4,6)$. Everything below is by hand; no code, no numerics; `ledger/` untouched. Notation as in lines 41 and 49: $E=\{e_l\}$, $\bar E=\{\bar e_l\}$, $\bar e_l=1111+e_l$, $O_4=E\sqcup\bar E$ (an affine $3$-space over $\mathbb F_2$), planes $P_l,Q_{ij},R_i$; "frame" = values on $E$, "junk" = values on $\bar E$; $\mu_4=\{\pm1,\pm i\}$.

## 1 Part (1): the proof of L5 in the open case (49, Section 4.3)

### 1.1 Setting and what the open case gives

The open case, as left by S33867 (line 41, Lemma 7, last paragraph): $V$ vanishes at no point of $O_4$; $K=V\cap\mathbb C^E=\mathbb CW_4$; at least three of the five states are full; the non-full ones (at most two) are singletons with disjoint nonempty junk-zero sets; w-pairs are only (D2) (no (D1) since $K$ holds no state, no (D3) by the case split). I rechecked that this is exactly what the end of Lemma 7's proof delivers. I also rechecked the extra rule 49 uses: $V_l=\{v\in V:v(\bar e_l)=0\}$ is a plane through $W_4$ ($V$ does not vanish at $\bar e_l$), so two of the $\lambda_k$ in it would be a w-pair among the $\lambda_k$, hence (D2), hence full, which they are not. So $V_l$ holds at most one of the $\lambda_k$. Correct in that form; 49 says "at most one state", which is more than is justified (1.7).

The reduction S33867 itself was refereed Correct by line 49 (4.1); it is outside my brief, but I spot-checked the counts $j=0,1,3$ ($10<12$, $14<15$, $20<21$) and both (D3) sub-cases of $\dim K=1$ (the computation $y\in\{0,2\}$, $|2+w|=1=|w|\Rightarrow w=-1$; the translation argument in $\mu_4$). No problem found.

### 1.2 Step 0: full states with given junk

Claim (0): the full stabilizer states with junk exactly $r\in\mu_4^{\bar E}$ are the vectors with frame $\varepsilon\odot\omega_r$, $\omega_r(l)=1/(Rr_l)$, $R=\prod_lr_l$, $\varepsilon$ an even sign vector. Verdict: Correct.

Check. A full stabilizer state is $c\,i^{\ell(x)}(-1)^{q(x)}$ with $\ell$ affine $0/1$-valued and $q$ quadratic on the affine $3$-space $O_4$. With $\lambda=i^h$, $h:O_4\to\mathbb Z/4$:
- $h\bmod2$ is affine iff it agrees at each $\bar e_l=e_i+e_j+e_k$ (an affine combination over $\mathbb F_2$) with the affine extension of its values on the affine basis $E$, i.e. iff $h(\bar e_l)\equiv\sum_{i\ne l}h(e_i)\pmod2$ for all $l$. That is the plane rule on the four $P_l$, and only on them. Right.
- Given that, $\prod_x\lambda(x)=i^{\sum h}=i^{\sum\ell}(-1)^{\sum q'}$ with $q'=(h-\ell)/2$; $\sum\ell\in\{0,4,8\}$, so the product is $1$ iff $\sum q'$ is even iff $q'$ has no cubic term. Right.
- Both conditions are invariant under $\lambda\mapsto i\lambda$ (the plane-rule ratio changes by $i/i^3=-1$, the product by $i^8$), so the normalisation into $\mu_4$ is harmless.

The algebra: (a) gives $\lambda(e_l)=\varepsilon_lp/r_l$; the product over $l$ gives $p=(\prod\varepsilon)p^4/R=(\prod\varepsilon)/R$ because $p\in\mu_4$ (the step "$p^4=1$" is silent in 49 but correct); (b) is $pR=1$; so $\prod\varepsilon=1$ and $\lambda(e_l)=\varepsilon_l/(Rr_l)$. Conversely, for any $r\in\mu_4^4$ and even $\varepsilon$ the vector $(\varepsilon_l/(Rr_l);r)$ has $p=R^{-5}=R^{-1}$, so (a), (b) hold. So for each junk $r$ there are exactly $8$ full states. The worked example $(-i,-i,-i,-1;1,1,1,i)$ checks: $P_4$ ratio $i/(-i)^3=1$, $P_1$ ratio $1/((-i)^2(-1))=1$, product $(-i)^3(-1)\,i=1$.

### 1.3 Steps 1-2: Lemma A, Lemma B

Step 1. The junk map has kernel $K=\mathbb CW_4$, so $\dim J_V=2$ and lines of $\mathbb P(V)$ through $[W_4]$ are points of $\mathbb P(J_V)$. Each such line is a plane through $W_4$, so it holds $\le2$ states (S33865), and two of the $\lambda_k$ on it form a (D2) pair (for other states of $V$ a (D3) pair is possible, 1.6–1.7). A state is full iff its junk has full support (a flat containing $\bar E$ is $O_4$, since $\bar E$ is affinely independent with hull $O_4$), and then its junk is a phase vector. Correct.

Lemma A (three non-proportional phase vectors in a $2$-dim $J\subseteq\mathbb C^4$ force $J=g\odot\operatorname{span}\{\mathbf 1_S,\mathbf 1_{S^c}\}$, phase vectors $g\odot(\mathbf 1_S+\beta\mathbf 1_{S^c})$). Verdict: Correct.
- $q=g'/g\in\mu_4^4$ is non-constant; the third vector is $xg+yg'$ with $xy\ne0$; its being a phase vector means $x+yq_l\in c\mu_4$ for all $l$ (divide by $g_l\in\mu_4$). Right.
- If $q$ took three values, $z\mapsto x+yz$ (a similarity, $y\ne0$) would send three vertices of $\mu_4$ injectively to three vertices of $c\mu_4$. Three vertices of a square form a right isosceles triangle with the right angle at the middle vertex; the similarity preserves this, so it sends the middle vertex to the middle vertex, the fourth vertex $v_1+v_3-v_2$ to the fourth vertex, and the centre $(v_1+v_3)/2$ to the centre. Centre $0\mapsto0$ gives $x=0$. Right. Four values contain three, so $q$ is two-valued.
- With $q$ two-valued on $S\sqcup S^c$, $J=\operatorname{span}\{g\odot\mathbf 1_S,g\odot\mathbf 1_{S^c}\}$; $ag_S+bg_{S^c}$ is a phase vector iff $ab\ne0$ and $b/a\in\mu_4$. Right.

Lemma B ($J_V$ has the form of Lemma A in the open case). Verdict: Correct, with one unstated justification (cosmetic).
- Three or more lines through $[W_4]$ carrying full states: Lemma A applies directly. Right.
- Exactly two lines: since $F\ge3$ and each line holds $\le2$, one line carries a (D2) pair. The normalisation: $s_\sigma$ is a real $\pm1$ stabilizer function on $O_4$, so $s_\sigma=(-1)^{q_0}$ with $q_0$ quadratic on $O_4$; extend $q_0$ to a quadratic function on $\mathbb F_2^4$; the diagonal Clifford $(-1)^{q_0}$ fixes $W_4$ ($s_\sigma=1$ on $E$), preserves $\mathcal O_4$, stabilizer states, supports and linear (in)dependence, and sends $s_\sigma\mapsto\mathbf 1_{O_4}$, $s_{-\sigma}\mapsto\mathbf 1_E-\mathbf 1_{\bar E}$. Right. So $\mathbf 1_E,\mathbf 1_{\bar E}\in V$.
- Two (D2) pairs and one non-full state: the second pair is $\mathbf 1_E\pm\sigma'$ with $\sigma'=\sigma\odot\tau$ even, $\sigma'\ne\pm\mathbf 1$; every vector of $V=\mathbb C\mathbf 1_E\oplus\operatorname{span}\{\mathbf 1_{\bar E},\sigma'\}$ has constant frame; a non-full state must have frame $0$ (else its support contains $E$, hull $O_4$); a state in $\operatorname{span}\{\mathbf 1_T,\mathbf 1_{T^c}\}$ ($|T|=2$, flats inside $\bar E$ have $\le2$ points) is $\propto\mathbf 1_T$ or $\mathbf 1_{T^c}$; and $\mathbf 1_{\bar E}-\sigma'=2\mathbf 1_T$, $\mathbf 1_{\bar E}+\sigma'=2\mathbf 1_{T^c}$ give the dependent triples. All right.
- One pair, a full $\lambda=(f,r)$, $r\in\mu_4^4$, and two non-full $\nu_k$. $\lambda\notin\operatorname{span}\{\mathbf 1_E,\mathbf 1_{\bar E}\}$ (the only states there are the pair: $a\mathbf 1_E+b\mathbf 1_{\bar E}$ needs $ab\ne0$, then $b=\pm a$ by the plane rule), so $V=\operatorname{span}\{\mathbf 1_E,\mathbf 1_{\bar E},\lambda\}$ and the $\lambda$-coefficient of $\nu_k$ is nonzero. Junk of $\nu_k$ is $r-\zeta_k$, so $N(\nu_k)=r^{-1}(\zeta_k)$, $\zeta_k\in\mu_4$ as $N\ne\emptyset$. The step "$\zeta_1\ne\zeta_2$" is stated without reason; it holds because the junk-zero sets are disjoint (S33867), or because $\zeta_1=\zeta_2$ would make $\nu_1-\nu_2\in\mathbb CW_4$ a w-pair of non-full states. The moduli $|\zeta(i-1)|=|\zeta(-i-1)|=\sqrt2\ne2=|-2\zeta|$ give the two options. Both relations ($\zeta_2=-\zeta_1$; $\zeta_2=\pm i\zeta_1$) force $N(\nu_1)\sqcup N(\nu_2)=\bar E$ as written; I redid both. So $r$ is two-valued and $J_V=\operatorname{span}\{\mathbf 1_{N(\nu_1)},\mathbf 1_{N(\nu_2)}\}$ (in the normalised coordinates; $g=\sigma$ before normalising). Right.
- No other distribution of $F\ge3$ full states on two lines exists ($(2,2)$ with one non-full state, $(2,1)$ with two). Right.

### 1.4 Step 3: coordinates and pictures

Verdict: Correct.
- Basis. $W_4$, $(\varphi_S,g_S)$, $(\varphi_{S^c},g_{S^c})$ form a basis of $V$ (the last two have independent junk, $W_4$ spans the kernel). The frames $\varphi_S,\varphi_{S^c}$ are fixed modulo $\mathbb CW_4$, which only shifts $t$.
- Full states. A full state's junk is a phase vector of $J_V$, so after scaling it is $[t_\beta,1,\beta]$ with junk exactly $r^\beta=g\odot(\mathbf 1_S+\beta\mathbf 1_{S^c})\in\mu_4^4$. Then $R=G\beta^{s'}$ and $\omega_\beta(l)=1/(G\beta^{s'}g_l\beta^{[l\in S^c]})=u_l\beta^{-m_l}$. Right.
- Non-full states. The vectors of $J_V$ with a zero entry are the multiples of $g_S$ and of $g_{S^c}$ (for $ab\ne0$, $ag_S+bg_{S^c}$ has no zero), and junk $0$ is excluded by $K=\mathbb CW_4$. So a non-full state is $\nu_0=[t_0,1,0]$ or $\nu_\infty=[t_\infty,0,1]$, at most one of each by the $V_l$ rule. Right.
- Dependence. $\det\big((t_k,1,\beta_k)_k\big)=0$ iff $(\beta_k,t_k)$ are collinear, and with the row $(t_\infty,0,1)$ the determinant is $t_1-t_2-t_\infty(\beta_1-\beta_2)$; I expanded both. $\nu_0$ is the point $(0,t_0)$. Right.
- (D2) pairs. Two full states at the same $\beta$ lie on one line through $[W_4]$, so they are a w-pair, hence (D2); conversely. Their frames differ by $(t-t')\mathbf 1_E$, which has no zero entry, while $\varepsilon\odot\omega_\beta-\varepsilon'\odot\omega_\beta$ vanishes where $\varepsilon=\varepsilon'$; so $\varepsilon'=-\varepsilon$. Right.
- Pictures. The frame value of $[t,a,b]$ at $e_l$ is $t\cdot1+a\varphi_S(l)+b\varphi_{S^c}(l)$. The shear $(\beta,t)\mapsto(\beta,t+\varphi_S(l)+\beta\varphi_{S^c}(l))$ is an invertible affine map of the plane (it preserves collinearity), sends $[t,1,\beta]$ to $(\beta,v(e_l))$, and sends slopes $s\mapsto s+\varphi_{S^c}(l)$, so $t_\infty\mapsto\nu_\infty(e_l)$. Right.
- Symmetry $S\leftrightarrow S^c$ ($\beta\leftrightarrow\beta^{-1}$, $\nu_0\leftrightarrow\nu_\infty$, $s'\leftrightarrow4-s'$): it is just the other choice of labels in Lemma A, whose conclusion is symmetric. So $s'\in\{1,2\}$ is no loss. Right.

### 1.5 Step 4: the count

(4a) Verdict: Correct. $m_l=2$ at $l\in S^c$ ($s'=1$) or $l\in S$ ($s'=2$); there the heights are $\varepsilon_\beta(l)u_l\beta^{-2}\in\{\pm u_l\}$. A horizontal line holds at most two of the full states (three would be a dependent triple; two at the same $\beta$ are a (D2) pair at opposite heights, so the two on one line have distinct $\beta$). So $F\le4$, and with five states at least one of $\nu_0,\nu_\infty$ is present.

(4b) Verdict: Correct. I re-derived the flats of $O_4$ through prescribed junk points.
- Three junk points $\{\bar e_i:i\ne l\}$: their hull is the plane $\{\bar e_i,\bar e_j,\bar e_k,\bar e_i+\bar e_j+\bar e_k\}$ and $\bar e_i+\bar e_j+\bar e_k=1111+(1111+e_l)=e_l$, so it is $R_l$; the only larger flat is $O_4$. So the support is $R_l$, frame support $\{e_l\}$.
- Two junk points $\{\bar e_i,\bar e_j\}$: the three planes through this line are $Q_{ij}$ and $R_k,R_{k'}$ ($\{k,k'\}=[4]\setminus\{i,j\}$), and the $R$'s contain a third junk point. So the support is the line (frame support $\emptyset$) or $Q_{ij}$ (frame support $\{e_i,e_j\}$).
- One junk point $\bar e_l$: planes through $\bar e_l$ are $P_l$, $Q_{lm}$ ($3$), $R_k$ ($k\ne l$, $3$); only $P_l$ avoids the other junk points; lines are $\{x,\bar e_l\}$ with $x\in E$. So the support is $\bar e_l$, $\{e_i,\bar e_l\}$ or $P_l$.

(4c) $s'=2$. Verdict: Correct.
- Picture $l\in S^c$: $m_l=3$, $\beta^{-3}=\beta$ on $\mu_4$, heights $\pm u_l\beta$, two lines through the origin; a (D2) pair has its members on different lines. If $\nu_0$ is present, its frame support is inside $\{e_i:i\in S\}$, so it is the origin. Among $F\ge3$ full states two lie on the same line through the origin, at distinct $\beta$, and with $\nu_0$ they are collinear.
- Picture $l\in S$: if $\nu_\infty$ is present, $\nu_\infty(e_l)=0$ (its frame support is inside $\{e_i:i\in S^c\}$), so its direction is horizontal; two full states share a height at distinct $\beta$; dependent triple.
- Both non-full states excluded, against (4a).

(4d) $s'=1$, $S^c=\{4\}$, $m=(1,1,1,2)$. Verdict: Correct.
- $\nu_0$ is supported on $R_4$ (4b), so it is the origin in pictures $1,2,3$. Two full states at $\beta_1\ne\beta_2$ are collinear with the origin iff $\varepsilon_{\beta_1}(l)\beta_1^{-2}=\varepsilon_{\beta_2}(l)\beta_2^{-2}$; the sign $\varepsilon_\beta(l)\beta^2$ is opposite on a (D2) pair, so two of $F\ge3$ full states with equal sign have distinct $\beta$. So $\nu_0$ is absent, $\nu_\infty$ present, $F=4$.
- Picture $4$: two full states at each height $\pm u_4$, so $\nu_\infty(e_4)\ne0$, so by (4b) the support of $\nu_\infty$ is $\{e_4,\bar e_4\}$, so $\nu_\infty(e_l)=0$ for $l\le3$. Right.
- Pictures $l\le3$ (horizontal $\nu_\infty$, heights $\varepsilon_\beta(l)u_l\beta^{-1}$): equal heights at $\beta\ne\beta'$ iff $\beta'=-\beta$ and $\varepsilon_{-\beta}(l)=-\varepsilon_\beta(l)$. I checked (i) and (ii) directly as well: $[t_\beta,1,\beta]-[t_{-\beta},1,-\beta]=[t_\beta-t_{-\beta},0,2\beta]$ is dependent with $[t_\infty,0,1]$ iff $t_\beta-t_{-\beta}=2\beta t_\infty$, iff the two frame values at $e_l$ agree (using $\varphi_{S^c}(l)=-t_\infty$ for $l\le3$). So (i) and (ii) are right, and (ii) extends to $l=4$ by evenness.
- Four full states, at most two per $\beta$: two pairs (excluded by Lemma B, the two-pair sub-case), a pair and two singles, or four singles. Pair at $\beta_0$, singles at $\beta_1,\beta_2$: some two of the three are antipodal, (i) keeps $\beta_0$ out, so $\beta_2=-\beta_1$; by (ii) the singles have the same height $\varepsilon(4)u_4\beta_1^{-2}$ in picture $4$, and a pair member has it too. Right.
- Four singles: (ii) gives $\varepsilon_\beta=\varepsilon_{-\beta}$; picture $4$ forces $\varepsilon_i(4)=\varepsilon_1(4)=e$ (else all four at one height), so $\varepsilon_\beta(4)\beta^{-2}=e\beta^2$. The Fourier step: $\varepsilon_\beta(l)u_l\beta^{-m_l}-t_\beta=\varphi_S(l)+\beta\varphi_{S^c}(l)$ for all four $\beta\in\mu_4$, so $D(\beta)=u_1\varepsilon_\beta(1)\beta^{-1}-u_4e\beta^2$ lies in $\operatorname{span}\{1,\beta\}$ as a function on $\mu_4$. With $\varepsilon_\beta(1)=a+b\beta^2$ the $\beta^2$-coefficient is $-u_4e\ne0$ (the characters $1,\beta,\beta^2,\beta^3$ are a basis of functions on $\mu_4$). A one-line version: $D(\beta)+D(-\beta)=-2u_4e\beta^2$ must be constant, and it is not ($\beta=1$ versus $\beta=i$). Right.

(4e) is the symmetry of Step 3. Correct.

Conclusion for Part (1): L5 holds in the open case; with S33867, L5 holds. I found no gap; only cosmetic omissions ($p^4=1$ in Step 0, the reason for $\zeta_1\ne\zeta_2$ in Lemma B).

### 1.6 Attempted counterexamples (by hand)

I tried to build a counterexample along each branch; each attempt fails exactly where the proof says.
- $s'=2$, $g=\mathbf 1$, $S=\{1,2\}$ (line 41's calibration space). Full frames are $\varepsilon\odot(\beta^{-2},\beta^{-2},\beta,\beta)$; the defining relation $p-q+i(r-s)=0$ forces $\varepsilon=(a,a,b,b)$ and $a\beta^{-2}-b\beta+i(1-\beta)=0$. Solutions: $\beta=1$, $a=b$ (the (D2) pair); $\beta=i$, $a=b=1$; $\beta=-i$, $a=b=-1$; none at $\beta=-1$. With $\nu_0$ on $Q_{12}$ and $\nu_\infty$ on $Q_{34}$ that is six states, and the two dependent triples through $\nu_0,\nu_\infty$ predicted by (4c) are there (I rechecked 49's two identities: $(i-1)/(1+i)=i$, $(1+i)/(1-i)=i$). Dropping $\nu_0,\nu_\infty$ leaves four states, the cap of (4a).
- $s'=1$, $g=\mathbf 1$, four singles at $\mu_4$ with constant sign $\varepsilon_\beta=s_\beta\mathbf 1$, $s_{-\beta}=s_\beta$ (as (ii) demands), and $\nu_\infty$ on $\{e_4,\bar e_4\}$. Subtracting the frame equations at $e_1$ and $e_4$ gives $s_\beta(\beta^{-2}-\beta^{-1})=c_0+c_1\beta$ on $\mu_4$; adding the values at $\pm\beta$ gives $s_\beta\beta^{-2}=c_0$, so $s_1=c_0=-s_i$, and then all four full states have height $s_1$ in picture $4$: collinear. This is the Fourier obstruction in its simplest instance.
- $s'=1$, $g=\mathbf 1$, starting from $\mathbf 1_{O_4}$ (at $\beta=1$) and $\nu_\infty=c|e_4\rangle+|\bar e_4\rangle$, $c\in\mu_4$. Solving for a full state at $\beta=-1$: $c=1$ gives $(1,1,1,-1;1,1,1,-1)=\mathbf 1_{O_4}-2\nu_\infty$ (the collinearity (ii) with $\varepsilon_{-1}=-\varepsilon_1$), and $c=-1$ gives $V_*=\{(x,x,x,x-z;y,y,y,y+z)\}$. I listed all stabilizer states of $V_*$ by hand: the pair $\mathbf 1_{O_4},\ \mathbf 1_E-\mathbf 1_{\bar E}$ at $\beta=1$; singles $(-1,-1,-1,1;1,1,1,-1)$, $(i,i,i,1;1,1,1,i)$, $(-i,-i,-i,1;1,1,1,-i)$ at $\beta=-1,i,-i$; $\nu_0=\mathbf 1_{R_4}$; $\nu_\infty=|\bar e_4\rangle-|e_4\rangle$; and $\mathbf 1_{P_4}$. That is eight, and it is line 41's second calibration space (six of them, all but $\mathbf 1_E-\mathbf 1_{\bar E}$ and $\nu_\infty$, lie in the plane $\operatorname{span}\{\mathbf 1_{R_4},\mathbf 1_{P_4}\}$, which misses $W_4$). So every five contain a dependent triple, as L5 says.

$V_*$ is not in the open case: $\{\mathbf 1_{P_4},\ |\bar e_4\rangle-|e_4\rangle\}$ is a (D3) pair inside $V_*$ ($W_4=\mathbf 1_{P_4}-\nu_\infty$), and both vanish at $\bar e_1,\bar e_2,\bar e_3$. It shows that a $3$-space through $W_4$ can hold a (D3) pair even when the five chosen states contain none. So the "$V_l$ rule" of 49 (each $V_l$ holds at most one state) and the clause "two only as a (D2) pair" in Step 1 are justified only for the five chosen states $\lambda_k$; for other states of $V$ they do not follow; see 1.7.

No counterexample found; the case analysis looks exhaustive to me.

### 1.7 A wording fix (scope of the $V_l$ rule)

49 states, in the preamble of 4.3 and in its remark at the end of 4.1, that each plane $V_l$ "holds at most one state". The justification (two states in $V_l$ would be a w-pair of type (D1) or (D3)) uses S33867's exclusion of (D3) pairs, which concerns pairs among $\lambda_1,\dots,\lambda_5$ only. Every use in Steps 1–4 is about the five chosen states: $F$ counts full $\lambda_k$; $\nu_0,\nu_\infty$ are non-full $\lambda_k$; (4a), (4c), (4d) count $\lambda_k$ on lines; Lemma B's "span$\{\mathbf 1_E,\mathbf 1_{\bar E}\}$ holds only the pair" is checked directly for all states. So the proof is valid. Fix: replace "holds at most one state" by "holds at most one of the $\lambda_k$", and in Step 1 replace "two only as a (D2) pair" by "two of the $\lambda_k$ only as a (D2) pair". No statement changes.


## 2 Part (2): $P_0(4,5)$, $P_0(4,6)$

### 2.1 Lower bound via S33866 (b) and L5; the polarity of S33870

The chain, rechecked step by step, for $b\in\{5,6\}$ ($B=\chi(W_b)=3$, [[S0030]]):
1. Odd reduction. Applying $\Pi^-_{Z_L}\otimes\Pi^-_{Z_R}$ to a product decomposition fixes $W_4\otimes W_b$ and sends each $u_j\otimes v_j$ to $0$ or to a product of stabilizer states (line 32, Lemma 1 (b); a Pauli projector maps a stabilizer state to $0$ or to a multiple of a stabilizer state, the projection lemma behind [[S0316]]). So a minimal $T$ may be taken with $u_j\in\mathcal O_4$, $v_j\in\mathcal O_b$. Right.
2. S33866 (a). Contracting $L$ with $\theta$, $\theta|_H=0$, $\theta(W_4)=1$, leaves a decomposition of $W_b$ by the terms with $u_j\notin H$, so at least $3$ of them. Hence any $|T|-2$ terms have $L$-factors spanning a space through $W_4$. $|T|\le3$ is impossible (one factor would be $\propto W_4$, and $W_4$ is not a stabilizer state); $|T|=4$ forces pairwise spans through $W_4$, hence (no repeated factor) three distinct factors in $\operatorname{span}\{u_1,W_4\}$, against S33865. So $|T|\ge5$. Right.
3. S33866 (b) at $|T|=5$: all $c_j\ne0$ (else a $4$-term decomposition); a repeated factor puts three factors in $\operatorname{span}\{u_1,W_4\}$, which holds only one state besides $u_1$, so a triple would span a line missing $W_4$; a dependent triple of distinct factors spans a plane through $W_4$ with three states. So any three of the $u_j$ are independent. Sylvester on $\Lambda DM^{\mathsf T}=W_4W_b^{\mathsf T}$ ($D$ invertible) gives $\operatorname{rank}\Lambda+\operatorname{rank}M\le6$; $W_b\in\operatorname{span}\{v_j\}$ (contract $L$), and a basis of that span chosen among the $v_j$ has $\ge\chi(W_b)=3$ members; so $\operatorname{rank}\Lambda=3$, and $V=\operatorname{span}\{u_j\}\subseteq\mathcal O_4$ is $3$-dimensional and contains $W_4$ (any three $u_j$ span $V$ and span $W_4$). Right.
4. That is exactly the configuration L5 forbids (its hypothesis needs nothing more). So $P_0(4,5)\ge6$ and $P_0(4,6)\ge6$. Correct.

Polarity of S33870. The ledger README (Reductions) says that in `assumes` "a question means its positive answer". The positive answer to S33868 is "such a $V$ exists". So `assumes: [S33868]`, `concludes: [S33869]` records "a $V$ exists $\Rightarrow P_0(4,5)=P_0(4,6)=6$", the reverse of the Statement ("if no such $V$ exists ..."). And `kind: reduction` is not in `KINDS` of `build.py` (definition, lemma, proposition, theorem, computation, conjecture, question), so the card would fail the build. With the polarity corrected, the hypothesis is L5 itself, i.e. the negation of S33868, which is now the theorem S34160; then S34161 (uses S33866, S34160) is the unconditional form. I agree with 49: deprecate S33870 with `superseded_by: S34161` and record the polarity error in its History. For the questions: S33868 can be set `refuted` (its positive answer is false), with Evidence pointing to S34160; nothing lists S33868 in `uses`, so no card is tainted. S33869 cannot be `proved` (an open kind, `build.py` line 207); leave it `stated` with a History line "answered yes by S34161", or deprecate it with `superseded_by: S34161`, at the coordinator's choice.

### 2.2 Upper bound 6 by an explicit decomposition

With $\pi_{ij}=|e_i\rangle+|e_j\rangle$ (a stabilizer state: two strings, equal amplitudes) on the relevant register:
- $W_4\otimes W_6=(\pi_{12}+\pi_{34})\otimes(\pi'_{12}+\pi'_{34}+\pi'_{56})$, six products of stabilizer states;
- $W_4\otimes W_5=(\pi_{12}+\pi_{34})\otimes(\pi'_{12}+\pi'_{34}+|e'_5\rangle)$, six products.

So $P_0(4,5)\le6$ and $P_0(4,6)\le6$ directly. (This is the product bound of [[S0318]], all of whose terms are products. 41's route for $(4,5)$, subadditivity with $P_0(4,3)=4$, is also right but not needed.) With 2.1: $P_0(4,5)=P_0(4,6)=6$. Correct.

## 3 Part (3): novelty and bearing on $\gamma(4,5)$, $\gamma(4,6)$

Against the ledger.
- [[S0324]] (computation, proved, unrefereed): $\gamma(4,5)\ge5$, so $\gamma(4,5)\in\{5,6\}$ and $\gamma(a,b)\ge5$ for $a\ge4$, $b\ge5$. Since $P_0\ge\gamma$, it gives $P_0(4,5),P_0(4,6)\ge5$ by machine. It says nothing about product decompositions beyond that.
- [[S0339]] (conjecture $\gamma\ge ab/4$): open, smallest open cells $(3,7)$, $(3,8)$, $(4,6)$ (also [[S0350]]). $(4,5)$ is already verified ($\gamma\ge5=ab/4$).
- [[S0318]]: the product upper bound $\lceil a/2\rceil\lceil b/2\rceil=6$ at both cells.
- [[S33594]] (round 52, line 32): $P_0(4,5),P_0(4,6)\in\{5,6\}$.
- A search of `ledger/cards/` for product-rank statements finds nothing at these cells (the hits for "$P_0$" are unrelated notation, e.g. chain pieces in [[S0383]]).

So: $P_0(4,5)=P_0(4,6)=6$ (S34161) is new against the ledger and settles the two cells that S33594 left open. L5 (S34160) is a new finite $4$-qubit configuration lemma, the "three-dimensional" sequel of S33865; I know of no ledger card stating it. The hand bound $P_0(4,b)\ge5$ at $b=5,6$ (S33866 (a)) is a hand proof of something the computation S0324 already implies.

What it does say.
- In the product class, S0339 holds at the open cell $(4,6)$ with equality ($P_0=6=ab/4$), and strictly at $(4,5)$ ($6>5$).
- Any $5$-term decomposition of $W_4\otimes W_5$ or $W_4\otimes W_6$ (if one exists) has at least one term that is not a product across the $4\,|\,b$ cut. (By [[S0316]] its terms still lie in the (odd, odd) sector.)
- $\lambda_0(4)\le P_0(4,6)/6=1$, which the pair product already gave.

What it does not say.
- Nothing about $\gamma(4,5)$ or $\gamma(4,6)$: both stay in $\{5,6\}$ ($\gamma(4,6)\ge\gamma(4,5)\ge5$ by monotonicity [[S0350]] and [[S0324]]; $\le6$ by [[S0318]]). S0339 at $(4,6)$ stays open.
- It gives no bound on how many terms must be entangled. From [[S33590]] (1), $P_0\le2^jP_j$, the one-entangled-term option (one Schmidt-rank-$2$ term plus four products, splitting into $6$ products) is consistent with $P_0=6$, so nothing is excluded beyond "all five are products".
- No lower bound on any slope: $\lambda_0(4)=\inf_bP_0(4,b)/b$, and one cell does not bound an infimum from below. In particular it says nothing towards R1, R2 or [[S33596]].
- The method is specific to $a=4$, but it is not specific to $b\in\{5,6\}$: see 3.1. It stops at $|T|=B+2$; a decomposition with $|T|=B+3$ gives only "any four factors span $W_4$" and $\operatorname{rank}\Lambda\le4$, which L5 does not address.

### 3.1 A free strengthening: $P_0(4,b)\ge\lceil b/2\rceil+3$ for all $b\ge5$ (PROVED)

S33866 (b) and S34161 are stated only for $b\in\{5,6\}$, but the argument of 2.1 never uses $B=3$ beyond $B\ge3$.

Proposition (PROVED; card S34280). For every $b\ge5$, $P_0(4,b)\ge\lceil b/2\rceil+3$. In particular $P_0(4,7),P_0(4,8)\in\{7,8\}$, and $P_0(4,7)\ge7=ab/4$.

Proof. Let $B=\lceil b/2\rceil\ge3$ and suppose $T$ is a product decomposition with $|T|=B+2$ (S33866 (a) gives $|T|\ge B+2$; reduce to the odd sectors as in 2.1). All $c_j\ne0$, else $B+1$ terms would suffice. Hyperplane counting: any $|T|-B+1=3$ of the $L$-factors span a space containing $W_4$. As in 2.1 step 3 (this needs only $|T|\ge5$): a repeated factor $u_1\propto u_2$ puts every $u_k$, $k\ge3$, in $\operatorname{span}\{u_1,W_4\}$ and not on $\mathbb Cu_1$, hence all $\propto$ the unique other state of that plane (S33865), and $u_3,u_4,u_5$ would span a line missing $W_4$; a dependent triple of distinct factors would put three states in a plane through $W_4$. So the $u_j$ are pairwise non-proportional and any three are independent. Sylvester on $\Lambda DM^{\mathsf T}=W_4W_b^{\mathsf T}$ gives $\operatorname{rank}\Lambda+\operatorname{rank}M\le|T|+1=B+3$, and $\operatorname{rank}M\ge\chi(W_b)=B$ ([[S0030]]), so $\operatorname{rank}\Lambda\le3$, hence $=3$. Any five of the $u_j$ then contradict L5 (S34160). So $|T|\ge B+3$. Upper bounds at $b=7,8$: $(\pi_{12}+\pi_{34})\otimes(\pi'_{12}+\pi'_{34}+\pi'_{56}+\pi'')$ with $\pi''=|e'_7\rangle$ or $\pi'_{78}$, eight products. $\square$

Comparison. 41 (1.4) notes that for $b\ge7$ the bound $P_0(4,b)\ge P_0(3,b)\ge\lceil\frac{14}{11}B\rceil$ ([[S32941]]) matches or beats $B+2$. Against $B+3$: $B+3>\lceil\frac{14}{11}B\rceil$ for $B=4,5,6,7$ ($7>6$, $8>7$, $9>8$, $10>9$), equality for $B=8,\dots,11$, and $\frac{14}{11}B$ wins from $B=12$ on. So S34280 is new exactly for $b\in\{7,\dots,14\}$ (and gives S34161 at $b=5,6$). It changes no slope ($B+3$ has slope $\frac12$) and nothing about $\gamma$. It is S0339 in the product class at $(4,7)$; at $(4,8)$ it gives $7<8=ab/4$.


## 4 Verdicts

- S34160 (L5), proof in 49, Section 4.3: **Correct with fixes** (wording only, no statement change). Every step checks: the frame formula (0), Lemma A (square-similarity), Lemma B (both sub-cases, including the two-pair exclusion), the coordinates and pictures, (4a)–(4e) including the Fourier obstruction. Fixes: (i) scope the $V_l$ rule and Step 1's "two only as a (D2) pair" to the five chosen states $\lambda_k$ (1.7; the space $V_*$ of 1.6 shows that other states of a $3$-space through $W_4$ can form a (D3) pair); (ii) say why $\zeta_1\ne\zeta_2$ in Lemma B (disjoint junk zeros, S33867); (iii) note $p^4=1$ in Step 0. The card S34160 is accurate as written; it can move to `refereed` on this file together with 49 (prover) once the coordinator accepts the fixes. The reduction S33867 was refereed by 49, not by me (spot checks only, 1.1).
- S34161 ($P_0(4,5)=P_0(4,6)=6$): **Correct**. Lower bound: S33866 (a), (b) plus L5, rechecked (2.1). Upper bound: explicit $2\times3$ pairing products (2.2). The Description's bearing paragraph is accurate.
- S33866 (a), (b), as used here: **Correct** (2.1).
- S33870: **Correct with fixes**, agreeing with 49: the Statement is right, but `assumes: [S33868]` has the wrong polarity under the README convention, and `kind: reduction` fails `build.py`. Deprecate with `superseded_by: S34161`.
- S33868: answered **no** by S34160; suggest `status: refuted`. S33869: answered **yes** by S34161.
- Novelty (Part 3): new against the ledger as a product-class statement; **no change** to $\gamma(4,5),\gamma(4,6)\in\{5,6\}$ or to S0339 at $(4,6)$.

No fix cards are needed: no Statement is wrong. One new card: S34280 ($P_0(4,b)\ge\lceil b/2\rceil+3$ for $b\ge5$; 3.1), in `cards-53/`, written by me, so it needs a referee other than me. Ids S34281–S34309 are unused.

Comparison with the other bounds of round 52 that I checked (S33866 (a), [[S32941]], [[S33590]] (3)): S34280 beats all of them for $b\in\{7,\dots,14\}$. I did not search every round-52 file for a finite bound on $P_0(4,b)$; a grep for "$P_0(4,7)$", "$P_0(4,8)$" and "$P_0(4,b)$" in the round directory finds only lines 41, 49 and this file.

## Hand-back

Referee line 53 on S34160/S34161 (49, Section 4.3). All by hand; `ledger/` untouched; new card S34280 in `cards-53/` (S34281–S34309 free).
- S34160 (L5): **Correct with fixes**, wording only. Every step rechecked: frame formula (0) (incl. the silent $p^4=1$), $J_V=g\odot\operatorname{span}\{\mathbf 1_S,\mathbf 1_{S^c}\}$ (square-similarity Lemma A; Lemma B both sub-cases; $\zeta_1\ne\zeta_2$ needs the disjoint junk zeros of S33867, unstated), the $(\beta,t)$ collinearity pictures, (4a)–(4e), and the Fourier obstruction ($D(\beta)+D(-\beta)=-2u_4e\beta^2$ is not constant). Fix: the "$V_l$ rule" (and Step 1's "two only as (D2)") hold for the five chosen $\lambda_k$, not for all states of $V$. The proof only uses that form. Line 41's second calibration space $V_*$ holds the (D3) pair $\{\mathbf 1_{P_4},|\bar e_4\rangle-|e_4\rangle\}$.
- Hand counterexample attempts (both calibration spaces, $s'=1$ with four singles, $s'=1$ from $\mathbf 1_{O_4}$ with $\nu_\infty$): each fails where the proof says. I listed all 8 states of $V_*$; 6 lie on one projective line.
- S34161 ($P_0(4,5)=P_0(4,6)=6$): **Correct**. The chain odd reduction, then S33866 (a), (b) (Sylvester, $\operatorname{rank}M\ge3$), then L5 rechecked. Upper bound: $(\pi_{12}+\pi_{34})\otimes(\pi'_{12}+\pi'_{34}+\pi'_{56}\text{ or }|e'_5\rangle)$.
- S33870: **Correct with fixes**, as 49 says: `assumes: [S33868]` reads as "$V$ exists" under the README polarity, and `kind: reduction` fails `build.py`. Deprecate it with `superseded_by: S34161`; set S33868 to `refuted` (no card uses it); S33869 is answered yes (a question cannot be `proved`).
- Novelty: new against the ledger (S0324 is the machine bound $\gamma(4,5)\ge5$; S33594 had $\{5,6\}$; no ledger product-rank card). $\gamma(4,5),\gamma(4,6)$ stay in $\{5,6\}$, and S0339 at $(4,6)$ stays open. What it says: a 5-term decomposition needs at least one term entangled across the cut. No slope information.
- NEW, PROVED (S34280): the same argument works for every $B\ge3$, so $P_0(4,b)\ge\lceil b/2\rceil+3$ for all $b\ge5$. Hence $P_0(4,7),P_0(4,8)\in\{7,8\}$, and $P_0(4,7)\ge ab/4$. It beats $\lceil\frac{14}{11}B\rceil$ (S32941) for $b=7..14$. My card needs a referee other than me.
