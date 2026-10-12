# Route 30 (round 29): referee of route 23 (0/1 vectors in general same-mode chains)

Status (2026-10-10, done): S1060, S1061, S1064 Correct after fixes (Description/Statement wording, applied); S1062 Correct after fixes (Statement names the instances, applied); S1063 Correct after fixes (Statement made precise, applied; stays `stated`); SETTLES.md Correct after one fix (the S0922 line had the comparison backwards). Independent exact code `scripts/r29_30_{lib,lat,dec,run,adapt}.py`.

Referee of `attacks/round29-depth/23-zero-one-shallow.md` and `cards-23/` (S1060 to S1064, SETTLES.md). No id from S1200 to S1219 used.

## Verdict table

| card | kind | verdict | status after | fixes applied |
|---|---|---|---|---|
| S1060 | theorem | Correct after fixes | refereed | Description: the 0/1 property is used only in Lemma 1.1; "the bound fails for $\{0,\pm1\}$ and unit-supported vectors" replaced by "the argument fails" (in two-strand chains S0921 gives the same bound for them); S0922 is a corollary, not sharper; `uses` + S0923 |
| S1061 | lemma | Correct after fixes | refereed | Statement: conventions for empty cells added; Description: sibling-congruence wording |
| S1062 | computation | Correct after fixes | refereed | Statement: instances named, $a_{\max}=2L+2$ only for the instances computed, (1,2) has one span with $a_{\max}=2$, counts are of vectors found; `uses` + S0101; scripts in `proofs` |
| S1063 | question | Correct after fixes | stated (+ referee pointer) | Statement: levels $0..L$, steps "affine or quarter" (one child flat), pieces independent; Description: "only same-mode chains" and "about $M/6$" made precise |
| S1064 | lemma | Correct after fixes | refereed | Description: the depth loss is in fact $\le1$ (real decomposition of depth $\le2\lceil e/2\rceil$); S0763, S0764 are not yet in the ledger (flag) |
| SETTLES.md | note | Correct after fixes | - | S0922 line: S1060 implies S0922 with a better constant |

## 1. S1060 (Theorem 1.2): re-derivation

*Setting.* Same-mode chain (S0920 (i), (iii)), arbitrary $q_b$, pieces independent, $M=\dim V$. By (i) the disjoint translates $F^k_j+c_j$ partition $G_{k+1}$, as do the $T^{k+1}_a$, so $F\mapsto F+c$ is a bijection from child flats onto non-root blocks. Pieces: $u^0,u'^0$ per root, $u'_b$ per non-root block, one $B_F$ per child flat; hence $M=2\beta_0+E+E$. Confirmed.

*Cell constancy* (S0923, any quadratics): on a block only $u'_b$, the parent protrusion ($\epsilon_b\mathbf 1_b$) and the child protrusions meet it; so $t$ is constant on the child flats $F'_j$, on $N_b$, and at level $L$ on $Z_b,N_b$. Then $t\mathbf 1_b=n_b\mathbf 1_{T_b}+\sum_j(h_{b,j}-n_b)\mathbf 1_{F'_j}$ ($k<L$; (iii) gives $Z\cap T_b=\bigsqcup_jF'_j$) and $t\mathbf 1_b=n_b\mathbf 1_{T_b}+(z_b-n_b)\mathbf 1_{Z_b}$ ($k=L$). Correct for any $n_b$ when $N_b=\emptyset$.

*Lemma 1.1.* $S_b=F_b\times\{k\}\cup T_b\times\{k+1\}=A\cup(A+d)$ with $d=(c,\mathrm{enc}(k)\oplus\mathrm{enc}(k+1))\notin\mathrm{dir}A$, a flat in which the two parts are the cosets of a hyperplane. The edge group $a\mathbf 1_A+\beta\mathbf 1_{A+d}$ has $a=h-n_p\in\{0,\pm1\}$, $\beta\in\{0,1\}$: zero, $\pm$ one indicator of a flat, or $a(\mathbf 1_A\pm\mathbf 1_{A+d})=a(-1)^{\ell}\mathbf 1_{S_b}$ with $\ell$ affine. One state. Correct.

