# Round 24, agent 05: the conditioning / straightening route at $k=5$

**Status:** DONE 2026-09-29. Target-relative $\Lambda^+$ is BG-hard uncapped (Prop 1.2) and goal-equivalent capped (Prop 1.3); no obstruction $\ge3/2$ known, and rigid spans cannot use the top-scale mechanism (Cor 2.2); new weighted restricted spectral frame (Thm 3.1) makes $\beta$ irrelevant at $k=5$ and reduces everything to Conjecture 3.7 (WHC). No unconditional superquadratic bound.

## 0. Task
1. Pin down what "BG-hard" means for $\Lambda^+(r)\ge r^{-\beta}$, $\beta<3/2$, and whether it bites at the target-relative level needed at $k=5$.
2. Best known obstruction exponent for $\Lambda^+$ and for $\mu^+$ on candidate approximant spans; try to build one $\ge3/2$, or prove a bound for a natural class.
3. Combine route 23 Thm 2.1 + route 05 Cor 1.3 + frame (0.1): weakest high-dimensional conditioning statement that suffices at $k=5$.

Notation: $N=\binom n5$, $\psi=D^n_5$, $q=((1-\delta)/(1+\delta))^2$, $\xi$ = stabilizer extent, $\Xi(r)=\sup\{\xi(\eta):\lVert\eta\rVert=1,\chi(\eta)\le r\}$. For a stabilizer-spanned $V$, $\Lambda^+(V)=\max_S\lambda_{\min}(G_S)$ over stabilizer bases $S$ of $V$, and $\Lambda^+(r)=\inf_{\dim V=r}\Lambda^+(V)$. Master inequality (paper `thm:straighten`): if $\phi\in V$ is a $\delta$-approximant and $r=\dim V$, then $r\ge q\,\Lambda^+(V)/F$.

## 1. What "BG-hard" means, and whether it bites target-relatively

### 1.1 The hard statement
**Fact 1.1 (paper, end of `sec:straighten`; Proved there).** For every unit $\eta$ and every stabilizer-spanned $V\ni\eta$ of dimension $r$: $\xi(\eta)\le r/\Lambda^+(V)$. (Straighten, then $\xi(\eta)\le\lVert c\rVert_1^2\le r\lVert c\rVert_2^2\le r/\lambda_{\min}$.) Hence a universal bound $\Lambda^+(r)\ge\Lambda_0r^{-\beta}$ gives $\Xi(r)\le r^{1+\beta}/\Lambda_0$, and with $\xi(\ket T^{\otimes m})=2^{0.2285m}$,
$$\chi(\ket T^{\otimes m})\ \ge\ (\Lambda_02^{0.2285m})^{1/(1+\beta)}=2^{\Omega(m)}.$$
So "BG-hard" means: **implies the Bravyi–Gosset exponential lower bound on the exact stabilizer rank of $\ket T^{\otimes m}$** (record: $\tilde\Omega(m^2)$). It holds for EVERY $\beta<\infty$, not just $\beta<3/2$; and by route 05 Prop 3.2 even $\Lambda^+(r)\ge e^{-r^c}$ with $c<1/2$ beats the record directly. The threshold $3/2$ plays no role in the hardness; it is only the threshold at which the *Dicke* use of the same inequality becomes superquadratic.

Referee 07 and route 05 Prop 3.1 add: the restriction of $\Lambda^+$ to spans of states of dimension $\ge D$ equals $\Lambda^+$ (fattening by $\ket+^{\otimes D}$), hence is equally hard.

### 1.2 Target-containing spans are still BG-hard
Let $\mathcal T_n(\delta)$ be the class of stabilizer-spanned $V\subseteq\mathbb C^{2^n}$ with $\mathrm{dist}(\psi,V)\le\delta$ (spans that contain a $\delta$-approximant of $D^n_5$), and $\mathcal T^{\rm opt}_n(\delta)$ the subclass of spans of *optimal* (minimum-length) decompositions of some $\delta$-approximant.

**Proposition 1.2 (Proved).** Suppose $\Lambda^+(V)\ge(\dim V)^{-\beta}$ for every $V\in\mathcal T^{\rm opt}_n(\delta)$, for all $n$, for some fixed $\beta<\infty$ and $\delta<1$. Then $\chi(\ket T^{\otimes m})\ge2^{\Omega(m)}$. The same holds for the weaker hypothesis "every unit vector of every $V\in\mathcal T^{\rm opt}_n(\delta)$ has extent $\le(\dim V)^{1+\beta}$".

*Proof.* Take $m=n-6$ and the off-layer block $B=\{x:x_1=\dots=x_6=1\}$ (all its points have weight $\ge6$, so $B\cap\Lambda_5=\emptyset$). Let $\eta=\ket{1^6}\otimes\ket T^{\otimes m}$, supported in $B$, and for $0<\epsilon\le\delta$ put $\phi_\epsilon=(\psi+\epsilon\eta)/\sqrt{1+\epsilon^2}$ (note $\psi\perp\eta$). Then $\lVert\psi-\phi_\epsilon\rVert\le\epsilon\le\delta$, so the span $V$ of an optimal decomposition of $\phi_\epsilon$ lies in $\mathcal T^{\rm opt}_n(\delta)$, and $r=\dim V=\chi(\phi_\epsilon)\le\chi(\psi)+\chi(\ket T^{\otimes m})\le N+\chi(\ket T^{\otimes m})$.

Extent lower bound. Let $y_0$ be an optimal dual witness for $\ket T^{\otimes m}$: $\lvert\langle y_0,s\rangle\rvert\le1$ for every unit stabilizer $s$ on $m$ qubits and $\lvert\langle y_0,T^{\otimes m}\rangle\rvert^2=\xi(T^{\otimes m})$. Put $y=\ket{1^6}\otimes y_0$. For any unit stabilizer $s$ on $n$ qubits, $\langle y,s\rangle=\langle y_0,s'\rangle$ with $s'=(\bra{1^6}\otimes I)s$, which is $0$ or a stabilizer state of norm $\le1$; so $\lvert\langle y,s\rangle\rvert\le1$ and $y$ is a valid witness. Since $\psi$ vanishes on $B$, $\langle y,\phi_\epsilon\rangle=\epsilon\langle y_0,T^{\otimes m}\rangle/\sqrt{1+\epsilon^2}$, so $\xi(\phi_\epsilon)\ge\tfrac{\epsilon^2}{2}\,2^{0.2285m}$.

