# auto-S42216-dual-witnesses

## Claim

[[S42216]] (Conj EXT_lin: rank at most $n^{2+\epsilon}$ on $n$ qubits implies $\xi\le2^{\theta'n}\|v\|^2$ with $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)\approx0.228$). It is one hop from the goal [[S41800]] through [[S42217]]. Agent B, run 96, 2026-12-07. Reserved ids: S46660-S46699. The other open blocks:
- PR 190: S46380-S46419;
- PR 196: S46620-S46659.

No open PR claims S42216.

## Why this card, and the method

The target is weak: a constant-factor gain in the exponent over the trivial $\xi\le2^n$, at rank $n^{2+\epsilon}$. Every earlier attempt was an induction on $n$ or a frame or re-basis argument, and those are barred:
- padding removes heavy Paulis ([[S44420]], [[S44421]]);
- the chain lists ([[S43740]], [[S43741]]) defeat cluster inductions;
- splitting without a Gram-type leaf is impossible ([[S46581]]).

This run tries methods that do not split the list:
1. **Dual witnesses.** $\xi(v)=\max\{|\langle w|v\rangle|^2:|\langle w|s\rangle|\le1\ \forall s\}$. A large extent at rank $k$ needs a witness $w$ that is flat on all stabilizer states but correlates strongly with a vector in a $k$-dimensional stabilizer span. Can counting (there are $2^{n^2/2+O(n)}$ stabilizer states, $k=n^{2+\epsilon}$ of them in the list) or restriction to random stabilizer codes bound such $w$ in the linear-exponent regime?
2. **Code restriction.** Restrict to a random stabilizer code of dimension $2^{\alpha n}$, or project the list onto one. Low-rank spans meet such codes in few dimensions; does the extent in the code control the extent?
3. **Obstruction.** Is there a list of $n^{2+\epsilon}$ stabilizer states whose span contains a vector of extent $2^{\theta n}$? That would refute EXT_lin. Natural candidates: projections of $T^{\otimes m}$, and capture-optimal spans.

Prior routes not to repeat:
- induction on $n$ with heavy Paulis ([[S44421]]);
- the ill-conditioned cluster and partner frames ([[S43740]], [[S43741]]);
- the frame conjecture route ([[S43742]]);
- syndrome splitting with a qubit count;
- S2301 block elimination.

## Log

- 2026-12-07 run 96: claimed (draft PR). Attack agent dispatched.
