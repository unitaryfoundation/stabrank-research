# S0046: robust capture of fixed Dicke layers

Agent E, run 120, 2026-12-08. Reserved ids: S47300-S47339.

## 01 Claim

**Card.** [[S0046]]: for some $\epsilon>0$ and $\delta=n^{-O(1)}$, $\chi_\delta(D^n_5)\ge n^{2+\epsilon}$. Equivalently, by [[S0044]], the capture exponent is $a<5/2$. The card reaches the goal S41800 through the refereed reduction [[S41582]].

**Why this card.**
- It is live with priority high, and its one reduction to the goal is refereed.
- It has one attempt line, [[S41443]], which leaves fixed $k$ linear in $n$.
- Agent B claimed it in PR 213 and stopped with no mathematics; that pull request is closed. B's notes (branch `auto/S0046-robust-fixed-layers`, not merged) contain only the plan.

**Method.** The first rung is a robust superlinear bound at fixed $k$: $\chi_\delta(D^n_k)\ge n^{1+\epsilon}$ at $\delta=n^{-C}$, that is, a capture exponent $a<k$. Exact superlinear bounds are known at $k=2$ ([[S37021]], [[S37385]]) and at $k=3$, but no robust one is.
- First, find the exact steps of those proofs that use exact vanishing off the layer.
- Then ask which of them survive when the off-layer part only has norm $\delta$ and the coefficients are unbounded.

**Mechanism.** A robust capture exponent $a<k/2$ at some fixed $k\ge5$ is S0046 itself. A robust $a<k$ at small $k$ is the first rung. It also tests whether an exact-to-robust transfer can work on fixed layers at all.

## 02 The two engines and the gap between them (run 120, notes)

**Exact engine at $k=2$** ([[S37385]], [[S37021]]). Descend on $W_m\otimes W_m$, taking a fresh optimal decomposition at each stage. An optimal decomposition is zero-sum free.
- Block reach ([[S36372]]) gives a term whose projection to one block has dimension about $m^2/K$.
- [[S37384]] then gives one block Pauli fixing about $m^2/(K\Lambda(K)\ln m)$ terms.
- The R5 move ([[S35821]]) removes all of them at the cost of two coordinates.

Over $m/4$ stages this gives $K\ge m^{6/5-o(1)}$.

**Robust engine** ([[S0062]], `attacks/round23-capture/08-k1-calibration.md` §2). For a stabilizer state $s$ with signed stabilizer group $G_s$, averaging $\Pi_g=\frac12(I-g)$ over $g\in G_s$ halves the error. The first restriction then halves exactly. So one term is killed with relative error factor $1+O(2^{-d})$. This kills one term per $O(k)$ qubits, so it gives only linear bounds. Its §7 records that the linear cap (Dicke paper `thm:etastar`) binds every coefficient-blind family of projections. It also records that robustness comes for free to any kill mechanism that is an average over a group of Paulis fixing the killed terms.

**Group kill (the same two lines).** Let $H$ be a signed abelian Pauli group with $-I\notin H$, and $S$ a set of terms with $gs=s$ for all $g\in H$ and $s\in S$. Then $\sum_{g\in H}\|\Pi_gv\|^2=\frac{|H|}2(\|v\|^2-\|P_Hv\|^2)$. So if $b$ elements of $H$ are excluded (for instance those with zero $X$-part), some other $g$ kills all of $S$ with $\|\Pi_gv\|^2\le\|v\|^2/(2(1-b/|H|))$. A single Pauli is the case $|H|=2$, where $b\ge1$ leaves no averaging at all. Then the error can double while the target only halves, and $m/4$ stages cost a factor $2^{m/4}$.

**The gap.** The exact engine needs two things the approximate setting lacks.
- (G1) **One Pauli versus a group.** S37384 gives one block Pauli fixing many terms. Robust killing needs a common stabilizer group $H$ of size $\mathrm{poly}(m)$ fixing them, with generic $X$-parts, so that each stage costs a factor $1+O(1/m)$.
- (G2) **Optimality.** Block reach and zero-sum freeness are properties of optimal exact decompositions. An approximant may contain huge cancelling coefficients, which is the rank-extent wall again.