*Count.* $E$ edge groups $\le1$ each, $\beta_0$ root constants $\le1$ each, leaf residual $(z_b-n_b)\mathbf 1_{Z_b}$: $0$ if $z_b=n_b$; one state if $Z_b$ is a flat; if instead $N_b$ is a flat, the leaf constant $z_b$ (still in $\{0,1\}$, so Lemma 1.1 still applies) leaves $(n_b-z_b)\mathbf 1_{N_b}$; always $\mathbf 1_{Z_b}=\frac12(\mathbf 1_{T_b}+\epsilon_bu'_b)$. Subadditivity gives $\chi(t)\le\beta_0+E+\sum c_b$. With $c_b\le1$ on every leaf: $\beta_0+E+\Lambda=M-\beta_0-I\le M-1$. Correct.

*Which leaves qualify.* A level set of a quadratic $q$ on a flat $T$ is a flat of codimension $r$ iff $1_{\{q=c\}}$ is a product of $r$ affine factors, so $r\le2$: $q$ affine, or $\ell_1\ell_2+$const. This is the route's "iff" (Section 1); correct.

*Exactly where $0/1$ is used.* Only in Lemma 1.1: the edge group needs $a/\beta\in\mu_4$ when both are nonzero, i.e. differences of values $h-n$ and values $n$ in $\{0\}\cup u\mu_4$ for one unit $u$. Root constants, leaf residuals and cell constancy hold for every vector of $V$. For $\{0,\pm1\}$-valued $t$ a difference $1-(-1)=2$, for unit-supported $t$ a difference $1-i$, is not a unit, so the edge group can cost two states and **the argument** gives nothing. The route says the **bound** fails for these; that is not shown and is false in places: for two-strand chains S0921 gives $\chi(t)\le2L+3=\beta_0+E+\Lambda$ for every unit-supported $t$. For generic integral vectors the conclusion itself fails (S0381 on the two-strand spans of S0663: rank-attaining). S1060's Description was changed accordingly (Section 7).

*S0922 is a corollary.* S0922's leaves (affine or codimension-$2$ flips, $N_b$ a flat) have $c_b\le1$, so S1060 gives $\chi\le M-\beta_0-I$ with $I$ = all blocks at levels $1..L-1$, which is at least as strong as S0922's $M-\beta_0-\beta'_+$ ($\beta'_+$ counts only levels $1..L-2$ meeting $Z$). Example: the fan chains of S0924 at $L=2$ have $\beta'_+=0$, $I=2$. SETTLES.md and the S1060 Description said the opposite; fixed. Compared with the two-strand $0/1$ count $2L+2$ of S0921, S1060 is weaker by one (no level-$0$ saving).

*Exact check (Section 6).* The decomposition, built by my own code from my own block tree, sums exactly to $t$ with every term a stabilizer state, and its length is $\le\beta_0+E+\sum c_b$, for every $0/1$ vector of: the explicit fan $M=6$ (both sign patterns), the explicit two-strand chain of S0662 at $L=2$ ($M=10$, $215$ vectors), an explicit quarter chain ($M=6$), route 23's random quarter chains ($M=6$, four spans; $M=10$, $a_{\max}=6$, three spans) and fan chains ($M=6$, $M=10$). Max lengths: two-strand $M=10$: $7$; quarter $M=10$: $7=M-\beta_0-I$; quarter $M=6$: $5$; fans: $7$ ($M=6$), $13$ ($M=10$, leaves cost $2$).

**Verdict S1060: Correct after fixes** (Description only; Statement correct).

## 2. S1061 (Lemma 2.1): re-derivation

*Budget.* Give each non-root block its incoming $B_{F_b}$ and $u'_b$, each root $u^0,u'^0$: $M=2\cdot\#\text{blocks}$. Confirmed.

