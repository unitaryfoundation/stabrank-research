# Route 42: referee of route 29 (chi(D^7_2), no depth-2 five-term decomposition)

Status: complete. S1182 Correct; S1180 Correct after fixes (frontmatter); S1181 Correct after
fixes (frontmatter). All three set to `refereed`; no Statement changed.

Cards refereed: S1180, S1181, S1182 (attacks/round29-depth/cards-29/).
Id block S1440 to S1459: unused.

## Verdict table

| card | claim | verdict |
|---|---|---|
| S1182 | depth-2 level condition, every top-class shape | Correct (S0347 moved to related) |
| S1180 | no depth-2 decomposition with <= 5 terms at (7,2) | Correct after fixes: S0347 to related, S0144 related; S0767 flag |
| S1181 | chi = 5 forces deep span; e_min = 2 iff chi = 6 | Correct after fixes: S0328, S0371 added to uses; S0767 flag |

## (a) S1182: re-derivation from S0346 relations (1), (2)

**Level relations re-checked** (note 08f, Lemma 1 and Theorem 2, read locally; private). Digit
identity $i^{\ell+2B}=1+i\pi\ell+i\pi^2B-\pi^3\ell B$: for $(1,0)$, $1+i(1+i)=i$; for $(0,1)$,
$1+i\cdot2i=-1$; for $(1,1)$, $1+(i-1)-2-(2i-2)=-i$. Normal form: $1,i,-1,-i$ are pairwise
incongruent mod $\pi^3$ (all differences have valuation 1 or 2), so every unit is
$\zeta(1+\pi^3z)$. Expansion $Y=X_0+\pi X_1+\pi^2X_2+\pi^3X_3$ with
$X_0=\sum_{I_0}\mathbf 1_{A_i}$, $X_1=i\sum_{I_0}\mathbf 1_{H_i}+\sum_{I_1}\mathbf 1_{A_i}$,
$X_2=i\sum_{I_0}\mathbf 1_{Q_i}+i\sum_{I_1}\mathbf 1_{H_i}+\sum_{I_2}\mathbf 1_{A_i}$ (all other
contributions lie in $\pi^3R^N$): checked. For $D\ge1$, $X_0=2h_0=-i\pi^2h_0$; for $D\ge2$,
$X_1=iG+F=(i-1)G+(G+F)=i\pi G-i\pi^2m$; dividing by $\pi^2$ and reducing gives
$\bar G+\mathrm{red}(X_2)+\bar h_0=[D=2]\bar\delta$, and $\sum_{\{i,k\}}\mathbf 1_{A_i\cap A_k}(x)
=\binom{2h}2\equiv h$. So relations (0), (1), (2) of [[S0346]] hold as stated. The proof
works for any integral target $\delta$ with $\bar\delta=\mathrm{red}(\delta)$ (used by the
[[S0344]] control, whose target has the entry 2).

**S1182.** At $D=2$, (1) reads $\sum_{I_0}\mathbf 1_{H_i}+\sum_{I_1}\mathbf 1_{A_i}=0$. Adding it
to (2): the $H_i$, $i\in I_0$, cancel and
$$\bar\delta=\textstyle\sum_{I_0}\mathbf 1_{Q_i}+\sum_{\{i,k\}\subseteq I_0}\mathbf 1_{A_i\cap A_k}
+\sum_{I_1}\mathbf 1_{A_i\setminus H_i}+\sum_{I_2}\mathbf 1_{A_i},$$
using $H_i\subseteq A_i$. $H_i$ is $\emptyset$, $A_i$ or a hyperplane of $A_i$, so
$A_i\setminus H_i$ is a flat or empty; there are $|I_1|+|I_2|\le r-|I_0|$ such sets.
$\mathbf 1_{Q_i}=B_i$ has degree $\le2$ on $A_i$, i.e. lies in $\mathrm{Quad}(A_i)$. Hence the
displayed condition of S1182. Correct.

**Definition of Quad(A).** The card's definition (functions supported on $A$ of degree $\le2$ in
affine coordinates of $A$) is the right space: it is $\{\mathbf 1_A\cdot f:\deg f\le2\}$ for $f$
on the ambient space (restrictions of ambient affine forms are affine forms of $A$ and
conversely), of dimension $1+d+\binom d2$. My script builds it this second way
(`quad`: $\mathbf 1_A$ times the 22 ambient monomials), route 29's `quad_basis` the first way;
both give the same space (equal pair results below). It contains every $\mathbf 1_{Q}$ for a
quadric $Q$ of $A$ and every subflat of codimension $\le2$ (product of two affine forms).

