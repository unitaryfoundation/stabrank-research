# Round 29 route 25: referee wave over S0374-S0378, S0420-S0425, S0940, S0941, S1000

**Status (2026-10-10, route 25): DONE.** 13 cards Correct and set `refereed`; S0941 Wrong as stated (two clauses), replacement S1100 proposed in `cards-25/`.

## 0. Scope and rules
Fourteen cards. Statements are sealed: only Description, Evidence, History and frontmatter were edited. Referee: round 29 route 25. I am not the prover of any of the cards: the provers are round 26 routes 01 and 04, and round 29 routes 17 and 20.

## 1. Verdict table

| card | kind | verdict | action |
|---|---|---|---|
| S0374 | lemma | **Correct** | refereed |
| S0375 | theorem | **Correct** | refereed |
| S0376 | lemma | **Correct** (one compressed step spelled out) | refereed |
| S0377 | theorem | **Correct** | refereed; Description: S0123 now refereed, exceptional points named |
| S0378 | lemma | **Correct** | refereed |
| S0420 | proposition | **Correct** | refereed; Description: old $\mu_4$ bound fails at $M=2$; S0125 to `uses` |
| S0421 | theorem | **Correct** (relative to the unrefereed S0183) | refereed; `uses` + S0392 |
| S0422 | lemma | **Correct** | refereed |
| S0423 | lemma | **Correct** | refereed |
| S0424 | theorem | **Correct** | refereed; Description: independence automatic; S0125 to `uses` |
| S0425 | theorem | **Correct** | refereed; S0125 to `uses` |
| S0940 | computation | **Correct** | refereed |
| S0941 | computation | **Wrong as stated** in two clauses: the count $186172$ omits the classes J and K, and "$a_{\max}=2$ only for $|P|\in\{7,8\}$" fails (J, K have $|P|=6$ and $a_{\max}=2$); $a_{\max}\le5$ and $\{0,2\}$ hold | status left `proved`; History; replacement S1100 proposed in `cards-25/` |
| S1000 | theorem (reduction) | **Correct** | refereed |

## 2. Round 26 route 01: S0374-S0378

Conventions of [[S0100]]. Prover: round 26 route 01 (`attacks/round26-towers/01-tower-rank.md`). Referee: this file (round 29 route 25), not involved in round 26.

### S0374 (symmetric square)
Three pairwise non-proportional $g_1,g_2,g_3$ in a plane: $g_1=ag_2+bg_3$ with $ab\ne0$; rescaling $g_2,g_3$ (scalars do not change $\chi$) gives $g_1=g_2+g_3$. In the basis $(g_2,g_3)$ of $W$, $\psi\otimes\psi$ has coefficient matrix $\begin{pmatrix}v_1^2&v_1v_2\\v_1v_2&v_2^2\end{pmatrix}$, $g_1\otimes g_1$ has $\begin{pmatrix}1&1\\1&1\end{pmatrix}$, $g_2\otimes g_2$ and $g_3\otimes g_3$ the two diagonal units; the displayed identity is the entrywise sum. Products of stabilizer states are stabilizer states, so $\chi(\psi^{\otimes2})\le3$; $\chi(\psi)\le2$ and sub-multiplicativity over pairs give $3^{\lfloor m/2\rfloor}2^{m-2\lfloor m/2\rfloor}$ (at $m=1$ this is $2$). The pointer to [[S0122]] (refereed): a span of two stabilizer states is non-rigid iff it has $3$ or $6$ rays. **Correct.** Numerically: 400 random pairs of 3-qubit rays, ray counts `{2: 309, 3: 80, 6: 11}`; the identity holds for a random $\psi$ in all 91 non-rigid spans.

