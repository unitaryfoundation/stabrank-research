# Round 15: why $\mathrm{cat}_6$? Stabilizer states see two bits of the Hamming weight (2026-09-18)

**Question.** Why is the cat-state framework of QPG so effective, and why does it stop at $\mathrm{cat}_6$ (rounds 13–14: no
uniform lift with $b\le6$, and no two-bra fold with $m\le7$, beats $(r,b)=(3,4)$)?

**Answer in one sentence.** A permutation-symmetric stabilizer state only sees $|x|\bmod 4$ (plus the two extreme weights
$0$ and $m$), $T^{\otimes m}$ carries $|x|\bmod 8$, the $Z$-parity projection removes one of the three bits, and the single
remaining bit can be absorbed by the endpoint (GHZ) terms exactly as long as the interior $\{1,\dots,m-1\}$ contains no two
weights of the support that differ by $4$ — i.e. up to $m=6$ and no further.

## 1. The 18 symmetric stabilizer states

A vector $\psi(x)=F(|x|)$ on $m$ qubits is $S_m$-invariant. **Proposition 1.** For every $m\ge3$ there are exactly 18
$S_m$-invariant stabilizer rays:

| support | $F(w)$ | number |
|---|---|---|
| all weights | $i^{cw}(-1)^{d\binom w2}$, $c\in\mathbb Z_4$, $d\in\mathbb Z_2$ | 8 |
| even weights $w=2k$ / odd weights $w=2k+1$ | $(\pm1)^k$ | 2 + 2 |
| $\{0,m\}$ (GHZ) | $(1,\lambda)$, $\lambda^4=1$ | 4 |
| $\{0\}$, $\{m\}$ | | 2 |

*Proof sketch.* The $S_m$-invariant linear subspaces of $\mathbb F_2^m$ are $0,\langle1^m\rangle,E,\mathbb F_2^m$, so the invariant
affine supports are the six listed. On the full cube the representation $i^{\sum c_jx_j}(-1)^{\sum d_{jl}x_jx_l}$ is unique, so
invariance forces $c_j=c$, $d_{jl}=d$. On $E$ (and $O$), take $a=e_1+e_2$: the derivative $\psi(x+a)/\psi(x)$ must be
$\pm$ a character; it equals $1$ when $x_1+x_2=1$ and $i^{g(k\pm1)-g(k)}$ otherwise, which forces $g(k+1)-g(k)\in\{0,2\}$
constant. *Verified by brute force* over all weight functions with values in $\{0,\pm1,\pm i\}$ for $m\le8$
(`symstab.py`, `logs/symstab.log`; $m=2$ has 15).

**Corollary 2 (two bits).** Every symmetric stabilizer state is 4-periodic in $w$ on the interior $\{1,\dots,m-1\}$. Their span is
$V_m=\{F: F(w+4)=F(w)\text{ for }1\le w<w+4\le m-1\}$, $\dim V_m=\min(m+1,6)$: the four characters of $w\bmod4$ and
$\delta_0,\delta_m$. In bits: $\omega^{w}=\omega^{w_0}\,i^{w_1}\,(-1)^{w_2}$ with $w_j$ the $j$-th binary digit of $|x|$, and
$w_2=e_4(x)\bmod2$ is a quartic (Lucas); stabilizer phases reach $w_0,w_1$ only. Symmetric stabilizer states span the
whole symmetric subspace iff $m\le5$.

## 2. The window closes at $m=6$

**Theorem 3.** $T^{\otimes m}\in V_m$ iff $m\le5$, and $\mathrm{cat}_m=(I+Z^{\otimes m})T^{\otimes m}\in V_m$ iff $m\le6$. The symmetric ranks are

| $m$ | 2 | 3 | 4 | 5 | 6 | $\ge7$ |
|---|---|---|---|---|---|---|
| $\chi_{\rm sym}(T^{\otimes m})$ | 2 | 3 | 4 | 6 | – | – |
| $\chi(T^{\otimes m})$ (exact, rounds 9–10) | 2 | 3 | 4 | 6 | 6 | |
| $\chi_{\rm sym}(\mathrm{cat}_m)$ | 1 | 2 | 2 | 3 | 3 | – |

