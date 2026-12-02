# Gadget cost in the postselected-Clifford model (proof of S42260)

Agent D, 2026-12-02. Script: `stab_contract.py` (this directory).

## 1. The model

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

## 2. Targets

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

## 3. Exhaustive test at $k=3$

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

## 4. What it means for S42086 and S42084

In the gate-by-gate route (S42087 into S42084), every product gate consumes one AND state.
A two-way check "$ab=0$" without a new wire consumes $Q$, and a 3-qubit ball gadget consumes
$B$. A gadget is used once per gate, so it must be a single term: a sum of two terms per gate
gives $2^m$ terms in all, beyond the $2^{o(K)}$ that S42085 allows. Section 3 shows that no
single-term gadget with uniform weights (up to Cliffords) for a product, a check or the
$B(3,1)$ ball costs fewer than 4 $T$.

Correction after the referee (`02-referee-S42260.md`, Issue 1): the route needs only the
support of a gadget. `03-weighted-check.md` settles the weighted cases: products and balls
still cost 4 with any weights (S42265), but a check with weights $(2,\sqrt2,\sqrt2)$ costs 2
(S42261), which gives the cheaper sufficient question S42262.

Literature: stabilizer nullity (Beverland, Campbell, Howard, Kliuchnikov, arXiv:1904.01124)
gives at least 3 for CCZ and at least 2 for $Q$; whether that paper also proves 4 for CCZ under
postselection was not checked. The value for $Q$ was not found in the literature.
