# Referee R07 (round 35): Dicke S-L audit and Dicke overlap-3 computations

Batch: S2602, S2604, S2605, S2920, S2921, S2922, S2923, S2924, S2925, S2926.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2602 | Wrong | no | Clause 1 false: $\Delta=1$ forces valuation exactly 1, so $\zeta_{12}\in\{\pm i\zeta_0\}$. Counterexample $n=2,k=1$, $c=\varpi^{-3},\varpi^{-3}(-2-i),\varpi^{-2}$ on $\mathbb{F}_2^2$. Contradicts S2401(4). Other clauses hold. Script label hard-coded; no log. |
| S2604 | Minor | yes | All clauses proved. Route's extremal class needs $r\ge1$; $r=0$ gives $\binom{d}{2}$. Task 4 checks graph and "Moreover", not the $\binom{d+1}{2}$ cap; no log or table. |
| S2605 | Correct | yes | Three-way partition by distinct column classes gives the three terms exactly. Task 4 compares the formula to enumeration; no log or table. |
| S2920 | Correct | yes | Relative-phase factorization, atom-degree count and atom partition checked; $\rho_T,r_\lambda$ from S2142 carry to $\mathbb{C}$ coefficients. |
| S2921 | Overclaimed | no | Inequalities true by S2920, but script never evaluates $\mathbf{1}_{g\notin R}$, depths 10, 20, 50 never enter, 160 of 200 trials use hand-set atom unions. Route table only, no log. |
| S2922 | Correct | yes | Both clauses proved from S2240(1) and the normalization. Proof never invokes S2602; remove it from `uses`. |
| S2923 | Overclaimed | no | Only deep pieces built; shallow and low are a comment. Mod-$\varpi$ ANF argument shows no completion exists for 10 of 12; other 2 have $T_*<k$. Checks true by construction. "Mod $\varpi^5$" is $v\ge3$. No log. |
| S2924 | Correct | yes | Direct coordinate count and affine-functional parity; hypotheses and range match. |
| S2925 | Minor | yes | Script tests the card; 0 exceptions entailed by S2924. 5,040 planted triples counted twice, so 42,770 is instances. Totals not re-run; route has totals and a row subset, no log. |
| S2926 | Correct | yes | Radical grows by at most $c$; classical Dickson sum gives the density bound. |

## Notes per card

### S2602

Items other than clause 1 pass: reduction mod $\varpi$; even $m_{\mathrm{top}}$ via S2240(1); $e_1=e_2>e_3$; clauses 2, 3. Existence and uniqueness of $\zeta_0$: $\mu_4$ is a full set of representatives of $(R/\varpi^3)^\times$.

Clause 1 is false. Route Lemma 2.1(3), bullet $\Delta=1$: $u_1+u_2\zeta_{12}\equiv-\varpi u_3\zeta_{13}\pmod{\varpi^3}$ has valuation exactly 1, not $\ge 2$ (the route's "$\equiv\varpi^2$ or $0\pmod{\varpi^2}$" is the slip). Valuations of $u_1+u_2\zeta$ are $\ge3,2,1,1$ at $\zeta_0,-\zeta_0,\pm i\zeta_0$, so $\zeta_{12}\in\{\pm i\zeta_0\}$, the complement of the sealed set.

Counterexample: $n=2$, $k=1$, $T_*=1$, $e_{\mathrm{sh}}=0$. Pieces $l=1,2,3$ on $A=\mathbb{F}_2^2$ with $\tau\equiv1$, $c_1=\varpi^{-3}$, $c_2=\varpi^{-3}(-2-i)$, $c_3=\varpi^{-2}$ (sum 0 since $1+(-2-i)+\varpi=0$; $-2-i$ has norm 5, a unit); point pieces at $10$, $01$ with coefficient 1. Then $U_{\le 1}=\Lambda_1$, $x=00$ lies in the cell, $e=3$, $e_3=2$, $\Delta=1$. $\zeta_0=i$ (as $1+(-2-i)i=2-2i$ has valuation 3) but $\zeta_{12}(00)=1\notin\{\pm i\}$. Repeated pieces are not essential: take $\tau_2=(-1)^{x_1}$, $\tau_3=(-1)^{x_2}$ and absorb the residual at $10,01,11$ with point pieces.

S2922(2), $\delta=1$, is the correct form ($\zeta_0=-1$, $\zeta_{12}\in\{\pm i\}$) and contradicts S2602(1) directly. Script: the "Antipodal pair $\{+\zeta_0,-\zeta_0\}$" text is a hard-coded label (line 353); Task 2B never computes $\zeta_0$, only the atom count. Output: no log, only the route's transcribed table.

### S2604

Clause 1: edge condition $Me_i+Me_j=0$ gives cliques. Bound: with $S$ the nonzero classes, $|S|\ge r$, $m_0+\sum_S(m_v-1)\le d$, and $f(a)=\binom{a+1}{2}$ is superadditive with $\binom{m_0}{2}\le f(m_0)$. Slip: the route's extremal class $v_*\in S$ needs $r\ge1$; for $r=0$ the sum is $\binom{d}{2}\le\binom{d+1}{2}$. Clause 2: at least $r-1$ nonempty nonzero pairs, $\sum_j(P_j-1)\le d+1$, and $g(P)=\lfloor P^2/4\rfloor$ satisfies $g(P)+g(Q)\le g(P+Q-1)$ for $P,Q\ge1$ (checked: for $P,Q\ge2$ split $P=p_1+p_2$, $Q=q_1+q_2$ and use $(p_1+q_1)(p_2+q_2-1)$). Clause 3: $\lfloor(d+2)^2/4\rfloor\le\binom{d+1}{2}$ for $d\ge3$ (equality 6 at $d=3$). "Moreover": counting pairs $(S',i)$ gives the bound. All clauses hold.