*Scheme with free constants.* For a non-leaf block $p$: $t\mathbf 1_p=\beta_p\mathbf 1_{T_p}+\sum_j(h_{p,j}-\beta_p)\mathbf 1_{F'_j}+(n_p-\beta_p)\mathbf 1_{N_p}$, any $\beta_p\in\{0,1\}$. The edge groups $(g_b-\beta_{p(b)})\mathbf 1_{F_b}+\beta_b\mathbf 1_{T_b}$ keep values in $\{0,\pm1\}$ and $\{0,1\}$: one state, none if both vanish. Spine block cost: incoming edge (root: $\beta\mathbf 1_{T}$) $\le1$ plus $[\beta_p\ne n_p]\chi(\mathbf 1_{N_p})$; saving $\ge1-[\beta_p\ne n_p]\chi(\mathbf 1_{N_p})$. Leaf with $z_b=n_b$: $\beta_b=z_b$, cost $\le1$, saving $\ge1$. Leaf with $z_b\ne n_b$ ($t\mathbf 1_b=\mathbf 1_{Y_b}$, $Y_b$ a level set of $u'_b$): $\beta_b=0$ and residual $\mathbf 1_{Y_b}$, cost $[g_b\ne\beta_{p(b)}]+\chi(\mathbf 1_{Y_b})$; or $\beta_b=1$ and residual $-\mathbf 1_{Y_b^c}$, cost $1+\chi(\mathbf 1_{Y^c_b})$. So cost $\le2$ if $Y_b$ or $Y_b^c$ is a flat, and $\le2+[g_b\ne\beta_{p(b)}]$ if neither is ($\chi(\mathbf 1_Y)\le2$ by $\frac12(\mathbf 1_T\pm\epsilon u')$). Summing gives exactly the Statement's inequality. Correct.

*Conventions (fixed).* The Statement used $n_b$ for blocks with $N_b=\emptyset$ and $z_b$ for leaves with $Z_b=\emptyset$ without saying what they are. Inserted: if $N_b=\emptyset$ put $n_b=\beta_b$ (no correction) at levels $<L$ and $n_b=z_b$ at level $L$; if $Z_b=\emptyset$ put $z_b=n_b$. With these the inequality holds as stated (I checked it in code with these conventions).

*Exact check.* For every $0/1$ vector of every chain of Section 1 and **every** choice of spine constants $\beta$ (all $2^{\#\text{spine}}$), the scheme was built explicitly, summed exactly to $t$ with all terms stabilizer states, and its length was $\le M-\mathrm{RHS}(\beta)$, with $\chi(\mathbf 1_{N_p})$ replaced by its upper bound $0/1/2$ (empty / flat / otherwise), which the scheme realises. No failure.

*Sibling congruence (S0923).* $x_{F_b}=\epsilon_b(z_b+\nu_b)/2$ on leaves and $x_{F'_j}-x_{F'_1}=\epsilon_p(g_j-g_1)\in\mathbb Z$, so all leaves of one parent are of the same type (for **every** $0/1$ vector, not only full-depth ones), and for half-block leaves $x_{F_j}=\epsilon_j/2$, $g_j-g_1=\epsilon_p(\epsilon_j-\epsilon_1)/2$. Full depth in the piece basis needs a half-block leaf (S0923 History), and $e^{\min}(V,t)=2(L+1)$ forces presented depth $2(L+1)$ (it is $\ge e^{\min}$ and $\le2(L+1)$). So under a full-depth vector all leaves of at least one parent are half-block, with parent-cell values fixed by the leaf signs. The card's "all leaves of one parent" is meant this way; Description reworded.

*Remark (not a fix).* Mixed leaf signs are not needed for non-exclusion: in the M=6 fan with equal signs ($++$) $8$ of the $16$ depth-4 vectors also have $\max_\beta\mathrm{RHS}\le0$, because $\beta_{\rm root}\ne n_{\rm root}$ costs $\chi(\mathbf 1_{N_0})=2$ there.

**Verdict S1061: Correct after fixes** (Statement conventions, Description wording).

## 3. S1062 (computation): rebuild of the M = 6 instance and re-runs

*Explicit M = 6 fan (my data, the card's shape).* $\mathbb F_2^5\times\{0,1\}$ (6 qubits), $q_0=x_0x_1+x_2$, $F_1=\{x_0=x_2=0\}$, $F_2=\{x_0=1,x_2=x_1\}$, leaves $T_a=F_a$ at level $1$ ($c=0$), $u'_a=e_a(-1)^{x_1x_3+x_4}\mathbf 1_{T_a\times1}$ (on each $3$-flat, coordinates $x_1,x_3,x_4$, both level sets are non-flat $4$-sets). `scripts/r29_30_run.py fan6 +- emin`: $8$ atoms, $15$ $0/1$ vectors (exact enumeration of all $2^7$ atom patterns), $|\Sigma(V)|=6$ (only the pieces), exps $[0,0,0,0,0,4]$, $a_{\max}=4$; depths $0{:}3$, $2{:}4$, $4{:}8$. Since $\Sigma(V)$ is the piece basis, $L_S=L_B$ and $e^{\min}(V,t)$ is the presented depth; e.g. the card's vector $t=\mathbf 1_{G_0\times0}-\mathbf 1_{F_2\times0}+\mathbf 1_{Y_1\times1}+\mathbf 1_{Y_2\times1}$ has coordinates $(x_u,y_0,x_1,x_2,y_1,y_2)=(\frac34,-\frac14,\frac12,-\frac12,\pm\frac12,\pm\frac12)$, depth $4$, and needs $e_1\ne e_2$ (from $g_1-g_2=(e_1-e_2)/2=1$), as the card's mixed signs say. With signs $++$: $27$ vectors, $16$ of depth $4$.

*No local count excludes it.* (a) S1061: for the $8$ depth-4 vectors $\max_\beta\mathrm{RHS}=0$, best scheme $6=M$ terms; S1060 gives $7$. (b) Blockwise (S0924): for the card's $t$ the three blocks cost exactly $\chi(t\mathbf 1_{\rm root})=2$ ($\mathbf 1_{G_0\setminus F_2}=u^0-\mathbf 1_{F_2}$; $24$ points, not one state) and $\chi(\mathbf 1_{Y_a})=2$ ($4$ points, not a flat): $6=M$. For the four depth-4 vectors with value $0$ on $N_0$ the root costs $1$ and the blockwise bound is $5$, so route 16's bound excludes exactly half: this is why route 23's run reports $4$ not excluded per span and mine reports $8$ for S1061 alone. (c) The family bound of S0922 is vacuous at $L=1$. Confirmed.

*Route 23's own instances, rebuilt into my block tree* (`scripts/r29_30_adapt.py`, which reads the piece list of route 23's builders, recovers blocks, parents and $u'$ and asserts (i), (iii)), my exact enumeration and depths:

| builder, args | spans | $M$ | #0/1 per span (mine = route's) | $|\Sigma|$ | $a_{\max}$ | full-depth vectors with $\max_\beta\mathrm{RHS}\le0$ |
|---|---|---|---|---|---|---|
| fan `5 1 2 1 3 7 h` | 3 | 6 | 15, 15, 27 | 6, 6, 6 | 4, 4, 4 | 8, 8, 8 (route, with UB16 too: 4, 4, 8) |
| fan `6 1 2 2 6 3 h` | 4 accepted | 10 | 47, 47, 47, 99 | 14, 10, 10, 16 | 4, 4, 4, **2** | 32, 32, 32 at depth 4; span 4: 32 at depth 2 (route: 16, 32, 16, 32) |
| quarter `5 1 2 4 1` | 4 | 6 | 27, 27, 15, 15 | 6 | 4 | 0 (S1060 max 5) |
| quarter `7 2 2 3 1` | 3 | 10 | 187, 187, 215 | 10 | 6 | 0 (S1060 max 7) |

Every count, $|\Sigma|$ and $a_{\max}$ agrees with route 23's output (`r29_23_dp.py`, `r29_23_quarter.py`, re-run by me), and route 23's quarter runs reproduce "UB $=M$" for one full-depth vector per $L=1$ span and two in the third $L=2$ span. So (a) and the $M=6,10$ parts of (b) are confirmed independently. One correction: at $(L,s)=(1,2)$ one of the four spans has $a_{\max}=2$ (its non-excluded vectors have depth $2$), so "$a_{\max}=4$" in route 23's Computed 4.2 holds for three of four spans; the card's Statement is existential and stays true once the instances are named.

*M = 22.* Not re-run: my exact enumeration is $2^K$ with $K=29$. I read `logs/r29_23_dp_L2s4.log`: 15 spans (trial 3 rejected), all $M=22$, $a_{\max}=6$; trials 0, 1, 2, 4, 6, 9, 10, 11, 13, 14, 15 (eleven) have $256,256,512,512,768,1024,256,256,512,768,768$ depth-6 vectors with $\min(\mathrm{UB16},\mathrm{DP})\in\{22,23\}$; trials 5, 7, 8, 12 have maximum $21,20,21,21<22$. Matches the card. These vectors come from route 16's floating meet-in-the-middle enumeration (S0924 caveat: every hit exact, completeness not certified), so the counts are counts of vectors found; the existence claims are unaffected.

*Statement fixes (applied).* (a) "for $L=1$ ($M=6$) and $L=2$ ($M=10$), $a_{\max}=2L+2$" read as a statement about all quarter chains, which is false (degenerate translates give $a_{\max}=0$: route 23's own `quarter.py 4 1 2 3 1 zero`, and my explicit quarter chain with $c=0$ at $L=2$, `r29_30_run.py quarter10 +-+- emin`, $a_{\max}=0$); now the instances are named. (b) the "not excluded" clause now covers $(1,1)$ and $(1,2)$ explicitly; counts at $(2,4)$ are "vectors found". Old and new text in Section 7.

**Verdict S1062: Correct after fixes.**

## 4. S1063 (question)

*Well-posed.* $e^{\min}(V,t)$ (S0100) and $\chi(t)=M=\dim V$ are defined; $e^{\min}(V,t)\le a_{\max}(V)\le2(L+1)$ (S0923 History), so "full depth" is the maximum possible. Precision fixes: (1) "with $L$ levels" vs $M=4L-2+4s$: the formula counts blocks at levels $0..L$ ($1+2(L-1)+2s$ blocks, two dimensions each), so the chain has levels $0,\dots,L$; (2) "affine or codimension-$2$ steps": the formula needs exactly one child flat per internal block, which holds for affine halvings and quarter steps ($Z\cap T$ a hyperplane or codimension-$2$ subflat) but not for codimension-$2$ flips ($Z\cap T=T\setminus P$ needs $\ge2$ child flats); (3) pieces linearly independent, so that $M=\dim V$. Statement rewritten (Section 7); for $L=1$ the root has $2s$ children ($s$ per strand), as in the computed instances.

*Consequence.* A family with $L\to\infty$, $s=O(L)$, $\chi(t)=M$, $e^{\min}(V,t)=2(L+1)$ has depth linear in $M=O(L)$, so $e^{\min}(V,t)\le C\log_2M$ fails for every $C$: S0925 (a statement about every rank-attaining span) is refuted. S0627 is about $A_{01}(M)$, built from $e^{\min}(t)=\min_V e^{\min}(V,t)$ (S0585), so it survives if $t$ has a shallower rank-attaining span: correct as stated. "About $M/6$" is the value at $s=2L$ ($M=12L-2$); the card now says "linear in $M$ (about $M/6$ at $s=2L$)". The Description's "these are the only same-mode chains in which local rank counts fail" overstated S1061, which only says over-spending needs doubly non-flat half-block leaves; reworded to "a same-mode chain can escape the counts of S1060, S1061 only through doubly non-flat leaves; the fans are the simplest such family". "The counts fail once $s\ge2L$" is the route's Sketch (majority choice of $\beta$, ignoring $\beta_p\ne n_p$ options); marked as such.

**Verdict S1063: Correct after fixes** (stays `stated`, referee pointer).

## 5. S1064 (real targets)

*(1) Conjugate spans.* Complex conjugation is a field automorphism of $\mathbb Q(i)$ preserving $R=\mathbb Z[i]_{(\varpi)}$ and $v$ ($\bar\varpi=1-i=-i\varpi$). It maps stabilizer states to stabilizer states (conjugate the Clifford phase), hence $\Sigma(V)\to\Sigma(\bar V)$, $L_V\to L_{\bar V}$, $L_S(V)\to L_S(\bar V)$, a stabilizer basis $B$ of $V$ with $t=\sum c_ss$ to the basis $\bar B$ with $t=\bar t=\sum\bar c_s\bar s$ and $v(\bar c_s)=v(c_s)$. So $e^{\min}(\bar V,t)=e^{\min}(V,t)$, and $\dim\bar V=\dim V=\chi(t)$, $t\in\bar V$. Correct.

*(2) Real decompositions: the factor $2$.* A $\mu_4$-valued stabilizer state is $s=c\,i^{\ell}(-1)^q\mathbf 1_A$ with $c\in\mu_4$, $\ell$ an affine $\{0,1\}$-valued form and $q$ quadratic: in coordinates of $A$ the phase is $i^{a+\sum l_jy_j+2Q(y)}$ with $l_j\in\mathbb Z_4$; write $l_j=\epsilon_j+2\delta_j$ and use $i^{\sum\epsilon_jy_j}=i^{\ell}(-1)^{\binom{w}{2}}$ with $\ell=\bigoplus\epsilon_jy_j$, $w=\sum\epsilon_jy_j$ and $\binom w2\equiv\sum_{j<k}\epsilon_j\epsilon_ky_jy_k$ (mod 2), a quadratic. Then $\mathrm{Re}(bs)=(-1)^q\big(\mathrm{Re}(bc)\mathbf 1_{A\cap\{\ell=0\}}-\mathrm{Im}(bc)\mathbf 1_{A\cap\{\ell=1\}}\big)$, each set a flat (or empty), each term a real stabilizer state; $t=\mathrm{Re}\,t$ gives $\le2M$ terms. Correct.

*The $+2$.* Correct as an upper bound, but not sharp. $R=\mathbb Z_{(2)}+i\mathbb Z_{(2)}$ (every element is $(x+iy)/d$, $d$ odd), $\varpi^{2j}R=2^jR$ and $\varpi^{2j+1}R\subseteq2^jR$; so $z\in\varpi^kR$ gives $\mathrm{Re}\,z,\mathrm{Im}\,z\in2^{\lfloor k/2\rfloor}\mathbb Z_{(2)}$, i.e. $v(\mathrm{Re}\,z)\ge2\lfloor v(z)/2\rfloor\ge v(z)-1$ (valuations of rationals are even). Hence the real decomposition has depth $\le2\lceil e/2\rceil\le e+1$, and **no loss at all when $e$ is even**. The $+1$ is attained by the termwise procedure: on one qubit $t=(1,1)=b\,s+\bar b\,\bar s$ with $s=(1,i)$, $b=(1-i)/2$ ($e=1$), and $\mathrm{Re}(bs)=\frac12\mathbf 1$ has valuation $-2$. The Statement ($\ge-e-2$) is true; I added the sharper form to the Description rather than change a correct Statement. Neither form helps S0925, as the card says (the $2M$ terms are not rank-attaining).

*Hygiene.* The Description and `related` cite S0763, S0764, which are **not yet in the ledger** (S0760 to S0767 are pending). The coordinator must move them in first or the build will flag unknown ids; I left the links (they are not in `uses`).

**Verdict S1064: Correct after fixes** (Description only).

## 6. SETTLES.md and frontmatter hygiene

*SETTLES.md.* S0925 line: correct (stays `stated`), but "escape every local count" now reads "escape the local counts of S0924 and S1061". **S0922 line: wrong direction**; S1060 implies S0922 with the constant $I\ge\beta'_+$, so S0922's bound is not sharper; rewritten. S0921, S0670 lines and the route 16 Question 4.2 note: correct. "Nothing is refuted; S1000, S0627, S0628 untouched": correct.

*Frontmatter.* Ids S1060 to S1064 in route 23's block, no collision with `ledger/cards/` (listed). Kinds/statuses admissible; titles ASCII without `$`; no empty `lean:` lines. `uses` only definitions or proved/refereed cards: S0001, S0100, S0562, S0920 (definitions), S0921, S0923, S0924 (refereed), plus S1060, S1061 from the same batch (move `cards-23/` in together). Added: S0923 to S1060's `uses` (cell constancy and the cell formulas are used), S0101 to S1062's `uses` (lattice form of $e^{\min}$), the four route-23 scripts to S1062's `proofs`. `related` ids all exist except S0763, S0764 (S1064, flagged above) and the batch ids.

## 7. Card edits (old and new text; all cards unbuilt)

- **S1061 Statement**, old: "... $D_b=1$ if neither level set of $u'_b$ on $T_b$ is a flat, $D_b=0$ otherwise. Then for every choice ..."; new: "... $D_b=0$ otherwise (if $N_b=\emptyset$ put $n_b=\beta_b$ at levels $<L$ and $n_b=z_b$ at level $L$; if $Z_L\cap T_b=\emptyset$ put $z_b=n_b$). Then for every choice ...".
- **S1062 Statement**, old: "(a) Two-strand chains with quarter steps (child flat of codimension $2$, non-flat complement) at every level $\ge1$: for $L=1$ ($M=6$) and $L=2$ ($M=10$), $a_{\max}=2L+2$, some $0/1$ vectors of full depth have the blockwise bound of [[S0924]] equal to $M$, and every $0/1$ vector has an explicit decomposition with $\le\beta_0+E+\Lambda=2L+3$ stabilizer states (the one of [[S1060]], verified exactly). (b) Two-strand chains with $L$ spine levels and a fan of $s$ leaves per strand on which $u'_b=e_b(-1)^{\ell_1\ell_2+\ell_3}$ (neither level set flat): at $(L,s)=(1,1)$ ($M=6$, $6$ qubits) and $(1,2)$ ($M=10$) there are $0/1$ vectors with $e^{\min}(V,t)=4=a_{\max}$, and at $(L,s)=(2,4)$ ($M=22$, $10$ qubits, $a_{\max}=6$) in $11$ of $15$ random spans there are $256$ to $1024$ vectors with $e^{\min}(V,t)=6$, for which neither the blockwise-plus-family bound of [[S0924]] nor the optimal edge scheme of [[S1061]] is below $M$." New: as now in the card (instances named by script and arguments; (a) "all have $a_{\max}=2L+2$; in each $L=1$ span and in one $L=2$ span ..."; (b) the not-excluded clause for $(1,1)$, $(1,2)$, "$a_{\max}=4$ in three of" the four $(1,2)$ spans, "the enumeration of [[S0924]] finds" at $(2,4)$, "in the other $4$ every vector found has a bound $\le21$").
- **S1063 Statement**, old: "Let $V$ be the span of a same-mode two-strand sign chain ([[S0920]], [[S0562]]) with $L$ levels whose blocks at levels $1,\dots,L-1$ have affine or codimension-$2$ steps and whose last internal level fans out into $s$ child flats per strand, each translated to a leaf block $T_b$ on which neither level set of $u'_b$ is a flat ($M=4L-2+4s$). Is there ...". New: "Let $V$ be the span of a same-mode two-strand sign chain ([[S0920]], [[S0562]]) with levels $0,\dots,L$ ($L\ge1$) and linearly independent pieces, whose blocks at levels $1,\dots,L-2$ have affine or quarter steps ($Z\cap T$ a hyperplane or a codimension-$2$ subflat of $T$, one child flat), whose level-$(L-1)$ blocks (the root if $L=1$) have $s$ child flats per strand, and whose $2s$ leaf blocks $T_b$ at level $L$ each have neither level set of $u'_b$ a flat; so $M=\dim V=4L-2+4s$. Is there ..." (the two questions unchanged).
- **Descriptions**: S1060 (use of $0/1$; S0922 corollary; "argument fails" for $\{0,\pm1\}$ and unit-supported; integral via S0381 with S0663), S1061 (sibling congruence), S1062 (enumeration caveat, independent reproduction, (a) about these instances), S1063 ("only same-mode chains", "about $M/6$", Sketch label), S1064 (sharper depth loss).
- **Frontmatter**: `status: refereed` and `referees: [attacks/round29-depth/30-referee-23.md]` on S1060, S1061, S1062, S1064; referee pointer only on S1063 (stays `stated`). S1060 `uses` + S0923, `related` + S0380, S0381 (S0923 moved to `uses`); S1061 `uses` + S0921; S1062 `uses` + S0101, `proofs` + the four route-23 scripts. History lines on every card.
- **SETTLES.md**: S0925 line ("escape the local counts of S0924 and S1061"); S0922 line rewritten (old: "... with a constant weaker by one; S0922's bound is sharper where it applies."; new: "[[S1060]] implies S0922 with the better bound chi(t) <= M - beta0 - I ... and extends it ...").

## 8. Commands and outputs (repo root, each under 30 s)

- `uv run --with numpy python scripts/r29_30_run.py fan6 +- emin`: `qubits 6 M=6 L=1 atoms 8 blocks 3, 0/1 vectors 15`; `|Sigma|=6 exps=[0, 0, 0, 0, 0, 4] a_max=4`; per depth [#vectors, max S1060 terms, max min-beta S1061 terms, max RHS, #RHS<=0]: `0 [3, 2, 2, 3, 0]`, `2 [4, 3, 3, 3, 0]`, `4 [8, 7, 6, 0, 8]`; deep coordinates `['3/4', '-1/4', '1/2', '1/2', '-1/2', '-1/2']` (piece order $u^0,u'^0$, then per leaf $u'_a,B_a$); `all decompositions verified exactly`.
- `... r29_30_run.py fan6 ++ emin`: $27$ vectors, same $\Sigma$, depth 4: `[16, 7, 6, 1, 8]`.
- `... r29_30_run.py quarter6 +- emin`: $7$ qubits, $M=6$, $a_{\max}=4$, depth 4: `[8, 5, 5, 1, 0]`.
- `... r29_30_run.py two10 ++++ emin`: $7$ qubits, $M=10$, $215$ vectors (= route 20's count for this chain), `|Sigma|=12`, `a_max=6`, depths `0 [25, 5, 5, 5, 0]`, `2 [26, 5, 5, 5, 0]`, `4 [52, 5, 5, 5, 0]`, `6 [112, 7, 6, 3, 0]`. Also `two10 +--+`: $65$ vectors, max S1060 terms $7$.
- `... r29_30_run.py quarter10 +-+- emin`: $8$ qubits, $187$ vectors, `a_max=0` (degenerate, $c=0$), max S1060 terms $7$.
- `... r29_30_adapt.py fan 5 1 2 1 3 7 h emin`, `... fan 6 1 2 2 6 3 h emin`, `... quarter 5 1 2 4 1 emin`, `... quarter 7 2 2 3 1 emin`: the table of Section 3; every decomposition verified exactly.
- Route 23's scripts re-run for comparison: `uv run --with numpy python scripts/r29_23_dp.py 5 1 2 1 3 7 h` (notExcluded $4,4,8$), `... r29_23_dp.py 6 1 2 2 6 3 h` ($16,32,16,32$; trial 5 `a_max=2`), `... r29_23_quarter.py 7 2 2 3 1 rand`, `... r29_23_quarter.py 5 1 2 4 1 rand` (counts as in Section 3).
- Scripts (mine): `scripts/r29_30_lib.py` (Chain builder from explicit data with assertions for (i), (iii); flat test; $v_\varpi(z)=v_2(N(z))$), `scripts/r29_30_lat.py` (exact $0/1$ enumeration over all atom patterns, DVR echelon, $e^{\min}$ by S0101), `scripts/r29_30_dec.py` (S1060 and S1061 schemes, exact verification), `scripts/r29_30_run.py`, `scripts/r29_30_adapt.py`. From the library only `r26_04_amax` (GQ, atoms, `is_stabilizer`, $\Sigma$ by `sigma_and_amax` at $M\le7$) and `r29_02_rays.sigma_amax_rays` ($\Sigma$ at $M=10$) are reused; no route 16 or route 23 function enters my checks except the builders read by the adapter. No watchdog job was needed.

## Hand-back

Status: done. All fixes applied in `cards-23/` (the cards are unbuilt). Verdicts:
- S1060: Correct after fixes, refereed.
- S1061: Correct after fixes, refereed.
- S1062: Correct after fixes, refereed.
- S1063: Correct after fixes, stays `stated`.
- S1064: Correct after fixes, refereed.
- SETTLES.md: one line fixed.

1. **S1060 (edge count).** Re-derived: the bijection between child flats and blocks, cell constancy (S0923, any quadratics), Lemma 1.1 on the flat $\mathrm{supp}\,B_F$, the three leaf cases. The $0/1$ property is used in exactly one place, the gluing of each edge group: differences of values $h-n$ and values $n$ lie in $\{0\}\cup u\mu_4$. Everything else holds for every vector of $V$.
   - The route said the **bound** fails for $\{0,\pm1\}$-valued and unit-supported vectors. Only the **argument** fails there. In two-strand chains S0921 already gives the same $2L+3$ for every unit-supported vector.
   - For integral vectors the conclusion itself is false (S0381 with S0663).
   - S0922 is a corollary of S1060 with a better constant. The SETTLES line had this backwards; fixed.
2. **S1061.** Re-derived. Only fix: conventions for empty cells in the Statement. Sibling congruence holds for every $0/1$ vector, not only full-depth ones.
3. **Exact checks (my own code).**
   - Both decompositions are built on my own block tree and checked exactly (stabilizer terms, exact sum, length bounds).
   - Coverage: every $0/1$ vector of explicit and random fan, quarter and two-strand chains with $M=6,10$; for S1061, every choice of spine constants. Zero failures.
   - Counts, $|\Sigma|$ and $a_{\max}$ agree with route 23 on all its $M=6,10$ instances.
4. **The M = 6 obstruction (S1062, S1063).** Rebuilt from explicit data: $q_0=x_0x_1+x_2$, leaves $(-1)^{x_1x_3+x_4}$ on $3$-flats.
   - $\Sigma(V)$ is just the six pieces, $a_{\max}=4$, and $8$ vectors have $e^{\min}=4$.
   - The card's $t$ has coordinates $(\frac34,-\frac14,\pm\frac12,\dots)$ and needs mixed leaf signs.
   - The blockwise bound is exactly $6$ and the best S1061 scheme gives $6=M$, so neither excludes it.
   - Remark: with equal leaf signs, half of the depth-4 vectors also escape S1061 (the root correction costs $2$).
5. **S1062 Statement narrowed to the named instances.**
   - Degenerate quarter chains have $a_{\max}=0$.
   - One of the four $(L,s)=(1,2)$ spans has $a_{\max}=2$.
   - The $M=22$ counts are counts of vectors found by a floating enumeration. Log read; it matches the card.
6. **S1063.** Made precise: levels $0..L$, internal steps affine or quarter (codimension-$2$ flips break $M=4L-2+4s$), pieces independent. The consequence is correct: a positive answer for growing $L$ refutes S0925 with linear depth, while S0627 survives.
7. **S1064.** Correct. The $+2$ in depth is not sharp: $v(\mathrm{Re}\,z)\ge2\lfloor v(z)/2\rfloor$, so the real decomposition has depth $\le2\lceil e/2\rceil$, with no loss for even $e$. Added to the Description.
8. **Coordinator.**
   - Move `cards-23/` in as one batch (S1061 and S1062 use S1060, S1061).
   - S1064 cites S0763 and S0764, which are not yet in the ledger.
   - No id from S1200 to S1219 used. No existing card changes status.