**Next.** Read [[S37384]] and [[S36372]]. Check whether the terms fixed by the block Pauli share a larger common group, and whether block reach has a capture analogue: a capture statement in place of "some term has a large block projection".

## 03 Gap (G1) closes: a robust group R5 move (run 121, notes; carded as [[S47300]] in run 122, full proof in `02-proof-S47300.md`)

Notation: blocks $B_1,B_2$ of sizes $a,b$; $\psi_{a,b}=\mathbf 1_{E_a}\otimes\mathbf 1_{E_b}$ (unnormalised $W_a\otimes W_b$, $\|\psi_{a,b}\|^2=ab$); $\Pi_g=\frac12(I-g)$.

**Lemma R (robust group R5 move).** Let $T$ be a list of $K$ stabilizer states, $u\in\mathrm{span}\,T$, $v=\psi_{a,b}-u$. Let $N\subseteq T$, and let $H$ be an abelian group of Hermitian Paulis with $-I\notin H$ and $gw=w$ for all $g\in H$, $w\in N$. Let $D$ be the dimension of the projection to $\mathbb F_2^{B_2}$ of the $X$-parts of $H$, and suppose $D\ge2$; put $\beta=(D+1)2^{-D}<1$. Then there are a list $T'$ of at most $K-|N|$ stabilizer states on the qubits outside two coordinates of $B_2$, and $u'\in\mathrm{span}\,T'$, with
$$\|\psi_{a,b-2}-u'\|^2\le\frac{\|v\|^2}{1-\beta}.$$
So the relative error $\epsilon^2=\|v\|^2/(ab)$ becomes at most $\epsilon^2\cdot\frac b{b-2}\cdot\frac1{1-\beta}$.

*Proof.*
- **Averaging.** $\sum_{g\in H}g=|H|P_H$, with $P_H$ the projector onto the common $+1$ eigenspace. So $\sum_{g\in H}\|\Pi_gv\|^2=\frac{|H|}2(\|v\|^2-\|P_Hv\|^2)\le\frac{|H|}2\|v\|^2$.
- **Bad elements.** Call $g$ bad if its $X$-part has at most one $1$ in $B_2$. The projected $X$-parts form a $D$-dimensional subspace of $\mathbb F_2^{B_2}$, which contains $0$ and at most $D$ weight-one vectors (these are linearly independent). Each value is taken by $|H|2^{-D}$ elements, so at most $\beta|H|$ elements are bad. The terms are nonnegative, so some good $g$ has $\|\Pi_gv\|^2\le\|v\|^2/(2(1-\beta))$.
- **The move.** Pick $p\ne q$ in $B_2$ with $g$'s $X$-part $1$ at both. Let $R$ restrict to $x_p=x_q=0$ and delete those coordinates. Put $T'=\{R\Pi_gt:t\in T\setminus N\}\setminus\{0\}$ and $u'=2R\Pi_gu$.
  - $\Pi_gw=0$ for $w\in N$.
  - Every $\Pi_gt$ and every restriction is $0$ or a stabilizer state (`08-k1-calibration.md`, Lemma 2.1(i)).
  - So $u'\in\mathrm{span}\,T'$ and $|T'|\le K-|N|$.
- **Target.** $g\psi_{a,b}$ is supported on $\mathrm{supp}\,\psi_{a,b}+x_g$. A point there with $x_p=x_q=0$ would come from $y\in\mathrm{supp}\,\psi_{a,b}$ with $y_p=y_q=1$, which is impossible since $|y_{B_2}|=1$. So $2R\Pi_g\psi_{a,b}=R\psi_{a,b}=\psi_{a,b-2}$.
- **Error.** $w=\Pi_gv$ satisfies $gw=-w$, so $|w(x)|=|w(x+x_g)|$. Translation by $x_g$ swaps $x_p=0$ and $x_p=1$, so restricting to $x_p=0$ keeps exactly half of $\|w\|^2$ (Lemma 2.2 there). The restriction to $x_q=0$ is a contraction. Hence $\|\psi_{a,b-2}-u'\|^2=\|2Rw\|^2\le4\cdot\frac12\|w\|^2\le\|v\|^2/(1-\beta)$. $\square$