By Fact 1.1 and the hypothesis, $\tfrac{\epsilon^2}2 2^{0.2285m}\le r^{1+\beta}\le(N+\chi(T^{\otimes m}))^{1+\beta}$. With $\epsilon=\delta$ fixed and $N=O(m^5)$ this forces $\chi(T^{\otimes m})\ge2^{0.2285m/(1+\beta)-O(1)}$ for large $m$. $\square$

So the restriction "spans that actually approximate $D^n_5$", even to *optimal* decompositions, does not remove the hardness: the hard part rides along off the layer at negligible cost in $\delta$. What saves the Dicke application is the **dimension cap**, and the cap makes the statement goal-equivalent:

**Proposition 1.3 (Proved; the capped statement is exactly the goal).** Let $R=R(n)$ and $\beta\ge0$ with $R^{1+\beta}<qN/\rho_5$. Then the following are equivalent:
- (a) $\Lambda^+(V)\ge(\dim V)^{-\beta}$ for every $V\in\mathcal T_n(\delta)$ with $\dim V\le R$;
- (b) $\chi_\delta(D^n_5)>R$.

*Proof.* (b)$\Rightarrow$(a): the class in (a) is empty (any $V\in\mathcal T_n(\delta)$ with $\dim V\le R$ would give $\chi_\delta\le R$). (a)$\Rightarrow$(b): if $\chi_\delta\le R$, the optimal span $V$ has $r=\chi_\delta\le R$ and by the master inequality $r\ge q\Lambda^+(V)N/\rho_5\ge qr^{-\beta}N/\rho_5$, i.e. $r^{1+\beta}\ge qN/\rho_5>R^{1+\beta}$, contradiction. $\square$

**Reading (answer to Task 1).**
- The hard statement is exponential $T$-rank. It bites on the universal class, on high-dimensional spans (fattening), and on target-containing spans *without* a dimension cap (Prop 1.2).
- It does **not** bite at the level the $k=5$ proof needs, because that level carries the cap $\dim V\le n^{5/(1+\beta)}$; but there the statement is *literally equivalent to the goal* (Prop 1.3). So "not BG-hard" buys nothing by itself: there is no target-relative $\Lambda^+$ statement strictly between "BG-hard" and "the goal" unless the class is cut by **structural** properties of cheap approximants that the hard construction of Prop 1.2 violates.
- What the Prop 1.2 construction violates: the hard block $W=\ket{1^6}\otimes\mathrm{span}(\text{decomp of }T^{\otimes m})$ carries **zero layer weight**. So the first structural cut to make is layer weighting, i.e. the $\mu$ route (route 05 §3.2, route 18) or the peeled $\lambda^\perp$ of §3 below. Prop 1.2 does not transfer to them (§1.3).

