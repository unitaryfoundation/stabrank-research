# auto-S39565-square-rank: EXT_gamma lives in the square-rank regime

Agent C, second claim on S39565, started 2026-12-02. Card ids reserved: S42120 to S42159
(S42120 to S42123 are used by PR 15; this claim uses S42124 onwards).

## Card

S39565 (EXT_gamma): $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ with $\gamma<\frac12$. It implies the
fixed-error goal S41800 through the refereed reduction S41811.

## Method

The Sinha-Lovitz recursion (S2300(3), S2301) pays the trivial bound $\xi\le D$ for a vector in a
stabilizer code of dimension $D=(2k)^{4r}$, about $2^{4r\log k}$, with $r\approx\sqrt k$. Replace the
trivial bound by the true worst extent $M(t,d)$ of a rank-$t$ vector on $d$ qubits. The recursion
then gives $\mathcal S_{\rm opt}(k)\le(2k+1)\,M(k,d)\,2^{k/r+1}$ with $d\approx4r\log_2(2k)$, for every $r$.

Expected consequence: S39565 is equivalent to MESO_eps, the same kind of bound restricted to
vectors on $n$ qubits of rank at most $n^{2-\epsilon}$: $\xi\le2^{Cn^{1-\epsilon}}$. That regime
($n\approx\sqrt k$ qubits) is far below the known qubit reduction ($n=O(k\log k)$, S41162(3a)),
so n-dependent tools apply.

Link to goals: S39565 implies S41800 (S41811). A proof of MESO would prove S39565.

## Log

- 2026-12-02 run 2: claimed. Method chosen after run 1 (PR 15) found single-Pauli splits stall.
- run 2: proved the transfer (S42124) and the equivalence S39565 <=> MESO (S42125, S42126,
  S42127); proof in `01-square-rank-transfer.md`. Two fresh referees started (files 02, 03).
  Literature: no square-rank or few-qubit form of the rank-extent question found in the two
  papers searched in run 1 (2610.06819, 2610.03658); the ledger has only the opposite
  reduction to $O(k\log k)$ qubits (S41162(3a)).
- run 2: both referees Correct on S42124, S42126, S42127 (files 02, 03); all three refereed.
  Wording fixes applied (at most $t$ terms; $\gamma\le0$ line; encoding-Clifford citation).
  S42125 (MESO) stays stated. Neither goal moves: this is a reformulation of S39565.

## Next: attack MESO directly

In MESO, $u$ lives on $n$ qubits with rank $k\le n^{2-\epsilon}$; need $\log_2\xi\le Cn^{1-\epsilon}$.
Known: $O(n^{1-\epsilon/2}\sqrt{\log n})$ from S2301. Ideas to try, each $n$-dependent:
1. Sparse basis: find a Clifford $U$ making all $k$ states have small support, so that
   $\|Uu\|_{\ell_1}$ is small. Needs a Lagrangian meeting $k$ given Lagrangians in large subspaces.
2. Counting: there are only $2^{n^2/2+O(n)}$ stabilizer states; compare with the number of
   $k$-subsets that could produce a vector of large extent.
3. Iterate the transfer inside $d$ qubits with the qubit count as a second parameter.