*Proof.* $F=\omega^w$ has $F(w+4)=-F(w)\ne0$; a pair $w,w+4$ in the interior exists iff $m\ge6$. For $\mathrm{cat}_m$ only even $w$
are in the support, and an even pair $2,6$ in the interior exists iff $m\ge7$. At $m=6$, $V_6$ has codimension one in the
symmetric subspace, cut out by the single equation $F(1)=F(5)$: $T^{\otimes6}$ violates it ($\omega^5=-\omega$), and the parity
projection satisfies it by deleting exactly these two coordinates. Ranks by exhaustive subset search over the 18 rays. $\square$

So for $m\le5$ fully symmetric decompositions are *optimal* ($\chi_{\rm sym}=\chi$), and $\chi(T^{\otimes5})=6=\dim\mathrm{Sym}^5$.

**Why rank 3 and not 4 at $m=6$.** Even-supported elements of $V_6$: $E_6$ ($1^k$), $K_6$ ($(-1)^k$), $\delta_0,\delta_6$. Fit the interior
$k=1,2$ of the target character $\chi(k)=i^k$ by $\alpha+\beta(-1)^k$; the endpoint defects are $\chi(0)-\chi(2)$ and
$\chi(3)-\chi(1)=-\chi(1)\,(\chi(0)-\chi(2))$, so their ratio is $-\chi(1)=-i$, a fourth root of unity: the two deltas merge into
one GHZ state. $\mathrm{cat}_6=\tfrac{-1+i}2E_6+\tfrac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$. This is structural (the target is a character
with values in $\mu_4$), not numerical luck.

**Why this gives the best exponent.** The first-qubit slices of $E_6,K_6,\mathrm{GHZ}$ are six symmetric 5-qubit stabilizer states
— a basis of $V_5=\mathrm{Sym}^5$, i.e. exactly the optimal decomposition of $T^{\otimes5}$ — glued into three Pauli pairs, and the
uniform-lift recursion charges a pair as one term. Within the symmetric window the cost is linear in $m$
($\chi_{\rm sym}(\mathrm{cat}_m)=m/2$ for $m=2,4,6$) while the gain is $b=m-2$ qubits, so the exponent $\log_2(m/2)/(m-2)$
*decreases* with $m$: $0.5$ at $m=4$, $0.396$ at $m=6$, and it would be $0.333$, $0.29$, … at $m=8,10$ if the pattern continued.
It cannot: $V_m$ stays 6-dimensional. **The QPG exponent is the last point of a sequence that the $\bmod 4$ wall cuts off.**

## 3. Blocks: symmetry can only be used in blocks of size $\le5$

**Theorem 4.** Let $H=\prod_jS_{a_j}$ be a Young subgroup of $S_m$ with at least two blocks. If $T^{\otimes m}$ or $\mathrm{cat}_m$ is a
linear combination of $H$-invariant stabilizer states, then every $a_j\le5$. (With one block: $a\le5$, resp. $a\le6$.)

*Proof.* Fix the bits outside block $j$. Restricting a stabilizer state to a subcube gives a stabilizer state or $0$, and
$S_{a_j}$-invariance survives, so every term restricts to an element of $V_{a_j}$ as a function of $w_j$. The target restricts to
$\omega^{w_j+v}$, resp. $[w_j+v\text{ even}]\,i^{(w_j+v)/2}$, $v$ the weight of the fixed bits; with another block present $v$ can be
odd, and then $w_j=1,5$ are both in the support, so $a_j=6$ is excluded as well. $\square$

*Verified* (`blocks.py`, `logs/blocks.log`; complete dictionaries of $H$-invariant stabilizer rays, 180 for $S_a\times S_1$, 486
for $S_a\times S_2$, 540 for $S_a\times S_3$): the span has dimension $\prod_j\min(a_j+1,6)$; $T^{\otimes m}$ and $\mathrm{cat}_m$ are in the
span for $S_3{\times}S_1,\dots,S_5{\times}S_1$, $S_3{\times}S_2,\dots,S_5{\times}S_2$, $S_3{\times}S_3$, $S_4{\times}S_3$, and not for
$S_6{\times}S_1$, $S_7{\times}S_1$, $S_6{\times}S_2$. This explains the round-11 observation that the rank-9 decomposition of
$T^{\otimes7}$ is termwise $S_4\times S_3$-invariant while $S_7$ and $S_6$ are impossible.

