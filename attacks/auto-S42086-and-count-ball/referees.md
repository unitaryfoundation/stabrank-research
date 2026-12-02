# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42260

## Referee report on S42260

Fresh-context referee, 2026-12-02. Card `ledger/cards/S42260-AND-check-and-ball-gadgets-need-four-T-states.md`.

### Scope

Read in full: the card, the proof file `README.md#01-gadget-cost`, the script `stab_contract.py`; for
context the cards S42084 (via S42085), S42085, S42086, S42087. The script runs were not repeated
by me (no shell); I take the five printed lines given in the brief as the output and check that
the script computes what the proof says it computes, and that those numbers prove the
Statement. All algebra below was redone by hand.

### Check 1: Lemmas 1 and 2

**Lemma 1, ($\Rightarrow$).** Let $L=(\langle\phi|\otimes I)C(I\otimes|0^a\rangle)$, a linear
map from $k$ qubits to $n$ qubits; then $\psi=L|T\rangle^{\otimes k}$, so
$\psi(z)=\sum_x\omega^{|x|}L_{zx}$ with $L_{zx}=\langle z|L|x\rangle$. The vector
$\sum_{x,z}L_{zx}|x\rangle|z\rangle=(I\otimes L)\sum_x|x\rangle|x\rangle
=(I\otimes\langle\phi|\otimes I)(I\otimes C)(\sum_x|x\rangle|x\rangle\otimes|0^a\rangle)$.
The argument of the bra is a stabilizer vector (Bell pairs, $|0\rangle$ ancillas, Clifford), and
contracting a stabilizer vector with a stabilizer bra on a subset of its qubits gives a
stabilizer vector or $0$ (map $\phi$ to $|0\cdots0\rangle$ by a Clifford, then project onto
$\langle0|$ qubit by qubit; each such projection of a stabilizer vector is stabilizer or $0$).
It is $0$ only if $L=0$, which forces $\psi=0$. So $S(x,z):=L_{zx}$ works. The proof file says
"projecting onto $|0\rangle$ ancillas"; the ancillas are inputs, not projections, but the
conclusion is unaffected (minor wording).