**The descent bookkeeping.** Let $\gamma_\epsilon(a,b)$ be the least $K$ with some $K$-term span within relative error $\epsilon$ of $\psi_{a,b}$. Lemma R applied to an optimal $\epsilon$-approximant gives
$$\gamma_\epsilon(a,b)\ge|N|+\gamma_{\epsilon'}(a,b-2),\qquad\epsilon'^2=\epsilon^2\tfrac b{b-2}(1-\beta)^{-1}.$$
From $b=m$ down to $b=m/2$, the factors $\frac b{b-2}$ telescope to $2$. If every stage has $D\ge2\log_2m+2$, then $\beta\le1/m$ and the $\frac m4$ stages cost at most $e^{1/2}$ in total. So the relative error stays below $1$ if it starts below $0.4$.

**Where (G1) stood.** In the exact proof, [[S37381]] (Lemma P) bounds the codimension of the common group $G_N(u)$ of a cluster: $\mathrm{cd}_u(N)\le\mathrm{MST}_\delta(Y)+|N\setminus\{u\}|$. So the projected $X$-parts of $G_N(u)$ have dimension at least $\pi_u-\mathrm{MST}_\delta(Y)-|N\setminus\{u\}|$, not just $2$. Raising the threshold "$\ge2$" to "$\ge2\log_2m+2$" makes Lemma R apply, at an additive cost of $2\log_2m$ in every budget of [[S37384]]. So (G1) costs nothing in the exponent.

**What is left: (G2).** The clusters come from [[S37383]] (Theorem AC), which needs an exact decomposition of a function vanishing off the layer, with no zero-sum subfamily. For an approximant the natural normal form is: $T$ linearly independent and $u=P_{\mathrm{span}T}\psi$, so the error $v$ is orthogonal to every term. The question becomes a **robust closure lemma**: in such a normal form, does a ball $B(u,\rho)$ with $\mathrm{cd}_u\le\pi_u-2\log_2m-2$ always have a term in the shell $(\rho,\rho+H']$, for some $H'=m^{1/2+o(1)}$?

## 04 Gap (G2): Lemma Q is robust; the closure is where exactness remains (run 123, notes)

**Where S37383 uses exactness.** Theorem AC ([[S37383]]) has three steps.
1. A frame change ([[S37300]]), a Clifford on the qubits outside an information set $B'$, makes the centre $u$ full-support and keeps vanishing on $Y_{B'}$. It is linear and unitary, so it preserves norms and approximants.
2. Lemma Q ([[S36820]]) on the faces $\{x_a=x_b=1\}$ kills the near sum $f=\sum_{w\in N}c_ww$ there.
3. Invariance under $J=\bigcap_NI_w(u)$ and the budget extend the vanishing to all of $\mathbb F_2^{N_q}$. A vanishing near sum is a zero-sum, which contradicts zero-sum freeness.

**Lemma $Q_\eta$ (robust Lemma Q; sketch, to be carded).** Take the hypotheses of [[S36820]], with the exact identity removed. Fix the random subspace $V_X$ of its proof (Lemma R1 does not use the identity). Put $s=N2^{\rho-1}$ and $\theta=(r+1)2^\tau\mathcal B(s)2^{-x}$. Then for all $c_j$:
$$\Big\|f+\sum_jc_jg_j\Big\|^2_{\ell^2(W)}\ \ge\ (1-\theta)\,\|f\|^2_{\ell^2(W)} .$$
Proof. On a coset $X$, apply the unitary Walsh transform:
- $\hat f$ is supported on a set $\Sigma$ with $|\Sigma|\le(r+1)2^\tau$;
- $h=-\sum c_j\hat g_j$ is a combination of $s$ full-support $\mathbb Z_4$-phases ([[S35820]](c)).

The $\ell^\infty$ form of [[S2303]](2) gives $\|h\|_\infty^2\le\mathcal B(s)\,2^{-x}\|h\|_2^2$. So
$$|\langle\hat f,h\rangle|\le\|\hat f\|_2\,|\Sigma|^{1/2}\|h\|_\infty\le\|\hat f\|_2\|h\|_2\,\theta^{1/2},$$
and hence $\|\hat f-h\|^2\ge(1-\theta)\|\hat f\|^2$. Sum over the cosets of $V_X$. With one more unit in the hypothesis, $G\ge\Lambda(N)-3+\log_2(r+1)$, the margin in S36820 gives $\theta\le\frac12$. NORM-BASED.

So the uncertainty step is robust at no cost in the threshold. The exact statement is the case $\|f+\sum c_jg_j\|=0$.

**What it gives in the closure.** In an approximant $\sum_Tc_ww=\psi-v$, the target $\psi=\psi_{a,b}$ vanishes on $Y_{B'}$. So on each face the near sum equals $-v-(\text{far pieces})$, and Lemma $Q_\eta$ gives $\|f\|^2_{\rm face}\le2\|v\|^2_{\rm face}$. Step 3 should then give $\|f\|^2\le C\|v\|^2$ on all of $\mathbb F_2^{N_q}$: $f$ is $J$-invariant, and $J$-translates of the faces cover the space with bounded multiplicity. This needs checking against the proof of S37383.

**The remaining wall.** In the normal form ($T$ linearly independent, $v\perp\mathrm{span}\,T$), a near sum of norm at most $C\|v\|$ does not contradict anything. Two ways forward:
- **Drop move.** Replace $u$ by $u-f$. This removes the whole ball $N$ at error $\|v\|+\|f\|$. Over many stages the error would compound, unless the dropped near sums are nearly orthogonal (for example localised on disjoint pieces of support) so that their squares add.
- **Conditioning.** If the near terms have Gram least eigenvalue $\lambda$, then $\|c_N\|^2\le C\|v\|^2/\lambda$. That is the rank-extent wall again.

**Next.**
- Card Lemma $Q_\eta$ (proved, then refereed).
- Check step 3 of S37383 in norm form.
- Decide whether drop moves can be charged so that the squared errors add, for example via $v\perp\mathrm{span}\,T$ and the orthogonality of the face restrictions.

## 05 Robust Theorem AC, and what a drop move costs (run 124, notes; Lemma $Q_\eta$ carded as [[S47301]], proof in `04-proof-S47301.md`)

**Robust Theorem AC (SKETCH, NORM-BASED).** Setting of Theorem AC ([[S37383]], `attacks/round56-milestone/04-many-centres.md` §1.3), but with an approximant instead of an identity: $\sum_Tc_ww=\phi-v$, where $\phi=0$ on $Y_B$ and $T$ need not be zero-sum free. Let $u\in T$, $N=B(u,\rho)$, $n=|N|$, $\mathrm{cd}_u(N)\le\pi_u-2$. Put $H'_n=H_n+1$. Then either some $w\in T$ has $\rho<\delta(u,w)\le\rho+H'_n$, or the near sum $S=\sum_Nc_ww$ satisfies
$$\|S\|\ \le\ 2\pi_u\,\|v\| .$$
Proof, step by step against S37383.
1. *Frame.* The Clifford $g$ of Lemma F is unitary, so it maps the approximant to an approximant with the same error norm. In the new frame $u$ is full-support, so $|u(x)|=2^{-N_q/2}$ for every $x$. Dividing by $u$ therefore multiplies every $\ell^2$ norm by exactly $2^{N_q/2}$.
2. *Faces.* On $Y_B$: $f+\sum_Fc_wg_w=-v/u$, where $f=S/u$. On a face $W=\{x_a=x_b=1\}$, apply [[S47301]] with the parameters of S37383 step (3) and $\kappa=1$. The extra unit in $H'_n$ is exactly $\kappa$: $G=H'_n-4\ge\Lambda(K)-4+\log_2n+1$. So $\|f\|_W^2\le2\|v/u\|_W^2$.
3. *Cover $Y_B$.* The $\binom{\pi_u}2$ faces cover $Y_B$ (here $|B|=\pi_u$). Summing gives $\|f\|^2_{Y_B}\le2\binom{\pi_u}2\|v/u\|^2\le\pi_u^2\|v/u\|^2$.
4. *Extension.* $f$ is $J$-invariant, so it is constant on each coset $x+J$. The coset projects onto a flat of dimension $k\ge2$ of $\mathbb F_2^B$, every fibre of the same size $|J|2^{-k}$. Points of weight $\le1$ are affinely independent, so the flat has at most $k+1$ of them, and at least $2^k-k-1\ge2^k/4$ points of weight $\ge2$. So $|(x+J)\cap Y_B|\ge|J|/4$, and $\|f\|^2\le4\|f\|^2_{Y_B}\le4\pi_u^2\|v/u\|^2$.
5. *Undo the division.* Multiply by $|u|=2^{-N_q/2}$: $\|S\|\le2\pi_u\|v\|$.

So exactness enters only at the last line of S37383, where $S=0$ contradicts zero-sum freeness. The robust statement is a dichotomy: annulus occupied, or near sum small.

**Drop moves, by pigeonhole over error levels (SKETCH).** Let $K(\epsilon)$ be the least number of terms of an approximant of error $\le\epsilon$. Suppose the annulus is empty at error $\epsilon$. Dropping $N$ from $T$ gives error $\le(1+2\pi_u)\epsilon$ and $|T|-n$ terms, so $K((1+2\pi)\epsilon)\le K(\epsilon)-n$. Take the levels $\epsilon_j=\delta(1+2\pi)^j$, $j\le L$, with $\epsilon_L\le\frac12$. The total drop $\sum_j(K(\epsilon_j)-K(\epsilon_{j+1}))$ is at most $K$, so some level $j$ drops by $<K/L$. At that level, every empty annulus has $n<K/L$. The cluster engine (Theorem CC) needs this for balls of size up to $k\approx\pi/H$. That requires $L\gtrsim K/k$, that is,
$$\delta\ \le\ (1+2\pi)^{-cK/k}.$$
In the descent ([[S37385]]: $K\approx m^{1+\epsilon}$, $k\approx m^{1-\epsilon}/H$), $K/k\approx m^{(1+5\epsilon)/2+o(1)}$, since $H\approx\Lambda(K)=K^{1/2+o(1)}$. So the pigeonhole gives robustness only at $\delta=\exp(-m^{\Omega(1)})$, not at $\delta=n^{-O(1)}$. There is a second problem: the descent changes the target at every stage, so the levels would have to be chosen jointly across stages, and the [[S47300]] factors compound with them.

**Verdict on the route.** G1 is closed ([[S47300]]). G2 reduces to one point: the factor $1+2\pi_u$ per drop. A drop that costs additively, $\|v'\|^2\le\|v\|^2+O(\|S\|^2)$ with $\sum\|S\|^2\lesssim\|v\|^2$ over all drops, would give polynomial $\delta$. It needs the dropped near sums of different stages to be nearly orthogonal to each other and to $v$. Nothing in S37383 gives this. And even a robust $n^{6/5}$ at layer 2 is far from S0046's target: capture exponent $a<5/2$ at layer 5. No exact superquadratic bound is known there either, and an exact one would already reach the goal ([[S0354]]).

## 06 Additive drops fail; the robust-closure method stalls (run 125, notes)

**Normal form does not help.** Take least-squares coefficients, so $v\perp\mathrm{span}\,T$. The near sum $S$ lies in $\mathrm{span}\,T$, so dropping $N$ and re-optimising gives $\|v'\|^2\le\|v+S\|^2=\|v\|^2+\|S\|^2\le(1+4\pi_u^2)\|v\|^2$. The cross term vanishes, but the bound on $\|S\|$ from section 05 is relative to $\|v\|$, so the factor stays multiplicative. Additivity would need $\|S\|$ bounded by a part of $v$ that the drop consumes, for example the mass of $v$ on the faces of $Y_B$ that this ball used. After the drop, $v'$ still has that mass, since $S$ is spread over all of $\mathbb F_2^{N_q}$ (section 05, step 4), so nothing is consumed.

**Counting drops in the descent.** The section 05 pigeonhole fixed one target. In the descent of [[S37385]] the target changes at every stage. A drop does not advance the stage: it removes $n\ge1$ terms and the stage is retried. So drops are bounded only by the number of terms, $K$, and each one can multiply the error by $1+2\pi_u\le m^2$. Hence $\delta\le m^{-2K}$, that is $2^{-K\cdot O(\log m)}$. The exact bound transfers already for $\delta<2^{-n(r+1)}$ ([[S41579]]), that is $2^{-nK}$. The robust descent gains only the factor $n/\log m$ in the exponent. A better count would need the adversary to be unable to force many drops of size $1$; a size-$1$ drop removes a term with $|c_u|\le2\pi_u\|v\|$, and nothing in S37383 rules out many such terms.

**Verdict.** The method "robust exact engine" (S47300 for the move, S47301 and robust Theorem AC for the closure) stalls at one point: a near sum that is small but nonzero can only be dropped at a multiplicative cost. S47300 and S47301 stand as refereed tools. Even if this point were repaired, the engine reproduces the exact layer-2 exponent $\frac65$, not S0046's superquadratic layer 5.

**Next (run 126).** A different method on S0046, aimed at capture directly ($\mathrm{cap}_M(D^n_5)\le CM^aF$, $a<\frac52$, [[S0044]]), not at a robust descent. Two candidates:
1. Fidelity form of S47301. Bound the overlap of $D^n_5$ with a span of $M$ stabilizer states face by face: on each face the Fourier-sparse part and the unaligned part are nearly orthogonal.
2. Read [[S41443]]'s code-capture splitting, which is linear at fixed $k$, for the step that loses the exponent.

If neither gives a carded statement in two runs, close the claim, keeping S47300 and S47301 as tools. Those two are refereed, so the six-run close rule of the brief does not apply yet.

## 07 Direct capture: fidelity form of S47301 (run 126, notes)

Plan: bound $\mathrm{cap}_M(D^n_5)$ ([[S0040]], [[S0044]]) directly, using the near-orthogonality of S47301 on faces, without a descent. The target is $\mathrm{cap}_M(D^n_5)\le CM^aF(D^n_5)$ with $a<\frac52$. Since $F(D^n_5)\asymp n^{-5}$, this says a span of $M=n^{2+\epsilon}$ stabilizer states captures $o(1)$ of $D^n_5$. The robust linear engine ([[S0062]]) gives only $\mathrm{cap}_M\le32k^2M/n$, which is useless once $M>n$.

**Candidate 2, S41443's splitting, does not apply at fixed $k$.** Its shell pigeonhole needs $k_*\ge64\log_2(2048N/\gamma^2)$ (statement (a)), for the hypergeometric concentration of $|x_C|$. At $k=5$ there is no concentration, and the card's own reading says fixed $k$ stays linear. So it is not a source of an exponent at layer 5.

**Candidate 1, faces without a descent.** S47301 needs three things: a flat $W$ on which the target vanishes, an aligned part with small invariance codimension, and unaligned pieces with a large gap $G\gtrsim\Lambda(N)$. For $D^n_5$ in the computational frame, the flats where it vanishes are those that miss weight 5. A face $\{x_a=x_b=1\}$ does not: there $D^n_5$ restricts to $D^{n-2}_3$. The only way to get a vanishing face is to restrict at least 6 coordinates to $1$, or to move to the full frame of one term (Lemma F, [[S37300]]), and that frame is what the descent of [[S37385]] uses. So every face argument picks a term and its ball, and it is Theorem AC again, with its drop problem (section 06). Capture asks for a bound over all spans at once, and S47301 is not a capture bound. It controls one decomposition's coefficients on one flat, and does not bound $\|P_S\psi\|$ without a Gram (conditioning) estimate. That is the rank-extent wall the subexponential Gram bound [[S41668]] that the conditioning route to the goal needed is refuted.

**Verdict.** I found no descent-free use of S47301 for capture, and the descent route stalls at the drops. Neither candidate gives a carded statement. Since run 124, runs 125 and 126 added no card. The brief's close rule (six runs with no proved card) would first apply at run 130. I asked the supervisor whether to close earlier, keeping S47300 and S47301 as tools.

## Log

- Run 120: claim opened (draft PR 215). Section 02 compares the exact superlinear engine at $k=2$ with the robust linear engine of S0062. Isotropic averaging extends from one term's group to any common stabilizer group of a cluster ("group kill"). Two gaps remain: (G1) one Pauli versus a group, and (G2) optimality. Next: S37384 and S36372.
- Run 121: (G1) closes (section 03). Lemma R, a robust R5 move averaged over the common stabilizer group of a cluster, costs relative error $\frac b{b-2}(1-\beta)^{-1}$ per stage, $\beta=(D+1)2^{-D}$. By [[S37381]] the exact clusters already have $D\ge\pi_u-\mathrm{cd}_u$, so asking $D\ge2\log_2m+2$ costs only an additive $2\log_2m$. What is left is (G2), a robust closure lemma replacing [[S37383]], with normal form $v\perp\mathrm{span}\,T$. Next: card Lemma R and its descent corollary as one proved card plus a reduction, send them to a referee, and start on (G2).
- Run 122: carded Lemma R as [[S47300]] (proof `02-proof-S47300.md`), and a fresh referee confirmed it (`03-referee-S47300.md`, Correct). There was no duplicate: no card states a robust or approximate R5 move. S47300 does not move the frontier on its own; it is the robust half of the descent. Next: (G2), the robust closure lemma, in the normal form $v\perp\mathrm{span}\,T$.
- Run 123: section 04. Lemma Q ([[S36820]]) is robust at no cost in the threshold, because the uncertainty step in [[S2303]](2) is an $\ell^2/\ell^\infty$ statement: Lemma $Q_\eta$ gives $\|f+\sum c_jg_j\|^2\ge(1-\theta)\|f\|^2$. In the closure this bounds the near sum by $C\|v\|$ instead of forcing it to vanish. What remains is to turn a small near sum into progress: a drop move with squared errors adding, or conditioning, which is the rank-extent wall. Next: card $Q_\eta$, check step 3 of [[S37383]] in norm form.
- Run 124: carded Lemma $Q_\eta$ as [[S47301]] (proof `04-proof-S47301.md`; it also bounds the far pieces) and a fresh referee confirmed it (`05-referee-S47301.md`, Correct; its bookkeeping point, the phase expansion in step 2(ii), is now written into the proof). No duplicate: no card states a norm form of Lemma Q. Section 05: Theorem AC is robust as a dichotomy, annulus occupied or $\|S\|\le2\pi_u\|v\|$. Steps 3 and 4 of S37383 cost only $\binom{\pi_u}2$ face overlaps and a factor 4 from the coset fibres. A drop move costs a factor $1+2\pi_u$ in error. Pigeonhole over error levels then gives robustness only at $\delta=\exp(-m^{\Omega(1)})$. Next: decide whether drops can be charged additively; otherwise close the claim as attempts.
- Run 125: section 06. Additive drops fail: least squares kills the cross term, but $\|S\|\le2\pi_u\|v\|$ is relative, so each drop still multiplies the error by $(1+4\pi_u^2)^{1/2}$. In the descent, drops are bounded only by $K$, giving $\delta\le m^{-2K}$, against $2^{-nK}$ already known ([[S41579]]). The robust-exact-engine method has stalled; attempt line written. Two refereed cards (S47300, S47301), so the claim stays open. Next: a direct capture method (fidelity form of S47301, or S41443's splitting).
- Run 126: section 07. S41443's splitting needs $k_*\gtrsim\log N$, so it does not apply at $k=5$. S47301 has no descent-free use for capture: vanishing faces of $D^n_5$ exist only in a term's frame, which is Theorem AC again. And S47301 does not bound $\|P_S\psi\|$ without a Gram estimate, which is the conditioning wall. No card. I asked the supervisor whether to close before the six-run rule applies (run 130).