### S0375 (rigid tower not rank-attaining; refutes S0154)
Values $t_1(00,10,01,11)=(0,i,i-1,-1)$ re-derived ($\varpi^{-1}(i-1)=i$, $\varpi^{-1}(-2)=i-1$, $\varpi^{-1}(-i-1)=-1$); $h_1=h_2+h_3$, $t_1=(i-1)h_2+ih_3$. S0374 with $(v_1,v_2)=(i-1,i)$: $v_1v_2=-1-i$, $v_1^2-v_1v_2=-2i+1+i=1-i$, $v_2^2-v_1v_2=-1+1+i=i$. So the identity holds; $3^k2^{m-2k}<2^m$ for $k=\lfloor m/2\rfloor\ge1$; the tower decomposition has $2^m>\chi$ pieces, so it is not rank-attaining. **Correct.** Description claim $\chi(t_1^{\otimes2})=3$: own 4-qubit enumeration finds no rank-$\le2$ decomposition (Section 5), and the rank-3 search finds one (control in `r29_25_gen.py`), so it is confirmed.

### S0376 (three product pieces)
Re-derived as in Prop 3.1: $\psi'\in\mathrm{span}(\beta_l)$ (apply a functional $g$ on $A$ with $g(\psi)\ne0$); independent $\beta$'s with dual functionals $f_k$ give $c_k\alpha_k=f_k(\psi')\psi$ with some $f_k(\psi')\ne0$, so $\psi$ would be stabilizer; collinear $\beta$'s make $\psi'$ stabilizer; so exactly three terms ($c_l\ne0$), $\beta$'s pairwise non-proportional (merging two would leave two terms) in a plane, $\beta_3=a\beta_1+b\beta_2$, $ab\ne0$. Writing $\psi'=p\beta_1+q\beta_2$: $c_1\alpha_1+ac_3\alpha_3=p\psi$, $c_2\alpha_2+bc_3\alpha_3=q\psi$, $p,q\ne0$ ($\psi'$ not stabilizer). $\alpha_1\propto\alpha_3$ or $\alpha_2\propto\alpha_3$ would make $\psi$ stabilizer. One step the route file compresses: $\alpha_1\propto\alpha_2$ is excluded by the same argument with the roles of the two registers exchanged (then the $\alpha$'s span a line or are independent after merging, and the first part applies to $\psi'$). Then $\mathrm{span}(\alpha_1,\alpha_3)=\mathrm{span}(\alpha_2,\alpha_3)\ni\psi$. The "in particular" clause follows since a plane with three stabilizer rays is non-rigid. **Correct.**

### S0377 (rigid spans generically multiplicative)
$[[S0123]]$ is now refereed (round 28 route 04), so the card's caveat is obsolete. $\Sigma(V\otimes V)=\{g_i\otimes g_j\}$; a symmetric tensor has equal $g_1\otimes g_2$ and $g_2\otimes g_1$ coordinates, so $\Sigma(\mathrm{Sym}^2V)=\{g_1\otimes g_1,g_2\otimes g_2\}$ and the $3$-dimensional $\mathrm{Sym}^2V$ is not stabilizer-spanned. A stabilizer-spanned $U$ with $\dim U\le3$ therefore does not contain $\mathrm{Sym}^2V$, $\mathbb P(U\cap\mathrm{Sym}^2V)$ is at most a line, and it meets the smooth conic $y_1^2=y_0y_2$ (image of the injective map $(a:b)\mapsto(a^2:ab:b^2)$) in at most two points; finitely many $U$. **Correct** (the two rays $g_1,g_2$ themselves are among the exceptional points, harmless). Numerically: 25 rigid 3-qubit spans, $|\Sigma(V\otimes V)|=4$ on 6 qubits in all 25; on 2 qubits, random $\psi\in V_1$ (rigid) has no decomposition of $\psi\otimes\psi$ into $\le3$ rays (Section 5), while $t_1\in V_1$ is an exceptional point (it also lies in a 3-ray span), consistent with the theorem.

### S0378 (restriction chain)
Restriction to a flat maps each piece to a stabilizer state or $0$ (a Clifford phase restricted to a sub-flat, read in affine coordinates, is a Clifford phase), so $\chi(t|_F)\le\chi(t)$; product flats give the tensor form. The three identifications and the extension by zero from $H^m$ (an affine injection maps stabilizer states to stabilizer states) are checked by `r29_25_r01.py`. Upper bound $2^m$ from $\chi(t_2)=2$ ([[S0125]]). **Correct.** Description: $\chi(u'^{\otimes2})=3$ confirmed (no rank-2 decomposition; Cor 2.3 identity checked), and all $15$ optimal spans of $u$ are rigid (own count).

## 3. Round 26 route 04: S0420-S0425

Prover: round 26 route 04 (`attacks/round26-towers/04-exchange-depth-growth.md`).

### S0420 (corrected single-flat Smith bound)
$L_V/L_B=\{c:Nc\in R^{\mathcal A}\}/R^M$ (single flat, $\bar\tau_1$ unimodular). Dropping rows enlarges $\{c:\cdot\in R\}$, so its exponent is at most that of $\{c:N'c\in R^M\}/R^M\cong\bigoplus R/d_k$, i.e. $\le v(d_M(N'))$; $a_{\max}\le$ that exponent since $L_B\subseteq L_S$. All entries of $N'$ are units, so $d_1=1$; a $2\times2$ minor $ad-bc$ of units is $\equiv1-1\pmod\varpi$, so $v(D_2)\ge1$ and $v(d_k)\ge v(d_2)\ge1$ for $k\ge2$; for $\pm1$ entries $ad-bc\in\{0,\pm2\}$, $v\ge2$. Hence $v(\det N')=\sum_kv(d_k)\ge(M-2)+v(d_M)$ (resp. $2(M-2)+v(d_M)$). Hadamard: $|\det N'|\le M^{M/2}$ and $2^{v(z)}\mid N(z)=|z|^2$, so $v\le M\log_2M$. Attained at $M=4$ (real, $8-4=4$) by $V_2^{\otimes2}$. The old bounds are false: real $8-6=2<4$ at $M=4$; the $\mu_4$ one, $M\log_2M-(M-1)$, gives $1$ at $M=2$, against $a_{\max}(V_2)=2$ (sieve pair, real hence $\mu_4$). **Correct.** Note: the parenthesis "(the real one gives 2 at M=4)" witnesses only the real bound; the $\mu_4$ bound fails at $M=2$ (added to Description). Random check (`r29_25_flat.py 120 5`): $a_{\max}\le e_B\le v(d_M(N'))\le$ bound in all families ($n=3..5$, $M=2..5$, real and $\mu_4$), 0 violations.

