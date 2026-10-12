# Route 46: referee of route 36 (lossless lifts and contractions)

Status (2026-10-10, done): no card Wrong. S1320, S1323, S1324, S1329 Correct; S1321, S1325,
S1326, S1327, S1328 Correct after fixes (applied in `cards-36/`); S1322, S1330 well-posed,
stay `stated`. S1322 turns out equivalent to $A_{01}(M)\le C\log_2M$. V4 search reproduced
exactly with independent code; depth-4 lifts all Clifford images (rank $\le3$).

Referee of `attacks/round29-depth/36-unit-tower-growth.md` and `cards-36/S1320` to `S1330`.
Own code: `scripts/r29_46_lib.py` (stabilizer enumerator by flats and $\mathbb Z_4$/quadratic
phases, independent of `r26_04_amax` and `r29_36_*`), `scripts/r29_46_checks.py`,
`scripts/r29_46_v4lift.py`. Ray counts reproduce $6,60,1080,36720$ for $N=1,\dots,4$.

## Verdict table

| card | kind | verdict | status after | section |
|---|---|---|---|---|
| S1320 lossless contraction | lemma | **Correct** | refereed | 1 |
| S1321 lossless lifts, $A_{01}\ge e^{\min}(c)$ | theorem | **Correct after fixes** (title, Description) | refereed | 2 |
| S1322 no deep lossless lifts | conjecture | well-posed; equivalent to $A_{01}(M)\le C\log_2M$ | stated | 3 |
| S1323 S0925 $\Rightarrow$ S1322 | theorem | **Correct** (Description wording) | refereed | 3 |
| S1324 S1322 $\Rightarrow$ S0627 | theorem | **Correct** | refereed | 3 |
| S1325 $V_4$ one-ancilla lifts | computation | **Correct after fixes** (Statement) | refereed | 6 |
| S1326 product lifts of chains | computation | **Correct after fixes** (Statement, Description, uses) | refereed | 7 |
| S1327 co-grouping | lemma | **Correct after fixes** (Statement hypothesis) | refereed | 4 |
| S1328 no class growth, no carry inheritance | proposition | **Correct after fixes** (Statement "Hence" clause) | refereed | 8 |
| S1329 one-ancilla lift menu | lemma | **Correct** | refereed | 5 |
| S1330 lifts of two-strand vectors | question | well-posed | stated | 9 |

No card is Wrong. Ids: S1320 to S1330 are free in `ledger/cards/` (checked by `ls`; the
neighbouring blocks S1340 to S1350 and S1360 to S1365 are other routes'); every id cited in
`uses`/`related` exists in the ledger or in `cards-36/`. Block S1520 to S1539 unused.

## 1. S1320 (contraction never raises $e^{\min}$)

**Convention.** Everything is unnormalised as in S0100: stabilizer states $s=\tau\mathbf 1_A$
have entries in $\mu_4\cup\{0\}$, $L_S(V)=\sum_{s\in\Sigma(V)}Rs$, $R=\mathbb Z[i]_{(\varpi)}$,
and the functional $\varphi$ is also unnormalised ($\varphi\in(\mu_4\cup0)^{2^k}$). No factor
$2^{-a/2}$ occurs anywhere, so the bookkeeping is purely integral.

**(1) Re-derived.** Fix $x$. The slice $y\mapsto s(x,y)$ is $0$ or a stabilizer state on $k$
qubits (S0373(1), $n$ times), and $\Phi s(x)=\sum_y\varphi(y)s(x,y)$ is an unnormalised overlap.
Globally: let $C$ be a Clifford on the ancillas with $C|0\rangle\propto|\bar\varphi\rangle$;
then $\Phi=\lambda(\mathrm{id}\otimes\langle0|)(\mathrm{id}\otimes C^\dagger)$, $(\mathrm{id}\otimes
C^\dagger)s$ is a stabilizer state and its $y=0$ slice is $0$ or a stabilizer state (S0373(1)).
Hence $\Phi s=\sigma s'$ with $s'$ in the $\mu_4$ normal form. $\sigma\in\mathbb Z[i]$: $\Phi s$
has entries in $\mathbb Z[i]$ and $s'$ has unit entries on its support. **Which scalar:** in
normalised terms $|\Phi s|^2=2^{d+r}p$ with $d=\dim\mathrm{supp}\,s$, $r=\dim\mathrm{supp}\,\varphi$
and $p\in\{0\}\cup\{2^{-j}\}$ a stabilizer measurement probability, while $|s'|^2=2^{d'}$; so
$|\sigma|^2$ is a power of $2$, and a Gaussian integer of norm $2^h$ is $i^a\varpi^h$. So
$\sigma=i^a\varpi^h$, $h\ge0$, $v(\sigma)=h$. Checked exhaustively (Section 10): all
$36720$ four-qubit states against all stabilizer $\varphi$ for $(n,k)=(2,2),(3,1),(1,3)$.

