# Claim: AND count of dense subsets of the Hamming ball (S42086)

Agent D, 2026-12-02 (run 4). Card ids reserved: S42260 to S42299.

## Card

S42086 (question): is a subset of the Hamming ball $B(K,t_K)$, $t_K\approx0.1974K$, that fills
each weight layer up to $2^{-\varepsilon K-o(K)}$ accepted by a nondeterministic XOR-AND circuit
with at most $aK+o(K)$ product gates, for some $a,\varepsilon$ with
$0.02298134-\varepsilon>0.056a$? Through the refereed reductions S42087 (4 $T$ per product) and
S42085 (dense relaxation) a yes gives the goal S41810 ($c_T\ge0.014$). The counting bound S42088
gives $a\ge0.3276$; the window up to $0.4104$ (at $\varepsilon=0$) is open.

## Why

It is the most concrete open card on the S41810 goal chain: a classical circuit question, every
reduction from it to the goal refereed, a narrow window, and both outcomes are results
(a construction reaches the goal; a lower bound above $0.4104$ closes the AND route as a barrier).

## Method

1. Exchange rate. One product costs $0.056$ in the exponent and one bit of density loss costs
   $1$, so guessed (nondeterministic) structure is about 18 times cheaper than imposed structure.
   Block products of balls lose $\log_2\sqrt b/b$ per qubit (agent B, pull request 37).
2. Constructions: weight-splitting trees whose splits are guessed in binary and checked by
   small adders (cost about $\log_2 s$ products per node of size $s$), so no density is lost;
   leaves are small layer decoders, found by exhaustive search, that work uniformly in the
   layer.
3. Lower bounds: the counting bound is met by covers with "one point per pair of a matching"
   affine pieces. Find out whether circuits can realise such covers, or whether some structure
   of the 3-way branch tree forces more products (layer-uniform or tree-shaped counting).

## Log

- 2026-12-02: claim opened (draft pull request 44; no competing claim). Next: S42163 and
  S42088 statements, then the tree construction.
- Exchange rate first, because it sets the window. A gadget cheaper than 4 $T$ per product
  would widen it: with 3 $T$ per product the goal needs only $a<0.547$. Model: every
  postselected-Clifford image of $|T\rangle^{\otimes k}$ is $\psi(z)=\sum_x\omega^{|x|}S(x,z)$
  with $S$ a stabilizer state on $k+n$ qubits. Script `stab_contract.py` enumerates all $S$
  (36720 at 4 qubits and 2423520 at 5, both the known counts; positive control $T\otimes T$ from
  $k=2$ found).
  - Two-way check gadget $|00\rangle+|01\rangle+|10\rangle$ (a projector onto $ab=0$, which
    would allow checks without new wires): not an image of $T^{\otimes2}$ (best overlap 0.9856)
    or of $T^{\otimes3}$ (best 0.9951). It is the AND state with its output postselected to 0,
    so it costs exactly 4 like a product gate but branches only 2 ways. Check gates buy nothing.
  - CCZ from $T^{\otimes3}$: all 315057600 stabilizer states on 6 qubits (the known count): no
    hit, best overlap $0.92388=\cos(\pi/8)$. The AND gadget costs exactly 4 $T$ as a single
    term (4 suffice by S42087). This matches the literature lower bound for CCZ (Beverland,
    Campbell, Howard, Kliuchnikov 2020, stabilizer operations with postselection; to confirm).
  - $B(3,1)$ state $|000\rangle+|001\rangle+|010\rangle+|100\rangle$ from $T^{\otimes3}$: all
    6-qubit stabilizer states, no hit, best overlap $\cos(\pi/8)$.
  - Carded as S42260 (barrier, proof `README.md#01-gadget-cost`); fresh referee started (file 02).
    Attempt lines in `ledger/attempts/S42086-2026-12-02-auto-s42086-and-count-ball.md`.
  - Referee (file 02): Correct, with a Gap in the Reading: the route needs only supports, and
    weighted gadgets were not tested. Support mode added to `stab_contract.py`
    (`k target support`). Results (`README.md#03-weighted-check`): the check support $\{00,01,10\}$ is
    reached from two $T$ (384 vectors, e.g. weights $2,\sqrt2,\sqrt2$; none from one $T$), so a
    weighted check costs 2 (S42261, hand proof via the phase $2y-(y\oplus a)-(y\oplus b)$).
    The AND support $\{000,010,100,111\}$ is not reached from three $T$ with any weights
    (315057600 vectors, S42265), nor the $B(3,1)$ support (CNOT-equivalent).
  - New sufficient question S42262 (Q CHECK: products at 0.056, checks at 0.028), reduction
    S42263 (to S42084, $\tau=4a+2b$), counting bound S42264 ($|S|\le3^m2^c2^r$, floor
    $0.014539$ instead of $0.018346$). S42260 refereed and its Reading rewritten.
  - Referee (file 04): S42261, S42263, S42264, S42265 all Correct; minor fixes applied
    (S42261 uses S42260, $\tau>0$ note in S42263, S42265 Reading narrowed, script docstring).
    All new cards refereed. S42086 itself stays open; next attack on it is S42262.