### S0421 (least dimension with $a_{\max}\ge3$ is $4$)
$A(1)=0$ ($L_V=Rs=L_S$, unit entries). $A(2)\le2$ by [[S0110]] (refereed: "in all cases $e^{\min}\le2$"), $A(3)\le2$ by [[S0183]] (proved, not refereed: the lower clause rests on it, as the card's review note says), $A(3)\ge A(2)\ge2$ by [[S0422]] and $V_2$. $M=4$: own exact computation (Section 5, independent of [[S0123]]/[[S0124]]): in $V_2^{\otimes2}$ the only flat union of cells is $O\times O$, there are exactly $4$ cell-constant Clifford phases on it up to $\mu_4$, and the determinantal divisors give exponents $[0,2,2,4]$; `sigma_and_amax` agrees ($|\Sigma|=4$, $K=5$), and $V_1\otimes V_2$ gives $[0,1,2,3]$. General $m$: $a_{\max}(V_2^{\otimes m})=2m$ ([[S0125]], refereed) against $\lfloor\log_22^m\rfloor+1=m+1$, a gap of $m-1$. **Correct** (relative to [[S0183]]). Hygiene: the Statement uses $A(M)$, whose definition card is [[S0392]]; added to `uses`.

### S0422 ($A$ nondecreasing)
Restriction of $\tau\mathbf 1_F$ to $\{x_{n+1}=c\}$ is $\tau\mathbf 1_{F\cap H}$, a ray (with unit entries) or $0$; the $x_{n+1}=0$ slice lies in $V\otimes\delta_0$, the other in $\mathbb Q(i)\delta_{0^n}\otimes\delta_1$; so $L_S(V')\subseteq(L_S(V)\otimes\delta_0)\oplus R\delta$, and $\supseteq$ is clear; integrality is coordinatewise, giving $L_{V'}$. **Correct.** Check: $V_2$: $[0,2]\to[0,0,2]$; $V_1\otimes V_2$: $[0,1,2,3]\to[0,0,1,2,3]$.

### S0423 (separating configurations)
$\psi(\tau_{l'})=\sum_y\overline{\tau_l(x_y)}\tau_{l'}(x_y)=\gamma_{l'}\sum_y(-1)^{\alpha_{l'}\cdot y}=2^k\delta_{ll'}$ (for $l'=l$ the ratio is $1$, $\gamma_l=1$, $\alpha_l=0$); repetitions of points do not matter; $\psi(t)\in R$ for integral $t$; independence makes $c_l$ well defined. So $v(c_l)\ge-2k$, $\varpi^{2k}L_V\subseteq L_B$. **Correct.**

### S0424 (full-image character families)
Expected number of $\sigma\ne\sigma_0$ with $L(\sigma+\sigma_0)=0$ is $(M-1)2^{-k}<1$ for $2^k\ge M$; with $\Phi(x_y)=L^{\mathsf T}y$, the ratio is $(-1)^{(\sigma+\sigma_0)\cdot L^{\mathsf T}y}=(-1)^{L(\sigma+\sigma_0)\cdot y}$; S0423 applies. Independence of the $\tau_\sigma$ (needed by S0423 and not stated) is automatic: in the full-image case they are characters pulled back along a surjection; in the general form the functionals $\psi_{\sigma_0}$ separate them. General form: $\gamma=(-1)^{(\sigma+\sigma_0)\cdot b}$, character nontrivial iff $\sigma+\sigma_0\notin W^\perp$. Tightness: $\Phi=(e_2(x),e_2(y))$ is onto on $O\times O$, bound $4$, and $a_{\max}(V_2^{\otimes2})=4$ (own computation). Random check: 120 full-image families on $\mathbb F_2^5$ ($r=3$, $M=2..8$), max $e_B$ by $M$ `{2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 4, 8: 6}` against bounds `{2: 2, 3: 4, 4: 4, 5: 6, 6: 6, 7: 6, 8: 6}`, 0 violations (tight at $M=2,4,8$). **Correct.**

### S0425 (single flat, $\dim\le4$; real $\dim5$)
*Real.* Hand proof, no enumeration needed: an order-$M$ $\pm1$ matrix has $2^{M-1}\mid\det$, $|\det|\le M^{M/2}$; at $M=4$ $v_2(\det)\le4$, at $M=5$ $|\det|\le55<64$ so $v_2(\det)\le5$; $v_2(d_k)\ge1$ for $k\ge2$, so $v_2(d_M)\le2$, $\varpi$-exponent $\le4$. Own enumeration agrees: max exponent $4$ at orders $4,5$ (174 and 22560 nonsingular normalised matrices, as in the route's Smith counts $168+6$, $20160+2400$). *$\mu_4$, $M=4$.* Own code (determinantal divisors, batched): over the $39711$ four-row sets through $0$, max exponent $5$, $144$ with exponent $5$; closing under adding rows gives $159$ sets of sizes $4,5$; $48$ have $P\bmod2$ affine, all of size $4$ with injective reduction. Completeness: a rank-$4$ $P\ni0$ contains a nonsingular $4$-subset through $0$, every intermediate set between it and $P$ has $\epsilon\ge\epsilon(P)$ (rows only add conditions), so the closure from the seeds reaches every $P$ with $\epsilon\ge5$. Realisability: exponents of ratios are $\lambda_l-\lambda_1+2(\cdot)$, so $p\bmod2$ is an affine map and $P\bmod2$ an affine subspace. For the $48$: atoms are fibres of an affine map, hence flats; $|P|=M=4$ and $V\subseteq\tau_1\cdot\{\text{atom-constant}\}$, both of dimension $4$, so $L_V=\tau_1R^{\mathcal A}$, generated by the rays $\tau_1\mathbf 1_{\text{atom}}$, and $L_S=L_V$ (elementary; the same as [[S0500]](a),(c), not needed as a dependency). *n-independence:* everything is a statement about $P\subseteq\mathbb Z_4^3$ (resp. $\pm1$ matrices) and the affine-image constraint, valid for any $\dim A$. *$M\le3$:* [[S0420]] with Hadamard ($M=3$: $v(\det)\le4$, so $\le3$; $M=2$: $\le2$). **Correct.** Hygiene: `uses` fine; the Description's sentence "For $M=3$ the general bound $2$ is [[S0183]]" is context only (S0183 is in `related`, per the round-26 review note).

## 4. Round 29: S0940, S0941, S1000

### S0940 ($V_4$ on 4 qubits; writer: round 29 route 17)
Own enumeration (`r29_25_lib.all_states`: subspaces by BFS, coset representatives, phases $i^{a\cdot y}(-1)^{\sum B_{jl}y_jy_l}$; different code from `r29_17_v4.py`): $60$, $1080$, $36720$ rays for $n=2,3,4$, all distinct. Cells of $(q_1,q_2)$ (bit $j$ of $x$ is $x_j$): sizes $[5,3,3,5]$, none a flat, and the only union of cells that is a flat is all of $\mathbb F_2^4$. $K=4=\dim V_4$ and no zero atom, so $V_4$ is the space of cell-constant functions and $\Sigma(V_4)$ is the set of cell-constant rays: exactly $4$ (the basis). So $V_4$ is rigid, $L_V=R^4$ in cell coordinates, and own determinantal divisors of the $4\times4$ cell-value matrix of $\Sigma$ give $[0,2,2,4]$ (by hand: it is $H_2\otimes H_2$, Smith form $\mathrm{diag}(1,2,2,4)$ over $\mathbb Z_{(2)}$, doubled for $\varpi$). `sigma_and_amax` agrees. Tensor powers: [[S0124]] (refereed; a rigid factor has no Pauli pair) gives product rays only, so $V_4^{\otimes m}$ has $4^m$ rays (rigid) and $a_{\max}=4m$. $A(4)\ge4$: [[S0392]]. Beam clause: read from `attacks/round28-amax/data/r28_01_beam_n4.log` (M=4: max $4$, once in $213288$; M=5: max $4$, $29701$ times; M=6: max $4$, $268219$ of $268275$); the beam width is not recorded in the log and was not re-run ($6188$ s). **Correct.**

### S0941 (real single flat, $M=6$, $\dim A\le4$; writer: round 29 route 17)
*Matrix part.* $a_{\max}\le\epsilon(P)$ ([[S0420]]); real $\epsilon=2e_2$; seed-and-extend as in S0425. Own code (`r29_25_deep.py`): $104286$ nonsingular six-row seeds, $921$ deep sets ($546/315/60$), the $1440$ nine-point extensions not deep, $23$ classes, the same representatives as the round-28 log. Confirmed.
*$\mathbb F_2^3$ (independent method).* A real family with $\tau_1=1$, $q_l(0)=0$ is a quadratic map $\Phi:\mathbb F_2^3\to\mathbb F_2^5$, $\Phi(0)=0$, free on $e_1,e_2,e_3,e_{12},e_{13},e_{23}$, with $\Phi(e_{123})$ the XOR of the six. Enumerating the maps onto each class representative: $1249920=120\times10416$ ordered maps, $10416$ distinct families, every one $a_{\max}=0$ ($\rho_2(V)=6$, [[S0103]]), $|\Sigma|$ histogram identical to route 17's. Confirmed.
*$\mathbb F_2^4$ (complete, independent enumeration).* Same parametrisation on $\mathbb F_2^4$ (free on $e_i$, $e_i+e_j$; $\Phi(e_{ijk})=$ XOR of three singles and three pairs, $\Phi(1111)=$ XOR of the six pairs): all maps onto the $23$ representatives, $26171460$ in all. Binning by the $\mathrm{GL}(4,2)$-orbit of the route's column $a$ gives integral $c_k$, and $\sum_kc_k$ equals round 28 plus route 17's count **for all 21 classes with an injective triple** (0 mismatches), so the total $186172$ for those classes and the completeness of route 17's supplement are confirmed. A stratified sample of $189$ realisations (3 per class and orbit): $a_{\max}\in\{0,2\}$, own $|\Sigma|$ and $\rho_2$ agree with `sigma_and_amax` in all $189$.
*Defect: J and K.* Round 28 printed "0 realisations" for the two classes without an injective triple, and the S0941 count excludes them. In fact each has $309120$ maps on $\mathbb F_2^4$, which is $5352$ after reducing coordinate $0$ to orbit representatives. Exact $a_{\max}$ of all reduced J realisations (`r29_25_jk.py 0 3`): `{0: 3456, 2: 1896}`. Example: $q_1,\dots,q_5$ with truth tables `0000111111110000`, `0001111011101110`, `0001110111011110`, `0001101110111110`, `0001011101111110`; atom sizes $[4,2,2,2,2,4]$; exponents $[0^5,2]$. K: also $309120$ maps, $5352$ reduced, `{0: 3456, 2: 1896}` (consistent with K being J after a reference change). S0544(d) still applies ($a_{\max}\le2$), so S0941's main claims hold: $a_{\max}\le5$, and $a_{\max}\in\{0,2\}$ on $\mathbb F_2^4$. Two parts of its Statement are false:
- "$186172$ families" is not the number of deep realisations on $\mathbb F_2^4$; it omits J and K.
- "$a_{\max}=2$ only for $|P|\in\{7,8\}$" fails, because J has $|P|=6$ and $a_{\max}=2$.

**Verdict: Wrong as stated** (in those two clauses). The status stays `proved`, and the verdict is recorded in History. Replacement proposed: **S1100**, in `attacks/round29-depth/cards-25/`, for the coordinator to card. It deprecates S0941 with `superseded_by: S1100`. Its J/K part is my computation and needs another referee.

### S1000 (reduction S0925 $\Rightarrow$ S0627; writer: round 29 route 20)
For $M\ge2$ and $0/1$ $t$ with $\chi(t)=M$: a rank-attaining span exists (span of an optimal decomposition has dimension exactly $M$), each has $e^{\min}(V,t)\le C\log_2M$ by S0925 (which quantifies over all $n$), so $e^{\min}(t)\le C\log_2M$ and $A_{01}(M)\le C\log_2M$ ([[S0585]]; $\sup\emptyset$ harmless). $M=1$: $t=cs$, the entries of $t$ on $\mathrm{supp}\,s$ are $1$ and those of $s$ are in $\mu_4$, so $c\in\mu_4$, $t\in L_S(\mathrm{span}\,s)$, $e^{\min}=0$. For $\theta\in(0,\frac12)$, $\log_2M\le C_\theta M^\theta$, which is S0627 with that $\theta$. Frontmatter: `assumes: [S0925]`, `concludes: [S0627]`, hypotheses not repeated in `uses` (README rule), `uses: [S0001, S0100, S0585]` are definitions, the onward step to the goal is the refereed [[S0628]] (in `related`, correctly not in `concludes` since the Statement stops at S0627). **Correct.**

## 5. Commands and outputs

All from the repo root; scripts are mine (`scripts/r29_25_*.py`), reusing from `scripts/r26_04_amax.py` only `sigma_and_amax` (as a cross-check or for exponents of sampled families), `is_stabilizer`, `make_state` and `tensor`. Library `scripts/r29_25_lib.py`: own ray enumeration, Gaussian Bareiss, determinantal divisors, collision test for rank $\le2$.
- `uv run --with numpy python scripts/r29_25_r01.py` (1 s): rays `[60, 1080, 36720]`, all distinct; S0375 identity `True`; Cor 2.3 identity `True`; optimal 2-dim spans: `t1` 7 with rays `[2,2,2,3,3,3,3]`, `u'` 4 with `[2,2,2,3]`, `u` 15 all with 2, `t2 n0=5` 36 all with 2, `t1 (x) t1` 0, `u' (x) u'` 0 (so $\chi\ge3$ for both); the three restriction identities `True`. Identical to route 01's `r26_01_rank2spans.py` output.
- `uv run --with numpy python scripts/r29_25_rigid.py 400 7`: ray counts `{2: 309, 3: 80, 6: 11}`; S0374 identity in `91 of 91` non-rigid spans; `25` rigid spans, `|Sigma(V x V)| = 4` in `25`.
- watchdog `scripts/r29_25_gen.py 11` (log `logs/r29_25_gen.log`; rank-$\le3$ search on 4 qubits, $s_1$ over the $25245$ rays through a support point): controls $t_1\otimes t_1$ and a random $\psi\in\mathrm{span}(h_2,h_3)$ (3 rays): a 3-term decomposition found (e.g. rays `(635, 4915, 1275)` with coefficients $(-1-i,-1,-1-i)$ for $t_1\otimes t_1$, another integral depth-0 one); two random $\psi$ in the rigid $V_1$: `rank-3 decompositions found 0 (after 25245 first pieces)` each, so $\chi(\psi\otimes\psi)=4$ (981 s, peak RSS 0.10 GiB). Floating decisions, every positive re-checked by least squares; a numerical check, not a proof.
- `uv run --with numpy python scripts/r29_25_amax.py`: V4 cells `[5, 3, 3, 5]`, no cell a flat, flat unions `[(0, 1, 2, 3)]`, `cell-constant rays (= Sigma(V4)): 4`, determinantal divisors `[0, 2, 2, 4]`, cross-check `|Sigma| 4 K 4 exps [0, 2, 2, 4]`; V2xV2: flat unions of cells only $O\times O$, `cell-constant Clifford phases on O x O: 4`, `[0, 2, 2, 4]`, cross-check `|Sigma| 4 K 5`; `V1 x V2`: `[0, 1, 2, 3]`; `V1 x V1`: `[0, 1, 1, 2]`; S0422: `[0, 2] -> [0, 0, 2]`, `[0, 1, 2, 3] -> [0, 0, 1, 2, 3]`.
- `uv run --with numpy python scripts/r29_25_flat.py 120 5`: `S0420 random families: violations 0`; `S0424 ...: violations 0; max e_B by M: {2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 4, 8: 6}`.
- `uv run --with numpy python scripts/r29_25_mu4.py`: `real order 4: ... nonsingular 174, max varpi-exponent of d_M: 4`; `real order 5: ... nonsingular 22560, ... 4`; `mu4 order 4: 4-row sets 39711, nonsingular 35300, max exponent 5, exponent >= 5: 144`; `all P containing 0 with exponent >= 5: 159, sizes [4, 5]`; `affine: 48; ... |P| = 4 with injective reduction: 48`.
- `uv run --with numpy python scripts/r29_25_deep.py` (7 s): `6-row seeds with 0: nonsingular 104286` (first run); `deep sets 921 by size {6: 546, 7: 315, 8: 60}`; `9-point extensions ... not deep: 1440`; `classes ...: 23`, the same 23 representatives as the round-28 log.
- `uv run --with numpy python scripts/r29_25_f23.py` (9 s): `ordered maps onto deep sets: 1249920 = 120 x 10416.0 families; distinct families from the reps: 10416`; histogram `(|P|, |Sigma|, a_max=0)`: `(6,78): 6048, (6,111): 336, (6,162): 1512, (8,27): 1344, (8,55): 1008, (8,111): 168`, all $a_{\max}=0$ by the $\rho_2$ criterion; `sigma_and_amax` on 40: `a_max values [0]`.
- watchdog `scripts/r29_25_f24.py 3 29` (log `logs/r29_25_f24.log`, 197 s, peak RSS 0.56 GiB): GL(4,2)-orbit sizes `[1, 105, 280, 420, 15, 168, 35]`; per class `maps`, `c_k`, `sum c_k`, `route`; e.g. `|P|=8 ... maps 5414640; ... sum c_k 25776.0; route 25776` ($=19080+6696$), `|P|=6 ['00000','00011','00101','01110','10111','11001'] ... sum c_k 684.0; route 684`, J and K `maps 309120 ... sum c_k 5352.0; route 0`; `all maps onto deep sets (reps): 26171460; classes with a count mismatch vs rounds 28+29: 0`; sample `189 families ... {(6, 0): 68, (6, 2): 4, (7, 0): 53, (7, 2): 4, (8, 0): 41, (8, 2): 19}; own |Sigma| and rho_2 criterion agree ... in 189; max a_max 2`.
- watchdog `scripts/r29_25_jk.py 0 3` (log `logs/r29_25_jk.log`): J `maps 309120`, `GL(4,2)-reduced 5352`, `a_max histogram {0: 3456, 2: 1896}`; K the same (`309120`, `5352`, `{0: 3456, 2: 1896}`); peak RSS 0.17 GiB. (A first run of this script had a wrong weight-4 formula; it was fixed and the run repeated. Its counts now agree with `r29_25_f24.py`.)

## 6. Hand-back

**Verdicts.** All fourteen cards were refereed. Thirteen are Correct: S0374 to S0378, S0420 to S0425, S0940 and S1000. The thirteen are set to `refereed` with this file in `referees:` and a History line each.

S0941 is **Wrong as stated** in two clauses. Its status stays `proved`, and the verdict is in its History. The classes J and K have no injective triple. Round 28 reported them unrealised on $\mathbb F_2^4$, but each has $309120$ realisations there ($5352$ after the orbit reduction), and $1896$ of the reduced ones have $a_{\max}=2$ at $|P|=6$. So "$186172$ families" is incomplete, and "$a_{\max}=2$ only for $|P|\in\{7,8\}$" is false. The main bounds survive: $a_{\max}\le5$, and $a_{\max}\in\{0,2\}$ on $\mathbb F_2^4$, the latter via S0544(d). I wrote the replacement card **S1100** at `attacks/round29-depth/cards-25/S1100-real-single-flat-M6-small-flats-all-classes.md`; S1101 to S1119 are unused. No Statement was touched.

**Fixes (Description and frontmatter only).**
- S0377: the caveat "S0123 not refereed" is obsolete and was updated; the exceptional points are named.
- S0420: the old $\mu_4$ bound already fails at $M=2$; the card's parenthesis covered only the real bound.
- S0424: independence of the $\tau_\sigma$ is automatic, now noted.
- S0420, S0424, S0425: S0125 moved to `uses`, because their equality and attainment clauses are S0125's $a_{\max}(V_2^{\otimes m})=2m$.
- S0421: `uses` + S0392.

**What was re-derived.** Every proof was checked line by line (Sections 2 to 4). Two steps the route file compressed are now spelled out: the $\alpha_1\propto\alpha_2$ case in S0376, and the real case of S0425, which follows by hand from $2^{M-1}\mid\det$ and Hadamard. S0425's completeness argument (seed-and-extend, affine mod-2 image) holds independently of $n$.

**What was recomputed with my own code** (independent ray enumeration and determinantal divisors).
- All route 01 span counts. $\chi(t_1^{\otimes2})=\chi(u'^{\otimes2})=3$.
- A rank-3 search on 4 qubits: random $\psi$ in the rigid $V_1$ gives $\chi(\psi\otimes\psi)=4$; the two controls give 3.
- $V_4$: 4 rays, exponents $[0,2,2,4]$. $V_2^{\otimes2}$: exponents $[0,2,2,4]$, without using S0123 or S0124.
- The S0425 $\mu_4$ enumeration: 144, 159 and 48 sets.
- S0941: the 921 deep sets and 23 classes, and the whole $\mathbb F_2^3$ part (10416 families, all $a_{\max}=0$, identical $|\Sigma|$ histogram).
- A complete $\mathbb F_2^4$ enumeration, $26171460$ maps onto the 23 class representatives in 197 s. Its per-class counts reproduce the $186172$ of rounds 28 and 29 exactly for the 21 classes with an injective triple. The $a_{\max}$ sample (189 families) matches. All of J and K was computed exactly.

**For the coordinator.**
- Card S1100 and deprecate S0941 with `superseded_by: S1100`. S1100's J/K part needs a referee other than me.
- Check the S0545 Description and Computation 2.5 of round 28. Both say J has no realisation on $\mathbb F_2^4$, which is false; it has realisations, all with $a_{\max}\le2$.
- Rebuild the ledger. S0421's effective status stays below refereed until S0183 is refereed.
- Scripts are `scripts/r29_25_{lib,r01,rigid,gen,amax,flat,mu4,deep,f23,f24,jk}.py`. Logs are `attacks/round29-depth/logs/r29_25_{gen,f24,jk}.log`.
