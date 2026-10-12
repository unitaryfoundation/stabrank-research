# Round 29 route 17: referee of round 28 route 01 (S0540 to S0546)

**Status (2026-10-10, route 17): DONE.** S0540, S0541, S0543, S0544 Correct; S0542 Correct after a
Description fix; all five set `refereed`. S0545 and S0546: every mathematical/computed claim confirmed,
but each Statement contains one false or unproved clause (S0545: the count $151276$, from an
incomplete $\mathbb F_2^4$ enumeration that I completed; S0546: "$A(4)=4$"), so both stay `proved` with
replacements S0940, S0941 proposed (Sections 2, 4). Referee: route 17 of round 29, not the prover
(round 28 route 01, `attacks/round28-amax/01-adversary.md`). Ids S0940, S0941 proposed, not carded;
S0942 to S0959 unused.

## 1. Verdict table

| card | kind | verdict | action |
|---|---|---|---|
| S0540 | lemma | **Correct** | refereed; `related` + S0701, S0703 |
| S0541 | lemma | **Correct** | refereed; Description pointer S0128 -> S0500, zero-atom convention noted |
| S0542 | proposition | **Correct after fixes** (Description: false side claims about atom-constant states) | Description rewritten, refereed |
| S0543 | lemma | **Correct** | refereed; `related` + S0701, S0703 |
| S0544 | lemma | **Correct** | refereed; `related` + S0128 |
| S0545 | computation | **Wrong as stated (the count "151276" only)**; all $a_{\max}$ claims true after the supplement (Section 4) | status left `proved`; Evidence + History; replacement S0941 proposed |
| S0546 | computation | **Wrong as stated** (clause "$A(4)=4$" unproved; all computed content confirmed) | status left `proved`; History; replacement S0940 proposed (Section 2) |

## 2. Re-derivations

Conventions of [[S0100]]: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v(2)=2$; rays $\tau\mathbf 1_A$
with unit entries; $L_V=V\cap R^{2^n}$, $L_S(V)$, $a_{\max}(V)$ = exponent of $L_V/L_S(V)$.

### S0540 (adjoining a state)

*Finiteness of $k_0$.* $R^{2^n}/L_V$ is torsion-free (if $\varpi y\in L_V$ with $y$ integral then
$y\in V\cap R^{2^n}$) and finitely generated over the DVR $R$, hence free, so $R^{2^n}=L_V\oplus C$.
If $s\in L_V+\varpi^kR^{2^n}$ for all $k$, write $s=l_k+c_k$ with $c_k\in C\cap\varpi^kR^{2^n}=\varpi^kC$;
the $C$-component of $s$ is then in $\bigcap_k\varpi^kC=0$, so $s\in L_V\subseteq V$, contradicting
$s\notin V$. So $k_0<\infty$ ($k_0\ge0$ trivially, since $s$ is integral).