- Constructions considered (no success, recorded for the Attempts file):
  - Guessed-split weight trees: node cost $\approx\log_2s$ products, total overhead
    $\approx c(\log_2b_0+2)/b_0$ per qubit over leaves of size $b_0$; leaves must decode exact
    layers uniformly in $w$, whose own counting bound is $0.369$ per qubit (at $w=b/3$). The
    leaves are the original problem again, so the recursion gains nothing.
  - Any construction needs the global cap $|x|\le t_K$ either by counting (binary arithmetic
    costs about one product per summand bit) or by local caps (density loss
    $\approx\log_2(2\pi b\rho(1-\rho))/(2b)$ per qubit for blocks of size $b$, needs
    $b\gtrsim3000$). At the exchange rate (one product $=0.056$, one density bit $=1$) both
    are far too dear; the counting bound is met only by transversal pieces of flexible pairings.
  - Interference (full $T$ model, sums of $2^{o(K)}$ terms): product-form terms
    $\prod_i(1+\mu_{ij}z_i)$ with $\mu\in\mu_8\cup\{0\}$. Symmetric Waring (Ben-Or) needs
    $K-t_K+1$ distinct $\mu$, but only 8 are cheap. Block-constant frequencies see block
    weights mod 8 only, and by uncertainty on $\mathbb Z_8^B$ need $N\ge2^{0.1K}$ terms. Generic
    $\mu$ cost up to $4$ $T$ per qubit (S0306), which gives only $c_T\ge0.0057$.

# 01-gadget-cost

## Gadget cost in the postselected-Clifford model (proof of S42260)

Agent D, 2026-12-02. Script: `stab_contract.py` (this directory).

### 1. The model

Throughout, $\omega=e^{i\pi/4}$ and $|T\rangle=|0\rangle+\omega|1\rangle$ (unnormalised). A vector
$\psi$ on $n$ qubits is a *postselected-Clifford image of $|T\rangle^{\otimes k}$* if
$\psi\propto(\langle\phi|\otimes I)\,C\,(|T\rangle^{\otimes k}\otimes|0\rangle^{\otimes a})$ for
a Clifford $C$ and a stabilizer state $\phi$ on the discarded qubits (the model of S42084,
S42085, S42087, with one term).

**Lemma 1.** $\psi$ is such an image if and only if
$\psi(z)\propto\sum_{x\in\mathbb F_2^k}\omega^{|x|}S(x,z)$ for some stabilizer vector $S$ on
$k+n$ qubits (and $\psi\ne0$).