**Pair case = S0347.** With $I_0=\{1,2\}$, $A_1=A_2=A$ (relation (0)), carry $\mathbf 1_A$:
the condition says $\bar\delta+\mathbf 1_A+g$ is a sum of $\le r-2$ flats for some
$g\in\mathrm{Quad}(A)$. S0347's inequality is the same statement with $g=\mathbf 1_{Q_1}+
\mathbf 1_{Q_2}$, and $\mathbf 1_A+\mathbf 1_{Q_1\triangle Q_2}=\mathbf 1_{A\setminus
(Q_1\triangle Q_2)}$. Every $g\in\mathrm{Quad}(A)$ is some $Q_1\triangle Q_2$ ($B_1+B_2$ is
any quadratic function), so S1182 for a pair is exactly S0347 with the quadrics quantified
existentially. Matches the card.

**Carries.** Generic formula: carry $=e_2(\mathbf 1_{A_i}:i\in I_0)=\binom{m(x)}2$ mod 2. $(A,A)$:
$\mathbf 1_A$. Type (I) $B_1=B_2\sqcup B_3$: $\mathbf 1_{B_2}+\mathbf 1_{B_3}$, in
$\mathrm{Quad}(B_2)+\mathrm{Quad}(B_3)$. Type (II): $C_0+C_1+C_2$, each $C_j$ a hyperplane of a
member. $(A,A,B,B)$: $\mathbf 1_A+\mathbf 1_B+4\,\mathbf 1_{A\cap B}$; $(A,A,A,A)$: $6\cdot
\mathbf 1_A=0$. $(A,A)+$triple: $\mathbf 1_A+C_T+2\sum_k\mathbf 1_{A\cap B_k}$. Four or five
distinct flats: $m(x)\in\{0,2,4\}$ by (0) and $\binom m2$ odd iff $m=2$. All as stated.
Note: for a hyperplane coset $B_2\subset B_1$, $\mathrm{Quad}(B_2)\not\subseteq
\mathrm{Quad}(B_1)$ in general ($\ell\cdot q$ is cubic on $B_1$); both codes take the sum over
all members, so nothing depends on this.

**Verdict S1182: Correct.** It rests on the level relations of the private note (unrefereed
in the ledger, re-checked here), not on the small-dependency lemma.

## (b) S1180: reduction, shape list, enumeration, independent re-run

**Reduction to E.** $\chi(D^7_2)\ge5$ ([[S0328]]) makes every decomposition with $\le5$ terms
optimal with $r=5$, independent terms and unique coefficients in $\mathbb Q(i)$ (after making
the terms primitive). [[S0316]] (refereed, Lean `dicke_terms_parity`) puts every term on $E$.
$y=(x_1,\dots,x_6)$ is a linear isomorphism $E\to\mathbb F_2^6$; flats, quadratic phases and
the sets $A_i,H_i,Q_i$ are intrinsic, and all level relations vanish off $E$, so they may be
computed in $\mathbb F_2^{64}$ with $\bar\delta=g_6=\mathbf 1_{\{|y|\in\{1,2\}\}}$ (for
$x\in E$: $|x|=|y|+(|y|\bmod2)=2$ iff $|y|\in\{1,2\}$). Correct.

**Symmetry.** $S_7$ permutes coordinates of $\mathbb F_2^7$, preserves $E$, $\Lambda_2$, flats,
stabilizer states and coefficients (so depth and levels), and the test is equivariant
($W(\sigma I_0)=\sigma W(I_0)$, carries and flats move along). So one chosen member of the
top-class family (or of a case of it) may be fixed up to $S_7$, and in case (b) a member through
$p=e_1+e_2$ up to $\mathrm{Stab}(p)=S_2\times S_5$. Route 29's generators ((12),...,(56) and
(67) as $y_6\mapsto|y|\bmod2$) are correct. Mine, (12) and (1...7): **117** orbits of the
**26,387** flats (2,825 subspaces, by RREF), orbit sizes summing to 26,387; **111**
$\mathrm{Stab}(p)$-orbits on the 2,825 flats through $p$ (generators (12), (34), (3...7)).

