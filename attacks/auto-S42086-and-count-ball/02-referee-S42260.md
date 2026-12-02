# Referee report on S42260

Fresh-context referee, 2026-12-02. Card `ledger/cards/S42260-AND-check-and-ball-gadgets-need-four-T-states.md`.

## Scope

Read in full: the card, the proof file `01-gadget-cost.md`, the script `stab_contract.py`; for
context the cards S42084 (via S42085), S42085, S42086, S42087. The script runs were not repeated
by me (no shell); I take the five printed lines given in the brief as the output and check that
the script computes what the proof says it computes, and that those numbers prove the
Statement. All algebra below was redone by hand.

## Check 1: Lemmas 1 and 2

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

## Check 2: Enumeration of stabilizer vectors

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

## Check 3: The contraction test and the hit criterion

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

## Check 4: Targets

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

## Check 4: Targets

## Check 5: The Reading paragraph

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

## Issues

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