*Direct sum and the inclusion.* $s\notin V$ gives $V'=V\oplus\mathbb Q(i)s$. For $t'=t+cs\in L_{V'}$:
if $v(c)\ge0$ then $t=t'-cs\in V\cap R^{2^n}=L_V$; if $v(c)=-k<0$, $u=\varpi^kc$ is a unit and
$\varpi^kt=\varpi^kt'-us\in L_V$, so $s\equiv-u^{-1}\varpi^kt\pmod{\varpi^kR^{2^n}}$ with
$-u^{-1}\varpi^kt\in L_V$, i.e. $k\le k_0$. In both cases $\varpi^{k_0}t'=\varpi^{k_0}t+(\varpi^{k_0}c)s$ with
$\varpi^{k_0}t\in L_V$ and $\varpi^{k_0}c\in R$: $L_{V'}\subseteq X:=\varpi^{-k_0}(L_V\oplus Rs)$.

*Quotient.* $\Sigma(V)\cup\{s\}\subseteq\Sigma(V')$, so $Y:=L_S(V)\oplus Rs\subseteq L_S(V')$ (direct since
$s\notin V$). With $a=a_{\max}(V)$, $\varpi^aL_V\subseteq L_S(V)$, hence
$\varpi^{k_0+a}L_{V'}\subseteq\varpi^{a}(L_V\oplus Rs)\subseteq Y\subseteq L_S(V')$. So the exponent of
$L_{V'}/L_S(V')$ is $\le a+k_0$. **Correct.** Consistent with the refereed [[S0701]], [[S0703]](i)
($\gamma(V,\mathbb Q(i)s)=k_0$), which re-derive it as a glue bound. Description examples checked:
sieve step $k_0=2$ ($(1-c)-(-1-c)=2$ has $v=2<3$), $V_1$: $k_0=1$ ($v(1-i)=1$).

### S0541 ($k_0\le2$ unless atom-constant)

Atoms = level sets of $x\mapsto(f(x))_{f\in V}$ (basis-independent; includes the zero atom).
If $s\equiv t\pmod{\varpi^3}$ with $t\in L_V$, then for $x,y$ in one atom $s(x)-s(y)\equiv
t(x)-t(y)=0\pmod{\varpi^3}$. For distinct $a,b\in\{0\}\cup\mu_4$: $v(0-i^k)=0$, $v(1-i)=v(1+i)=1$,
$v(1-(-1))=v(2)=2$; by multiplicativity $v(i^a-i^b)=v(1-i^{b-a})\in\{1,2\}$. All $<3$, so $s$ is
atom-constant. Contrapositive: not atom-constant gives $k_0\le2$, and S0540 gives $+2$.
*"In particular" clause.* $V\subseteq\{$atom-constant functions$\}$, a space of dimension $K=|\mathcal A(V)|$.
If a zero atom exists, $V$ lies in the $(K-1)$-dimensional subspace vanishing on it, so $K=\dim V$
forces no zero atom and $V=$ all atom-constant functions; an atom-constant $s$ would lie in $V$.
(With the other convention, atoms inside $\bigcup\mathrm{supp}$ only, an atom-constant $s\notin V$ must
have a unit entry where $L_V$ vanishes, so $k_0=0$; the conclusion holds either way.) **Correct.**

### S0542 (sieve tower square plus one state)

$V=V_2^{\otimes2}$, $O\subseteq\mathbb F_2^4$ odd, $T_1,T_3$ the weight-$1$, weight-$3$ points (the level sets
of $e_2$ on $O$). Atoms: four cells $T_a\times T_b$ ($16$ points each) and the zero atom
$C=\mathbb F_2^8\setminus O\times O$. $L_V=\bigoplus_{a,b}R\mathbf 1_{T_a\times T_b}$ ([[S0124]]: $L_{V_2}=Rt_2\oplus R\mathbf 1_O$).

*Step 1 ($\mathrm{supp}\,s\ne O\times O\Rightarrow k_0=0$).* $s\bmod\varpi=\mathbf 1_{\mathrm{supp}\,s}$, and
$L_V\bmod\varpi$ is the set of indicators of unions of cells. So $k_0\ge1$ forces $\mathrm{supp}\,s$ to be a
union of cells that is a flat. Sizes $16,32,48,64$; a single cell or $T_a\times O$, $O\times T_b$ is not a
flat because $T_1,T_3$ are not ($e_1+e_2+e_3\ne e_0$); the two diagonal unions are the level sets of
$e_2(x)+e_2(y)$ on $O\times O$, not affine, so not hyperplanes of $O\times O$. Only $O\times O$ remains.
Then S0540 gives $a_{\max}\le4$ whenever $\mathrm{supp}\,s\ne O\times O$.

*Step 2 ($\mathrm{supp}\,s=O\times O$, $s\notin V\Rightarrow k_0\le2$).* An atom-constant phase on $O\times O$ is
$i^{f(u,v)}$, $u=e_2(x)$, $v=e_2(y)$, $f=a+\alpha u+\beta v+\gamma uv$ over $\mathbb Z_4$. Clifford needs the
parity part affine: $e_2(x)$, $e_2(y)$ have exact degree $2$ on $O$ and $e_2(x)e_2(y)$ degree $4$, so
$\alpha,\beta,\gamma$ are even; then $(f-a)/2=b\,e_2(x)+c\,e_2(y)+d\,e_2(x)e_2(y)$ must be quadratic, so $d=0$:
$s=i^a(-1)^{be_2(x)+ce_2(y)}\mathbf 1_{O\times O}\in V$. Hence $s\notin V$ is not atom-constant, $k_0\le2$ (S0541).

*Step 3 ($k_0=2\Rightarrow\lambda$ constant $\Rightarrow\le4$).* Write the exponent of $s$ as $\lambda+2q$, $\lambda$ an
affine $\{0,1\}$-valued function on $O\times O$. Mod $2=-i\varpi^2$, $s\equiv i^\lambda$, and $1-i$ has $v=1$, so
$s\equiv t\pmod 2$ with $t$ cell-constant forces $\lambda$ constant on each cell. $\lambda=\lambda_1(x)+\lambda_2(y)+c$
and $T_1=\{e_0,\dots,e_3\}$ affinely spans $O$, so $\lambda$ is constant. Then $s=i^c(-1)^q\mathbf 1_{O\times O}$
and $V+\mathbb Q(i)s$ is spanned by $5$ independent phases on one flat with real ratios (rescale $s$ by
$i^{-c}$): [[S0425]] gives $\le4$. Otherwise $k_0\le1$ and S0540 gives $\le5$. **Statement correct.**

*Defect in the Description (and in Cor. 3.3's proof text).* "No stabilizer state outside $V$ is
atom-constant" and "the only flat that is a union of atoms is $O\times O$" are false: the zero atom
$C$ is an atom, $O\times O\cup C=\mathbb F_2^8$ is a flat, and $\mathbf 1$ and $(-1)^{p_1p_2}$ ($p_1,p_2$ the
parities of $x,y$) are atom-constant stabilizer states not in $V$ (computed: the atom-constant
Clifford phases on $\mathbb F_2^8$ are exactly these two times $\mu_4$, $8$ in all; on $O\times O$ exactly the
$16$ of Step 2). They have $k_0=0$ (Step 1) and $a_{\max}(V+\mathbb Q(i)s)=4$
(computed), so the Statement survives; the Description is fixed to the three-step argument above.

### S0543 (disjoint-support direct sums)

$f=f'+f''$ with disjoint supports is integral iff $f'$ and $f''$ are, so $L_V=L_{V'}\oplus L_{V''}$;
$\Sigma(V')\cup\Sigma(V'')\subseteq\Sigma(V)$ gives $L_S(V)\supseteq L_S(V')\oplus L_S(V'')$. So $L_V/L_S(V)$ is a
quotient of $L_{V'}/L_S(V')\oplus L_{V''}/L_S(V'')$, exponent $\le\max$. *Equality.* If
$\mathrm{supp}V'\subseteq\{x_j=0\}$, $\mathrm{supp}V''\subseteq\{x_j=1\}$, a ray $s=\tau\mathbf 1_A$ of $V$ splits as
$s|_{x_j=0}+s|_{x_j=1}$; each half is $\tau\mathbf 1_{A\cap\{x_j=c\}}$, a ray or $0$ (a flat meets a hyperplane
in a flat; a Clifford phase restricts to a Clifford phase), and lies in $V'$ resp. $V''$ (the
projections of $V$ along the decomposition). So $s\in L_S(V')\oplus L_S(V'')$, equality of lattices,
and the quotient is the direct sum. **Correct.** Any affine hyperplane works after a monomial change
of coordinates. This is [[S0701]] with $\gamma=0$ ([[S0703]](iii)). `uses: [S0100, S0422]`: S0422 is
cited for the restriction fact; acceptable (proved).

### S0544 (|P| = M: depth only from non-flat atoms)

(a) The atoms of the family are the classes of the pattern $x\mapsto(\bar\tau_1\tau_l(x))_l$ on $A$ (the
same partition as S0500's "up to a common phase" atoms: the common phase is forced to be
$\tau_1(x')/\tau_1(x)$), so $|\mathcal A|=|P|=M$. $V\subseteq\tau_1\cdot\{$atom-constant functions on $A\}$, both of
dimension $M$ (independence), so equality; $\tau_1$ is unit-valued, so $L_V=\tau_1R^{\mathcal A}$. This is
[[S0500]](a) with $\rho=\tau_1$; the Statement's pointer to S0128 is to the deprecated predecessor, and
`uses` correctly points to S0500 (proved). (b) A flat atom $F$: $\tau_1\mathbf 1_F\in V$ is the restriction of
a Clifford phase to a flat, a ray, so $e^{\min}=0$ (S0500(c)). (c) Sets of size $1$ or $2$ are flats,
so a non-flat atom has $\ge3$ points and $2^{\dim A}=\sum_F|F|\ge3M$. Note: $a_{\max}(V)>0$ already forces
some atom indicator out of $L_S$ (they generate $L_V$), which is the reading behind the title.
(d) $P=\{0\}\cup\{\mathbf 1-e_j\}$: $q_l=1$ off $F_0\cup F_l$, so $(-1)^{q_l}=-1+2\mathbf 1_{F_0}+2\mathbf 1_{F_l}$ and
$\sum_l(-1)^{q_l}=-3+8\mathbf 1_{F_0}$; own Smith form of $N_P$: exponents $[0,2,2,2,2,6]$, $\det=-128$, so
$\epsilon(P)=6$. If $F_j$ ($j\ge1$) is a flat, $2\mathbf 1_{F_0}=(1+(-1)^{q_j})-2\mathbf 1_{F_j}\in L_S$, then
$2\mathbf 1_{F_l}=(1+(-1)^{q_l})-2\mathbf 1_{F_0}\in L_S$ for all $l$; if $F_0$ is a flat, the second formula
directly. $L_V=\bigoplus R\mathbf 1_F$, so $\varpi^2L_V\subseteq L_S$, $a_{\max}\le2$. Six non-flat atoms need $18>16$
points, so on $\dim A\le4$ every realisation has a flat atom and $a_{\max}\le2$. **Correct.**
Hygiene: S0425 (definition of the realised pattern set $P$, cited in the Statement) is in
`related`; it is notation only, not a proof step, so it stays there.

### S0545 (real single flat, M = 6, flats of dimension <= 4)

*What the card asserts.* (i) $a_{\max}\le5$ for every real $6$-dimensional single-flat span on a flat of
dimension $\le4$; (ii) the $P\ni0$ with $\epsilon(P)\ge6$ are exactly $921$ sets of sizes $6,7,8$ in $23$
column-permutation classes, all others have $\epsilon\le5$; (iii) on $\mathbb F_2^3$ the $10416$ families with a
deep image all have $a_{\max}=0$; (iv) on $\mathbb F_2^4$ ($151276$ families "up to $\mathrm{AGL}(4,2)$ on the first
phase") $a_{\max}\in\{0,2\}$, $2$ only for $|P|\in\{7,8\}$.

*Matrix ceiling.* $L_V/L_B\cong\{c:N_Pc\in R^P\}/R^6$ (single flat, $\tau_1$ a unit), $L_V/L_S$ is its
quotient, so $a_{\max}\le\epsilon(P)$ ([[S0420]]). More rows impose more conditions, so $\epsilon$ is
non-increasing in $P$ (among rank-$6$ sets); a deep set of size $\ge9$ contains a deep $9$-set
containing $0$, which contains a deep $8$-set containing $0$ (drop a nonzero row outside a row basis
through row $0$). So (ii) is settled by sizes $6$ to $8$ plus the $9$-point extensions of deep $8$-sets.
For real $\pm1$ matrices $\epsilon=2e$, $e$ the $2$-adic exponent ($\mathbb Z_{(2)}\subseteq R$ and $v(2)=2$);
translation of $P$ rescales columns by $\pm1$ and does not change $\epsilon$. A flat of dimension $d$ is
monomially a copy of $\mathbb F_2^d$; $d\le2$ has $\le4$ points, too few for $M=6$.

*Recomputation (own code, Section 3).* (ii): $921$ sets, sizes $546/315/60$, $1440$ nine-point
extensions none deep, $23$ classes, translation closure $4592$: all as in the route.
(iii): all $\binom{63}{5}=7\,028\,847$ families enumerated; $10416$ have a deep image; histogram
identical to the route's log ($6048+336+1512$ with $|P|=6$, $1344+1008+168$ with $|P|=8$, $|\Sigma|$
values $78,111,162,27,55,111$); every one $a_{\max}=0$. All realised rank-$6$ $P$ on $\mathbb F_2^3$ have
$\epsilon\le6$, so with (ii) every real $M=6$ family on $\mathbb F_2^3$ has $a_{\max}\le4$.

*(iv): a gap in the enumeration.* `r28_01_realM6_thin.py` fixes $P$ exactly (all $q(0)=0$) and runs $q_a$
over the four $\mathrm{AGL}(4,2)$ representatives $x_0,x_0x_1,x_0x_1+x_2,x_0x_1+x_2x_3$. An affine map moving $0$
to $b$ translates the pattern set by $\Phi(b)$, so with $P$ fixed only maps with $\Phi(b)=0$ are allowed,
and they preserve the number of zeros of $q_a$. The honest reduction is $\mathrm{GL}(4,2)$: its orbits on the
$1023$ nonzero quadratics with $q(0)=0$ have sizes $105,280,420,15,168,35$ (zero counts $12,10,8,8,6,4$),
and the two orbits with $6$ and $4$ zeros ($203$ functions, e.g. $x_0x_1+x_0+x_1$) contain no route
representative. Families whose $q_a$ lies there were not enumerated (they may be equivalent to
enumerated ones under translations of $P$ combined with column permutations, but the script does not
track that). I ran the route's algorithm, same class representatives and injective triples, for $q_a$
in the two missed orbits (`r29_17_gl4.py run`). Result: Section 4.
The two classes without an injective $3$-projection are $J$ and $K$; $K$ is $J$ after a change of the
reference phase (checked: `reference change to J: True`), i.e. the same spans, and every $J$-realisation
on $\dim A\le4$ has $a_{\max}\le2$ by S0544(d) (proved above), whatever the enumeration found.

### S0546 (V_4 on 4 qubits)

Own enumeration of all stabilizer states of $4$ qubits ($36720$, all distinct). Cells of $(q_1,q_2)$ have
sizes $5,3,3,5$ (not powers of $2$, so not flats). $K=M=4$ and no zero atom, so $V_4$ is the space of all
cell-constant functions, and $\Sigma(V_4)$ = the cell-constant stabilizer states: exactly $4$, the basis
(tables `0002022200020222`, `0200020002220222`, `0202002202200000`, all-$0$; they equal the box log
`data/r28_01_beam_n4.log` lines 27 to 30). So $V_4$ is rigid, $L_S=L_B$, $L_V=R^4$, and
$L_V/L_S=\mathrm{coker}(H_2\otimes H_2)$: own determinantal divisors give $\varpi$-exponents $[0,2,2,4]$;
`sigma_and_amax` agrees ($|\Sigma|=4$, $K=4$). Tensor powers: $V_4$ rigid, hence no Pauli pair, and
[[S0124]] makes $\Sigma(V_4\otimes W)$ the product rays and $a_{\max}$ additive; induction gives
$V_4^{\otimes m}$ rigid with $a_{\max}=4m$ on $4m$ qubits. Beam clause: the log reports at $M=4$ one span
at $4$ out of $213288$, at $M=5$ max $4$ ($29701$), at $M=6$ max $4$ ($268219$ of $268275$), as the card
says; not rerun ($6188$ s on the box), and it is heuristic coverage, which the card states.

*Defect.* The Statement says "$A(4)=4$ is attained on $4$ qubits". The ledger knows only $A(4)\ge4$
([[S0392]], [[S0421]]); $A(4)\le4$ is proved nowhere (the general bound is $4\log_24=8$, [[S0103]]; [[S0425]]
covers single-flat spans only; [[S0426]] is refuted). The beam is not exhaustive. So the clause
"$A(4)=4$" is unproved. Everything else in the Statement is confirmed. Since a Statement cannot be
edited, verdict **Wrong as stated (one unproved clause)**; proposed replacement for the coordinator:

> **S0940 (computation).** On $4$ qubits let $q_1=x_0x_1+x_0x_2+x_1x_2$, $q_2=x_0+x_0x_1+x_1x_3$ and
> $V_4=\mathrm{span}\{\mathbf 1,(-1)^{q_1},(-1)^{q_2},(-1)^{q_1+q_2}\}$. Then $V_4$ is rigid, its atoms are the four
> cells of $(q_1,q_2)$ (sizes $5,3,3,5$, none a flat), $L_{V_4}/L_S(V_4)\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$
> and $a_{\max}(V_4)=4=2\log_2\dim V_4$. Consequently $V_4^{\otimes m}$ is rigid with $a_{\max}=4m$ at dimension
> $4^m$ on $4m$ qubits, and the lower bound $A(4)\ge4$ is attained on $4$ qubits. A beam search over
> $\mathbb Q(i)^{16}$ (beam $8$, every extension by all $36720$ stabilizer states, exact values) reached no
> span with $a_{\max}>4$ at $M=4,5,6$.

(`uses: [S0100, S0124]`, `related: [S0546, S0421, S0125, S0424, S0392]`, proofs as S0546; status
`refereed` by this file once carded.)

## 3. Scripts, commands, outputs

All my own code; it reuses `sigma_and_amax`, `smith_exponents`, `is_stabilizer`, `make_state`,
`tensor` of `scripts/r26_04_amax.py` only where said.

- `uv run --with numpy python scripts/r29_17_v4.py` (own state enumeration, own Bareiss determinants
  and determinantal divisors): `V4 cell sizes [5, 3, 3, 5]`; `4-qubit stabilizer states: 36720
  distinct: 36720`; `cell-constant states: 4` (the basis); `Smith varpi-exponents [0, 2, 2, 4]`;
  `sigma_and_amax(V4): exps [0, 2, 2, 4] |Sigma| 4 K 4`; `J-2I pattern N_P varpi-exponents
  [0, 2, 2, 2, 2, 6] det -128`.
- `uv run --with numpy python scripts/r29_17_sieve.py 20 1`: `V2xV2: exps [0,2,2,4] |Sigma| 4 K 5`;
  flat unions of atoms `[(0,1,2,3), (0,1,2,3,4)]` ($O\times O$, $\mathbb F_2^8$); `16` atom-constant
  Clifford phases on $O\times O$ (exactly $i^a(-1)^{bu+cv}$); `8` on $\mathbb F_2^8$ (values constant on the
  cells, zero atom $=$ cells or cells $+2$); `s = 1: k0=0 a_max=4 exps=[0,0,2,2,4] |Sigma|=6`, same
  for $(-1)^{p_1p_2}$; $\lambda$ constant: `{k0=2 a_max=4: 20}`; $\lambda$ random: `{k0=1 a_max=4: 20}`.
- `uv run --with numpy python scripts/r29_17_eps.py` ($10$ s; vectorised Smith form over $\mathbb Z/2^{12}$
  with minimal-valuation pivots): `self-test vs determinantal divisors, 300 random P: mismatches 0`;
  `deep sets: 921 by size {6: 546, 7: 315, 8: 60}`; `9-point extensions of deep 8-sets: 1440 deep
  among them: 0`; `classes up to permutation of the 5 coordinates: 23`; `translation closure (all 32
  translates): 4592; translates containing 0 all in the deep list: True`.
- watchdog `scripts/r29_17_f23.py` (log `logs/r29_17_f23.log`, $169$ s, peak RSS $1.03$ GiB):
  `families: 7028847`, `families with a deep image: 10416`, `distinct realised P of size 6..8: 61576,
  rank 6: 57274, max eps over them: 6`; histogram $|P|=6$: $6048$ ($|\Sigma|=78$), $336$ ($111$), $1512$
  ($162$); $|P|=8$: $1344$ ($27$), $1008$ ($55$), $168$ ($111$); `max a_max over deep families: 0`.
- `uv run --with numpy python scripts/r29_17_gl4.py orbits`: GL(4,2)-orbits of the nonzero
  quadratics with $q(0)=0$: sizes $105,280,420,15,168,35$, zeros $12,10,8,8,6,4$; `missed orbits: [4, 5]`.
- watchdog `scripts/r29_17_gl4.py run` (log `logs/r29_17_gl4.log`): see Section 4.
- `scripts/r29_17_f24.py` (a random sampler for $\mathbb F_2^4$) was written but not run; superseded by
  the complete supplementary enumeration `gl4.py run`.

## 4. The F_2^4 supplement (S0545)

`uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_17_gl4.py run >
attacks/round29-depth/logs/r29_17_gl4.log 2>&1 &`. Same $23$ class representatives (canonical form
and first injective triple exactly as in `r28_01_realM6_thin.py`), $q_a$ = the least element of each
of the two missed GL(4,2)-orbits, $q_b$ over all $1023$, $q_c$ vectorised, $q_d,q_e$ forced and tested;
every hit evaluated by `sigma_and_amax`. Together with the route's run (which is complete for $q_a$ in
the other four orbits: an $h\in\mathrm{GL}(4,2)$ moving $q_a$ to the representative fixes $0$, hence $P$) this
is an exhaustive enumeration of real single-flat $M=6$ families on $\mathbb F_2^4$ with a deep image, up to
GL(4,2) on $q_a$. First lines of the log: K is J after a reference change; class `00000 00011 00101
01010 01100 01111 10110 11001` ($|P|=8$): $6696$ extra realisations; class `... 01111 10110 11001`
($|P|=7$): $3018$; class `00000 00011 00101 01110 10111 11001` ($|P|=6$), for which the route found
**no** realisation: $684$.

*Full result* ($508$ s, peak RSS $0.96$ GiB): $34896$ realisations missed by the route, in $11$ of the
$21$ classes with an injective $3$-projection: $6696$ in each of the three $8$-row classes the route
counted $19080$; $3018$ in each of four $7$-row classes; $684$ in each of the four $6$-row classes
`...00101 01110 10111 11001`, `...01101 01110 10101 11001`, `...01101 01110 10111 11011`,
`00000 00111 01011 01101 10011 11110`, **all four reported by the route as having no realisation on
$\mathbb F_2^4$**. Histogram: $|P|=6$: $2736$ with $a_{\max}=0$; $|P|=7$: $11232$ with $0$, $840$ with $2$; $|P|=8$:
$10368$ with $0$, $9720$ with $2$ (profile $[0^5,2]$); **max $a_{\max}=2$**, nothing $\ge3$.

*Consequence for S0545.* Route plus supplement is exhaustive: $151276+34896=186172$ realisations on
$\mathbb F_2^4$ with the first projected phase reduced to the six GL(4,2)-orbit representatives, all with
$a_{\max}\in\{0,2\}$, and $a_{\max}=2$ only for $|P|\in\{7,8\}$. So clauses (i), (ii), (iii) and the value claims
of (iv) are **true**. The parenthetical "$151276$ families up to $\mathrm{AGL}(4,2)$ on the first phase" is
**false** as a description of all realisations ($\mathrm{AGL}$ does not preserve $P$, and the route's run
misses two GL-orbits); the Description's "class J none on $\mathbb F_2^4$" is fine, but the route file's
implicit claim that four $6$-row classes have no realisation there is wrong. Verdict: **Wrong as stated
(the count only)**; status left `proved`. Proposed replacement for the coordinator:

> **S0941 (computation).** Let $V$ be spanned by $6$ independent real Clifford phases $(-1)^{q_l}\mathbf 1_A$ on
> one flat $A$ with $\dim A\le4$. Then $a_{\max}(V)\le5<2\log_26$. More precisely, with $P\subseteq\mathbb F_2^5$ the
> realised pattern set and $\epsilon(P)$ the exponent of $L_V/L_B$: the pattern sets with $\epsilon(P)\ge6$ are
> exactly $921$ sets (containing $0$) of sizes $6,7,8$ in $23$ classes up to column permutation, and all
> others have $\epsilon(P)\le5$; every family realising a deep set on $\mathbb F_2^3$ ($10416$ families) has
> $a_{\max}=0$, and on $\mathbb F_2^4$ ($186172$ families, the first projected phase reduced to
> $\mathrm{GL}(4,2)$-orbit representatives) $a_{\max}\in\{0,2\}$, with $a_{\max}=2$ only for $|P|\in\{7,8\}$.

(`uses: [S0100, S0420, S0425]`, `related: [S0545, S0544, S0426]`, proofs: the round-28 route file
Computations 2.3, 2.5 and this file Sections 2 and 4. The $34896$-family supplement is my
computation, so S0941 needs a referee other than me for that part; the rest I have checked.)

## 5. Frontmatter hygiene

- Titles ASCII, math in `$...$`, kinds and statuses admissible, `proofs` point at the route file.
- `uses` of all seven cards cite only definition, proved or refereed cards: S0100 (definition),
  S0103, S0124, S0125 (refereed), S0420, S0422, S0425, S0500 (proved, unrefereed), S0540, S0541
  (refereed now). No round-29 pending card is used. S0542 and S0545 inherit S0425's unrefereed status
  (round 26 computer-assisted theorem).
- S0544: `uses: [S0100, S0500]` is right (S0500 is the corrected S0128); the Statement's citation of
  S0128 is sealed and harmless; S0128 added to `related` for the trail.
- S0541: Description pointer to the deprecated S0128 replaced by S0500 (kept S0128 in `related`).
- S0540, S0543: `related` + S0701, S0703 (the refereed glue form of both).
- S0546: `uses: [S0100, S0124]` suffices for what is proved; the unproved clause has no possible
  `uses` (nothing proves $A(4)\le4$).

## 6. Hand-back

**Verdicts.** S0540 Correct. S0541 Correct. S0542 Correct after fixes. S0543 Correct. S0544 Correct.
These five are now `refereed`, with this file in `referees:` and a History line each. S0545 and S0546
are **Wrong as stated in one clause each** and stay `proved`, with the verdict in History.
- S0545: the count. All $a_{\max}$ claims are true.
- S0546: "$A(4)=4$". Only $A(4)\ge4$ is known.

**What was re-derived.**
- S0540: finiteness of $k_0$ by saturation, the inclusion, and the quotient. This matches the refereed
  S0701/S0703 ($\gamma=k_0$).
- S0541: $v(i^a-i^b)\in\{1,2\}$. The zero atom has to be counted.
- S0542: three-step proof. The Description had two false side claims, and I fixed them. $\mathbb F_2^8$ is a
  flat union of atoms, and $\mathbf 1$ and $(-1)^{p_1p_2}$ are atom-constant states outside $V$. Both have
  $k_0=0$ and $a_{\max}=4$, so the Statement is unaffected.
- S0543: the direct sum.
- S0544: (a) to (d). For $J-2I$, own Smith form $[0,2,2,2,2,6]$.

**What was recomputed with my own code.**
- S0546. Enumerated all $36720$ states. $V_4$ has exactly $4$ rays, cells $5,3,3,5$, own Smith
  form $[0,2,2,4]$. This matches the box log.
- S0545.
  - $921$ deep sets, $23$ classes, $4592$ translates, none of size $\ge9$.
  - $\mathbb F_2^3$: all $7028847$ families checked. $10416$ are deep, all with $a_{\max}=0$ (same histogram
    as the route).
  - **Gap found on $\mathbb F_2^4$.** `r28_01_realM6_thin.py` reduces $q_a$ by AGL(4,2) while fixing $P$, but
    only GL(4,2) is allowed. Two GL-orbits were never enumerated. My supplement adds $34896$
    realisations, including all realisations of four $6$-row classes that the route reported empty.
    The maximum is still $a_{\max}=2$, so the conclusions survive. The correct total is $186172$, not
    $151276$.

**For the coordinator.**
- Card S0940 (replaces S0546) and S0941 (replaces S0545) from the texts in Sections 2 and 4. Deprecate
  S0545 and S0546 with `superseded_by`.
- S0940 is checked here. S0941's supplement is my own computation and needs another referee.
- Correct the counts in Computation 2.5 of round 28 (route file). The $R_3$ text slip in Computation
  2.1 is diagnosed in `14-referee-04.md` Section 5.
- Scripts: `scripts/r29_17_{v4,sieve,eps,f23,gl4}.py`. Logs: `attacks/round29-depth/logs/r29_17_{f23,gl4}.log`.
  The unused `scripts/r29_17_f24.py` can be deleted.