**Shape list.** If $D\ge1$, (0) says $\sum_{I_0}\mathbf 1_{A_i}=0$ (pointwise, this is
[[S0144]]: the minimal-valuation pieces at a point with $v(t)\ge0>-D$ are even in number). A
zero-sum multiset of flats splits into minimal zero-sum subfamilies (remove one and the rest
still sums to $0$). Minimal ones: size 2 = $(A,A)$; size $\ge3$ have distinct members. So for
$|I_0|\le5$: $2=(A,A)$; $3=$ minimal triple; $4=(A,A)(B,B)$ or minimal 4; $5=(A,A)+$minimal
triple or minimal 5 ($|I_0|=1$ is impossible, and $3+1$, $4+1$, $2+2+1$ would need an empty
member). Four (five) distinct flats with zero sum are automatically minimal (a proper zero
subfamily would leave $\le1$ flat or two equal flats). The list in S1180 is complete.
Triples: the small-dependency lemma (types (I), (II)) is NOT needed: I enumerated all
zero-sum triples of distinct flats of $\mathbb F_2^6$ by brute force: **953,841**, all of
type (I) (154,413) or (II) (799,428), equal to the closed forms $\sum_A(2^d-1)$ and
$4\sum_A\binom d2_2$; likewise at $\mathbb F_2^4$, $\mathbb F_2^5$. Route 29's 11,187 triple
configurations equal $\sum_{\rm reps}(2^d-1)+4\sum_{\rm reps}\binom d2_2=919+10{,}268$ (rep
dimensions from `r29_29_pair6.log`: 4, 16, 34, 36, 20, 6, 1 reps of dims 0..6).

**Code review of route 29** (`r29_29_f2d2.py`, `r29_29_dep5.py`).
- `solve`, k = 3 pivot: off $A$ the residual must vanish and $W$, the carry live in $A$, so a
  flat contains the least point of $g_6\setminus A$; valid. Only $A=E$ has $g_6\subseteq A$
  (the affine span of $g_6$ is $\mathbb F_2^6$), and there the loop runs over all of $U$.
- Support prunes (aabb, dep4: the extra flat equals $g_6$ off $\bigcup A_i$; aa3, dep5:
  $g_6\subseteq\bigcup A_i$ when $k=0$): valid, since $W$ and the carry vanish off the union.