**(2) Re-derived.** $\Phi(\Sigma(V))\subseteq\{0\}\cup\bigcup_{s'\in\Sigma(\Phi V)}\mathbb Z[i]s'$
and these images span $\Phi V$, so $\Phi V$ is stabilizer-spanned and
$\Phi(L_S(V))\subseteq L_S(\Phi V)$ (here $v(\sigma)\ge0$ is what matters: a negative
valuation, which a normalised convention would produce, would break this). $\Phi$ has
$\mu_4\cup0$ matrix entries, so $\Phi(R^{2^{n+k}})\subseteq R^{2^n}$ and $\Phi t\in L_{\Phi V}$.
S0101 applies to every stabilizer-spanned space: $\varpi^et\in L_S(V)$ for $e=e^{\min}(V,t)$
gives $\varpi^e\Phi t\in L_S(\Phi V)$, so $e^{\min}(\Phi V,\Phi t)\le e^{\min}(V,t)$.

**Why it cannot rise, and that it can drop.** It cannot rise because the lattice map has no
denominators. It can drop strictly: $t=|0\rangle a+|1\rangle a$, $\varphi=(1,1)$ gives
$\Phi t=2a$ with $\chi(2a)=\chi(t)$ (lossless) and $e^{\min}(2a)=\max(0,e^{\min}(a)-2)$; the
$\sigma=2$ and $\sigma=1\pm i$ lifts of S1329 are exactly where depth is lost.

**(3) Re-derived.** $\chi(\Phi t)\le\dim\Phi V\le\dim V=\chi(t)=\chi(\Phi t)$, so $\Phi|_V$ is
injective, the images of a basis are nonzero ($\sigma_l\ne0$) and form a basis of the
rank-attaining span $\Phi V$; then $e^{\min}(\Phi t)\le e^{\min}(\Phi V,\Phi t)\le
e^{\min}(V,t)$, and minimising over $V$ gives $e^{\min}(\Phi t)\le e^{\min}(t)$.

**Verdict S1320: Correct.** No edits needed. (Note for the Description: "dual form" with
$\psi\otimes\varphi$ is correct as stated, $\tilde\psi(\tilde s)=\psi(\Phi\tilde s)$.)

## 2. S1321 (lossless lifts carry integral depth)

**(1) Re-derived.** For a rank-attaining $\tilde V$ of $\tilde t$, S1320(3) gives
$e^{\min}(\tilde V,\tilde t)\ge e^{\min}(\Phi\tilde V,c)\ge e^{\min}(c)$; minimising,
$e^{\min}(\tilde t)\ge e^{\min}(c)$, and $\chi(\tilde t)=\chi(c)=M$, so
$A_{01}(M)\ge e^{\min}(c)$ (S0585 asks $n\ge1$: if $n+k=0$ pad by $|0\rangle$, which changes
neither $\chi$ nor $e^{\min}$).

**(2) Re-derived, with the definition made precise.** A *unit-scalar lift* of
$c=\sum_{l\le M}\beta_ls_l$ is a family of stabilizer states $\tilde s_l$ with
$\Phi\tilde s_l=s_l$ exactly ($\sigma_l=1$). Then $\Phi\tilde t=c$ for
$\tilde t=\sum\beta_l\tilde s_l$, $\chi(\tilde t)\le M$, and $\chi(\tilde t)\ge\chi(c)=M$
because images of a decomposition are a decomposition (S1320(1)). The coefficient vector is
literally the same, so $e(B,\cdot)$, $g=\varpi^eb$, $J_j$, $W_j$ of S0164 coincide; the carries
satisfy $\Phi\tilde c_j=c_j$ (they are not equal, only their valuation data are).
*Addition (proved here):* if $B=\{s_l\}$ is lattice-maximal in $V=\mathrm{span}B$, then
$\tilde B=\{\tilde s_l\}$ is lattice-maximal in $\tilde V$ and
$e^{\min}(\tilde V,\tilde t)=e^{\min}(V,c)$. Indeed $\Phi:\tilde V\to V$ is an isomorphism with
$\Phi(\tilde B)=B$, $\Phi(L_S(\tilde V))\subseteq L_S(V)=L_B$, and
$\Phi^{-1}(L_B)\cap\tilde V=L_{\tilde B}$; so $L_S(\tilde V)\subseteq L_{\tilde B}\subseteq
L_S(\tilde V)$. Hence the tower normal form S0169 also transfers.
*Naming.* The route calls these "graph lifts" (Cor 2.6), but S1327 uses "graph lift" for the
narrower form $\tilde s_l=s_l\epsilon_l[y=\Lambda_l(x)]$. For one ancilla with
$\varphi=(1,\varphi_1)$ the two coincide (S1329 cases (1), (2) are the $\sigma=1$ entries);
for $\mathrm{supp}\,\varphi\ne\mathbb F_2^k$ they do not ($\varphi=\delta_0$,
$\tilde s=s\otimes(1,1)$ has $\sigma=1$ and is not a graph). Title edited to "unit-scalar lifts".

*Description fix.* "for every $L$ it would refute S0925 and S0627" read as "a lift at each
$L$"; a single $L$ refutes nothing asymptotic. Changed to "for infinitely many $L$".

**Verdict S1321: Correct after fixes** (title and Description only; Statement unchanged).

## 3. S1322, S1323, S1324

**S1322 (conjecture) is well-posed, and equivalent to the $0/1$ log law.** With $k=0$
($\varphi=1$) it gives $A_{01}(M)\le C\log_2M$ for $M\ge2$; conversely, if
$A_{01}(M)\le C\log_2M$, a lossless lift gives $e^{\min}(c)\le e^{\min}(\tilde t)\le
A_{01}(M)$ by S1320(3). So S1322 $\iff$ "$A_{01}(M)\le C\log_2M$ for $M\ge2$" with the same
$C$: a restatement, not a new weaker statement. Recorded in its Description; status stays
`stated`.

**S1323 (S0925 $\Rightarrow$ S1322): Correct.** $\tilde t$ has a rank-attaining span
$\tilde V$ (span of any $M$-term decomposition), S0925 (over all $n$, applied on $n+k$
qubits) bounds $e^{\min}(\tilde V,\tilde t)$, S1320(3) moves it down to $\Phi\tilde V$, and
$e^{\min}(c)\le e^{\min}(\Phi\tilde V,c)$ by S0100. `assumes: [S0925]`,
`concludes: [S1322]`, hypothesis not in `uses`. Description wording "one lossless lift of a
family" fixed to "lossless lifts of a family with unbounded $e^{\min}(c)/\log_2\chi(c)$".

**S1324 (S1322 $\Rightarrow$ S0627): Correct.** $k=0$ is the identity; to avoid the
$0$-qubit convention one may take $k=1$, $\varphi=\delta_0$, $\tilde t=|0\rangle t$
($\chi(|0\rangle t)=\chi(t)$ by S0373(4)); then $A_{01}(M)\le C\log_2M$ for $M\ge2$,
$A_{01}(1)=0$ as in S1000, and $C\log_2M\le C_\theta M^\theta$ for every $\theta\in(0,\frac12)$:
S0627 holds with every exponent $\theta>0$, in particular some $\theta<\frac12$, which is what
S0628 needs. `assumes: [S1322]`, `concludes: [S0627]`. The remark added to the Description.

## 4. S1327 (co-grouping)

**Re-derived.** $\tilde t(x,y)=\sum_{l\in G_y(x)}\beta_l\,s_l(x)\epsilon_l(x)$, each
$s_l\epsilon_l$ a unit at $x$. If $m=\min_{G_y(x)}v(\beta_l)<0\le v(\tilde t(x,y))$, divide by
$\varpi^m$ and reduce mod $\varpi$ (residue field $\mathbb F_2$, units $\equiv1$): the number of
minimal terms is even (S0144 at the point $(x,y)$; integrality of $\tilde t$ is all that is
used). If exactly two pieces $l,l'\ni x$ attain the global minimum $m(x)<0$ at $x$, take
$y=\Lambda_l(x)$: $G_y(x)$ contains $l$ and its minimum is $m(x)$, so it contains an even
number $\ge2$ of minimal pieces, which must be $l$ and $l'$; so $\Lambda_{l'}(x)=y$.
$E_{ll'}$ is the zero set of the affine map $\Lambda_l-\Lambda_{l'}$ on the flat
$A_l\cap A_{l'}$, hence a flat (or empty) containing the affine hull of such points. Correct.

**Fix (Statement).** $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$ needs
$\varphi(\Lambda_l(x))\ne0$, i.e. $\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$; this was
implicit. (With it, $\tilde s_l$ is a stabilizer state: $\varphi\circ\Lambda_l$ is a stabilizer
phase on $A_l$, as pullbacks of $i^{\ell}(-1)^q$ phases along affine maps are again such
phases, and the graph embedding is a Clifford image; the lemma itself does not need this.)
Old: "with $\Lambda_l:A_l\to\mathbb F_2^k$ affine and $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$".
New: "with $\Lambda_l:A_l\to\mathbb F_2^k$ affine, $\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$,
and $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$". **Verdict: Correct after fixes.**

## 5. S1329 (one-ancilla lift menu)

**Re-derived.** By S0373(1),(2) the slices $u,v$ of $\tilde s$ are $0$ or stabilizer states,
and if both are nonzero $v=\mu X^\alpha Z^zu$, so their supports are equal or disjoint
parallel cosets. The support of $u+\varphi_1v=\sigma s$ is exactly $A$. One slice zero: case
(1). Disjoint: two parallel cosets whose union is the flat $A$ are complementary hyperplane
cosets of $A$, and $u=s\mathbf 1_H$, $v=s\mathbf 1_{A\setminus H}/\varphi_1$ (scalar
normalised to $\sigma=1$); this is a stabilizer state (graph of an affine function), case (2).
Equal support $A'$: for a stabilizer state $u$ on $A'$, $u(x+\alpha)/u(x)$ is a constant times
an affine sign, so the ratio $r=\varphi_1v/u$ is $\omega(-1)^\lambda$, $\lambda$ affine, and
$u(1+r)$ vanishes exactly on $\{r=-1\}$. If $A'=A$, no zero: $r$ constant $\ne-1$ ($r=1$:
$\sigma=2$; $r=\pm i$ constant) or $r\in\{\pm i\}$ with nonconstant pattern; together
$u=s\,i^f$, $v=s\,i^{1-f}/\varphi_1$, $f$ affine on $A$, $\sigma=1+i$ (after rescaling), case
(3). If $A'\ne A$, $\{r=-1\}$ is a hyperplane coset $A+w$ of $A'$ and $r=1$ on $A$: case (4),
$u|_A=s$ forces $\sigma=2$. Conversely each listed pair is a stabilizer state by S0373(3)
($v$ is a diagonal Pauli times $u$ up to $\mu_4$, or one slice is $0$). Complete. Correct.