**Lemma 1, ($\Leftarrow$).** Prepare $S$ by a Clifford on $k+n$ fresh qubits and postselect each
pair (T-qubit $i$, $x$-qubit $i$ of $S$) onto $\sum_y|yy\rangle$. Since
$\sum_y\langle yy|$ has real coefficients there is no conjugation:
$\langle\Phi|^{\otimes k}(\sum_x\omega^{|x|}|x\rangle\otimes\sum_{x',z}S(x',z)|x'\rangle|z\rangle)
=\sum_z(\sum_x\omega^{|x|}S(x,z))|z\rangle$. The Bell bras form one stabilizer bra on $2k$
qubits, and a qubit permutation (Clifford) puts the output qubits last, so this is the card's
model with $a=k+n$. Correct.

**Conventions.** Both directions use the bilinear contraction $\sum_x\omega^{|x|}S(x,z)$, and the
script uses the same one (no conjugate on $S$, $\omega=e^{i\pi/4}$, `tx[x]` $=\omega^{|x|}$).
Even a conjugation mismatch would be harmless here: the set of stabilizer vectors is closed under
complex conjugation and all three targets are real, so the image set for $\bar\omega$ is the
conjugate of the one for $\omega$ and contains a real target iff the other does. The $x$/$z$
ordering is discussed under Check 2.

**Lemma 2.** $\langle0|T\rangle=1$, so postselecting extra $T$ qubits on $\langle0|$ is free:
images of $|T\rangle^{\otimes k}$ are images of $|T\rangle^{\otimes k'}$, $k'\ge k$. A Clifford
$U$ on the output replaces $S$ by $(I\otimes U)S$, still stabilizer. Correct. Used implicitly
as well: postselecting an output qubit onto a stabilizer bra keeps one in the model (it merges
into $\langle\phi|$), which is how $Q$ is obtained from $A$.

**Breadth of the model.** S42087 phrases its circuits with Pauli postselections and
mid-circuit stabilizer ancillas. A Pauli projector $(I+P)/2$ equals
$V^\dagger(|0\rangle\langle0|\otimes I)V$ for a Clifford $V$, i.e. postselect a qubit on
$\langle0|$ and re-prepare a fresh $|0\rangle$; fresh ancillas move to the start and
postselections to the end. So that model coincides with the card's, and the barrier applies to it.

### Check 2: Enumeration of stabilizer vectors

**Form.** By Dehaene-De Moor, every stabilizer vector on $m$ qubits is, up to a scalar,
$\sum_{u\in\mathbb F_2^d}i^{l\cdot u}(-1)^{q(u)}|x_0+Gu\rangle$ with $x_0+\mathrm{span}(G)$ an
affine subspace, $l\in\mathbb F_2^d$ and $q$ a quadratic form. Writing
$q(u)=\sum_iQ_{ii}u_i+\sum_{i<j}Q_{ij}u_iu_j$ and $(-1)^{Q_{ii}u_i}=i^{2Q_{ii}u_i}$, the phase is
$i^{c\cdot u+2\sum_{i<j}Q_{ij}u_iu_j}$ with $c_i=l_i+2Q_{ii}\in\mathbb Z_4$ (all of
$\mathbb Z_4$ reached) and $Q$ strictly upper triangular. The class of such $\mathbb Z_4$-valued
functions is invariant under affine changes of $u$ (substituting $u_i\mapsto u_i+u_j-2u_iu_j$
keeps the form, since $2\cdot2u_iu_ju_k\equiv0$), so fixing the RREF parametrisation loses
nothing. Conversely every such vector is a stabilizer vector.

**Injectivity.** The affine subspace is determined by the support, and the RREF basis together
with the representative $x_0$ vanishing on the pivot columns is unique. On a fixed support the
amplitude at $x_0$ is $1$, and $f(e_i)=c_i$, $f(e_i+e_j)=c_i+c_j+2Q_{ij}$ (mod 4) recover
$(c,Q)$; so distinct parameters give non-proportional vectors.

**Counts.** The number of vectors is
$\sum_{d}N_{m,d}\,4^d2^{\binom d2}$ ($N_{m,d}$ affine subspaces of dimension $d$), which I
checked equals $2^m\prod_{i=1}^m(2^i+1)$ at $m=1$ ($2+4=6$) and $m=2$ ($4+24+32=60$); the general
identity is the standard count. The closed form gives $16\cdot3\cdot5\cdot9\cdot17=36720$,
$32\cdot3\cdot5\cdot9\cdot17\cdot33=2423520$ and $64\cdot3\cdot5\cdot9\cdot17\cdot33\cdot65
=315057600$, matching the printed totals at $m=4,5,6$. Together with injectivity and the
correctness of the code below, the enumeration is exactly the set of stabilizer rays.

**Code, `subspaces`.** For pivots $p_0<\dots<p_{d-1}$, row $r$ has $1$ at $p_r$, zeros at the
other pivots and left of $p_r$, free bits at non-pivot columns $j>p_r$: exactly RREF. The offset
ranges over all bit patterns on non-pivot columns. Correct.

**Code, `states`.** `U` lists $\mathbb F_2^d$; `idx` $=((UG+x_0)\bmod2)\cdot$`pw` with
`pw` $=2^{m-1-j}$ for column $j$, so qubit $0$ is the most significant bit; distinct $u$ give
distinct indices since $G$ has full row rank. `quad[u,(i,j)]` $=u_iu_j$, `QU` $=2\,Q\cdot$`quad`
mod 4, `CU` $=c\cdot u$ mod 4, `PHASE[e]` $=i^e$. Degenerate cases $d=0,1$ give arrays of shape
$(1,0)$ or $(2,0)$ and the products are the zero arrays of the right shape (checked by hand).

**Chunking.** `step` $=\max(1,2^{18}/4^d)$; the loop takes `Qs[s:s+step]` for
$s=0,\mathrm{step},2\,\mathrm{step},\dots$, which partitions all of `Qs`, and pairs each slice
with all of `Cs` by broadcasting (`CU[:,None,:]+QU[None,slice,:]`, reshaped to rows). No
$(c,Q)$ is skipped or repeated. Memory per block at $m=6$, $d=6$ is $2^{18}\times64$ complex64,
128 MiB.

**Qubit order.** In `main`, `V.reshape(-1, 2^k, 2^n)` splits the index $x\cdot2^n+z$, so $x$ is
the first $k$ qubits (the high bits) and $z$ the last $n$, consistent with `pw`. In any case
the set of all stabilizer vectors is invariant under qubit permutations, `tx` depends only on
$|x|$, and all targets are permutation-symmetric, so no ordering convention can change the
result.

### Check 3: The contraction test and the hit criterion

**Contraction.** `np.einsum("x,sxz->sz", tx, V3)` with `V3[s,x,z]` $=S_s(x,z)$ is
$\psi_s(z)=\sum_x\omega^{|x|}S_s(x,z)$, $x$ the first $k$ qubits. This is Lemma 1's expression.
The overlap $|\langle\tau,\psi\rangle|/\|\psi\|$ with $\tau$ normalised (`psi @ tgt.conj()`)
equals $1$ exactly iff $\psi\propto\tau$ (Cauchy-Schwarz).

**Zero filter.** Rows with $\|\psi\|\le10^{-4}$ are dropped. Every amplitude of an enumerated
$S$ is a power of $i$ on its support, so $\psi(z)$ is a sum of at most $2^k\le8$ eighth roots of
unity. Its real part is $a+b/\sqrt2$ with integers $|a|+|b|\le8$; if nonzero,
$|2a+b\sqrt2|=|4a^2-2b^2|/|2a-b\sqrt2|\ge2/(16+8\sqrt2)>0.07$, and the same holds for the
imaginary part. So a nonzero $\psi$ has norm above $0.035$, and the filter removes exactly the
$\psi=0$ rows (whose computed norm is at most about $10^{-6}$), which Lemma 1 excludes anyway.

**Precision.** Inputs are exact up to complex64 rounding (relative $6\cdot10^{-8}$); each
$\psi(z)$ is a sum of at most 8 unit terms, so an exact hit would print an overlap within about
$10^{-6}$ of 1, above the $1-10^{-5}$ threshold. No exact hit can be missed. The printed maxima
($0.98560$, $0.99513$, $0.92388$) are far below the threshold, so no near miss was mistaken
for a non-hit either; they are not needed for the proof, only `exact_hits=0`. The positive
control `2 tt` finds 8 exact hits; 8 hits are accounted for by hand: the Choi vectors of the
maps $|T\rangle^{\otimes2}\mapsto|T\rangle^{\otimes2}$ given by the qubit swap or not and, on
each qubit, $I$ or $SX$ (note $SX|T\rangle=\omega|T\rangle$), $2\cdot2\cdot2=8$. This
confirms the contraction, the indexing and the hit detector end to end.
The printed CCZ maximum $0.923879563808$ agrees with $\cos(\pi/8)=0.9238795325$ to single
precision.

### Check 4: Targets

**Script targets.** `three` is $[1,1,1,0]$ on $z=00,01,10,11$, i.e. $Q=|00\rangle+|01\rangle+|10\rangle$.
`w3` puts $1$ at indices $0,1,2,4$, i.e. $|000\rangle+|001\rangle+|010\rangle+|100\rangle=B$.
`ccz` is $(-1)^{abc}$. All three as named in the card.

**AND versus CCZ.** $(I\otimes I\otimes H)\sum_{a,b,c}(-1)^{abc}|abc\rangle
=\sum_{a,b}|ab\rangle\otimes\sqrt2\,|ab\rangle$, so $A\propto(I\otimes I\otimes H)\mathrm{CCZ}$
and, $H$ being a Clifford involution, Lemma 2 in both directions makes "$A$ is an image of
$|T\rangle^{\otimes k}$" equivalent to the same for CCZ. Testing CCZ settles $A$.

**$A$ from four $T$** (S42087, redone). $F(a,b,0)=(a\oplus b)-a-b=-2ab$ and
$F(a,b,1)=1+(1-a\oplus b)-(1-a)-(1-b)=a+b-(a\oplus b)=2ab$. Each of the four terms of $F$ is a
$T^{\pm1}$ on a linear form ($T^\dagger\propto S^\dagger T$, one $T$ state each, by postselected
teleportation). From $\sum_{a,b,y}\omega^F|aby\rangle\otimes|+\rangle_c$, apply $CZ(y,c)$ and
postselect $y$ on $\langle+|$: the coefficient of $|abc\rangle$ is
$i^{-ab}+i^{ab}(-1)^c$, i.e. $2\delta_{c,0}$ if $ab=0$ and $-2i\,\delta_{c,1}$ if $ab=1$. An $S$
on $c$ turns $-2i$ into $2$, leaving $2\sum_{a,b}|a,b,ab\rangle$. Correct.

**$Q$ from $A$.** Postselecting the third qubit of $A$ on $\langle0|$ keeps the $ab=0$ terms:
$\sum_{ab=0}|ab\rangle|0\rangle$, i.e. $Q$ on the first two qubits. Correct.

**$B$ from $A$.** $(a,b,p)\mapsto(a\oplus p,b\oplus p,p)$ sends
$000,010,100,111$ to $000,010,100,001$: the support of $B$, uniform weights. Correct.

With Check 2 and 3, the runs `3 three`, `3 ccz`, `3 w3` (exact_hits $=0$) show that $Q$, CCZ
(hence $A$) and $B$ are not images of $|T\rangle^{\otimes3}$, hence by Lemma 2 not of
$|T\rangle^{\otimes k}$ for any $k\le3$ (including $k=0$), with any number of ancillas
(absorbed in Lemma 1). Each is an image of $|T\rangle^{\otimes4}$. The Statement is proved.

### Check 4: Targets

### Check 5: The Reading paragraph

What is fair. (i) A gadget used once per gate must be one term: $s$ terms per gate give
$s^m$ terms with $m=aK$ linear, i.e. $2^{\Theta(K)}$ extra rank, which swamps the
$0.02298K$ budget of S42085 (S42084 allows $2^{\varepsilon K}$ terms, but only with
$\varepsilon<0.023$). (ii) For the uniform gadgets $A$, $Q$, $B$ the costs $4,4,4$ are exact in
the card's model. (iii) A check gate "$ab=0$" implemented exactly as the projector
$I-|11\rangle\langle11|$ has Choi vector $\sum_{ab\ne11}|ab\rangle|ab\rangle$, which is $Q$ up to
CNOTs and a $|00\rangle$ factor; a single-term gadget for that map yields its Choi vector by
Bell postselection, so it costs at least as much as $Q$. Good.

What is overclaimed. The route S42087 into S42084 only needs the right *support*: S42084 asks
for a postselected-Clifford image whose support is a dense subset of the ball, with arbitrary
amplitudes, and S42087 itself already produces non-uniform weights $N(x)$. So a product gate
does not need the uniform $A$; any single-term gadget
$A_w=\sum_{a,b}w_{ab}|a,b,ab\rangle$ with nonzero weights that do not cancel when composed (for
instance $w_{ab}>0$, or any weights that keep the final support dense) would serve, and likewise
$\sum_{ab\ne11}w_{ab}|ab\rangle$ for checks and weighted versions of $B$. The computation tests
only the uniform vectors and their Clifford images. Clifford images include Clifford-phase
reweightings ($w_{ab}\in\{\pm1,\pm i\}$ patterns from diagonal Cliffords), but not weights with
unequal moduli or eighth-root phases, e.g. $w=(1,1,1,\sqrt2)$ or $(1,1,1,\omega)$. Simple
monotones do not exclude these at $k=3$: $A_w$ for any nonzero $w$ has trivial Pauli stabilizer
group (its support $\{000,010,100,111\}$ is not a coset and no $Z$-string is constant on it), so
its stabilizer nullity is $3$, the same as for $A$ itself. Hence the sentences "a product gate
costs exactly 4 $T$", "no single-gate gadget improves the exchange rate $0.056$ per product" and
"the threshold of S42086 stays $a<0.4104$" are not established by this card. They hold for
uniform (equivalently, Clifford-equivalent to uniform) gadgets only.

Also slightly loose: "the threshold of S42086 stays $a<0.4104$" reads as a claim about the
question S42086; the threshold in S42086 is a property of the reduction S42087 and is not
changed by any gadget result. What the card could say is that gate-by-gate gadgets of the tested
kind cannot turn a circuit with $a\ge0.4104$ into a yes for S42084.

Suggested rewording of the Reading (Description is editable): replace "a gadget ... must be one
term ... So a product gate costs exactly 4 $T$ ... no single-gate gadget improves the exchange
rate" by "a one-term gadget with uniform weights (up to Cliffords) costs exactly 4 $T$ for a
product, a two-way check and the $B(3,1)$ ball; weighted gadgets $\sum w_{ab}|a,b,ab\rangle$ with
non-cancelling weights, which the route also accepts, were not tested". A natural follow-up
computation: at $k=3$, enumerate the $315057600$ vectors $\psi$ and test whether any has support
exactly $\{000,010,100,111\}$ up to the output Cliffords that matter (e.g. support test after
each of the few CNOT/$H$ frames), rather than proportionality to $A$.

### Issues

1. Gap (Reading paragraph only, not the Statement): the consequences for S42086/S42084 are
   drawn for uniform gadgets, but the route needs only support; weighted gadgets are not
   excluded. Reword as above.
2. Minor: Lemma 1 ($\Rightarrow$) says "projecting onto $|0\rangle$ ancillas"; the ancillas are
   tensored in, not projected. No effect.
3. Minor: Lemma 2 does not state closure under postselecting output qubits onto stabilizer
   bras, which Section 2 uses for $Q$ from $A$; it is immediate from the definition.
4. Minor: the card's run reports are not reproduced by this referee (no shell); the code paths
   were checked line by line, the totals agree with the closed form, and the positive control
   count 8 agrees with an independent hand count.

The Statement (four $T$ suffice and three do not, for $A$, $Q$, $B$ exactly as defined) is
proved by the proof file and the script. Issue 1 concerns only the Description and should be
fixed by the coordinator; it does not affect the status.

Verdict: Correct

# 04-referee-s42261-s42263-s42264-s42265

## Referee report: S42261, S42263, S42264, S42265

Referee: fresh-context agent, 2026-12-02. Proof files read:
`README.md#03-weighted-check`, `stab_contract.py`; inputs `README.md#01-gadget-cost`,
`referees.md#02-referee-s42260`, card S42260, `../auto-S42161-dense-ball-synthesis/02-positive-model.md`,
cards S42084, S42086, S42087, S42088, S42163.

The script runs were not repeated (no shell). I take the five printed lines of the brief as the
output, and check that the code computes what the proof says and that these numbers prove the
claims. The enumeration (`subspaces`, `states`) was checked line by line in `referees.md#02-referee-s42260`,
Check 2. I reread it and agree: RREF affine subspaces, phases $i^{c\cdot u+2\sum_{i<j}Q_{ij}u_iu_j}$,
each stabilizer ray once. The totals 1080, 36720, 2423520 and 315057600 match
$2^m\prod_{i\le m}(2^i+1)$ at $m=3,4,5,6$ (I recomputed $8\cdot3\cdot5\cdot9=1080$).

### Shared code (`stab_contract.py`, support mode)

**Contraction.** `pw` makes qubit 0 the most significant bit. `V.reshape(-1, 2^k, 2^n)` splits the
index as $x\cdot2^n+z$, so $x$ is the first $k$ qubits. `tx[x]` $=\omega^{|x|}$ and the einsum
gives $\psi(z)=\sum_x\omega^{|x|}S(x,z)$, the form of Lemma 1 of `README.md#01-gadget-cost` (refereed).
$S$ is unnormalised, with entries in $\{0,\pm1,\pm i\}$, so each $\psi(z)$ is a sum of at most $2^k$
eighth roots of unity.

**Target masks.** `supp = abs(tgt) > 0` after normalising, with exact zeros kept.
- `and`: $z\mapsto(a,b,c)=(z\gg2\,\&1,\ z\gg1\,\&1,\ z\&1)$, so $a$ is the high bit. The entry is 1
  iff $c=ab$, so the support is $z\in\{0,2,4,7\}$, i.e. $\{000,010,100,111\}$ in $(a,b,c)$. This is
  the support of $\sum_{a,b}|a,b,ab\rangle$. Correct.
- `three`: $[1,1,1,0]$ on $z=00,01,10,11$, support $\{00,01,10\}$. Correct.
- `tt`: $|T\rangle\otimes|T\rangle$, full support (control only).

**Threshold 0.03.** A nonzero sum $\alpha$ of at most $N$ eighth roots of unity is a nonzero
algebraic integer of $\mathbb Q(\zeta_8)$. Its norm $|\alpha|^2|\sigma_3(\alpha)|^2$, where
$\sigma_3:\omega\mapsto\omega^3$, is a positive integer, and $|\sigma_3(\alpha)|\le N$. So
$|\alpha|\ge1/N$: at least $1/8=0.125$ for $k=3$ and $1/2$ for $k=1$. The elementary bound of
`referees.md#02-referee-s42260` (real or imaginary part $a+b/\sqrt2$ with $|a|+|b|\le8$, hence $\ge0.0366$
when nonzero), which Proposition 7 cites as "$>0.035$", also suffices. For $k=1$ the sharp value
is $|1+\omega^3|=2\cos(3\pi/8)=2\sin(\pi/8)=0.7654$, as Lemma 4 says. Rounding: complex64
inputs, at most 8 unit terms, so the error is about $10^{-6}$, far below 0.03. The printed
`max_zero` ($\le6\cdot10^{-8}$) and `min_nonzero` ($\ge0.448$) agree. So `nz = |psi| > 0.03` is
exactly the nonzero set of the exact $\psi$.

**Hit criterion.** `hit = (nz == supp[None,:]).all(axis=1) & ok` requires the nonzero set to equal
the target support coordinate by coordinate, with no extra nonzeros and no missing ones. The
`& ok` is redundant when the support is nonempty. `support_hits` counts these rows over the whole
enumeration (`total` equals the known counts, so no block is skipped). The pattern sampling
afterwards only prints and does not affect the count. Correct.

**Independent check of the $k=1$ run.** For $k=1$, $\psi(z)=S(0,z)+\omega S(1,z)$. A term
$i^e+\omega i^{e'}$ never vanishes, so $\mathrm{supp}\,\psi$ is the projection to $z$ of the
support of $S$, an affine subspace of $\mathbb F_2^3$. Its image is affine, so it never has 3
elements. This proves `support_hits=0` for `1 three support` by hand.

**CNOT equivalence (S42265).** $(a,b,p)\mapsto(a\oplus p,b\oplus p,p)$ is CNOT $p\to a$ and
CNOT $p\to b$. It is an involutive permutation of basis states. It sends $000,010,100,111$ to
$000,010,100,001$, so a vector with support exactly the second set maps to one with support exactly
the first, and back. By Lemma 2 (Cliffords on the output preserve images) the second claim
follows from the first. Correct.

Minor (code): the docstring still describes only the proportionality test and does not document
the `support` argument. The comment "0 or > 0.07" is true (by the norm bound $\ge1/8$) but is not
the bound the proof cites. No effect.

### S42261

**Phase identity, all eight $(a,b,y)$.** $G=2y-(y\oplus a)-(y\oplus b)$.
$y=0$: $G=-(a+b)$, giving $0,-1,-1,-2$ at $ab=00,01,10,11$.
$y=1$: $G=2-(1-a)-(1-b)=a+b$, giving $0,1,1,2$.
Sums $\omega^{G(a,b,0)}+\omega^{G(a,b,1)}$: $1+1=2$; $\omega^{-1}+\omega=2\cos(\pi/4)=\sqrt2$ (twice);
$\omega^{-2}+\omega^2=-i+i=0$. So the output is $2|00\rangle+\sqrt2|01\rangle+\sqrt2|10\rangle$. Correct.

**Circuit and $T$ count.** $\omega^{2y}=i^y$ is $S$ on $y$. $\omega^{-(y\oplus a)}$: CNOT $a\to y$,
then $T^\dagger=S^\dagger T$ on $y$, then CNOT $a\to y$. Same for $b$. One $T$ each: CNOT the data
qubit onto a fresh $|T\rangle=|0\rangle+\omega|1\rangle$ and postselect it on $\langle0|$. This
keeps $j=q$ and multiplies by $\omega^q$, a correction-free $T$. The postselected teleport qubits
are not touched again, so their postselections move to the end. Starting from $|+\rangle^{\otimes3}$
(from $|0\rangle$ by $H$) and postselecting $y$ on $\langle+|$ gives amplitude
$\propto\sum_y\omega^{G(a,b,y)}$ on $|a,b\rangle$. That is one Clifford, $|0\rangle$ ancillas and one
stabilizer bra on $|T\rangle^{\otimes2}$: the model of S42260. The first claim is proved.
The comparison with $F$ of S42087 is right (the terms $y+(y\oplus a\oplus b)$ become $2y$).

**Lemma 4.** By Lemma 1 (refereed, S42260) an image of $|T\rangle^{\otimes1}$ on 2 qubits has the
contraction form with $S$ on 3 qubits. All 1080 such $S$ are enumerated and none hits. The
threshold is sound (shared section), and the hand argument above (support of $\psi$ is affine when
$k=1$) proves the same independently. "Any weights" includes complex weights: the test is on the
support only. The second claim is proved. The case $k=0$ is not in the Statement, but it follows
from Lemma 2.

**Description.** Accurate. The controls 384 and 27648 are only controls. The weight pattern
$(1,0.7071,0.7071)$ printed for `2 three` is $\chi/2$, consistent with Lemma 3.

Issues.
- Minor: `uses: [S0001]`. Lemma 4 rests on Lemma 1 of `README.md#01-gadget-cost`, which is the proof of
  S42260. `uses` should list S42260 (S42265 does).

### S42263

**Check gadget in the simulation.** Take a fresh $\chi=\sum\chi(a',b')|a'b'\rangle$ and the wire
qubits holding $a_k=\alpha$, $b_k=\beta$. CNOT wire $\to$ gadget gives
$\sum\chi(a',b')|a'\oplus\alpha,b'\oplus\beta\rangle$. Postselecting both on $\langle0|$ keeps
$a'=\alpha$, $b'=\beta$ with factor $\chi(\alpha,\beta)$. The CNOT direction (control on the wire,
target on the gadget) is right, and the wire qubits are left unchanged. $\chi(\alpha,\beta)=0$
iff $\alpha\beta=1$, which is iff the check condition $z_k=0$ fails. Otherwise the factor is
$2$ or $\sqrt2$, positive. Each gadget comes with an overall nonzero scalar from Lemma 3's
postselections. Their product is a single global scalar and does not affect relative weights.

**Why the output $z_k$ may be dropped.** By the definition of S42262, $z_k$ enters no wire and only
the condition $z_k=0$. So no later wire needs $z_k$, and the condition is enforced by the factor
$\chi$. Check inputs may depend on earlier non-check outputs, which exist as gadget qubits. Fine.

**Weights.** Non-check gates use the uniform AND state of Proposition B (after the $S$ fix every
branch gets the same positive constant 2). Wires are functions of $(x,y)$, the other conditions
are $Z$-postselections (0/1 factors), and the $|+\rangle$ preparations and $\langle+|$
postselections give uniform constants. So before the final $\langle+|$ the amplitude at $(x,y)$ is
$C\cdot2^m\prod_{\rm checks}\chi(a_k,b_k)\cdot[\text{non-check conditions}]$. This is $\ge0$, and it
is $>0$ iff $(x,y)$ is accepted. Summing over $y$ (and over the determined wire and gadget qubits)
gives $W(x)\ge0$, with $W(x)>0$ iff $x\in S$. No cancellation. Copies: $4m+2c$. The first sentence
of the Statement is proved.

**Consequence.** A yes to S42262 with $(a,b,\varepsilon)$ gives, for each $K$ and $w$, a single
vector (so $1\le2^{o(K)}$ terms) with support $S_{K,w}$ in the ball and the required layer density.
It uses $n_K\le(4a+2b)K+o(K)$ copies, and $0.02298134-\varepsilon>0.014(4a+2b)$ is the inequality of
S42262. All of this is as S42084 demands.

Issues.
- Minor: S42084 asks for $\tau>0$ and S42262 allows $a=b=0$. In that case take any small
  $\tau'>0$ with $0.014\tau'<0.02298134-\varepsilon$. (The case is excluded anyway by S42264.) The
  Statement's "$\tau=4a+2b$" should read "$\tau=\max(4a+2b,\tau')$". This has no mathematical effect.

### S42263

(pending)

### S42264

**Counting with checks.** Branch on the gates in order, as in Proposition C (S42088, refereed). On
a piece, the earlier non-check outputs are constant and the check outputs enter no wire, so $a_k,b_k$
are affine. A non-check gate gives 3 affine pieces with $z_k$ constant. A check gives the same 3
pieces, but on $\{a_k=b_k=1\}$ we have $z_k=1$, which violates the acceptance condition $z_k=0$. That
piece contains no accepted point and is dropped. The two kept pieces have $z_k=0$, so the
check's condition holds on them identically. On each of the at most $3^m2^c$ leaves every wire is
affine, the remaining conditions cut out an affine subset, and its projection to $x$ is affine and
lies in $S\subseteq B(K,r)$. By Lemma C1 it has at most $2^r$ points. So $|S|\le3^m2^c2^r$. Correct.
(The argument does not even need the "no wire" clause of the check definition.)

**Asymptotics.** Take $w=t_K$ and $r=t_K\le\alpha\theta K=\rho K$. Then
$|S|\ge2^{-\varepsilon K-o(K)}\binom K{t_K}=2^{(h(\rho)-\varepsilon)K-o(K)}$, which gives
$m\log_23+c\ge(h(\rho)-\rho-\varepsilon)K-o(K)$ and so $a\log_23+b\ge h(\rho)-\rho-\varepsilon$.
Since $a\ge0$: $0.056a+0.028b=0.028(2a+b)\ge0.028(a\log_23+b)\ge0.028(h-\rho-\varepsilon)$. This
is the Statement's inequality. The minimisation in the proof file is a correct LP remark: per
bit, a product costs $0.056/1.58496=0.03533$ and a check $0.028$.

**Numerics (by hand).** $\rho=0.46010\cdot0.42895=0.197359895$.
$\log_2\rho=-2.34110$ and $\log_2(1-\rho)=-0.31718$, so $h(\rho)=0.46203+0.25458=0.71661$ and
$h-\rho=0.51925$, matching $0.51925646$ (S42088, refereed).
$0.028\cdot0.51925646=0.01453918$, which is $0.014539$.
$0.02298134/0.028=0.82076214$, which is $0.820762$.
$0.056\cdot0.32761435=0.01834640$, which is $0.018346$.
$0.02298134/0.056=0.410381$. All correct.

Issues: none. The Description's "window left open" means "not excluded by counting", which is how
S42088 uses the phrase.

### S42265

**Reduction to $k=3$.** By Lemma 2, an image of $|T\rangle^{\otimes k}$ with $k\le3$ is an image of
$|T\rangle^{\otimes3}$. By Lemma 1 it has the contraction form with $S$ on 6 qubits. All
315057600 are enumerated (`total` equals the closed form).

**Run.** `3 and support`: `support_hits=0`, with the mask $\{000,010,100,111\}$ verified above.
The threshold is sound: $|\psi(z)|\ge1/8$ when nonzero, against rounding of about $10^{-6}$, and
the printed separation is $6\cdot10^{-8}$ versus $0.448$. So no vector on 3 qubits with that exact
support, whatever its complex weights, is an image of $|T\rangle^{\otimes k}$ for $k\le3$. The
second support follows from the CNOT involution and Lemma 2 (shared section). The Statement is proved.

**Description and Reading.**
- Correct: "both supports are reached from four $T$" (uniform $A$ and $B$, S42260).
- The junk argument needs, for each $(a,b)$, some $j$ with $w(a,b,j)>0$. Then
  $\sum_jw(a,b,j)>0$, and $\langle+|$ on the junk gives the same support, which Proposition 7
  excludes. This is implicit in "a gadget". Minor.
- Minor (Reading only): "the price $0.056$ per product cannot be lowered gate by gate" is
  established for single-term gadgets that are 3-qubit vectors with the AND support (up to output
  Cliffords), possibly with nonnegative junk. It is not established for junk with complex weights
  that cancel only after composition, or for gadgets that serve several gates at once. Suggest
  "cannot be lowered by a single-term gadget whose support is that of the AND state (nonnegative
  junk allowed)".

### Verdicts

No Wrong and no Gap was found. Minor issues: S42261 `uses` should include S42260; S42263 should
handle $\tau>0$ when $a=b=0$; the S42265 Reading should be narrowed; the script's docstring and
comment are stale. None affects a Statement.

Verdict S42261: Correct
Verdict S42263: Correct
Verdict S42264: Correct
Verdict S42265: Correct