- $A=E$ handlers (`aabb_one`, `dep4_one`, `runaE`) test every flat at once; correct.
- Case (a)/(b) split of five distinct flats: complete (if $A_1+A_2=F$ is a flat then
  $F\notin\{A_3,A_4,A_5\}$, else $A_4=A_5$). `partners(F)` checked against brute force for
  ALL 117 reps (`partners` mode below: 117 reps, 0 mismatches). Case (b): skipping $A_3$ with
  $A_1+A_3$ or $A_2+A_3$ a flat only drops case-(a) families; $T_2$ = 290,112,399 nonzero pair
  sums (+0 = route 08's 290,112,400); bitmap prefilter is one-sided and self-tested.
- Counts in the logs equal the table: aa3b candidates 410,539+461,186+438,792+499,579 =
  1,810,096; aabbb candidates 1,625,096+1,612,373 = 3,237,469; dep4 4-sets total 2,091,301;
  dep5a2 covers sum to 498,198; dep5b covers 20,609+10,211+4,828+7,136+6,420+7,355 = 56,559.
  `grep SURV` over all `r29_29_*.log` on the box: no line; `pair6.log`: 117 reps, none survive.

**Independent re-run** (`scripts/r29_42_ref.py`, written from scratch: RREF subspaces,
$\mathrm{Quad}(A)=\mathbf 1_A\cdot$ ambient monomials, lowest-pivot echelon, symmetry by
(12) and (1...n), triples by brute force, k-flat search by plain exhaustion over the distinct
reduced flats $U$ (no pivot, no support prune), every witness re-checked unreduced by a rank
test). How "at most $k$ flats" is searched: reduce all 26,387 flats mod $W$, $U$ = distinct
reductions plus $0$ (the empty set, so "at most"); $k=1$: $\bar\tau\in U$; $k=2$:
$(\bar\tau+U)\cap U\ne\emptyset$; $k=3$: for every $u_1\in U$, $(\bar\tau+u_1+U)\cap U\ne
\emptyset$ (sorted-array membership); this is exhaustive over all ordered triples of
reduced classes, so over all $\le3$ flats.

| test (n = 7 unless stated) | configurations | survivors | log (box) |
|---|---|---|---|
| orbits | 2,825 subspaces, 26,387 flats, 117 orbits; 111 Stab($p$)-orbits | - | local |
| pair, $k=3$ | 117 reps of $A$ ($|U|$ from 13,892 at $A=E$ to 26,387) | **0** | `r29_42_pair7_P.log` (8 parts, 117 rep lines) |
| zero-sum triples, $k=2$ | 12,247 (rep, triple) incidences, all type I/II | **0** | `r29_42_triple7_P.log` (4 parts) |
| all zero-sum triples of flats | 953,841 = 154,413 (I) + 799,428 (II) = closed forms | - | `r29_42_tcount7.log` |
| `partners()` of route 29 vs brute force | 117 reps | 0 mismatches | `r29_42_partners.log` |
| $(A,A,B,B)$, $k=1$, no prune | 117 reps $\times$ 26,387 $B$ = 3,087,279 | **0** | `r29_42_aabb7_P.log` (8 parts, all DONE) |
| $(A,A)+$triple, $k=0$; $A$ rep, triple over ALL 953,841 | 963,271 pass the cover prune (953,841 at $A=E$) | **0** | `r29_42_aa3_P.log` (4 parts, all DONE) |
| control (5,2) pair $k=0$ | 23 reps | only $A=E$, empty witness | local |
| control (6,2) pair $k=1$ / $k=0$ | 56 reps | only $A=E$, witness point $y=31$ ($x=1^6$) / none | local |
| control (6,2) triples $k=0$ | 2,699 incidences | 0 | local |
| control [[S0344]] at $A=E\cap\{x_2=0\}$, target $\bar\delta+\delta_{e_6+e_7}$ | explicit supports of $s_1,s_2,s_3$ are flats and satisfy the condition; search finds a witness; true target on the same $A$: none | - | local |
| cross-check $(A,A,B,B)$ at (6,2), $k=1$: mine (no prune) vs route 29 `aabbb 5 0 1` | 56 $\times$ 2,451 | 2,550 = 2,550 | `r29_42_aabb6.log`, `r29_42_theirs_aabbb5.log` |

All of route 29's controls are reproduced: the sieve pair of $D^5_2$ (only $A=E$, $k=0$),
the unique decomposition of $D^6_2$ (only $A=E$, the extra flat is the point $1^6$), the
level-zero pair of the five-term free-weights identity [[S0344]] (found on its own
hyperplane, with S0344's three flats as an explicit witness), and the negatives.

Not re-implemented: the minimal 4-dependency mode and both 5-dependency cases (code
reviewed above, counts consistent, `partners` verified exhaustively, hand-stops checked
below). They are the most expensive modes; a second implementation of them would be the
remaining strengthening.

**Verdict S1180: Correct after fixes** (frontmatter: S0347 to `related`, S0144 to
`related`, Evidence paragraph; S0767 flag). Statement unchanged.

## (b') Hand-stopped jobs

Representatives are sorted by flat index and $E$ is the last flat (index 26,386), so it is
the last rep of exactly one part. Checked from the box logs (line counts by `grep -c`):

| job | part with $E$ | reps done (all parts) | how $E$ is covered |
|---|---|---|---|
| `aabbb 6 P 2` | 0 (stops after rep 26272, no DONE) | 58 + 58 = 116 | `aabb_one 6 -1`: DONE, 0 of 26,387 $B$ |
| `dep4 6 P 8` | 4 (stops after rep 24000) | 15,15,15,15,14,14,14,14 = 116 | `dep4_one 6 -1 P 2`: both DONE, 6,510 4-sets through $E$, 0 |
| `dep5 run P 6` (case b) | 2 (in rep 26386 at A2 2100) | 19,19,18,18,18,18 = 110 = 111 - 1 | redundant, see below |
| `runa2 P 8` (case a) | skips $E$ by design | 15,15,15,15,14,14,14,14 = 116 | `runaE P 4`: all DONE, 6,510 x 63, 0 |

Case (b), $A_1=E$: a case-(b) family containing $E$ has a second member $A'\ni p$; map it by
$\sigma\in\mathrm{Stab}(p)$ to its rep; then $A_1=\mathrm{rep}(A')$, $A_2=E$ (in the $A_2$
loop over all flats through $p$; the skip "$A_1+A_2$ a flat" fires only if $A'$ is a
hyperplane, and then the family is case (a)), and $A_3$, $\{A_4,A_5\}$ range over everything.
So the rep $E$ adds nothing: correct.

Superseded first versions (killed, replaced by complete runs, nothing relied on them):
`aabb6.log`, `aa36.log` (empty; replaced by `aabbb`+`aabbE`, `aa3b`), `dep5_P.log` (first
case-(b) start, replaced by `dep5b_P`), `dep5a_P.log` (slow case (a), 11 to 13 reps per part;
its cumulative 4-dependency counts agree with `dep5a2` on every common rep, e.g. part 0:
5859, 18693, ..., 194247 in both). The route file names three $E$-stops (the first three
rows); with the four superseded groups these are all incomplete `r29_29_*` logs on the box,
and each is covered by a complete run or by the redundancy argument.

## (c) S1181: logic

Assume $\chi=5$. A rank-attaining span $V$ has $\dim V=5$ ([[S0100]]), and every stabilizer
basis $B$ of $V$ is a 5-term decomposition of $t$, so $e(B,t)\ge2$ ([[S0346]], last sentence;
also [[S0767]]) and $e(B,t)\ne2$ ([[S1180]]): $e^{\min}(V,t)=\min_Be(B,t)\ge3$. By [[S0101]]
$e^{\min}(V,t)=\min\{e:\varpi^et\in L_S(V)\}$, and $\varpi^{a_{\max}}L_V\subseteq L_S(V)$ with
$t\in L_V$ gives $e^{\min}\le a_{\max}(V)$. For a lattice-maximal $B$ ($L_B=L_S(V)$) the
presented depth is $e=e^{\min}(V,t)\ge3$. With $Y=\{j:v(c_j)\le-e+2\}$,
$y:=\varpi^{e-3}\sum_Yc_js_j=\varpi^{e-3}t-\varpi^{e-3}\sum_{j\notin Y}c_js_j$; the first term
is integral ($e\ge3$), the second lies in $L_B\subseteq R^N$, so $y\in L_{\mathrm{span}Y}$. Its
coefficients in $Y$ have minimum valuation exactly $-3$ (the top class lies in $Y$), $Y$ is
lattice-maximal for $\mathrm{span}\,Y$ (S0101, hereditary), so $e^{\min}(\mathrm{span}Y,y)=3$ and
$a_{\max}(\mathrm{span}Y)\ge3$; [[S0183]] (refereed: $a_{\max}\le2$ in dimension $\le3$) forces
$|Y|\ge4$. Finally $5\le\chi\le6$ ([[S0328]], [[S0371]]); $\chi=6\Rightarrow e^{\min}(t)=2$ is
[[S0767]]; $\chi=5\Rightarrow e^{\min}(t)\ge3$ by the above. So the iff holds.

**Verdict S1181: Correct after fixes** (frontmatter only): `uses` lacks [[S0328]] and
[[S0371]] (the iff needs $5\le\chi\le6$); S0371 moved from `related` to `uses`. Statement
unchanged.

## Dependencies on unrefereed private lemmas

- Level relations (0)-(2) (note 08f Thm 2, behind [[S0346]], status proved, unrefereed):
  used by S1182, hence by S1180 and S1181. Re-checked line by line in (a) above. A separate
  card for the level relations (or a referee of S0346 restricted to them) would let the
  three cards inherit a refereed base; until then they must carry S0346 in `uses`.
- Small-dependency lemma (note 08f Lemma 3, cited in [[S0347]]): route 29's triple and
  pair+triple modes enumerate types (I)/(II) only. This dependence is REMOVED by the
  brute-force count above (every zero-sum triple of flats of $\mathbb F_2^6$ is of type (I)
  or (II), numbers equal to the closed forms) and by my triple run, which never uses the
  classification. S0347 is therefore only `related` for S1180 and S1182.
- [[S0328]] ($\chi\ge5$, large unrefereed computation): needed by S1180 for optimality, hence
  for the reduction to $E$ through [[S0316]]. Stays in `uses`.
- [[S0767]] (refereed, not yet in the ledger): S1180's Statement links it (depth $\ge3$);
  the same consequence follows from [[S0346]]'s last sentence (depth $\ge2$ for $\le5$ terms).
  S1181 needs S0767 for $\chi=6\Rightarrow e^{\min}=2$. Both cards must enter the ledger
  with or after S0767.

S1180 is therefore not a self-contained computation: it is an exact $\mathbb F_2$ computation
on top of S1182 (whose only nontrivial input is the level relations), S0316 and S0328.

## Dependencies on unrefereed private lemmas

## Commands and outputs

Local (repo root): `uv run --with numpy python scripts/r29_42_ref.py orbits 7` (also 6, 5:
374 subspaces, 2,451 flats, 56 orbits; 67, 307, 23); `... pair 5 0`, `pair 6 1`, `pair 6 0`,
`triple 6 0`, `triple 5 0` (19 incidences survive: the test is only necessary), `ctrl344 7`,
`tcount 6` (41,137 = 9,517 + 31,620), `tcount 5` (2,305 = 765 + 1,540).
Box (`rsync -a scripts/r29_42_ref.py stabrank-r28:~/stabrank-research/scripts/`, then
`nohup python3 -u scripts/r29_42_ref.py MODE 7 k P NP`): `pair 7 3 P 8`, `triple 7 2 P 4`,
`partners 7`, `tcount 7`, `aa3 7 0 P 4`, `aabb 7 1 P 8`, `aabb 6 1`; route 29's own
`r29_29_f2d2.py aabbb 5 0 1` for the cross-check.

Box logs to copy back (`~/stabrank-research/logs/`): `r29_42_pair7_{0..7}.log`,
`r29_42_triple7_{0..3}.log`, `r29_42_aabb7_{0..7}.log`, `r29_42_aa3_{0..3}.log`,
`r29_42_partners.log`, `r29_42_tcount7.log`, `r29_42_aabb6.log`,
`r29_42_theirs_aabbb5.log`; and route 29's `r29_29_*.log`. Route 29's `r29_29_*.npy`
(about 15 GB) were not used by this referee and can be deleted by the coordinator; I did not
delete them.

## Edits applied to cards

- S1182: `status: refereed`, `referees: [attacks/round29-depth/42-referee-29.md]`; `uses`
  `[S0001, S0004, S0346, S0347]` -> `[S0001, S0004, S0346]`, S0347 added to `related`;
  Description: the count "15 surviving triples" marked as route 29's convention, the S0347
  comparison and the ambient form of Quad(A) spelled out; Evidence and History lines.
- S1180: `status: refereed`, referees set; `uses` drops S0347; `related` gains S0144, S0347;
  referee paragraph in Evidence; History line.
- S1181: `status: refereed`, referees set; `uses` `[S0100, S0101, S0183, S0346, S0767, S1180]`
  -> `[S0100, S0101, S0183, S0328, S0346, S0371, S0767, S1180]`, S0371 removed from
  `related`; Evidence sentence; History line.
- No Statement changed. Ids: S1180 to S1182 are free (not in the ledger list given);
  S0767 is the only not-yet-ledger dependency (S1180 Statement link, S1181 uses).

## Hand-back

- Verdicts: S1182 Correct; S1180 Correct after fixes; S1181 Correct after fixes (all
  frontmatter, no Statement changed); all three set to `refereed`.
- S1182 re-derived from the level relations of note 08f, which I re-checked line by line
  (digit identity, unit normal form, levels 0 to 2, carry $\binom{2h}2\equiv h$). Quad(A) is
  the right space; the pair case is S0347 with the quadrics quantified existentially.
- S1180: reduction to E (S0328 + S0316), $S_7$ symmetry (117 orbits, 111 Stab-orbits), shape
  list (zero-sum multisets split into minimal ones; complete for $\le5$) all confirmed.
  Independent code `scripts/r29_42_ref.py` (no pivot, no prune in the k-flat search):
  pair $k=3$ 0/117; every zero-sum triple $k=2$ 0; $(A,A,B,B)$ $k=1$ 0/3,087,279;
  $(A,A)+$triple $k=0$ 0/963,271 (symmetry on the pair, opposite to route 29). Controls:
  $D^5_2$, $D^6_2$ unique decompositions and S0344's pair recovered. Cross-check with route
  29's own aabb at (6,2): 2,550 = 2,550.
- Small-dependency lemma no longer needed: all 953,841 zero-sum triples of flats of
  $\mathbb F_2^6$ are type (I)/(II) (closed-form counts match). Level relations remain the
  one unrefereed private input (via S0346).
- Hand-stops: the three $E$-stops (aabbb part 0, dep4 part 4, case (b) part 2) are covered by
  `aabb_one`, `dep4_one`, and a valid redundancy argument; superseded first versions checked.
- Not re-implemented: 4-dependency and 5-dependency modes (reviewed; partners verified).
- Flag: S0767 must enter the ledger before or with S1180 and S1181.