**Computed (own enumeration, Section 10).** Counting all stabilizer rays on $3+1$ qubits with
$u+\varphi_1v\propto s$, for each $\varphi_1\in\mu_4$:
$s$ on the 2-flat $\{x_0=0\}$ with phase $i^{x_1}(-1)^{x_1x_2}$: $33$ lifts, $v(\sigma)$
histogram $\{0:8,1:8,2:17\}$, as predicted by the menu ($2+6$ with $\sigma$ a unit; $8$ phase
pairs with $v(\sigma)=1$; $1$ doubled $+16$ doubled-flat extensions with $v(\sigma)=2$);
full-support $s=i^{x_0}(-1)^{x_1x_2+x_0x_2}$: $33$ lifts, $\{0:16,1:16,2:1\}$ ($2+14$, $16$,
$1$; case (4) void). On $4+1$ qubits for the full-support pieces of $V_4$: $65$ (Section 6).
**Verdict S1329: Correct.**

## 6. S1325 (one-ancilla lifts of $V_4$), re-implemented

**Own code** `scripts/r29_46_v4lift.py`: the menus are *not* taken from S1329; every stabilizer
ray on $5$ qubits with support dimension $\ge4$ (about $2\cdot10^6$, own enumerator) with
$\tilde s(\cdot,0)+\varphi_1\tilde s(\cdot,1)=\sigma s_l$ is found by brute force. Then for every
cell vector $c$ with values in $\{a+\varphi_1b\}$ and $e^{\min}(V_4,c)=4-\min_lv((Hc)_l)\ge3$
($V_4$ rigid, so $L_S=L_B$, S0940), all $65^4$ menu 4-tuples with
$\tilde t=\sum_l\beta_l\tilde s_l/\sigma_l\in\{0,1\}^{32}$ are counted in exact Gaussian
integers (meet in the middle keyed on the $y=0$ slice; the $y=1$ slice is then forced by
$\Phi\tilde t=c$; points where $c(x)$ does not determine $a(x)$, i.e. $c=1$ for $\varphi_1=1$
and $c=0$ for $\varphi_1=-1$, are checked after matching). Each lift $\tilde t$ is also tested for
*graph form* $\tilde t(x,y)=c_0(x)[y=h(x)]$, $c_0$ $0/1$, $h$ affine or constant (then
$\tilde t$ is a Clifford image of $|0\rangle c_0$ and $\chi(\tilde t)=\chi(c_0)\le3$ by S0589).

