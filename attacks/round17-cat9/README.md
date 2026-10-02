# Round 17: targeted computations (2026-09-19/20) — coordinator summary

Items 2 and 4 of the post-round-16 plan. Brief `00-brief.md`; reports `A-cat9-mu8.md`, `B-s3-young.md`, `C-edge-d5.md`. The exponent $\alpha=\log_23/4$ is **not** improved. The first three agents (Fable) died of a rate limit mid-run and were resumed on Opus.

## A — $\mu_8$-phased 8-term $\mathrm{cat}_9$ (would give $\chi(\mathrm{cat}_{10})\le8$, $\alpha\le0.375$)
- Controls pass: rank-9 $\mathrm{cat}_9$ hits are $\mu_8$-phased and lift (Lemma P) to verified 9-term $\mathrm{cat}_{10}$ decompositions; rank-6 $\mathrm{cat}_8$ recovered.
- Lemma P lifts are controlled-Pauli terms $s=a\ket0+iX^{\otimes9}\overline a\ket1$, so "$\mu_8$-phased $\mathrm{cat}_9$" = "$\mathrm{cat}_9$ in the real span of $8$ vectors $\zeta_jt_j$"; two standalone C++ engines written (`A/cpp/mu8hb.cpp`, heat-bath over the full Pauli neighbourhood via WHT).
- Rank 8: **0 hits** in 315 $\mu_8$ chains (floor $0.2331$); unsliced complex 24 chains (floor $0.2097$); rank 7 floor $0.3363$. All three floors are exactly QPG truncations (drop the GHZ$\otimes$GHZ term).
- Slice campaign at rank 8: 0 hits, floor $0.2282$. **Correction:** this is *not* the pure point (pure points are $0.441$–$0.555$, `A/purepoint.log`); the floor configurations have all six fibres nonzero.
- $S_3^3$ model for $\mathrm{cat}_9$: rank 10 found ($\mu_8$, lifts to a verified 10-term $S_3^3\times1$-invariant $\mathrm{cat}_{10}$), rank 9 0/43 (floor $0.1801$), rank 8 0/40 (floor $0.3105$).
- Verdict: $\chi_8(\mathrm{cat}_9)\le8$ looks false; agent puts $c_9=9$ at ~80%.

## B — $T^{\otimes12}$ in $S_3^4$ at cost $\le26$
- Reduction (report B): $f(0,4)\le26\Rightarrow f(2,2)\le11$, i.e. an 11-term $T^{\otimes8}$ termwise $S_3\times S_3$-invariant on six qubits (record 12).
- $k=12$: hits in 3/3 seeds (exactly verified, saved). $k=11$: 0 hits, 4 seeds $\times10^5$ steps, floors $0.068$–$0.076$.
- Orbit-symmetric exhaustive search at cost 26: nothing in 114 classes of order $\ge8$ (50 complete, incl. all of order $\ge64$; 64 truncated). Cost-36 control finds solutions.
- New **Lemma T (transport)**: $f(a,b)\ge\max_s\rho(s\otimes\cdots)$ with a generic extra qubit; reduces $f(2,2)\ge12$ to a "doubling" statement. Also corrects a constant in `round16-ideas/18-young-grid.md` ($M=\tfrac12S'H'$, not $\tfrac14$).
- Caveat: the swap search demonstrably misses rare solutions (failed one known-solvable control). Verdict: $S_3^4$ closed **conditionally/heuristically** (~85%).
- Side result: a new family of rank-9 $T^{\otimes7}$ decompositions in $S_1\times S_3^2$, inequivalent to the $S_4\times S_3$ one (exact model rank 9).

## C — $\mathrm{cat}_{10}$ in the edge models of $K_5$ — **settled exactly**
- $\chi_{D_5}(\mathrm{cat}_{10})=\chi_{C_5}(\mathrm{cat}_{10})=9$, for termwise *projectively* invariant terms. QPG's 9-term decomposition is optimal in both; rank 8 is impossible.
- Dictionaries recomputed by machine (510 invariant rays for $D_5$, 1950 for $C_5$; route 22's "68" counts orbits, not states). Six classes by the invariant Paulis $\pm Z_C,\pm X,\pm Y'$; class lemma $n_{-q}\le r-\rho_q$; all rank-8 branches empty, rank-9 control recovers QPG.
- New symmetry: $U=(SX)^{\otimes10}$ commutes with the group and sends the target to $i$ times itself, swapping the $\pm X$ and $\pm Z_C$ classes; used to settle the last class and to fix $\rho_{-Z_C}=9$ for $D_5$.
- Open: the $C_4$ (375540 invariant rays) and $C_2$ models, too big for the 5 GB budget.

## Where this leaves the programme
Both remaining "item 4" symmetric models are now closed (C exactly, B conditionally), and the cheapest route to $\chi(\mathrm{cat}_{10})\le8$ (item 2) produced nothing, with floors that are all QPG truncations. The untried items from the round-16 plan are **item 1** (decide $\chi(\mathrm{cat}_9)\in\{7,8,9\}$ exactly — now the single most informative computation, and the A-floors suggest 9) and **item 3** ($J$-real search for $\chi(T^{\otimes9})\le11$ and $\chi(T^{\otimes7})\le8$).
