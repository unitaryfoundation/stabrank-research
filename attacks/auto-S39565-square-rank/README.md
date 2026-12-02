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