### 1.2' Check of agent 01's §3.7 (coordinator request)
- **"Universal $\Lambda^+(r)\ge r^{-\beta}$ with ANY finite $\beta$ gives $\chi(T^{\otimes m})\ge2^{\Omega(m)}$ via $\Xi(r)\le r/\Lambda^+(r)$": VERIFIED** (Fact 1.1; exponent $0.2285m/(1+\beta)$). Even $\Lambda^+(r)\ge e^{-r^c}$, $c<1/2$, already beats $m^2$ (05 Prop 3.2).
- **"So only target-relative or class forms are realistic": needs a correction.** Target-relative *unweighted* $\Lambda^+$ is still BG-hard when uncapped (Prop 1.2: optimal decompositions of $\delta$-approximants of $D^n_5$ already suffice), and goal-equivalent when capped (Prop 1.3). What escapes is **layer weighting** ($\mu$, or §3's restricted weighted form), not target-relativity per se.
- **"Some stabilizer basis with $\lambda_{\min}\ge M^{-\beta}$, $\beta<3/2$, gives $M\ge n^{5/(1+\beta)}$": VERIFIED** (paper `thm:master` with $F=\rho_5/N$; the class contains every tower). §3 improves it: if the *restricted high* family has $\lambda_{\min}\ge M^{-\beta}$ for ANY fixed $\beta$, then $M\ge n^5/\mathrm{polylog}$ (Cor 3.3). Caveat: unrestricted $\lambda_{\min}(G_S)$ does not imply restricted conditioning, so this is a different class, not a strengthening of 01's.
- **"$\mu$ tower exponents $\le\sim0.54$": consistent** (best known $0.5365$).
- **"The $\mu$ route needs 05's band bound": VERIFIED** (23 Thm 3.2). §3 below removes the angle altogether by absorbing the low part into $L^2(U)$ (the frame (0.1) device), at the price of restricting the high states.

### 1.3 Weighted quantities escape every known hardness transfer
**Remark 1.4 (Proved, by citation plus one line).**
- Prop 1.2's block has $a_l=0$ for all its states, so it drops out of any layer-weighted quantity: by route 23 Prop 3.3, $\mu(S)$ only sees the projections $P_{\mathcal J^\perp}s_l$ of layer-carrying states, and $\psi\perp\mathcal J$.
- Fattening multiplies the integral Gram by $2^D$ (05 Prop 3.5), and dense embeddings lose $2^q$ in the extent argument (23 Prop 4.4). So no known reduction takes a weighted conditioning statement to a bound on $\xi$ better than $r2^q$, which is vacuous against $\xi(T^{\otimes q})=2^{0.2285q}$.
- **Consequence.** Weighted, restricted, spectral statements (§3) are the first ones that are (i) uncapped, so not goal-equivalent by triviality, (ii) not known to be BG-hard, (iii) sufficient at $k=5$.

**Referee 07 / route 05 claim, verdict.** "$\Lambda^+$ restricted to high-dimensional spans equals $\Lambda^+$, so it is BG-hard" is **Correct as stated** (fattening, FCYBC). It is **irrelevant to $k=5$**: §3 shows that at $k=5$ the high part of an approximant never needs *polynomial* conditioning of any exponent, only conditioning at the scale $n^{-3}\omega_5(T)\approx2^{-T}$ in the layer-weighted, low-restricted sense, and that statement is not reached by the fattening transfer.

---

## 2. Obstruction exponents

### 2.1 Table
Exponent $\beta$ means $\Lambda^+(r)\le Cr^{-\beta}$ (resp. $\mu^+$) along the family. "Relevant at $k=5$" means the family could sit inside a sub-$n^{2+\epsilon}$ approximant span in a way that the frame of §3 does not absorb.

| family | quantity | exponent | status | relevant at $k=5$? |
|---|---|---|---|---|
| $V_\ast=\mathrm{span}(\ket{000},\ket{+++})$ tower | $\Lambda^+$ / $\mu$ | $0.6293$ / $0.2177$ | Proved (paper; 05 Prop 3.4) | no: dims $O(\log r)$, absorbed by coverage |
| rigid $(0,3,3)$ span, $\lambda=(3-\sqrt3)/4$, tower | $\Lambda^+$ / $\mu$ | $1.0458$ / $0.468$ | Proved (paper; 01, 18) | no: same |
| annealed extremisers $r=4,5,6$ | $\Lambda^+$ | $1.2587,1.2489,1.2355$ | only if rigid (tower); annealed | no: same |
| 18's $V_4$ | $\mu$ | would be $0.690$ | **not rigid** (01 final: 5 rays, best basis $\lambda_{\min}(M)=1.397$) | no |
| rigid $\mathrm{span}(\delta_0,s,t,u)$ on 3 qubits (01 final, exhaustive) | $\mu$ | $0.5365$ | Proved by exhaustive search | no: dims $\le3$ |
| top-scale families (all overlaps $1/2$) | presented $\lambda$ | $2$ (sharp, `prop:topscale`) | presented basis only | no: never rigid (Lemma 2.1), path case straightens |
| $\mathbb Z_4$ ladder (47 Prop 2.1) | presented $\lambda=2^{-r/2}$ | exponential | re-basing gives KMS$(2^{-1/2})$, $\lambda\ge0.17$ (47 Prop 2.3) | no |
| double Haar chain (37 Prop 4.1) | presented $2^{-(L-T)}$ | exponential | closed by re-basing (36 §3) | no |
| Kerdock / MUB clusters | $\lambda\ge1/2$ | $0$ | Proved | no |
| $E(6)^{\otimes t}$ gadget ($7^t$ phases spanning $\delta_0$) | presented $\lambda_{\min}(G_7)^t$ | unknown | contains $\delta_0$: not rigid; exact-relation spans straighten (23 Prop 4.3) | no (§3.4) |
| $G_3^{\otimes k}$ (`rem:notalphabet`) | $\lambda$ | $3.076$ | NOT realisable (parity rule) | — |

**Answer to "is any obstruction $\ge3/2$ known?"** No. The best proved universal obstruction is $\beta^\ast\ge1.0458$; the best conditional one (rigidity of the annealed $r=4$ extremiser) is $1.2587$. For $\mu$ the best is $0.5365$ (01's rigid 4-dimensional span with a point). And **no** known obstruction is relevant to approximant spans at $k=5$ at all (§3.4).

### 2.2 Where a $\beta\ge3/2$ obstruction would have to come from
**Lemma 2.1 (pairs; Proved).** Let $s,t$ be stabilizer states with $\lvert\langle s,t\rangle\rvert=2^{-k/2}$, $k\ge1$. Then $\mathrm{span}(s,t)$ contains a third stabilizer ray iff $k\le2$.

*Proof.* Apply a Clifford $C$ with $Cs=\ket{0^n}$. Then $Ct$ has support a $k$-dimensional *linear* space $A\ni0$ (it overlaps $\ket{0^n}$). A CNOT circuit (fixes $\ket{0^n}$) maps $A$ to $\mathrm{span}(e_1,\dots,e_k)$, and diagonal Cliffords $S$, $CZ$ (fix $\ket{0^n}$ up to phase) remove the $\mathbb Z_4$-linear and quadratic phase. So the pair is Clifford-equivalent to $(\ket{0^k},\ket{+^k})\otimes\ket{0^{n-k}}$. A vector $a\ket{0^k}+b\ket{+^k}$ with $a,b\ne0$ has amplitude $a+b2^{-k/2}$ at $0$ and $b2^{-k/2}$ elsewhere, so it is flat on $\mathbb F_2^k$ iff $a=b2^{-k/2}(e^{i\theta}-1)$, and it is then a stabilizer state iff $x\mapsto e^{i\theta[x=0]}$ is a stabilizer phase on $\mathbb F_2^k$. For $\theta=\pi$ this is $(-1)^{\prod_j(1+x_j)}$, a stabilizer phase iff $\deg\le2$, i.e. $k\le2$. For $\theta\ne0,\pi$ it is never a stabilizer phase for $k\ge2$: restricted to the line $\{0,e_1\}$ and to $\{e_1,e_1+e_2\}$ the phase ratios are $e^{i\theta}$ and $1$, and a $\mathbb Z_4$-valued phase $i^{\ell}(-1)^q$ on the plane $\mathrm{span}(e_1,e_2)$ with three equal values and one value $e^{i\theta}$ forces $e^{i\theta}=\pm1$ (the second difference $f(0)-f(e_1)-f(e_2)+f(e_1+e_2)$ of $\ell+2q$ must be even). For $k=1$ the span is all of $\mathbb C^2$. $\square$

**Corollary 2.2 (Proved).** In a rigid span, all nonzero overlaps of the unique basis have modulus $\le2^{-3/2}$. Hence, by Gershgorin, $\Lambda^+(V)=\lambda_{\min}(G)\ge1-2^{-3/2}\Delta$, where $\Delta$ is the maximum degree of the overlap graph; more precisely $\lambda_{\min}\ge1-\max_l\sum_{l'\ne l}\lvert G_{ll'}\rvert$.

*Proof.* If $s,t$ in the basis had overlap modulus $2^{-1/2}$ or $1/2$, Lemma 2.1 gives a third stabilizer ray $u\in\mathrm{span}(s,t)\subseteq V$, and $u$ is not a multiple of any basis vector (it is a combination of $s,t$ with both coefficients nonzero, and the basis is independent). That contradicts rigidity. $\square$

**Consequences for building an obstruction (all Proved from 2.2).**
- A rigid family whose overlap graph has bounded degree $\Delta\le2$ has $\lambda_{\min}\ge1-2^{-1/2}=0.293$: rigid chains and rigid cycles are *never* ill-conditioned. Decay to $0$ in a rigid span needs some row with $\sum_{l'\ne l}\lvert G_{ll'}\rvert\ge1$, so some state must overlap at least $3$ others (towers do this: the $V_\ast^{\otimes m}$ row sum is $(1+2^{-3/2})^m-1$).
- The top-scale mechanism (overlaps $1/2$, the only one with a proved $r^{-2}$ rate) is **unavailable in rigid spans**. So the "$r^{-2}$" of `prop:topscale` cannot be made basis-independent by rigidity; it would need a non-rigid span all of whose (many) bases stay bad, and the one example known (path basis) straightens to $1/2$.
- Towers from small rigid $v$: $\beta\ge3/2$ needs $\lambda\le v^{-3/2}$; annealed $\Lambda^+(4,5,6)$ miss it by factors $1.40,1.50,1.60$, and the gap grows with $v$. So towers of small rigid spans do not reach $3/2$ (this is 23 Prop 4.1, restated).

**Attempted construction (negative).** I tried the two natural non-tower templates.
1. *Rigid high-degree cluster at scale $2^{-3/2}$ with frustrated phases* (a rigid analogue of `rem:notalphabet`'s $G_3$). With all moduli $2^{-3/2}$, $\lambda_{\min}\ge1-2^{-3/2}\Delta$, so one needs $\Delta\ge3$; for $\Delta=3$ the best frustrated gain pattern on a 3-cycle gives exactly $(3-\sqrt3)/4$ (this IS the $(0,3,3)$ span), and larger cliques at a single scale are capped at $r\le3$ at odd scale (`rem:lambdameasured`, triangle-free pencil graphs). Mixed scales are what towers use. No new family found.
2. *Point plus many phases* (23 §4.2): straightens in its exact-relation form (23 Prop 4.3) and has heuristic exponent $\approx1$ otherwise.

So I could not build a $\beta\ge3/2$ obstruction, and §3 shows it would not matter for the Dicke problem anyway: any family with bounded-dimension or polynomially conditioned (in the restricted, weighted sense) high part is absorbed.

---

## 3. The weighted restricted spectral frame (Task 3)

### 3.1 Setup
- $S=(s_l)$ is any finite family of unit stabilizer states (independence not needed) with $\phi\in V=\mathrm{span}\,S$; $A_l,d_l$ as usual.
- Threshold $T$: $L=\{l:d_l\le T\}$, $H=\{l:d_l>T\}$, $U=\bigcup_{l\in L}A_l$.
- Restricted high states $r_h=\mathbf 1_{U^c}s_h$ and their outside layer counts $a'_h=\lvert A_h\cap\Lambda_5\setminus U\rvert$.
- Admissible weights: any $\nu_h>0$ with $\nu_h\ge a_h'^2\,2^{-d_h}$. Canonical choices: $\nu_h=\max(a_h'^22^{-d_h},\,\cdot)$, or the uniform $\nu_h\equiv\omega_5(T)=\max_{d>T}\pi_5(d)^22^{-d}$ (admissible since $a'_h\le\pi_5(d_h)$).
- $B:\mathbb C^H\to L^2$, $c\mapsto\sum_hc_hr_h$; $G^R=B^\ast B$; $D=\mathrm{diag}(\nu_h)$; $K=D^{-1/2}G^RD^{-1/2}$ with eigenpairs $(\kappa_i,u_i)$; $f_i=BD^{-1/2}u_i$, so $\langle f_i,f_j\rangle=\kappa_i\delta_{ij}$.
- $R=\mathrm{range}\,B$, $R^\nu_{\ge\tau}=\mathrm{span}\{f_i:\kappa_i\ge\tau\}$, $R^\nu_{<\tau}=\mathrm{span}\{f_i:\kappa_i<\tau\}$. Equivalently $R^\nu_{<\tau}$ is spanned by the vectors $f=\sum_hc_hr_h$ with $\lVert f\rVert^2<\tau\sum_h\nu_h\lvert c_h\rvert^2$ along the $K$-eigenbasis.

### 3.2 The frame
**Theorem 3.1 (Proved).** For every $\tau>0$ and every unimodular $\sigma$ on $\Lambda_5$, with $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_{\Lambda_5}$,
$$\mathrm{cap}_{\psi_\sigma}(V)\ \le\ \frac{\lvert\Lambda_5\cap U\rvert}N+\frac{\lvert H\rvert}{N\tau}+\mathrm{cap}_{\psi_\sigma}(R^\nu_{<\tau}).$$
In particular, if $\kappa_{\min}:=\lambda_{\min}(K)\ge\tau$ the last term vanishes, and the phase-blind quantity of frame (0.1) satisfies $\kappa_U(V)\le\lvert H\rvert/\kappa_{\min}$.

*Proof.*
1. $V\subseteq L^2(U)\oplus R$: for $v=\sum_lc_ls_l$, $\mathbf 1_{U^c}v=\sum_{h\in H}c_hr_h\in R$ because every low state vanishes off $U$. The two summands are orthogonal ($R\subseteq L^2(U^c)$), so $\mathrm{cap}(V)\le\mathrm{cap}(L^2(U))+\mathrm{cap}(R)=\lVert\mathbf 1_U\psi_\sigma\rVert^2+\mathrm{cap}(R)=\lvert\Lambda_5\cap U\rvert/N+\mathrm{cap}(R)$.
2. $R=\mathrm{span}\{f_i\}$ (all $f_i$, including $f_i=0$ when $\kappa_i=0$), and $R=R^\nu_{\ge\tau}\oplus R^\nu_{<\tau}$ orthogonally, so capture is additive.
3. For $f=BD^{-1/2}u\in R^\nu_{\ge\tau}$ ($u$ in the span of the $u_i$ with $\kappa_i\ge\tau$): $\lVert f\rVert^2=u^\ast Ku\ge\tau\lVert u\rVert^2$. Also $\lvert\langle\psi_\sigma,r_h\rangle\rvert\le N^{-1/2}a'_h2^{-d_h/2}\le N^{-1/2}\nu_h^{1/2}$, since $r_h$ has modulus $2^{-d_h/2}$ on $A_h\setminus U$ and $\psi_\sigma$ is supported on $\Lambda_5$. Hence $\lvert\langle\psi_\sigma,f\rangle\rvert\le N^{-1/2}\sum_h\lvert u_h\rvert\le\sqrt{\lvert H\rvert/N}\,\lVert u\rVert\le\sqrt{\lvert H\rvert/(N\tau)}\,\lVert f\rVert$.
4. For $\kappa_U$: if $\kappa_{\min}>0$ then $B$ is injective; for $f\in V$ write $\mathbf 1_{U^c}f=Bc$. Then $\lVert f\rVert_{1,\Lambda\setminus U}\le\sum_h\lvert c_h\rvert a'_h2^{-d_h/2}\le\sqrt{\lvert H\rvert}\,(c^\ast Dc)^{1/2}\le\sqrt{\lvert H\rvert/\kappa_{\min}}\,\lVert\mathbf 1_{U^c}f\rVert$. $\square$

This is exactly the combination asked for: route 23 Thm 2.1 (exactly additive eigen-split), route 05 Cor 1.3 / (F2) (the low part is paid by coverage, with no conditioning), and frame (0.1) (the low part is absorbed into $L^2(U)$, so **no low/high angle appears**). The new ingredient is the weight $\nu_h\approx a_h'^22^{-d_h}$ on the *restricted* states.

### 3.3 Reading at $k=5$
**Corollary 3.2 (anatomy; Proved).** Let $\phi$ be a $\delta$-approximant of $D^n_5$ whose span has a stabilizer basis $S$ of size $M\le n^{2+\epsilon}$. Then for **every** such $S$, **every** $T\le n^{3/5-2\epsilon}$ and **every** admissible $\nu$,
$$\mathrm{cap}\big(R^\nu_{<\tau}\big)\ \ge\ 1-\delta^2-O(n^{-\epsilon}),\qquad\tau=n^{-3+2\epsilon}.$$
With the uniform weight this says: the capturing directions are $f=\sum c_hr_h$ with $\lVert f\rVert^2<n^{-3+2\epsilon}\,\omega_5(T)\,\lVert c\rVert^2$, i.e. ill-conditioned at scale $n^{-3}T^{10}2^{-T}$; at $T=n^{3/5-2\epsilon}$ that is $2^{-n^{3/5-2\epsilon}(1-o(1))}$.

*Proof.* $\lvert\Lambda\cap U\rvert\le\lvert L\rvert B_5(T)\le n^{2+\epsilon}T^5(1+o(1))/120$, so $\lvert\Lambda\cap U\rvert/N=O(n^{-3+\epsilon}T^5)=O(n^{-9\epsilon})$; and $\lvert H\rvert/(N\tau)\le121n^{2+\epsilon}n^{-5}n^{3-2\epsilon}=O(n^{-\epsilon})$. Theorem 3.1 with $\sigma=1$ and $\mathrm{cap}(V)\ge1-\delta^2$. $\square$

**Corollary 3.3 (polynomial ill-conditioning of any exponent is harmless; Proved).** Fix $\beta\ge0$ and $C>5\beta+1$, and let $T=C\log_2n$. If some stabilizer basis $S$ of the span of a $\delta$-approximant has restricted high Gram $\lambda_{\min}(G^R)\ge M^{-\beta}$, then $M\ge(1-\delta^2-o(1))\,N/B_5(C\log_2n)=n^5/\mathrm{polylog}(n)$.

*Proof.* We may assume $M\le N$. Uniform weights give $\kappa_{\min}\ge M^{-\beta}/\omega_5(T)$. Theorem 3.1: $1-\delta^2\le MB_5(T)/N+M\omega_5(T)M^\beta/N\le MB_5(T)/N+N^\beta\omega_5(T)$, and $N^\beta\omega_5(T)=O(n^{5\beta}T^{10}n^{-C})=o(1)$. $\square$

*Attribution.* With uniform weights and no tame classes this is route 30 Cor 2.2 (tolerance $2^{-X}$, $2X\lesssim T$) specialised to $X=\beta\log M$; what is new here is only the reading, plus the weighted refinements of §3.4, which the unweighted form lacks.

So at $k=5$ the exponent $\beta$ of the straightening route is simply **not the right parameter**: the $3/2$ threshold comes from pricing every basis state at the worst weight $\rho_5$. Pricing each state at its true weight $a^22^{-d}$ and paying the low states by coverage leaves only *exponential* ill-conditioning (scale $2^{-T}$, $T$ up to $n^{3/5}$) as a possible obstruction. This covers every tower of any exponent, the table of §2.1, and (because the Gram is the restricted one) the carving gadgets below.

### 3.4 Three refinements that remove the known failure modes
**Lemma 3.4 (zero-layer states drop out; Proved).** Let $H_0=\{h:a'_h=0\}$, $H_+=H\setminus H_0$, $R_0=\mathrm{span}\{r_h\}_{h\in H_0}$, $P_0$ the projection onto $R_0^\perp$. Then $\mathrm{cap}_{\psi_\sigma}(R)=\mathrm{cap}_{\psi_\sigma}(\mathrm{span}\{P_0r_h\}_{h\in H_+})$ and $\langle\psi_\sigma,P_0r_h\rangle=\langle\psi_\sigma,r_h\rangle$. So Theorem 3.1 holds with the family $g_h=P_0r_h$, $h\in H_+$, and $\lvert H_+\rvert$ in place of $\lvert H\rvert$.

*Proof.* Each $r_h$, $h\in H_0$, vanishes on $\Lambda_5$ (on $U$ by restriction, off $U$ by $a'_h=0$), so $\psi_\sigma\perp R_0$, $P_0\psi_\sigma=\psi_\sigma$, and $R=R_0\oplus P_0\,\mathrm{span}\{r_h\}_{H_+}$ orthogonally with $\mathrm{cap}(R_0)=0$. Then rerun steps 2–4 of Theorem 3.1. $\square$

This is route 23 Prop 3.3 transplanted to the restricted family. **It deletes the BG-hard block of Prop 1.2 outright** (all its states lie in $B=\{x_1=\dots=x_6=1\}$, off the layer), whatever its conditioning.

**Lemma 3.5 (single states are never ill-conditioned; Proved).** Take $T\le n^{3/5-2\epsilon}$, $\lvert L\rvert\le M\le n^{2+\epsilon}$, and weights $\nu_h=a_h'^22^{-d_h}$ on $H_+$. Then every diagonal entry of $K$ satisfies $K_{hh}=\lVert r_h\rVert^2/\nu_h\ge c\,n^{-3+10\epsilon}$, which is $\ge n^{8\epsilon}\tau$ for $\tau=n^{-3+2\epsilon}$. (With $P_0$: $\lVert g_h\rVert\ge\lVert\mathbf 1_{\mathrm{Priv}}r_h\rVert$ gives the same bound whenever $A_h\setminus U$ has a layer point outside the $H_0$ supports; otherwise put $h$ into $H_0$'s span test. I state the lemma for $r_h$.)

*Proof.* $K_{hh}=\lvert A_h\setminus U\rvert/a_h'^2\ge1/a'_h\ge1/B_5(d_h)$, since $a'_h\le\lvert A_h\setminus U\rvert$.
- If $d_h\le T+\log_2(2M)$: $B_5(d_h)\le(T+\log_22M)^5/120\cdot(1+o(1))\le n^{3-10\epsilon}$.
- If $d_h>T+\log_2(2M)$: $\lvert A_h\cap U\rvert\le\lvert L\rvert2^T<2^{d_h-1}$, so $K_{hh}\ge2^{d_h-1}/B_5(d_h)^2$. Together with $K_{hh}\ge1/B_5(d_h)$ this is $\ge\min_d\max(1/B_5(d),2^{d-1}/B_5(d)^2)$ over $d$, which is at least a positive absolute constant ($\approx6.7\cdot10^{-4}$, attained near $d=15$) for $d\le(120n^3)^{1/5}$ and exponentially large beyond. $\square$

**Consequence.** Route 35's PCC counterexample (a $(T+1)$-flat carved down to one point $p$ by low flats) has $K_{hh}=1$: it is neutralised by the weights, whereas it kills the unweighted $\lambda^\perp$ of route 30. Every carving gadget is a single-state phenomenon and is neutralised the same way. An ill-conditioned direction of $K$ must be a **collective** near-cancellation.

**Proposition 3.6 (exact dependencies; Proved, with a Sketch for the general re-basing).** Let $S$ be a basis.
- (a) $\ker B\ne0$ iff $V_H\cap L^2(U)\ne0$, where $V_H=\mathrm{span}\{s_h\}_H$. (Indeed $Bc=0$ iff $\sum c_hs_h$ vanishes off $U$.) Such directions give $f=0$ and contribute nothing to capture.
- (b) If $w=\sum_hc_hs_h\in L^2(U)$ is a multiple of a stabilizer state $u$, swapping $u$ for any $s_h$ with $c_h\ne0$ gives a new stabilizer basis with the same $U$ (since $A_u\subseteq U$: either $d_u\le T$, or $u\in H$ with $r_u=0$), and $\dim\ker B$ drops by one.
- (c) *Sketch.* If $V\cap L^2(U)$ is stabilizer-spanned, iterating (b) removes all exact dependencies. In general it need not be; then (a) still makes the dependency harmless for the spectral form.

Example: the $E(6)^{\otimes t}$ gadget phases $s_j$ on a $6t$-flat, with $\delta_0\in U$ (via some low term), satisfy $\sum_ja_jr_j=0$; since $\delta_0\in V$ is a stabilizer state, (b) swaps it in and the dependency disappears.

### 3.5 The weakest sufficient statement, and the adversary zoo
**Conjecture 3.7 (WHC: weighted high conditioning; Conjecture).** There are $\epsilon>0$ and $n_0$ such that for $n\ge n_0$ and every family of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits with span $V$, some stabilizer basis $S$ of $V$ and some $T\le n^{3/5-2\epsilon}$ make the weighted restricted matrix $K$ (Lemma 3.4 form, weights $\nu_h=a_h'^22^{-d_h}$) have **no eigenvalue in $(0,n^{-3+2\epsilon})$**.

*Spectral weakening (Conj 3.7s).* Only $\mathrm{cap}(R^\nu_{<n^{-3+2\epsilon}})\le\frac12(1-\delta^2)$ is required, for the span of a $\delta$-approximant.

**Proposition 3.8 (Proved).** Conj 3.7 implies $\chi_\delta(D^n_5)>n^{2+\epsilon}$ for every constant $\delta<1$, hence $\chi(\ket T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$ (paper, `cor:beta2`). Conj 3.7s implies the same.

*Proof.* Under Conj 3.7 the only directions of $R^\nu_{<\tau}$ are $f_i$ with $\kappa_i=0$, i.e. $f_i=0$, so $\mathrm{cap}(R^\nu_{<\tau})=0$, contradicting Cor 3.2 for $M\le n^{2+\epsilon}$. For 3.7s, Cor 3.2 directly. $\square$

It is the weakest *conditioning* statement about high pieces I can find that suffices at $k=5$: the low part is unrestricted (coverage), the angle is gone (frame (0.1)), off-layer states are free (Lemma 3.4), single-state carving is free (Lemma 3.5), exact dependencies are free in the spectral form (Prop 3.6), and the tolerance is $n^{-3}$ **relative to weights** $a^22^{-d}$, i.e. about $2^{-T}$ in absolute terms, with $T$ up to $n^{3/5}$.

**Adversary checks (each Proved from the cited facts).**

| adversary | where it sits | Conj 3.7 status |
|---|---|---|
| towers of any exponent, path basis, plane chain | dims $O(\log r)\le T$: inside $U$ | vacuous (not in $H$) |
| BG-hard block of Prop 1.2 | off the layer | deleted by Lemma 3.4 |
| route 35 carving gadget (PCC counterexample) | one carved high state | $K_{hh}=1$ (Lemma 3.5) |
| Kerdock / MUB clusters on a common $d$-flat, $d>T$, uncut | $G\succeq\frac12I$ | $\kappa_{\min}\ge2^{d-1}/B_5(d)^2$ |
| $\mathbb Z_4$ ladder, hyperplane form (47): $\lambda=2^{-(n-1)/2}$ on dims $n-1$ | high | $\kappa_{\min}\ge2^{-(n-1)/2}\cdot2^{n-1}/B_5(n)^2=2^{(n-1)/2}/n^{O(1)}$: passes **even unre-based** |
| double Haar chain (37) | high, nested | passes after re-basing (36 §3) |
| $E(6)^{\otimes t}$ phases with $\delta_0\in U$ | exact dependency | removed by Prop 3.6(b) |
| flat-fattened leakage chain (route 47 §4.4) | fattened planes carved to 3 chain points | unre-based: $K\approx G_{\rm chain}/9$, exponentially small (fails); re-based to the chain point masses (05 Prop 3.6 peeling) the planes fall inside $U$: passes |
| fattened spans $V_0\otimes\ket+^{\otimes D}$, $D>n^{3/5}$ | high only | reduces to $\lambda_{\min}(M_{S_0})\ge n^{O(1)}2^{-D}$ for the integral Gram (below) |

**On fattened spans (Proved).** For $V=V_0\otimes\ket+^{\otimes D}$ every stabilizer basis is $S_0\otimes\ket+^{\otimes D}$ (FCYBC, 05 Prop 3.1), $U=\emptyset$ for $T<D$, and $\nu_h=a_h^22^{-d_{0,h}-D}$ with $1\le a_h\le B_5(n)$ on $H_+$. Writing $G=\Delta M\Delta$ with $\Delta=\mathrm{diag}(2^{-d_{0,h}/2})$, the Rayleigh quotient of $K$ is $y^\ast My\cdot2^D/\sum_ha_h^2\lvert y_h\rvert^2$ with $y=\Delta c$. So Conj 3.7 on fattened spans says exactly
$$\max_{S_0}\lambda_{\min}\big(A^{-1}M_{S_0}A^{-1}\big)\ \ge\ n^{-3+2\epsilon}2^{-D},\qquad A=\mathrm{diag}(a_h),$$
which is route 23's "M-form (c)" at the very weak scale $2^{-D}$ with $D>n^{3/5}$. Towers give only polynomial decay of $\lambda_{\min}(M)$, and 23 Prop 4.4's $2^q$ loss shows no BG transfer.

**Proposition 3.9 (Conj 3.7 is not known to be BG-hard or record-beating; Proved as a statement about the known reductions).** The only known reductions from conditioning to rank go through $\xi(\eta)\le(\sum\lvert c_l\rvert)^2$. Under Conj 3.7, for a unit $\eta\in V$ with high-only basis, $(\sum_h\lvert c_h\rvert)^2\le(\sum_h\nu_h^{-1})\,c^\ast Dc\le(\sum_h\nu_h^{-1})/\kappa_{\min}\le r\,2^{n}n^{3-2\epsilon}$, since $\nu_h\ge2^{-d_h}\ge2^{-n}$. Against $\xi(T^{\otimes q})=2^{0.2285q}$ with $q\le n$ this is vacuous. The Prop 1.2 block is deleted (Lemma 3.4), and fattening lands in the $M$-form above. $\square$

### 3.6 Relation to the round-23 conjectures (Proved implications)
- **Restricted PCC $\Rightarrow$ Conj 3.7.** If $\lambda_{\min}(G^R)\ge2^{-cT}$ with $c<1$ (route 30's $\lambda^\perp$ with $Z_0=L^2(U)$, no tame classes), then $\kappa_{\min}\ge2^{-cT}/\omega_5(T)\gg n^{-3}$. Conj 3.7 is strictly weaker: it survives route 35's refutation of PCC (Lemma 3.5).
- **Conj 3.7 $\Rightarrow$ phase-blind frame at $k=5$.** Theorem 3.1 gives $\kappa_U\le\lvert H\rvert n^{3-2\epsilon}\le n^{5-\epsilon}=o(N)$. This is far weaker than route 37's Conj 6.1 ($\kappa_U\le CM\,\mathrm{polylog}$), and it is all that $k=5$ needs; it matches the brief's "$\kappa_U\le CM^a$, $a<5/2$" ($a=1+(3-2\epsilon)/(2+\epsilon)<5/2$).
- **Route 23 Conj 2.3** (unrestricted Gram, weight $\rho_5$, $\tau=r^{-\beta}$) and **Conj 3.7s** (restricted Gram, weights $a^22^{-d}$, $\tau=n^{-3+2\epsilon}$ relative) are incomparable as stated; 3.7s is the version in which the threshold becomes exponential in absolute terms and the low part and the angle disappear.
- **Route 05 Cor 2.4** (angle $\ge n^{5s-3+2\epsilon}$ plus small $\mathrm{cap}(V_H)$): Theorem 3.1 replaces the angle by the restriction to $U^c$. The two are not comparable in general, but the restriction is what makes the carving/leakage gadgets harmless (they have small angle yet pass Lemma 3.5).

### 3.7 Anatomy of a counterexample to Conj 3.7 (Proved)
A violation is a collective weighted near-cancellation $f=\sum_{h\in H_+}c_hg_h$ with $\lVert f\rVert^2<n^{-3+2\epsilon}\sum_ha_h'^22^{-d_h}\lvert c_h\rvert^2$ in **every** stabilizer basis and at **every** $T\le n^{3/5-2\epsilon}$, involving at least two states (Lemma 3.5), not an exact dependency removable by Prop 3.6(b). Split its support:
- (E1) *band states*, $T<d_h\le T+\log_2(2M)$, which $U$ can carve. **Averaging lemma (Proved):** for $T_0=n^s$ some $T\in[T_0,2T_0]$ has at most $M\lceil\log_2(2M)\rceil/T_0=\tilde O(n^{2+\epsilon-s})$ band states (each state lies in the band for at most $\lceil\log_2 2M\rceil$ integer values of $T$). So (E1) involves few states, each with coverage $\le B_5(2T_0+\log 2M)$, total $\tilde O(n^{2+\epsilon+4s})\ll N$ for $s<3/4-\epsilon$; but coverage of the band does not by itself bound its contribution to $K$.
- (E2) *uncarved states* ($\lVert r_h-s_h\rVert^2\le M2^{T-d_h}$), for which the cancellation must be at absolute scale $\le n^{-3}\omega_5(T)\approx2^{-T}$: exponentially deep near-dependence among high stabilizer states, which fattening shows can exist for all we know, but then Conj 3.7 reduces to the integral-Gram statement of §3.5.

This is route 05's (E1)/(E2) dichotomy again, but with the angle removed and the scales made explicit: (E1) is polynomially weighted and involves $\tilde O(n^{2+\epsilon-s})$ states; (E2) needs $2^{-T}$-deep cancellation.

---

## Hand-back

**Main results.**

| # | statement | label |
|---|---|---|
| 1.1 | "BG-hard" = implies $\chi(T^{\otimes m})\ge2^{\Omega(m)}$ via $\xi\le r/\Lambda^+$; holds for EVERY finite $\beta$, not just $\beta<3/2$ | Proved (paper) |
| 1.2 | $\Lambda^+\ge r^{-\beta}$ on spans of *optimal decompositions of $\delta$-approximants of $D^n_5$* (no dimension cap) is still BG-hard: add $\epsilon\,\ket{1^6}\otimes\ket T^{\otimes(n-6)}$ off the layer | Proved |
| 1.3 | With the cap $\dim V\le R$, $R^{1+\beta}<qN/\rho_5$, the target-relative $\Lambda^+$ statement is *equivalent* to $\chi_\delta(D^n_5)>R$ | Proved |
| 1.2' | Agent 01 §3.7: the universal reduction and the "some basis with $\lambda_{\min}\ge M^{-\beta}$" class are Correct; "target-relative escapes hardness" is Wrong for unweighted $\Lambda^+$ (1.2); weighting is what escapes | Verified |
| 1.4 | Weighted quantities escape every known transfer (off-layer blocks drop out; fattening/embeddings lose $2^q$) | Proved (with 23 Props 3.3, 4.4) |
| 2.1 table | No obstruction $\ge3/2$ is known: $\Lambda^+$: $1.0458$ proved, $1.2587$ if the annealed $r=4$ extremiser is rigid; $\mu$: $0.5365$. None is relevant to approximant spans at $k=5$ | Proved / cited |
| 2.1 | A pair of stabilizer states spans a third stabilizer ray iff its overlap modulus is $2^{-1/2}$ or $1/2$ | Proved |
| 2.2 | Rigid spans have all overlaps $\le2^{-3/2}$, so $\lambda_{\min}\ge1-\max_l\sum_{l'}\lvert G_{ll'}\rvert$; rigid chains/cycles have $\lambda\ge0.293$; the top-scale ($r^{-2}$) mechanism is unavailable in rigid spans | Proved |
| 3.1 | **Weighted restricted spectral frame:** $\mathrm{cap}(V)\le\lvert\Lambda\cap U\rvert/N+\lvert H_+\rvert/(N\tau)+\mathrm{cap}(R^\nu_{<\tau})$, phase-blind, no angle, any family | Proved |
| 3.2 | $k=5$ anatomy: a sub-$n^{2+\epsilon}$ approximant has, in every basis and at every $T\le n^{3/5-2\epsilon}$, its capture in directions ill-conditioned at scale $n^{-3}\omega_5(T)\approx2^{-T}$ | Proved |
| 3.3 | Polynomial ill-conditioning of ANY exponent in the restricted high Gram is harmless ($n^5/\mathrm{polylog}$); = route 30 Cor 2.2 specialised | Proved |
| 3.4–3.6 | Off-layer states drop out; single carved states are never ill-conditioned (kills route 35's PCC counterexample); exact dependencies are harmless and often re-basable | Proved (3.6(c) Sketch) |
| 3.7 | **WHC:** some basis and $T\le n^{3/5-2\epsilon}$ give the weighted restricted matrix $K$ no spectrum in $(0,n^{-3+2\epsilon})$ | Conjecture |
| 3.8 | WHC (or its spectral form) $\Rightarrow\chi_\delta(D^n_5)>n^{2+\epsilon}$ at every constant $\delta$ $\Rightarrow\chi(T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$ | Proved |
| 3.9 | WHC is not known BG-hard or record-beating; on fattened spans it is the integral-Gram "M-form" at scale $2^{-D}$, $D>n^{3/5}$ | Proved (about known reductions) |
| 3.7' | Every zoo adversary passes WHC (towers vacuous, Z$_4$ ladder even unre-based, leakage chain after re-basing, fattened spans reduce to M-form) | Proved per item |

**Best exponent at $k=5$.**
- Unconditional: nothing beyond the known $n^{2+5\epsilon}$ for "all dimensions $\le n^{3/5-\epsilon}$" (05 Cor 1.3), and $n^5/\mathrm{polylog}$ for the class "restricted high Gram at $T=C\log n$ polynomially conditioned, any exponent" (Cor 3.3, essentially route 30's class).
- Conditional: WHC (Conj 3.7) gives $\chi_\delta(D^n_5)>n^{2+\epsilon}$ at constant $\delta$, hence $\chi(\ket T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$. Via the $\Lambda^+$ route itself: $n^{5/(1+\beta)}$ ($n^{2.444}$ at $\beta^\ast=1.0458$), but that route is BG-hard universally and goal-equivalent target-relatively (Props 1.2–1.3), so I recommend retiring it.

**Answers to the three questions.**
1. BG-hard means "implies exponential $T$-rank". It bites on universal, high-dimensional and uncapped target-containing spans; at the capped level it is replaced by exact goal-equivalence. It does not bite on layer-weighted statements.
2. No obstruction $\ge3/2$ is known or constructible from towers of small rigid spans; rigid spans cannot use the top-scale mechanism (Cor 2.2). More importantly, $\beta$ is the wrong parameter at $k=5$ (Cor 3.3): only $2^{-T}$-deep ill-conditioning of weighted restricted high pieces can obstruct.
3. The weakest high-dimensional conditioning statement found is WHC (Conj 3.7); its spectral form 3.7s is the weakest statement of this type that suffices. Proved parts: all single-state and off-layer failure modes. Open core: collective near-cancellations, split into (E1) $\tilde O(n^{2+\epsilon-s})$ band states and (E2) $2^{-T}$-deep dependence among uncarved high states (§3.7).

**Next step.**
- Referee (short): Props 1.2–1.3, Lemma 2.1 / Cor 2.2, Theorem 3.1, Lemmas 3.4–3.5.
- Theory: attack (E1) of WHC, the band. There are few band states after averaging $T$, each on a flat of dimension $\le T+\log_22M$; one needs a weighted-conditioning bound for restricted families of $\tilde O(n^{2-s})$ carved flat states at relative scale $n^{-3}$.
- Numerics (cheap): compute $\kappa_{\min}(K)$ for the crowded families of round 23 (route 25 family 4.9, Kerdock duals with low covers, 43's Miquelian planes) to test WHC. Also $\max_{S_0}\lambda_{\min}(A^{-1}M_{S_0}A^{-1})$ for small rigid spans, to see how far the M-form is from $2^{-D}$.

**What I need from other routes.**
- 02/03/04: whether any of their $k=5$ constructions or residual families violates WHC (a violation must be a collective weighted near-cancellation among $\ge2$ high states restricted to $U^c$).
- 04: any bound on $2^{-T}$-deep near-dependence among uncarved high stabilizer states (E2), e.g. through divisibility of restricted Gauss sums.
- 01: no further audit needed on §1; §1.2' records the verification of its §3.7.