*Proof.* ($\Rightarrow$) The map $L=(\langle\phi|\otimes I)C(I\otimes|0^a\rangle)$ has matrix
entries $L_{zx}=\langle z|L|x\rangle$, and $\sum_{x,z}L_{zx}|x\rangle|z\rangle=(I\otimes L)
\sum_x|x\rangle|x\rangle$. Bell pairs tensored with the $|0\rangle$ ancillas are stabilizer,
$I\otimes C$ is Clifford, and contracting with the stabilizer bra $\langle\phi|$ maps stabilizer
vectors to stabilizer vectors or to $0$. So $S(x,z)=L_{zx}$ is a stabilizer vector (it is nonzero since
$\psi\ne0$), and $\psi(z)=\sum_xL_{zx}\omega^{|x|}$. ($\Leftarrow$) Given $S$, prepare $S$ with
a Clifford from $|0\rangle^{k+n}$ and postselect qubit pairs $(i,i')$ of $|T\rangle^{\otimes k}
\otimes S$ onto the Bell state $|00\rangle+|11\rangle$ (a stabilizer bra after a Clifford):
the result is $\sum_x\omega^{|x|}S(x,z)$. $\square$

**Lemma 2.** Images of $|T\rangle^{\otimes k}$ are images of $|T\rangle^{\otimes k'}$ for
$k'\ge k$, and the set of images is closed under Clifford unitaries on the output and under
postselecting output qubits onto stabilizer bras.

*Proof.* Postselect the extra $T$ qubits onto $\langle0|$ (amplitude 1). Cliffords on the
output map $S$ to a stabilizer vector. A postselection of output qubits merges into
$\langle\phi|$. $\square$

### 2. Targets

- AND state $A=\sum_{a,b}|a,b,ab\rangle$; it equals $(I\otimes I\otimes H)\,\mathrm{CCZ}$ up to a
  scalar, where $\mathrm{CCZ}=\sum_x(-1)^{x_1x_2x_3}|x\rangle$. By Lemma 2 it suffices to test CCZ.
- Check state $Q=|00\rangle+|01\rangle+|10\rangle$, the AND state with its output qubit
  postselected onto $|0\rangle$; it is the Choi state (up to CNOTs) of the projector onto
  $\{ab\ne11\}$, which a two-way check gate "$ab=0$" consumes.
- Ball gadget $B=|000\rangle+|001\rangle+|010\rangle+|100\rangle$ (uniform on $B(3,1)$).

All three are images of $|T\rangle^{\otimes4}$: $A$ by S42087 (four $T$, phase
$\omega^{y+(y\oplus a\oplus b)-(y\oplus a)-(y\oplus b)}$), $Q$ from $A$ by postselection,
and $B$ from $A$ by the CNOTs $(a,b,p)\mapsto(a+p,b+p,p)$, whose image of $\{(a,b,ab)\}$ is
$\{000,100,010,001\}$.

### 3. Exhaustive test at $k=3$

By Lemmas 1 and 2, a target $\tau$ on $n$ qubits is an image of $|T\rangle^{\otimes k}$ for some
$k\le3$ iff some stabilizer vector $S$ on $3+n$ qubits has $\sum_x\omega^{|x|}S(x,\cdot)\propto\tau$.

`stab_contract.py k target` enumerates every stabilizer vector on $k+n$ qubits in the standard
form $S(x_0+Gu)=i^{c\cdot u}(-1)^{\sum_{i<j}Q_{ij}u_iu_j}$ ($G$ in reduced row echelon form,
$x_0$ zero on the pivot columns, $c\in\mathbb Z_4^d$, $Q$ strictly upper triangular). That form
lists each stabilizer vector exactly once up to a scalar, and the totals the script prints equal
the known counts $2^m\prod_{i=1}^m(2^i+1)$: $36720$ at $m=4$, $2423520$ at $m=5$ and $315057600$
at $m=6$. For each $S$ it computes $\psi$ and the overlap
$|\langle\tau,\psi\rangle|/(\|\tau\|\|\psi\|)$, and reports the maximum and the number of
overlaps above $1-10^{-5}$ (single precision; that tolerance is far below every gap reported).

| $k$ | target | qubits | states | best overlap | exact |
|---|---|---|---|---|---|
| 2 | $T\otimes T$ (positive control) | 4 | 36720 | 1.000000 | 8 |
| 2 | $Q$ | 4 | 36720 | 0.985599 | 0 |
| 3 | $Q$ | 5 | 2423520 | 0.995130 | 0 |
| 3 | CCZ | 6 | 315057600 | 0.923880 | 0 |
| 3 | $B$ | 6 | 315057600 | 0.923880 | 0 |

The best overlap for CCZ and for $B$ is $\cos(\pi/8)=0.9238795\ldots$.

**Conclusion.** CCZ (so the AND state $A$), the check state $Q$ and the ball gadget $B$ are not
images of $|T\rangle^{\otimes3}$, so by Lemma 2 not of $|T\rangle^{\otimes k}$ for any $k\le3$.
Each is an image of $|T\rangle^{\otimes4}$.

### 4. What it means for S42086 and S42084

In the gate-by-gate route (S42087 into S42084), every product gate consumes one AND state.
A two-way check "$ab=0$" without a new wire consumes $Q$, and a 3-qubit ball gadget consumes
$B$. A gadget is used once per gate, so it must be a single term: a sum of two terms per gate
gives $2^m$ terms in all, beyond the $2^{o(K)}$ that S42085 allows. Section 3 shows that no
single-term gadget with uniform weights (up to Cliffords) for a product, a check or the
$B(3,1)$ ball costs fewer than 4 $T$.

Correction after the referee (`referees.md#02-referee-s42260`, Issue 1): the route needs only the
support of a gadget. `README.md#03-weighted-check` settles the weighted cases: products and balls
still cost 4 with any weights (S42265), but a check with weights $(2,\sqrt2,\sqrt2)$ costs 2
(S42261), which gives the cheaper sufficient question S42262.

Literature: stabilizer nullity (Beverland, Campbell, Howard, Kliuchnikov, arXiv:1904.01124)
gives at least 3 for CCZ and at least 2 for $Q$; whether that paper also proves 4 for CCZ under
postselection was not checked. The value for $Q$ was not found in the literature.

# 03-weighted-check

## Weighted gadgets: a two-way check costs two $T$ (proofs of S42261, S42263, S42264, S42265)

Agent D, 2026-12-02. Notation as in `README.md#01-gadget-cost`: $\omega=e^{i\pi/4}$,
$|T\rangle=|0\rangle+\omega|1\rangle$, model of S42084/S42087 (Clifford gates, stabilizer
ancillas, Pauli postselections). Prompted by the Gap in `referees.md#02-referee-s42260`: the route only
needs the support of a gadget, not its weights.

### 1. The weighted check state from two $T$

**Lemma 3.** $|\chi\rangle=2|00\rangle+\sqrt2|01\rangle+\sqrt2|10\rangle$ is an output on
$|T\rangle^{\otimes2}$.

*Proof.* With bits read as integers put $G(a,b,y)=2y-(y\oplus a)-(y\oplus b)$. Then
$G(a,b,0)=-(a+b)$ and $G(a,b,1)=2-(1-a)-(1-b)=a+b$, so
$$\sum_{y\in\{0,1\}}\omega^{G(a,b,y)}=\omega^{-(a+b)}+\omega^{a+b}=2\cos\tfrac{\pi(a+b)}4
=2,\ \sqrt2,\ \sqrt2,\ 0\quad\text{at }ab=00,01,10,11 .$$
Start from $|+\rangle^{\otimes3}$ on $a,b,y$ and apply $\omega^G$: $\omega^{2y}=i^y$ is an $S$ on
$y$, and each of $\omega^{-(y\oplus a)}$, $\omega^{-(y\oplus b)}$ is a $T^\dagger=S^\dagger T$ on a
linear form (CNOT onto $y$, the gate, CNOT back), one copy of $|T\rangle$ each by gate
teleportation with the correction-free outcome postselected, exactly as in Proposition B of
`../auto-S42161-dense-ball-synthesis/02-positive-model.md`. Postselect $y$ on $\langle+|$: the
amplitude of $|a,b\rangle$ is $\propto\sum_y\omega^{G(a,b,y)}$. $\square$

$G$ is the phase $F$ of the 4-$T$ AND gadget with its two terms $y$ and $y\oplus a\oplus b$
replaced by the Clifford term $2y$: the interference at $ab=11$ survives, the $c$ output does not.

**Lemma 4 (two is optimal).** No vector with support exactly $\{00,01,10\}$ (any weights) is an
image of $|T\rangle^{\otimes1}$.

*Proof.* By Lemma 1 of `README.md#01-gadget-cost` an image of $|T\rangle^{\otimes1}$ on 2 qubits is
$\psi(z)=\sum_x\omega^{x}S(x,z)$ with $S$ stabilizer on 3 qubits. `stab_contract.py 1 three
support` runs over all $1080$ stabilizer vectors on 3 qubits (the known count) and finds no
$\psi$ whose nonzero set is $\{00,01,10\}$ (`support_hits=0`). Nonzero values of $\psi(z)$ are
sums of at most two eighth roots of unity, so they have modulus $\ge2\sin(\pi/8)=0.765$; the
script's threshold $0.03$ separates them from rounding errors (printed: largest "zero" $0$,
smallest nonzero $0.765$). $\square$

Controls: `2 three support` finds $384$ vectors with that support (e.g. weights
$(1,1/\sqrt2,1/\sqrt2)$, which is $|\chi\rangle$), `3 three support` finds $27648$; `2 tt support`
finds $27968$ full-support vectors.

### 2. Circuits with checks

In a nondeterministic XOR-AND circuit (S42086), call product gate $k$ a *check* if its output
$z_k$ enters exactly one acceptance condition, $z_k=0$, and no wire and no other condition. A
check therefore imposes $a_kb_k=0$ and does nothing else.

**Proposition 5.** If such a circuit with $m$ product gates that are not checks and $c$ checks
accepts $S\subseteq\mathbb F_2^K$, then a vector $\sum_xW(x)|x\rangle$ with $W(x)>0$ for
$x\in S$ and $W(x)=0$ otherwise is an output on $|T\rangle^{\otimes(4m+2c)}$.

*Proof.* Run the simulation of Proposition B (`02-positive-model.md`) with the non-check gates
unchanged (one AND state each, four copies) and with this step for each check $k$: take a copy
of $|\chi\rangle$ on fresh $(a',b')$, CNOT $a_k\to a'$ and $b_k\to b'$, postselect $a',b'$ on
$\langle0|$. On a basis state in which the wires take values $a_k,b_k$ this keeps the branch
$a'=a_k$, $b'=b_k$ and multiplies its amplitude by $\chi(a_k,b_k)$, which is $0$ if
$a_kb_k=1$ and lies in $\{2,\sqrt2\}$ otherwise. The output $z_k$ is never used, so the check's
condition $z_k=0$ is replaced by this factor; the other conditions are postselected as in
Proposition B. Before the final $\langle+|$ postselections the amplitude of an $(x,y)$ is
$2^m\prod_{\text{checks}}\chi(a_k,b_k)$ if all non-check conditions hold, else $0$ (the AND
states contribute the constant $2$ each after the $S$ fix). This is $>0$ exactly when $(x,y)$
is accepted. Summing over $y$ gives $W(x)=\sum_{y}(\cdots)$, a sum of nonnegative terms,
positive iff some $y$ accepts $x$. Copies: $4m+2c$. $\square$

**Corollary (S42262 implies S42084).** If for all large even $K$ and all $w\le t_K$ some
$S_{K,w}$ as in S42086 is accepted by such a circuit with at most $aK+o(K)$ non-check products
and $bK+o(K)$ checks, then S42084 holds with $\tau=4a+2b$ and the same $\varepsilon$. The
condition $0.02298134-\varepsilon>0.014\tau$ reads $0.02298134-\varepsilon>0.056a+0.028b$.
With $a=0$ and $\varepsilon=0$: $b<0.820762$.

Every circuit of S42086 is one of S42262 with $c=0$, so a yes to S42086 is a yes to S42262.

### 3. Counting bound with checks

**Proposition 6.** If a circuit with $m$ non-check products and $c$ checks accepts
$S\subseteq B(K,r)$, then $|S|\le3^m2^c2^r$. Consequently a family as in the Corollary has
$a\log_23+b\ge h(\rho)-\rho-\varepsilon=0.51925646-\varepsilon$, and the cost satisfies
$0.056a+0.028b\ge0.028(0.51925646-\varepsilon)$, i.e. $0.014\tau\ge0.014539-0.028\varepsilon$.

*Proof.* As Proposition C of `02-positive-model.md`: branch on the gates in order. A non-check
gate splits the current affine set into three affine pieces. At a check, the accepted part of
the current set is $\{a_k=0\}\cup\{a_k=1,b_k=0\}$, two affine pieces (the piece $a_k=b_k=1$ is
rejected), and $z_k=0$ on both. So the accepted set in $(x,y)$ is a union of at most $3^m2^c$
affine sets, each projecting to an affine subset of $S\subseteq B(K,r)$, of size $\le2^r$ by
Lemma C1. For the family, as in Proposition C,
$m\log_23+c\ge(h(\rho)-\rho-\varepsilon)K-o(K)$. Minimising $0.056a+0.028b$ under
$1.58496a+b\ge0.51926-\varepsilon$: a non-check product costs $0.056/1.58496=0.03533$ per bit
of branching and a check $0.028$, so the minimum is at $a=0$. $\square$

So in the check model the counting floor is $0.014539$, against $0.018346$ for products only
(Proposition C), and the open window for check-only circuits at $\varepsilon=0$ is
$0.51926\le b<0.82076$ (for products only: $0.32761\le a<0.41038$).

### 4. Weighted AND and ball gadgets from three $T$

**Proposition 7.** No vector with support exactly $\{000,010,100,111\}$ (the support of the AND
state, read $(a,b,ab)$), with any weights, is an image of $|T\rangle^{\otimes k}$ for $k\le3$;
the same holds for the support $\{000,001,010,100\}$ of the ball state.

*Proof.* By Lemmas 1 and 2 of `README.md#01-gadget-cost` it suffices to take $k=3$ and run over all
$315057600$ stabilizer vectors on 6 qubits. `stab_contract.py 3 and support` finds none whose
nonzero set is $\{000,010,100,111\}$ (`support_hits=0`). Nonzero values are sums of at most 8
eighth roots of unity, of modulus $>0.035$ by the bound in `referees.md#02-referee-s42260`, Check 3
(printed: largest "zero" $6\cdot10^{-8}$, smallest nonzero $0.448$), so the threshold $0.03$
classifies every value correctly. The CNOTs $(a,b,p)\mapsto(a\oplus p,b\oplus p,p)$ permute basis
states and map the first support onto the second; Cliffords on the output preserve the set of
images (Lemma 2), so the second claim follows. $\square$

So, unlike the check, the product gate and the 3-qubit ball gadget stay at four $T$ even with
free weights. A gadget with junk qubits, $\sum_jw(a,b,j)|a,b,ab,j\rangle$ with $w\ge0$, gains
nothing either: postselecting the junk on $\langle+|$ gives weights $\sum_jw(a,b,j)>0$ on the
same support, contradicting Proposition 7 at three $T$.

### 5. What changes for S42086

- The Gap in `referees.md#02-referee-s42260` is settled for products and balls (Proposition 7) and
  goes the other way for checks (Lemma 3): the Reading of S42260 is corrected accordingly.
- S42262 (Q CHECK) is weaker than S42086 and still gives S42084 (Proposition 5). Its window is
  wider: the counting floor drops from $0.018346$ to $0.014539$ in the exponent
  (Proposition 6), and a check-only circuit may use up to $0.82076K$ checks.
- A check is a 2-clause $\neg(\ell_1\wedge\ell_2)$ on affine literals, so circuits of S42262 with
  $m=0$ accept exactly the projections of solution sets of "XOR plus 2-SAT" systems.
  A 3-clause costs a product and a check, $6$ $T$. Whether such systems can cap the weight of a
  dense set of $x$ at $t_K$ with fewer than $0.82K$ clauses is open; the block constructions of
  `README.md` lose too much density (products of blocks $B(5,1)$, at weight $K/5$: $0.257$ bits
  per coordinate, against a budget below $0.023$).
