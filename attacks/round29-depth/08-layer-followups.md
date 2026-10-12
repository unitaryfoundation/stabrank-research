# Route 08: layer follow-ups ((10,2) exception, F2 flat ranks, chi(D^10_2) <= 9)

**Status:** DONE 2026-10-10. (A) the second exponent-2 divisor at $(10,2)$ is a six-piece exact 2-cover web, a genuine invariant of the rigid span; (B) $\rho_2(\delta_{8,4})=5$ (proved via a middle-layer lift) and $\rho_2(\delta_{7,2})=7$ (complete search), so S0725 needs no uniqueness and $e^{\min}(D^7_2)\ge2$ for either value of $\chi$; (C) $\chi(D^{10}_2)\le9$ carded. Cards S0760 to S0767.

Round 29, route 08, ids S0760 to S0779. Private inputs read locally only; only layer indicators and numbers leave the laptop.

## 0. Conventions

$R$, $\varpi=1+i$, $v$, $L_V$, $L_B$, $L_S(V)$, $\Sigma(V)$, $e^{\min}(V,t)$, exps as in [[S0100]]. A piece is $s_j=\tau_j\mathbf 1_{A_j}$; it is *real* if $\tau_j\in\{\pm1\}$. $t=\mathbf 1_{\Lambda_k}$. The witness of section A and C is the private record `D10-2-upper-9.json` (route 06's D102), read locally by `scripts/r29_08_web.py` and `scripts/r29_08_verify.py`; only numbers and structural invariants are reported here.

## A. The (10,2) exception: the second exponent-2 divisor

**Computed A.0** (`uv run --with numpy python scripts/r29_08_web.py`, and with argument `subsets` through the watchdog, log `attacks/round29-depth/logs/r29_08_web.log`, peak RSS 0.19 GiB). Number the 9 terms $0..8$ as in the record; dims $5,0,5,5,6,6,6,6,5$; all pieces real; coefficients $\pm\frac12$ except the point (coefficient $1$, a point of weight $10$, outside the layer).
1. The $\mathbb F_2$-kernel of $j\mapsto\mathbf 1_{A_j}$ has dimension $2$, basis $J_1=\{2,3\}$ and $J_2=\{0,4,5,6,7,8\}$.
2. $J_1$ is route 06's same-flat pair ($\dim5$). $J_2$ is an **exact $2$-cover**: every point of $\bigcup_{J_2}A_j$ ($160$ points) lies in exactly two of the six flats, no triple intersections.
3. Over all $511$ sub-spans: $134$ have $a_{\max}\ge2$; the inclusion-minimal ones are exactly $J_1$ ($\lvert\Sigma\rvert=2$, exps $[0,2]$) and $J_2$ ($\lvert\Sigma\rvert=6$, exps $[0^5,2]$, rigid). The minimal sub-span with two exponent-$2$ divisors is $J_1\cup J_2$ (exps $[0^6,2,2]$).
4. Put $q=\sum_{J_1}c_js_j$, $x=\sum_{J_2}c_js_j$. Then $t=s_1+q+x$ exactly; $q$ has values in $\{0,\pm1\}$, $x$ is a $0/1$ vector.
5. Geometry. There is a split of the coordinates into two 5-sets $B\sqcup R$ with: the common direction space of the six $J_2$ flats is $U=\{u:\mathrm{supp}\,u\subseteq B,\ \lvert u\rvert\text{ even}\}$ ($\dim4$), so each $J_2$ flat is a union of $U$-cosets (four for the 6-flats, two for the 5-flats). The 10 layer points of $q$ are the weight-2 points inside $R$; its 6 other points (value $-1$) have $B$-part $1^B$ and weight $6$ (five) or $10$ (one). The 35 layer points of $x$ are the layer points meeting $B$; its 5 other points have $B$-part $1^B$ and weight $6$, and cancel against $q$. Thus
$$t=\underbrace{[b=0]\,\delta_{5,2}(r)}_{\text{from }q}+\underbrace{[\lvert b\rvert=2,r=0]+[\lvert b\rvert=1,\lvert r\rvert=1]}_{\text{from }x},\qquad x=b\text{-}r\text{ part}+[b=1^B]\delta_{5,1}(r),$$
$q=[b=0]\delta_{5,2}(r)-[b=1^B](\delta_{5,1}+\delta_{5,5})(r)$, and the point term cancels the weight-10 junk.
6. Intersection multigraph of $J_2$ (vertices the six flats, an edge per $U$-coset in two of them): degrees $2,2$ (the two 5-flats, which are parallel and together form a 6-flat) and $4,4,4,4$; ten edges; two of the pairs meet in two cosets. Three of the six pieces are $U$-periodic up to a character, three are not.

**Lemma A.1 (Proved; F2 count of the deep divisors).** Let $B=(s_1,\dots,s_M)$ be independent stabilizer pieces spanning $V$ and $K_B=\ker(\mathbb F_2^M\to\mathbb F_2^{2^n},\ e_j\mapsto\mathbf 1_{A_j})$. (a) $L_V/L_B$ has exactly $\dim K_B$ nonzero invariant factors. (b) If every piece is real, each of them is $\ge2$. (c) If moreover the target $t$ is real-valued, its coefficients are rational and its presented depth in $B$ is even.

*Proof.* (a) The number of cyclic summands of a finite $R$-module $X$ is $\dim_{\mathbb F_2}X[\varpi]$. An element of $L_V/L_B$ killed by $\varpi$ is the class of $y=\varpi^{-1}\sum u_js_j$ with $u\in R^M$; $y$ is integral iff $\sum u_js_j\equiv0\pmod\varpi$ pointwise iff $\sum\bar u_j\mathbf 1_{A_j}=0$ in $\mathbb F_2$, since $\mu_4\equiv1\pmod\varpi$. The class depends only on $\bar u$, and is $0$ iff $\bar u=0$ (independence). So $X[\varpi]\cong K_B$. (This is the argument of [[S0443]] without the corank-1 hypothesis.) (b) For $J\in K_B$ put $z_J=\frac12\sum_{j\in J}s_j$: at each point an even number of $\pm1$ is summed, so $z_J$ is integral. Since $\varpi^2=2i$, $\varpi z_J=i\,\varpi^{-1}\sum_Js_j=i\,y_J$. So every element of $X[\varpi]$ lies in $\varpi X$. A summand $R/\varpi$ would contribute an element of $X[\varpi]$ outside $\varpi X$. (c) Conjugating $t=\sum c_js_j$ gives $t=\sum\bar c_js_j$, so $c_j=\bar c_j\in\mathbb Q$ and $v(c_j)=2v_2(c_j)$ is even. $\square$

**Computed A.0b** (`uv run --with numpy python scripts/r29_08_real.py`). All 18 witness decompositions of route 06 are real (every piece $\pm1$-valued, every coefficient real), and $\dim K_B$ is $0$ for D42 and the $W$ pair spans W5p, W6, W7, W8; $1$ for D52, D63, D62, D73, D84, D72, D82, D83, D82r7, W4, W5s; $2$ for D92 and D102. This matches the number of nonzero entries of exps_B in route 06's tables in every case, as A.1(a) predicts.

So in a real span with $L_S(V)=L_B$ (all of route 06's spans: exps_B = exps) a real target has $e^{\min}(V,t)\in\{0,2,4,\dots\}$, which explains why route 06 never saw the value $1$. Whether some rank-attaining layer span is non-real and has $e^{\min}(V,t)=1$ stays open (route 06's S0727).

**Lemma A.2 (Proved; exact 2-cover webs).** Let $s_j=(-1)^{q_j}\mathbf 1_{A_j}$, $j\in J$, be independent real pieces such that every point of $A=\bigcup_JA_j$ lies in exactly two of the $A_j$, and let $\epsilon_j=\pm1$. Then $z=\frac12\sum_J\epsilon_js_j$ is integral with values in $\{0,\pm1\}$: on $A_i\cap A_j$ it equals $\epsilon_i(-1)^{q_i}$ where $\epsilon_i(-1)^{q_i}=\epsilon_j(-1)^{q_j}$ and $0$ elsewhere. So $\mathrm{supp}\,z$ is the union over the intersection flats of the agreement sets (level sets of $q_i+q_j$ plus a constant). The presented depth of $z$ is exactly $2$, $J\in K_B$, and $e^{\min}(\mathrm{span}_J,z)\le2$; if $\Sigma(\mathrm{span}_J)$ is the basis, $e^{\min}=2$. *Proof.* Pointwise, and A.1(b); $e\le2$ is also [[S0442]](5) ($\mu_W=2$). $\square$

Special cases: $\lvert J\rvert=2$ with $A_1=A_2$ is the sieve pair ([[S0110]](iii); $z$ a quadric level set); $\lvert J\rvert=3$ is the triangle of cosets ([[S0184]]($\Delta$), [[S0443]]).

**Proved A.3 (answer to task A).** In the $(10,2)$ witness span $V$:
1. $L_S(V)=L_B$ (route 06: $\lvert\Sigma(V)\rvert=9$), so exps $[0^7,2,2]$ is an invariant of $V$, not of the basis: no stabilizer basis of $V$ other than $B$ exists, so no exchange changes it, and $e^{\min}(V,t)=2$ (route 06, re-checked here in C). Both nonzero factors are genuine.
2. By A.1 the two factors match $K_B=\langle J_1,J_2\rangle$: $J_1$ is the sieve pair (class of $q$), $J_2$ is a six-piece exact 2-cover (class of $x$), and $t\equiv q+x\pmod{L_B}$, so $t$ generates neither summand alone.
3. The second divisor is carried by $J_2$, which is **not** a same-flat pair (in any basis: the only stabilizer basis is $B$, and the only two members of $B$ with equal support are $J_1$), **not** a size-3 web ([[S0184]]), and not a Pauli pair. It is an exact 2-cover web (Lemma A.2) whose intersection multigraph is connected with six vertices and ten edges (A.0.6). It is uniformly deep with a single $\mathbb F_2$-dependence, rigid ($\lvert\Sigma\rvert=6$), and of depth $2$, so it is consistent with [[S0159]] (hereditary rigidity in the sense of [[S0140]] was not checked). It is the first connected 2-cover component of size $>3$ seen in a layer decomposition. Its role (A.0.5): under a $5+5$ coordinate split $B\sqcup R$, the sieve pair produces $[b=0]\delta_{5,2}(r)$ and the web produces the layer points meeting $B$, each with junk on $b=1^B$ that cancels.


## B. F2 flat ranks rho_2(delta_{8,4}) and rho_2(delta_{7,2})

$\rho_2(f)$ is the least $r$ with $f=\sum_{j\le r}\mathbf 1_{F_j}$ over $\mathbb F_2$, $F_j$ affine flats ([[S0342]]). Script `scripts/r29_08_f2rank.py` (public; my own encoding): flat $j$ is $\{x:R_jx=b_j\}$ with $R_j$ in reduced row echelon form (zero rows last, zero row forces $b=0$, so each nonempty flat has exactly one representation), consecutive flats strictly lex-ordered, membership and the pointwise parity by XOR chains, solved by `kissat`; every SAT model is decoded and re-verified pointwise (`is_flat` and the sum). UNSAT at every $r\le r_0$ means $\rho_2>r_0$ (a sum of fewer distinct flats is not excluded by "exactly $r$" only if it can be padded; the loop runs over all $r$ from $1$, so this is moot).

**Lemma B.1 (Proved; middle layer).** For $k\ge1$: $\rho_2(\delta_{2k,k})=\rho_2(\delta_{2k-1,k-1})=\rho_2(\delta_{2k-1,k})$.

*Proof.* Write $x=(y,s)\in\mathbb F_2^{2k-1}\times\mathbb F_2$. Restriction to an affine hyperplane maps flats to flats or $\emptyset$, so $\rho_2(f|_H)\le\rho_2(f)$. Here $\delta_{2k,k}|_{s=1}=\delta_{2k-1,k-1}$, giving $\ge$. Conversely, let $\delta_{2k-1,k-1}=\sum_j\mathbf 1_{G_j}$ and $\mathbf 1=1^{2k-1}$. Put $\tilde G_j=(G_j\times\{1\})\cup((G_j+\mathbf 1)\times\{0\})$; this is the flat $(G_j\times\{1\})+\{0,(\mathbf 1,1)\}$ of dimension $\dim G_j+1$. Then $\sum_j\mathbf 1_{\tilde G_j}$ is $\delta_{2k-1,k-1}(y)$ at $s=1$ and $\delta_{2k-1,k-1}(y+\mathbf 1)=[\lvert y\rvert=k]$ at $s=0$, which is $\delta_{2k,k}$. The last equality is translation by $\mathbf 1$ (which preserves flats) taking weight $k-1$ to weight $k$ in length $2k-1$. $\square$

Consistent with [[S0342]]: $\rho_2(\delta_{4,2})=2=\rho_2(\delta_{3,1})$ and $\rho_2(\delta_{6,3})=3=\rho_2(\delta_{5,2})$.

**Computed B.2.** `uv run --with numpy python scripts/r29_08_f2rank.py layer 7 3 1 4` (watchdog, log `attacks/round29-depth/logs/r29_08_f2rank.log`): $r=1,2,3$ UNSAT in under 1 s, $r=4$ UNSAT in 122.9 s, peak RSS 0.03 GiB. `uv run --with numpy python scripts/r29_08_f2rank.py lift 4`: SAT at $r=5$ for $\delta_{7,3}$ (13.6 s; one point and four 4-flats), and the lifted five flats (one line, four 5-flats) sum to $\delta_{8,4}$, re-verified pointwise. So $\rho_2(\delta_{7,3})=5$, re-proved independently of the private SAT scripts.

**Theorem B.3 (Proved, resting on Computed B.2 or on [[S0342]]).** $\rho_2(\delta_{8,4})=5$. Hence by [[S0346]](1), every decomposition of $\mathbf 1_{\Lambda_4}\subseteq\mathbb F_2^8$ with at most $4$ terms has presented depth $\ge2$. With $\chi(D^8_4)=3$ ([[S0371]]) every basis of every rank-attaining span has presented depth $\ge2$, so $e^{\min}(\mathbf 1^{(8)}_{\Lambda_4})\ge2$, and the witness gives $\le2$ (route 06, Computed 2.1). So route 06's S0725 becomes Proved by the argument of route 06's Proved 2.3, **without** the uniqueness half of [[S0371]]: the lower bound uses only $\chi(D^8_4)\le4<\rho_2$, the upper bound uses that the 3-term witness span is rank-attaining ($\chi=3$, the value in [[S0371]]) and has $e^{\min}(V,t)=2$. (The lower bound needs only $\rho_2(\delta_{8,4})\ge\rho_2(\delta_{7,3})=5$, i.e. restriction; the exact value $5$ is a bonus.)

**Lemma B.4 (Proved; support in a hyperplane).** If $f$ vanishes off an affine hyperplane $E$, then $\rho_2(f)=\rho_2(f|_E)$, computed inside $E\cong\mathbb F_2^{n-1}$: restriction gives $\ge$, flats inside $E$ give $\le$. For even $k$, $\delta_{n,k}$ lives on the even-weight hyperplane, and $E\to\mathbb F_2^{n-1}$ (drop $x_n$) identifies $\delta_{n,k}|_E$ with $g^{(k)}_{n-1}=\mathbf 1_{\{\lvert y\rvert\in\{k-1,k\}\}}$. So $\rho_2(\delta_{7,2})=\rho_2(g_6)$, $g_6=\mathbf 1_{\{\lvert y\rvert\in\{1,2\}\}}$ on $\mathbb F_2^6$. (The private note behind [[S0342]] uses the same reduction, "Proposition parity", and excluded $5$ by a 756 s UNSAT run on $g_6$.) Since $\lvert\mathrm{supp}\,g_6\rvert=21$ is odd and flats of positive dimension are even, every decomposition of $g_6$ contains an odd number of points.

**Method B.5 (exhaustive pivot search, no SAT solver).** `scripts/r29_08_mitm.py` (public, numpy). For an $S_n$-invariant target $g$ with odd support on $\mathbb F_2^n$, $n\le6$ (points are the bits of a uint64): every decomposition contains a point, by symmetry $p_W=1^W0^{n-W}$; $h=g+p_W$ is a sum of $m=r-1$ flats. *Pivot:* if $h\ne0$ is a sum of $m$ flats and $x=\min\mathrm{supp}\,h$, then $x$ is covered an odd number of times, so some flat $x+D$ of the sum contains it and $h+\mathbf 1_{x+D}$ is a sum of $m-1$ flats; branch over all $G_n$ subspaces $D$ ($G_6=2825$). After $m-2$ pivots test membership in the sorted table $S_2$ of all sums of at most two flats ($\lvert S_2\rvert=290{,}112{,}400$ at $n=6$). The last two pivots are vectorised. With `--sym`, the first pivot runs over orbit representatives of $D$ under the coordinate permutations fixing $p_W$ and $x$ (valid because $g$ is $S_n$-invariant: the permuted decomposition is again one of $g$ containing $p_W$ and $x+\sigma D$). The search is complete; a residual $0$ before the end means fewer flats.

**Computed B.6 (controls, box, `logs/r29_08_mitm.log`).**
- $\delta_{6,2}$ ($n=6$, weights $\{2\}$): $r=4$: 75 hits (all with the point $1^6$); $r=3$: 0 hits. Agrees with $\rho_2(\delta_{6,2})=4$ ([[S0342]]).
- $g_5$ (laptop): $r=4$ hits (point $1^5$ only, as the SAT model), $r=3$ none; agrees with $\rho_2(g_5)=\rho_2(\delta_{6,2})=4$. `--sym` at $r=6$ also finds hits.
- $g_6$, $r=5$: 0 hits in 61 s, i.e. $\rho_2(\delta_{7,2})=\rho_2(g_6)\ge6$, re-proving the lower bound of [[S0342]] (756 s SAT there) by a different method.
- Annealer `scripts/r29_08_anneal.py` (box, 8 seeds, about $2.2\times10^7$ moves each on $g_6$ with $r=6$, slot 0 a point): best residual weight $2$ (that is, $7$ flats), never $0$. Calibration: it finds 5-flat decompositions of $\delta_{7,3}$ and 4-flat ones of $g_5$ within seconds.

**Computed B.7 ($r=6$ for $g_6$: no decomposition).** `python3 -u scripts/r29_08_mitm.py 6 6 8 1,2 --sym` on the box (log `~/stabrank-research/logs/r29_08_mitm6.log`): setup 29 s; first-pivot orbits $68,376,376,556,556,376,157$ for $W=0..6$ (groups of order $720,24,24,12,12,24,120$); $2465$ tasks of $2825^2$ table lookups each; output `DONE: 0 hits over 2465 tasks, 2369s`. So $g_6$ is not a sum of $\le6$ flats.

**Theorem B.8 (Proved, resting on Computed B.7).** $\rho_2(\delta_{7,2})=7$. *Proof.* $\ge7$: Lemma B.4 and B.7. $\le7$: $\delta_{7,2}=\delta_{6,2}\otimes[x_7=0]+\delta_{6,1}\otimes[x_7=1]$, with $\rho_2(\delta_{6,2})=4$ ([[S0342]]; re-checked by `uv run --with numpy python scripts/r29_08_f2rank.py layer 6 2 1 4 --cms`, UNSAT at $r\le3$ and a verified model at $r=4$, and by the control in B.6) and $\delta_{6,1}=\mathbf 1_{\{e_1,e_2\}}+\mathbf 1_{\{e_3,e_4\}}+\mathbf 1_{\{e_5,e_6\}}$ (three lines). $\square$ This settles the open value in [[S0342]] (which states $\{6,7\}$).

**Corollary B.9 (Proved).** Every decomposition of $\mathbf 1_{\Lambda_2}\subseteq\mathbb F_2^7$ into at most $6$ stabilizer states has depth $\ge2$ ([[S0346]](1) with B.8; S0346 itself had this for $\le5$ terms). Since $\chi(D^7_2)\le6$ ([[S0371]]), every rank-attaining span has $e^{\min}(V,t)\ge2$ (link via [[S0101]] as in B.3), so $e^{\min}(\mathbf 1^{(7)}_{\Lambda_2})\ge2$ whatever $\chi\in\{5,6\}$ is. If $\chi(D^7_2)=6$, the six-term witness span is rank-attaining with $e^{\min}(V,t)=2$ (route 06, Computed 4.1), so $e^{\min}=2$. If $\chi=5$, only $\ge2$ is known. This answers route 06's (7,2) question: the value $1$ (and $0$) is excluded at $(7,2)$ without deciding $\chi$.

*Link used (as in route 06):* by [[S0101]] each span $V$ has a stabilizer basis $B'$ with $L_{B'}=L_S(V)$, and the presented depth of $t$ in $B'$ is $e^{\min}(V,t)$; so "every decomposition with $\le4$ terms has depth $\ge2$" gives $e^{\min}(V,t)\ge2$ for every span of dimension $\le4$.