### S2605

Partition by the number of distinct column classes in a triple: $3v=v=b$; $2v+w=w=b$, $v\ne b$; rainbow. Each count matches the three terms. No rank hypothesis is used; $r=0$ gives $\binom{n}{3}$. The `uses` entry S2604 is not needed.

### S2920

Clause 1: $b-a=(a\oplus b)-2a(a\oplus b)$ checked on all four bit pairs, so $q_{1j}$ picks up $\lambda_{l_1}\lambda_{1j}$, degree $\le2$. Clause 2: $\tilde g_T$ is constant on the relative atoms; atom indicator is a product of $\tilde\rho_T$ factors in $q_{1j}$ and a function of $\tilde r_\lambda$ independent affine forms; the atoms partition $A_T$. $m=1$ gives a constant. For $P_T^{\mathrm{bad}}$, $\tau_{l_1}$ is a unit of $R$ and $c_l\in\mathbb{Q}(i)$ makes the values lie in $\mathbb{Q}(i)$. Clause 3: $\rho_T,r_\lambda(T)$ are read from S2142; $\mathbb{Q}(i)$-rank equals $\mathbb{C}$-rank, so $I(T)$ spans over $\mathbb{C}$ and $g_T$ is constant on the full atoms. All clauses hold.

### S2921

The inequalities are true by S2920, but the script does not evaluate what the card says. No trial evaluates $\mathbf{1}_{g_T\notin R}$: `p_bad` is a hand-set union of relative atoms or a copy of `p_t` (lines 224-230, 241, 258). In 160 of 200 trials (and all $m=1$), `p_t` is set from `rel_match` with no coefficient built, so the degree bound holds by construction. `b_t` is always a hand-set atom union (lines 262-270). The depths $10,20,50$ never enter: `e_choices` is read once (line 246) as differences, uniform profiles all give scale 1, and $(50,50,20,10)$ gives scales $1,1,30,40$. Those last 40 trials are complex128 with threshold $10^{-13}$, not exact. Output: route Table 1.2 only, no log; the "exact maximum observed" degrees are not re-run and describe atom indicators.

### S2922

Clause 1: $\tilde c_l=\varpi^{-(e_l-3)}r_l$ and the shell identity are immediate; the empty shell is fine. Clause 2: multiply the three-term form of S2240(1) by $\varpi^e\bar\tau_{l_1}$; with $u_r\equiv1$, get $1+\zeta+\varpi^\delta\zeta_{13}\equiv0\pmod{\varpi^3}$. $\delta=1$: $v(1+\zeta)=1$, so $\zeta=\pm i$. $\delta=2$: $1+\zeta\equiv2$, so $\zeta=1$ ($\varpi^2=2i\equiv2\pmod{\varpi^3}$). $\delta\ge3$: $\zeta=-1$. All clauses hold. The proof does not invoke S2602: drop it from `uses`, else this card inherits the taint of a refuted S2602. Same for S2923.

