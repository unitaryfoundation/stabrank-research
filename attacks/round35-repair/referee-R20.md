# Referee R20: round 35 (S3205, S3206, S3240-S3247)

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3205 | Wrong | no | Clause 2: 2-cell on $\mathrm{Odd}(\mathbb{F}_2^6)\times\{0\}$, $k=3$, $d_*=5=d_{\mathrm{tr}}$, $r_1=0$, $g=e_2$, unpunctured. Theorem 6.1 is a different theorem; $d_{\mathrm{tr}}$ undefined anywhere. |
| S3206 | Overclaimed | no | Script exists, no log. Suites 2, 5 absent; 3, 4 degree checks tautological, no $g_T^H$; Suite 1 range wrong; Schubert size false; S3205 false. |
| S3240 | Correct | yes | All three clauses follow from the definition, `S2621(1)` and `S2620(1)`, all in `uses`. |
| S3241 | Overclaimed | no | No log. Experiment 1 has no cell, no web, no $W$; 1B draws random phases on $\mathbb{F}_2^{d_0}$; degree checks tautological. Mathematics true by S3240, not tested. |
| S3242 | Minor | yes | Proof assumes $r_1=0$ and fumbles $|V_{\mathrm{var}}|>3(d+1)$. Repairs: $r_1\ge1$ trivial; affine basis of $d+1$ weight-3 points gives $|V_{\mathrm{var}}|\le3(d+1)$. |
| S3243 | Minor | unknown | Genuine test of real hulls, no log, counts not rerun. "Non-trivial" false: $d=0$ included; ratio $0.3333$ is the singleton with patched $s_{\mathrm{eff}}=1$. |
| S3244 | Correct | yes | $\iota$ bijection, weight law and both codimension claims checked line by line; self-contained. |
| S3245 | Overclaimed | no | No log. 3A sound. 3B never intersects with $\Lambda_k$; `k` unused, so $\Omega_T^\circ$ of clause 2 is not what was tested. |
| S3246 | Wrong | no | Clause 2 drops `S2622(2)` superset hypothesis; explicit counterexample with $g_{T'}^H=x_2$. Clause 1 holds only conditionally; alignment not from `S2641`; `S2641(2)` itself fails. |
| S3247 | Overclaimed | no | No log. Clause 1 tested, counts rederived. Clause 2: `k` unused, no $d_{\mathrm{cut}}$, no flat-closure, cancellation built in; sealed dimension hypothesis impossible at $k=3$. |

Flag outside the batch: `S2641(2)` (refereed) and `S3201(2)` fail on the counterexamples in the notes below.

## Notes per card

### S3205

Pointer: route 46, Theorem 6.1. Theorem 6.1 is a different theorem: zero-crosstalk bound, Ov4 pruning, $(d_{\mathrm{SL-RM}},d^+)$ table. The route never defines $d_{\mathrm{tr}}$, $\mathcal{L}_{\mathrm{act}}$ or the Item 3 caps; `S2783`, cited for $d_{\mathrm{tr}}$, has no such object. Route table at $|T|=2$, $k=3$ on $F_*(T)$ gives $(10,11)$; the card gives $5$. "Gap-free canonical realization" is defined nowhere (`S0052` has no such notion).
Clause 2 is false. Counterexample ($k=3$): $x=(y,z)$, $y\in\mathbb{F}_2^6$, $z\in\mathbb{F}_2^{n-6}$, $n\ge T_*+2$. $V=\{|y|\text{ odd}\}$. Pieces $l_1$: $c=\frac12$, $\tau=1$; $l_2$: $c=-\frac12$, $\tau=(-1)^{e_2(y)}$; both on $V$ (or on $V$ and $V\cap\{z_{n-6}=0\}$, if distinct flats are wanted). Sum: $g=e_2(y)$ on $V$. All other pieces: $0$-dim points where $g\ne\mathbf{1}_{\Lambda_3}$. On $y$ odd of weight $1,3,5$, $e_2=0,1,0$, so $g=\mathbf{1}_{\Lambda_3}$ on $F:=\mathrm{Odd}(\mathbb{F}_2^6)\times\{0\}$ and no point piece meets $F$. $\Omega_T^\circ$ = 20 weight-3 $y$, $F_*(T)=F$, $d_*=5$, $e_1=e_2=2$, $r_1=0$, $b=2$, $d_{\mathrm{tr}}=5$. Hypothesis $d_*\ge\min(6,5)$ holds; $W=F$ meets no $A_l$, $l\notin T$, and the Kraft sum is $0$. For $k=5,7$ multiply by $\{01,10\}^{k-3}$: dimension $k+2$, same failure. Sharp value is `S2824(2)`: $k+1+b$.
Second failure, any $d_0$: $y\in\mathrm{Odd}(\mathbb{F}_2^{10})$, same two pieces; $g=\mathbf{1}_{\Lambda_3}$ except at weight 7, 120 point punctures. Only two high pieces, so $\mathrm{Ov}_3(H)=\emptyset$ ("forcing" fails), and on $E_*^{(0)}$ (dim 6) and $F_*$ (dim 9) all $c_l=6,9$, so both Kraft sums restricted to $c\le d_0=3$, $c\le 5$ are $0$. A $d_0$-flat can hit a puncture of codim $>d_0$.
Item 3 is vacuous as written: under Item 2's hypotheses "no punctures" contradicts Item 2.

### S3206

Script exists: `scripts/r31_46_grassmannian_ov4_elimination_verify.py`. No recorded output anywhere in the repo (0.16 s, RSS, exit code unverifiable). The five suites do not match the code.
Suite 1: code tests $d_0\le7$ on one random $U$ each, not $1..10$; no inequality check. Suite 2: no Grassmannian enumeration, no Schubert count; only $d=6$ dual count. The Schubert size is false: $d=3$, $c=2$, $d_0=2$ gives 5 hitting planes, formula 1. Suite 3: no $g_T^H$ computed, no 16-bit or 64-parameter loop; 400 random atom unions, degree $\le3$ is tautological; $\Phi_{123}$ on zeros untested. Suite 4: identity and 64-bit 4+0 test are real (float arithmetic); degree check is again a tautology on random atoms; $\le5$, $\Phi_T$ on zeros, 100% non-vanishing untested. Suite 5: Test 2 prints a table with no assertion; $d_{\mathrm{hull}}$, $d_{\mathrm{tr}}$, $\Delta_{\mathrm{deg}}$ absent. "All claims of S3200-S3205" cannot hold: S3205 is false.

### S3240

Route 48 Lemma 1.1. (1): $|x_0+v|=k+|v|$ for $v$ off $S_0$; the rest is $\{x_0\}\cap A_{l'}=\emptyset$; $x_0\notin A_{l'}$ for all $l'\in(H\setminus T)\cup L$ by definition of the cell. (2): `S2621(1)` gives $g_T^H=\mathbf{1}_{\Lambda_k}$ on $W$; delta polynomial has degree $d_0$, including $d_0=0$. (3): `S2620(1)` with $A=W$, $\mathcal{S}=\mathbb{C}\setminus\{0\}$ gives the cap. All cited cards are in `uses` and refereed. Every clause checked.

### S3241

Script `scripts/round31_wave3_chained_check.py` exists; no log anywhere, only the route's tables. Read, not run. Experiment 1 has no web, no pieces, no $g$, no cell. "Active cells" are random flats through a weight-$k$ point. Its $E_{\ker}^{(0)}$ is a swap-plus-free span, a subflat of the card's in general, disjoint from $S_0$ by construction, so 1A is a tautology. The 4,396 degree checks build $\delta_0$ abstractly on $\mathbb{F}_2^{d_0}$ with no $W$, and count $d_0=0$ despite "non-trivial". Clause 2 is false as a description: 1B has no $x_0$, $U$, $E_{\ker}^{(0)}$ or $\Lambda_k$; it draws random phases on $\mathbb{F}_2^{d_0}$ and forms atom unions, an `S2620` tautology. The trial counts match the loops. The mathematics is true by S3240.

### S3242

Route 48 Prop 2.1. (1), (2): checked; $d_{\min}\ge4$ from `S2821(2)`, $q\le3(d+1)$ from `S2821` preamble; the arithmetic $\frac13\binom q2\le\frac32(d+1)(d+\frac23)$ holds. (3), slip 1: the proof says every word of $\bar A^{(3)}$ is odd and $A^{(3)}$ is supported on $V_{\mathrm{var}}$; both need $r_1=0$. Repair: for $r_1=1$ the count is at most $\binom{S}{2}$; for $r_1=2$ all layer points lie in one class, so $S=s_{\max}\ge2$ and the count is $S\le s_{\max}\binom S2$; $r_1=3$ has $d=0$, excluded. Slip 2: the last paragraph treats $|V_{\mathrm{var}}|>3(d+1)$ by a muddled fallback. The case is empty: pick an affine basis of $d+1$ weight-3 points; every varying coordinate lies in their supports. For $r_1=0$ the class formula, the triple bound and the pair packing all check.

### S3243

Experiment 2 is genuine: real hulls $\mathrm{aff}(A\cap\Lambda_k)$ of random flats, with swap classes, quotient code and coset computed, and final asserts. It tests clauses 1, 2. No log; route tables only; counts (seed-dependent) not reproduced. Slip: $d=0$ hulls are not skipped, so "non-trivial" is wrong for the count. At $d=0$ the sealed bound is false with $s_{\max}=0$ ($1\le0$); the code patches $s_{\mathrm{eff}}=1$ (line 584), and the sealed ratio $0.3333$ is exactly that patched singleton ($1/3$). For $d\ge1$ the ratio is below that. Repair: read the $k=3$ bound for $d\ge1$ only. The code's assert $|V_{\mathrm{var}}|\le(k-r_1)(d+1)$ also confirms my repair of S3242(3).

### S3244

Route 48 Lemma 3.1. (1): $\iota$ is onto by the definition of $\mathrm{aff}$ over $\mathbb{F}_2$, injective because petals are disjoint and non-empty; weight formula and the odd-layer bijection check ($r+(2j+1)(k-r)=k+2j(k-r)$). (2): codim 0 and codim 1 both force $\Omega_T^\circ$ (resp. the $x_j$) into a proper flat or into $A_{l'}$, contradicting the hull. The $\iota$-transfer of codimension is immediate. No clause beyond the route.

### S3245

No log; route tables only. Experiment 3A tests clause 1 directly; counts match the loops ($60\cdot4\cdot(3+5)=1920$). Clause 2 is not what 3B does: `omega_pts = at_pts[~union_punc]` has no weight filter, so $\Omega$ is the whole punctured flat, not $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$. The loop variable `k` is never used. The test is the generic fact "a flat missing $S$ has codim $\ge2$ in $\mathrm{aff}(S)$", on the wrong sets. The law itself is proved in S3244.

### S3246

Route 48 Lemma 4.1. Clause 1 holds as a conditional: the congruence follows from $e_3\ge e_{\mathrm{sh}}+2$; $\delta=1$ phases are derived (`S2401(4)`, `S2641(3)`), the four formulas and the sign collapse check. For $\delta\ge2$ the $\tau_3$ alignment is a hypothesis, not a theorem: `S2641(1)` says nothing on $\tau_3$, and it fails for $\delta=3$, $r_1-r_2=i$, $\sigma=-i$, where $c_3=-i(c_1-c_2)$ is outside the 4-set. `S2641(2)` is itself false: $e=4$, $e_3=2$, $r_1=1$, $r_2=r_3=0$, all $\tau=i$ gives $g=1$ with $\tau_3=\tau_1$. Flag for the coordinator.
Clause 2 is false as sealed. It drops the hypotheses of `S2622(2)`: supersets of dimension $\le d_{\mathrm{cut}}(|T'|+1)$, $|T'|\le\mu_0$, $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$. Counterexample, $n$ large, $\mu_0=2$: $V=\{x_1=0\}$, $V'=V\cap\{x_2=1\}$. Pieces on $V$: $c=\frac12$, $\tau=1$; $c=-\frac12$, $\tau=(-1)^{x_2}$. Piece on $V'$: $c=-1$, $\tau=1$. Add a deep cell on $\{x_1=1\}$: $c=\varpi^{-3},\varpi^{-3},\varpi^{-2}$, $\tau=1,i,-1$, sum $0$, $\delta=1$, $e_3=2$. Add a point piece $c=1$ at each point of $\Lambda_k$. $T'$ = the two pieces on $V$: flat-closed, $\dim A_{T'}=n-1>d_{\mathrm{cut}}(2)$, but $g_{T'}^H=x_2\not\equiv0$, and $t_H=0\ne-1=t_{H\setminus T'}$ on $V'$. The route's Clause 2 proof is one line citing `S2622(2)`, whose superset hypothesis fails here ($\dim V'=n-2>T_*$).

### S3247

No log; route tables only. 4A (clause 1) is a real exact test in Gaussian integers, and it filters on the alignment hypothesis at $\delta\ge2$. I re-derived the valid counts by hand: $512\cdot16=8192$; $256\cdot8=2048$ ($r_1+r_2\equiv0$); $1024$; $512$. The filter removes the cases that break the lock (see S3246). "Modulo $\varpi^5$" is loose: the target reaches $\varpi^6$. The route's "$4^3=64$ unit triples" is a slip; the code has $8^3$. Clause 2 is not tested. 4B never computes $d_{\mathrm{cut}}$, flat-closure, or any decomposition of $\mathbf{1}_{\Lambda_k}$; `k` is unused. Its $T'$ has $c_1=c_2$, $\tau_2=-\tau_1$ on $A_{T'}$ by construction, so $t_H=t_{H\setminus T'}$ is an identity. The sealed $\dim A_{T'}>d_{\mathrm{cut}}$ cannot hold at $k=3$: $\dim\le7$, $d_{\mathrm{cut}}(2)\ge T_*+\lceil\log_2M\rceil+2\ge8$.