## C. chi(D^10_2) <= 9

**Computed C.1.** The record is `attacks/dicke-program/pipelines/results/witnesses/d9/D10-2-upper-9.json` (private; annealer hit of 2026-10-04 in the Perlmutter campaign, exactly certified by its authors; not listed in [[S0370]], which records `D10-2-upper-11.json`). `scripts/r29_08_verify.py` is a fresh verifier that imports no project code: it parses the record, checks that each term's rows $W$ are $\mathbb F_2$-independent and $Q$ is upper triangular (so each term is $i^{\ell(y)}(-1)^{Q(y)}$ on an affine flat of dimension $k_j$, a stabilizer state up to normalisation), and checks $\sum_jc_jT_j=\mathbf 1_{\{\lvert x\rvert=2\}}$ at all $1024$ points in exact Gaussian-rational arithmetic.

Command and output:
`uv run --with numpy python scripts/r29_08_verify.py attacks/dicke-program/pipelines/results/witnesses/d9/D10-2-upper-9.json`
`n=10 k=2 terms=9 dims=[0, 5, 5, 5, 5, 6, 6, 6, 6] coefficients=['-1/2', '-1/2', '1', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']: identity HOLDS at all 1024 points`

This agrees with route 06 (`scripts/r29_06_layer.py`, a different parser and validator) and with `scripts/r29_08_web.py` A.0.4 ($t=s_1+q+x$).