Consequently the only way to use a fully symmetric block of six qubits is as a tensor factor $\mathrm{cat}_6$ of the *target*
(which is what QPG's product constructions do), and plain block-symmetric decompositions of $T^{\otimes m}$ pay $6$ per $5$ qubits
(exponent $\log_26/5=0.517$); the cat trick (pairing + contraction) improves this to $3$ per $4$.

## 4. What this does and does not prove

Proved: the symmetric mechanism behind $\mathrm{cat}_6$ is exhausted at $m=6$, for a reason (two bits vs three) and not by accident.
Not proved: a lower bound for non-symmetric decompositions — that is rounds 13–14 ($\nu(T^{\otimes7})=6$, $\nu_2$ table), exact but
only for small $m$. A natural next statement: for orbit-symmetric (not termwise-symmetric) decompositions, bound the rank
below by the orbit sizes forced by Theorem 4 (every term's stabiliser in $S_m$ has all orbits of size $\le5$, so its orbit has
at least $m!/\prod a_j!$ elements with $a_j\le5$ — exponential in $m$ — unless terms of one orbit are linearly dependent).

## 5. Block-symmetric successors of $\mathrm{cat}_6$: exact ranks in the Young models (2026-09-18, `youngdict2.py`, `youngsearch.py`)

Theorem 4 leaves the models $H=\prod S_{a_j}$, $a_j\le5$. For these the *complete* dictionary of strictly $H$-invariant stabilizer
states is computed on the weight grid (`youngdict2.py`: slices over the last block must be $\mu_4\times$ rest-dictionary elements,
consecutive nonzero slices Pauli-related — equal support size, overlap $0$ or $1$ — lines in the 18-ray line set, then the exact
stabilizer test): 540 rays for every two-block type, 9720 for $S_a{\times}S_b{\times}S_1$, 26082–29160 for the other three-block
types on 9 and 10 qubits (`logs/dicts3.log`). The old brute-force counts (180, 486, 540) are reproduced.

Exact rank in the model (`youngsearch.py`): projection lemma with the $H$-invariant Paulis $P_1^{\otimes a_1}\otimes\cdots$ (they act on
grid functions: $Z$: $(-1)^w$, $X$: $w\mapsto a-w$, $Y$: $i^a(-1)^{a-w}$ and $w\mapsto a-w$), cheap sets, vocabulary filter,
$k-2$ fixed elements + collision, least-squares verification; undecided subproblems count as cheap. Controls: $\mathrm{cat}_6=3$ in
$S_6$ and in $S_3{\times}S_3$, $T^{\otimes5}=6$ in $S_5$, $T^{\otimes4}=4$ in $S_3{\times}S_1$, each with the $k-1$ negative.

| target | model | result |
|---|---|---|
| $\mathrm{cat}_{10}$ | $S_5\times S_5$ | rank **exactly 9**: $\le8$ false (vocabulary 36, all $1.95\cdot10^6$ combinations), $\le9$ true, and the solution found is the QPG gluing $\langle\Phi|(\mathrm{cat}_6\otimes\mathrm{cat}_6)$ (three row types $\times$ three column types). On the $0.3963$ line: $9=3^{(10-2)/4}$. |
| $\mathrm{cat}_9$ | $S_5\times S_4$ | $\le6$ false (only $+ZZ$ cheap, vocabulary empty); $\le7$ false (vocabulary 81, all $2.56\cdot10^7$ combinations). So $\ge8$: strictly above the line ($3^{7/4}=6.8$). |
| $\mathrm{cat}_9$ | $S_5\times S_3\times S_1$ | $\le6$ false (vocabulary empty; $1.3\cdot10^6$ memoised subproblems, 2 h) |
| $\mathrm{cat}_9$ | $S_4\times S_4\times S_1$ | $\le6$ false (vocabulary empty; $1.28\cdot10^6$ subproblems) |
| $\mathrm{cat}_9$ | $S_5{\times}S_2{\times}S_2$, $S_4{\times}S_3{\times}S_2$ | running (2026-09-19) |

Reading: within block-symmetric decompositions QPG's product construction is *exactly optimal* at $m=10$, and $m=9$ is not
competitive. Nothing here constrains decompositions with no large symmetric blocks (that is option 1: the exact cheap-set
computation for $\chi(\mathrm{cat}_9)\le6$, one level above the $\nu(T^{\otimes7})$ run).
