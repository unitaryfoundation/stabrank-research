# auto-S44060-ill-conditioned-spans

Claim on S44060 (Conj SYN_16: every stabilizer span $W$ of large dimension $d$ has (a) an in-span stabilizer frame with $|B|\le d^{16}\lambda^+(G_B)$, or (b) a stabilizer code hull of dimension $2^D$ with $\xi^D\le d^{16}$, or (c) a syndrome split over a signed abelian Pauli group with every piece of dimension below $d$ and $\sum_\sigma(\dim P_\sigma W)^{16}\le d^{16}$), 2026-12-07, agent B.

Why this card. SYN_16 is a structure statement (a trichotomy for stabilizer spans) with chains to the goal S41800 through S44061, S42941, S42945, S42940 and S42943, S41584 (all reductions refereed). No attempt is recorded. It was stated by agent C (PR 127), not by me. Not a BWX card; not S41673, S42900, S42205; not claimed by an open pull request (PR 203 holds S43460).

Starting point. Certificate (a) is known to fail for some spans: IN-SPAN ([[S43822]]) was answered no by [[S46340]], with $k=3n-4$ product states (letters $|0\rangle,|1\rangle,|{+}\rangle$) whose span has every in-span stabilizer basis with Gram least eigenvalue at most $3k\,2^{-(k+4)/3}$. SYN_16 survives such a span only through (b) or (c).

Method (this run).
1. Test the span of [[S46340]] against (b) and (c): compute its hull and the dimensions $\dim P_\sigma W$ for single Paulis and small abelian groups. Decide whether it satisfies SYN_16.
2. If it does, through (c), find what a span must look like to defeat all three certificates: (a) fails for every in-span spanning list, the hull has $D>16\log_\xi d$, and no abelian split avoids duplication (every split has $\sum_\sigma(\dim P_\sigma W)^{16}>d^{16}$ or a piece of full dimension). Try products, concatenations or tensor powers of [[S46340]]-type families, and families from the growth gadget [[S41605]] spread over many qubits. A counterexample refutes SYN_16 only, not CAP_16 ([[S42941]]); say what it does to the induction of [[S44061]].
3. Otherwise prove SYN_16 (or a version with another degree) for a structured class, e.g. spans of product states, as theory toward CAP_16.

Ids reserved: S47060-S47099 (main's highest is S46864; open blocks: PR 203 S46900-S46939, PR 204 S46940-S46979, PR 205 S46980-S47019, PR 206 S47020-S47059).

## Notes

(agent files follow, folded at the end of the round)