**Proved C.2.** $\chi(D^{10}_2)\le9$, hence also $\chi(D^{10}_8)\le9$ (reflection $x\mapsto x+\mathbf 1$, as in [[S0370]]). With the lower bound $5$ of [[S0370]], $5\le\chi(D^{10}_2)\le9$. This supersedes the value $11$ of [[S0370]] at the cell $(10,2)$ (and $(10,8)$); S0370 is otherwise unchanged. Card S0760; note `cards-08/SETTLES.md`.

## Proposed cards

In `attacks/round29-depth/cards-08/` (ids S0760 to S0779), with `SETTLES.md`:
- S0760 `chi(D^10_2) <= 9` (computation, proved; supersedes S0370's 11 at that cell, see SETTLES)
- S0761 `rho_2(delta_{2k,k}) = rho_2(delta_{2k-1,k-1})` (lemma, proved)
- S0762 `rho_2(delta_{8,4}) = 5`, hence depth $\ge2$ below 5 terms at $(8,4)$ (computation, proved)
- S0763 F2 kernel counts the deep divisors; real bases give factors $\ge2$, real targets even depth (lemma, proved)
- S0764 exact 2-cover webs give $0/\pm1$ vectors of depth 2 (lemma, proved)
- S0765 the $(10,2)$ witness span: sieve pair plus six-piece 2-cover web (computation, proved)
- S0766 `rho_2(delta_{7,2}) = 7` (computation, proved; settles S0342's open value)
- S0767 $e^{\min}(\mathbf 1_{\Lambda_2})\ge2$ on $\mathbb F_2^7$ for either $\chi$, $=2$ if $\chi=6$ (theorem, proved)

Scripts (all public except that `r29_08_web.py`, `r29_08_real.py`, `r29_08_verify.py` read private records at run time and print numbers only): `scripts/r29_08_f2rank.py`, `scripts/r29_08_mitm.py`, `scripts/r29_08_anneal.py` (only these three went to the box), `scripts/r29_08_web.py`, `scripts/r29_08_real.py`, `scripts/r29_08_verify.py`. Laptop log `attacks/round29-depth/logs/r29_08_f2rank72.log` belongs to a superseded 7-bit SAT attempt (`pts 7 2 6`, 2400 s per case), not used for any claim.

## Hand-back

**Results.**
- **(A) Proved/Computed (S0763, S0764, S0765).** In the 9-term $(10,2)$ witness span, $\Sigma(V)=B$, so exps $[0^7,2,2]$ is an invariant of $V$ and no exchange exists. The two factors are the two $\mathbb F_2$-relations among supports (Lemma A.1: the number of nonzero invariant factors of $L_V/L_B$ is $\dim K_B$). $J_1$ is the same-flat sieve pair. $J_2$ is a six-piece **exact 2-cover web**: every point is in exactly two of the six flats; the intersection multigraph is connected with degrees $2,2,4,4,4,4$; the sub-span is rigid with exps $[0^5,2]$. It is not a hidden sieve pair (no other basis exists), not a size-3 web (S0184), and not Pauli. Mechanism (Lemma A.2): half the signed sum of an exact 2-cover of real pieces is a $0/\pm1$ vector supported on quadric agreement sets, of depth exactly 2. The sieve pair and the S0184 triangle are its cases with 2 and 3 pieces. Under a $5+5$ coordinate split the pair yields the layer inside $R$, and the web yields the layer points meeting $B$ (plus cancelling junk).
- **Proved (S0763(b,c)):** in real spans all deep factors are $\ge2$, and real targets have even depth. All 18 known layer witnesses are real, which is why the value $1$ was never seen.
- **(B) Proved (S0761, S0762):** $\rho_2(\delta_{2k,k})=\rho_2(\delta_{2k-1,k-1})$ (restriction plus a lift), so $\rho_2(\delta_{8,4})=5>3$. S0725's $e^{\min}=2$ at $(8,4)$ then follows from S0346(1) without S0371's uniqueness. $\rho_2(\delta_{7,3})=5$ was re-proved with my own SAT encoding.
- **(B) Computed (S0766):** $\rho_2(\delta_{7,2})=7$. The reduction is to $g_6=\mathbf 1_{\{\lvert y\rvert\in\{1,2\}\}}$ on $\mathbb F_2^6$ (support in a hyperplane), followed by a complete symmetry-reduced pivot search against a table of all sums of $\le2$ flats: 0 hits in 2369 s. The controls reproduce the known values 4, 4 and $\ge6$.
- **Proved (S0767):** every $\le6$-term decomposition of $D^7_2$ has depth $\ge2$, so $e^{\min}\ge2$ for either value of $\chi\in\{5,6\}$, and $=2$ if $\chi=6$.
- **(C) Computed (S0760):** $\chi(D^{10}_2)\le9$ (and $(10,8)$). Checked by a stand-alone exact verifier; record path only.

**For the dichotomy.** The layer data now show one deep mechanism, exact 2-covers of real pieces, in two sizes (2 and 6 pieces), each giving exactly depth 2. By Lemma A.1, real rigid spans can only deepen through $\varpi^{\ge3}$ factors, i.e. relations beyond the $\mathbb F_2$ kernel. None occur at $n\le10$. The flat-rank lower bound now gives $e^{\min}\ge2$ at every exact cell with $k\ge2$ except $(4,2)$, including $(7,2)$ and $(8,4)$.

**Next.** (1) A referee rerun of S0766 (without `--sym`, or a SAT proof on $g_6$ at $r=6$). (2) Can an exact 2-cover web with multiplicity-2 structure ever give a factor $\ge3$ in a real span? S0442(5) says no ($\mu\le2\Rightarrow e\le2$), so real layer depth $\ge3$ needs multiplicity $\ge3$ webs: worth stating as the target for route 07. (3) $\rho_2(\delta_{8,2})=\rho_2(g_7)$ (Lemma B.4) by the same pivot search needs 128-bit points (a two-word version of the script) and $G_7=29212$ subspaces per pivot; it would decide whether $\rho_2>\chi$ at $(8,2)$.

**Needs.** None.