**Command** `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6
scripts/r29_46_v4lift.py 3 > attacks/round29-depth/logs/r29_46_v4lift.log 2>&1 &`.

**Output** (log `logs/r29_46_v4lift.log`): menus $[65,65,65,65]$ for every $\varphi_1$, with
$v(\sigma)$ histogram $\{0:32,1:32,2:1\}$ (S1329 confirmed at $4+1$ qubits).

| $\varphi_1$ | tried (depth $\ge3$) | liftable | depth-4 liftable | depth-4 lifts not of graph form |
|---|---|---|---|---|
| $1$ | $40$ | $8$ | $8$ (the $0/1$ ones, $32$ 4-tuples each) | $0$ |
| $i$ | $192$ | $48$ | $16$ ($0/1$ and $i\cdot0/1$) | $0$ |
| $-1$ | $40$ | $16$ | $16$ ($\pm0/1$) | $0$ |
| $-i$ | $192$ | $48$ | $16$ | $0$ |

Every tried/liftable count and every per-vector 4-tuple count agrees with route 36's log
`logs/r29_36_lift.log` (its "hits"). The $32$ depth-3 liftable vectors per $\varphi_1=\pm i$
are exactly the $\mathbf 1_A+\varphi_1\mathbf 1_B$ of the log, and none of their lifts is of
graph form (either both slices are $1$ at some point, or the two slices are separated by a
non-affine cell boundary, e.g. $\mathbf 1_{C_{10}}$, $\mathbf 1_{C_{11}}$ differ in $q_2$).