### S2923

The script builds only the 15 deep pieces, on five disjoint blocks. Shallow and low pieces are a comment (lines 509-516); the check is pointwise integrality of the residual. So "12 explicit high-flat stabilizer decompositions" is not what is tested, and no completion exists. Off the low flat $L$ (the script's $U$, $e_{\mathrm{sh}}=0$), $t_{\mathrm{sh}}\bmod\varpi$ has degree $\le n-T_*-1$ and $t_{\mathrm{deep}}\equiv\mathbf{1}_{b_1}$, so $G=\mathbf{1}_{\Lambda_k}+\mathbf{1}_{b_1}+P$ is supported on $L$. Every $S\supseteq[T_*]$ then has the same ANF coefficient $\sum_LG$; but for $|S|$ above the degree of $P$ the coefficient is $\binom{|S|}{k}\bmod2$. $(6,2),(7,2),(8,2)$: $|S|=5,6$ give $0,1$. $(7,3)$: $|S|=4,7$. $(8,3)$: $|S|=5,7$. $(6,3)$ has $T_*=2<k$, outside S2240.

Clauses (1) and (3)-points are true by construction (every block has even top; $q_2=q_1+1$ is set at line 437). Clause (2) is an algebraic tautology. "Mod $\varpi^5$" is a mislabel: validity is $v\ge3$ (line 638), and the $r$ grid has $4^3$ triples, not the printed $8^3$; the count 1024 is $16\cdot64$, as I re-derived. Output: route tables only, no log.

### S2924

Clause 1: on $C$, $1+1+1=1$; petals are disjoint because pairwise intersections equal $C$; weight $r+3(k-r)$, and $r\le k-1$ gives $\ge k+2$. $y\in A_T$ as an odd affine combination. Clause 2: $\alpha(y)=\alpha(x_1)+\alpha(x_2)+\alpha(x_3)$ for affine $\alpha$ (the constant counts three times, $3=1$), so $\alpha(y)=1$. The family version applies this per $l'$ with clause 1. All clauses hold. `uses` entries S2240, S2542 are context only.

### S2925

The script tests the card: weight and membership of $y$, and punctures via $\alpha\cdot c_y$; both are linear-algebra checks, entailed by S2924. Slip: the planted triple sits at coordinates $0,e_0,e_1$, so it is the first scan hit and is counted twice in each of the 5,040 flats (63 parameter cells, 80 flats each). Read 42,770 as test instances, at most 37,730 distinct. Totals not re-run. Script is seeded with asserts; route records the totals and the printed subset of rows (rows sum to 12,276 by design: $d\in\{4,6\}$, $n\in\{7,9\}$), no log. Consistency: 100,272/42,770 = 2.34 against the expected $10(2^{d-2}-1)/(2^d-1)$, which is $2.0$ to $2.44$ for $d=4$ to $7$.

### S2926

Clause 1: $\dim W'^{\perp}=c+\dim(W'\cap\ker B)$, so the radical grows by at most $c$ and the rank drops by at most $2c$. Clause 2: classical Dickson character sum, value $0$ or $\pm2^{(d-c)-r_{123}}$ on $A_{123}$ (the restriction is a quadratic polynomial with form $B|_{W_{123}}$), then $(1-2^{-r_{123}})/2\ge\frac12-2^{-(r_{12}-c+1)}\ge\frac14$. All clauses hold. Dickson is the only outside input; no card in `uses` is needed.

## Dependents of S2602

`uses` S2602: S2784, S2922, S2923. None needs clause 1. S2401(4), S2784(2a) and S2922(2) all state the correct $\{\pm i\zeta_0\}$ form; S2401(4) is refereed and contradicts S2602(1). Corrected text for a successor: $\Delta=1$ gives $\zeta_{12}\in\{\pm i\zeta_0\}$. Clauses 2, 3 and the even-multiplicity part stand; S2602 clause 2 needs only $e\ge e_{\mathrm{sh}}+3$, weaker than S2401(3), and is correct.