**Gap found and closed (depth 4).** "Lossless" (S1321) means $\chi(\tilde t)=\chi(c)$; the
relevant question for S0925 is whether the lifted 4-dimensional span is rank-attaining for
$\tilde t$, i.e. $\chi(\tilde t)=4$, which losslessness does not decide when $\chi(c)\le3$
(S1320(2) would still give that span depth $\ge e^{\min}(V_4,c)$). Route 36 only bounded
$\chi(c)$. The graph-form test closes this at depth $4$: every depth-4 lift is a Clifford image
of $|0\rangle c_0$, so $\chi(\tilde t)=\chi(c)\le3$; such lifts are lossless (trivially) but
their lifted spans are not rank-attaining. The card's "so none is lossless" is literally false
and was replaced (Section 9). **Depth 3 stays open:** for the non-graph lifts of
$\mathbf 1_A+i\mathbf 1_B$, $\chi(\tilde t)$ on $5$ qubits is not decided; $\chi(\tilde t)=4$
would give a depth-$\ge3$ rank-attaining span of a $0/1$ target of rank $4$ on $5$ qubits
(compare S0589: depth $\le2$ on $\le4$ qubits).

**Rank log** `logs/r29_36_rank_1i.log` (rank-3 search for $(1,i,1+i,1+i)$): $36720$ rays,
"rank$\le$2 pairs: 0", last line "progress 8000 hits 0", no "done" line. The run is
**unfinished** (stopped or still running at $8000$ of $36720$ choices of $r_1$, no rank-3 hit
so far); $\chi((1,i,1+i,1+i))\in\{3,4\}$ stays undecided.

**Verdict S1325: Correct after fixes** (Statement wording, Section 9).

## 7. S1326 (product lifts of two-strand chains)

Read `scripts/r29_36_pairs.py` and `logs/r29_36_pairs_L3.log` (not re-run: this harness only
lets me run `r29_46_*` scripts, and a wrapper would not be independent). Logic checked: a
product lift $\tilde s_l=f_l\otimes s_l$, $f_l\in\{|0\rangle,|1\rangle,|0\rangle+\rho_l|1\rangle\}$,
exists iff the coefficient vectors $\alpha,\gamma$ of $a,b$ have $\gamma_l/\alpha_l\in\mu_4$
where both are nonzero; $\Phi(f_l\otimes s_l)=(1+\varphi_1\rho_l)s_l$ dies iff
$\rho_l=-1/\varphi_1$, which gives a zero coefficient of $c$ (skipped either way); a zero
coefficient puts $c$ in an $(M-1)$-dimensional stabilizer span, so $\chi(c)<M$. Depth is
$\ell(L_V/L_S)-\ell(L_V/(L_S+Rc))$, the order of $c$, i.e. $e^{\min}(V,c)$. Log at $L=3$:
seeds 1, 2: $1023$, $325$ vectors; $1568$, $480$ full pairs; all depth $7$; UB at most $8$ and
$6$; "UB $\ge M$: 0". Matches the card. The $L=1,2$ numbers were run in the foreground and
have no log; taken from the route file.

**Coverage.** The script loops over unordered pairs $i<j$ of the enumerated vectors: $a=b$
and $a=0$ or $b=0$ are not tested, but then $c$ is a multiple of one $0/1$ vector of $V$ and
$\chi(c)\le2L+2=(M+2)/2$ by S0921 (refereed), so the Statement's bound still holds. Swapped
pairs are covered by $\mu_4$-scaling. Compatibility is a floating test on dyadic Gaussian
values (exact in practice); the $0/1$ enumeration is route 16's (caveat as in S0924).

**Overclaim in the Description.** "so none is lossless and none threatens S0925": the first
half is right, the second is not established. A product lift $\tilde t$ lies in the
$M$-dimensional product span $\tilde V$, and $e^{\min}(\tilde V,\tilde t)\ge
e^{\min}(V,c)=a_{\max}-1$ by S1320(2) regardless of ranks; $\tilde V$ is rank-attaining iff
$\chi(\tilde t)=M$, and only $\chi(\tilde t)\le\chi(a)+\chi(b)\le M+2$ is known. So whether a
product lift is a deep rank-attaining span of a $0/1$ target (a threat to S0925, not to
S1322) is open. Description corrected; `uses` gains S0921, S0924 (the UB is route 16's).
**Verdict S1326: Correct after fixes** (Statement: "pair" made "pair $a\ne b$ of nonzero"
with the remaining cases attributed to S0921; Description).

## 8. S1328 (no class-growth law, no carry inheritance)

**Computed** (`uv run --with numpy python scripts/r29_46_checks.py s1328`):
`2a == s1 + s2 + 2 s3: True`; `g = varpi^2 b = [1j, 1j, 2j]`, `v(g) = [0, 0, 2]`;
`top carry c_1 = (s1+s2)/2: value at 1111 = -1.0, values [-1.0, 0.0, 1.0], c_1 == a - s3: True`;
sieve on $n_0=4$: `2 t2 == 1_odd + (-1)^e2 1_odd: True`, `4 t2 x t2 == sum of the 4 products:
True`, `g = varpi^4/4 = -1, v = 0`, so $J_0$ is all four pieces and the class profile is
$(4,4,4,4)$. Part (2) and the profile are right; $V_2^{\otimes m}$ rigid for all $m$ is S0125.

**Error in the "Hence" clause of (1).** It says there are no $c\ge1,\delta>0$ with
$|W_{j+c}|\ge(1+\delta)|W_j|$ for all $j$ with $j+c<e$ in every rank-attaining decomposition
of every $0/1$ target. The only rank-attaining witness is $m=2$ ($e=4$), where the condition
is vacuous for $c\ge4$. Rank attainment of $t_2^{\otimes m}$ for $m\ge3$ is open (S0134). So
only $c\le3$ is refuted. Statement corrected (Section 9). The Description's "same holds for
$V_4^{\otimes m}$" concerns the class profile only: $V_4^{\otimes m}$ is not a rank-attaining
span of $\mathbf 1_{C_{00}}^{\otimes m}$ at $m=1$ ($\chi\le3$, S0589); noted there.
**Verdict S1328: Correct after fixes.**

## 9. S1330 (question) and the list of edits applied

**S1330** is well-posed: such $c$ exist (S0381 with $t_0=t_L$, S0663, $e^{\min}=8$, $c\in L_V$
since $V$ is its span), and a yes is automatically lossless ($\le14$ terms, $\chi\ge\chi(c)$).
Stays `stated`; History notes that for S0925 (not for $A_{01}$) a lift with
$\chi(\tilde t)=14$ already suffices even when $\chi(c)<14$, by S1320(2).

**Edits applied in `cards-36/`** (old and new Statement text also in each card's History):
- S1320: status refereed, referee; Evidence: exhaustive check and the $\sigma=i^a\varpi^h$ remark.
- S1321: title "graph lifts" to "unit-scalar lifts"; Description: naming, lattice-maximal
  transfer, "for every $L$" to "for infinitely many $L$"; related +S0169, S1327, S1329.
- S1322: Description: equivalence with $A_{01}(M)\le C\log_2M$, evidence sentence; related.
- S1323: Description contrapositive wording. S1324: Description $k=1$ remark; related +S0373.
- S1325 Statement. Old: "(depth $3$; the first lift found is always a product lift by
  $(|0\rangle\pm|1\rangle)\otimes s_l$). The trivial ones have $\chi\le3$ ([[S0589]]), so none
  is lossless;". New: "(depth $3$; each has a product lift $\tilde s_l=f_l\otimes s_l$). The
  trivial ones have $\chi(c)\le3$ ([[S0589]]) and each of their lifts is a Clifford image
  $\tilde t(x,y)=c_0(x)[y=h(x)]$ of $|0\rangle c_0$ ($c_0$ a $0/1$ vector, $h$ affine or
  constant), so $\chi(\tilde t)=\chi(c)\le3<4$ and no lifted span is rank-attaining;".
  Description: rank-log status, sufficiency remark. Evidence: route 46 run.
- S1326 Statement. Old: "for every pair of $0/1$ vectors $a,b\in V$". New: "for every pair of
  distinct nonzero $0/1$ vectors $a\ne b$ of $V$ (as enumerated by route 16's search,
  [[S0924]])", and appended "(For $a=b$, $a=0$ or $b=0$, $c$ is a multiple of one $0/1$
  vector of $V$ and $\chi(c)\le(M+2)/2$ by [[S0921]].)". Description: S0925 overclaim removed.
  `uses` +S0921, S0924.
- S1327 Statement. Old: "with $\Lambda_l:A_l\to\mathbb F_2^k$ affine and
  $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$". New: "with $\Lambda_l:A_l\to\mathbb F_2^k$
  affine, $\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$, and
  $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$". Description: relation to unit-scalar lifts.
- S1328 Statement. Old: "Hence there are no constants $c\ge1$, $\delta>0$ such that
  $|W_{j+c}|\ge(1+\delta)|W_j|$ for all $j$ with $j+c<e$, in every rank-attaining
  decomposition of every $0/1$ target." New: "Hence for $c\in\{1,2,3\}$ and every $\delta>0$
  it is false that $|W_{j+c}|\ge(1+\delta)|W_j|$ for all $j$ with $j+c<e$ in every
  rank-attaining decomposition in tower normal form ([[S0169]]) of every $0/1$ target; for a
  given larger $c$ the same follows once $t_2^{\otimes m}$ is rank-attaining in
  $V_2^{\otimes m}$ for some $m>c/2$ ([[S0134]], open for $m\ge3$)." `uses` +S0169.
- S1329, S1330: referee and History only.

The route file `36-unit-tower-growth.md` was not edited (other route's file). Its Refuted 2.1
("(G) refuted as stated") should be read with the S1328 correction; its 3.3 and 3.4 phrases
"none is lossless" / "none threatens S0925" with Sections 6 and 7 here.

## 10. Commands and outputs

- `uv run --with numpy python scripts/r29_46_checks.py counts`: `N=1 rays=6`, `N=2 rays=60`,
  `N=3 rays=1080`, `N=4 rays=36720`.
- `uv run --with numpy python scripts/r29_46_checks.py contract` (ran about 3 min, moved to
  the background by the harness; output read from its task file):
  `n=2 k=2: 2203200 contractions, zero 183600, bad 0, v(sigma) histogram {0: 498096, 1: 520128,
  2: 751392, 3: 200448, 4: 49536}`; `n=3 k=1: 220320 contractions, zero 6480, bad 0, ...
  {0: 120240, 1: 48960, 2: 44640}`; `n=1 k=3: 39657600 contractions, zero 6940080, bad 0, ...
  {0: ..., 6: 31744}`. "bad" counts images that are not $0$ or $i^a\varpi^h$ times a ray.
- `uv run --with numpy python scripts/r29_46_checks.py menu3`: `33 lifts` with histograms
  `{0: 8, 1: 8, 2: 17}` (2-flat piece) and `{0: 16, 1: 16, 2: 1}` (full support), for each
  $\varphi_1\in\{1,i,-1,-i\}$.
- `uv run --with numpy python scripts/r29_46_checks.py s1328`: outputs quoted in Section 8.
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6
  scripts/r29_46_v4lift.py 3 > attacks/round29-depth/logs/r29_46_v4lift.log 2>&1 &`
  (peak RSS 0.24 GiB): table in Section 6; every depth-3 line has `product-type>=1`, every
  depth-4 line has `non-graph-form t~=0`.
- Read only: `logs/r29_36_lift.log` (counts agree), `logs/r29_36_pairs_L3.log`,
  `logs/r29_36_rank_1i.log` (unfinished at 8000/36720, no hit).

## Hand-back

1. **No card is Wrong.** S1320 (contraction lemma), S1323, S1324, S1329 Correct; S1321,
   S1325, S1326, S1327, S1328 Correct after fixes, applied in `cards-36/` with old and new
   Statements recorded (Section 9). S1322, S1330 well-posed, `stated` (referee pointer
   added). Nine cards set `refereed`.
2. **S1320 bookkeeping.** Unnormalised conventions (S0100) throughout; the scalar is
   $\sigma=i^a\varpi^h$, $h\ge0$, so $\Phi(L_S(V))\subseteq L_S(\Phi V)$ and $e^{\min}$
   cannot rise; it can drop ($\Phi((|0\rangle+|1\rangle)a)=2a$). Exhaustive check on 4
   qubits, $4.2\cdot10^7$ contractions, no exception.
3. **S1322 is not new:** it is equivalent (same $C$) to $A_{01}(M)\le C\log_2M$ (k = 0 one way,
   S1320(3) the other). The reductions S1323, S1324 are right; S1324 gives S0627 with every
   $\theta>0$.
4. **Losslessness is sufficient, not necessary.** For S0925 the question is
   $\chi(\tilde t)=\dim\tilde V$ for the lifted span (S1320(2) gives its depth regardless).
   Route 36 bounded only $\chi(c)$. Closed here for $V_4$ at depth 4 (all lifts are Clifford
   images of $|0\rangle c_0$, $\chi\le3$); open for the depth-3 $V_4$ lifts and for the product
   lifts of S1326 ($\chi(\tilde t)\le M+2$ only). Card wording fixed accordingly.
5. **S1328:** (G) is refuted only for $c\le3$ (the one rank-attaining witness has $e=4$);
   larger $c$ waits on S0134. Carry value $-1$ confirmed.
6. **S1325 reproduced independently**: menus by brute force (65 each), all counts equal to
   route 36's log. The rank-3 search for $(1,i,1+i,1+i)$ did not finish (8000/36720, no hit).
7. **S1327** needed $\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$. "Graph lift" (S1327)
   and $\sigma=1$ lift (S1321) differ in general; S1321's title now says "unit-scalar".
8. Ids: S1320 to S1330 free, all cited ids exist; my block S1520 to S1539 unused.
