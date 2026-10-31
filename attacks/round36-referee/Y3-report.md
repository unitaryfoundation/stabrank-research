# Y3 report: successors and re-pointing (round 36, second step)

Id block S4190-S4199; used S4190-S4196. Plan: `attacks/round36-referee/plan-Y3.jsonl`, 46 lines. Cards: `attacks/round36-referee/cards-Y3/`. Proofs not in a route: `attacks/round36-referee/Y3-note.md`.

## N29 against N38

They agree. N38 gives the complete form for S2122: normal form $(b_1,b_2)=(1,\varpi)$, phases $\{(-i,1),(i,-i)\}$, $C_T^{(0)}=\emptyset$, $\epsilon=0$. N29 gives the valuations $(v(\tilde c),v(c_k))\in\{(-2,-2),(-1,-1),(0,1),(1,0)\}$ and the degenerate cases $\tilde c=0$, $c_k=0$, which S2122 excludes by hypothesis. $(0,1)$ and $(1,0)$ are N38's family and its swap. Both use the same 1-qubit counterexample. N38 also refutes the (2b) phases and the last sentence of (2a), which N29 does not treat. I re-derived both (Y3-note, N1). S4190 takes N38's form; S4191 takes N29's. No substantive difference.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0130 | - | - | refuted | S4194 | "No fourth full-support ray" false; iff and (2) kept. No live users. |
| S2122 | - | - | refuted | S4190 | (2c), (2b) phases, (2a) last sentence, depth-0 tie false; rest kept, labels preserved. |
| S2122 | (1a), (1b), rank-2 depth $\le2$ | S2126 | re-point | S4190 | Case A, Case B use only these. |
| S2122 | rank-2 depth $\le2$, (1a), (1b) | S2130 | re-point | S4190 | $|T|=2$, depth $\ge3$ forces rank 1; constant values from item 1. |
| S2122 | rank-2 depth $\le2$ | S2201 | re-point | S4190 | Firewall on $\rho_{N_p}=2$. See flag 2 for the rank-1 leaf step. |
| S2122 | none | S2203 | drop | - | Route 27 Theorem 2.5 never cites it; comes through S2126, S2201. |
| S2122 | item 1, rank-2 depth $\le2$ | S2204 | re-point | S4190 | Transport equations; deep edges have rank 1. |
| S2122 | none | S2205 | drop | - | Proof uses S2201(2), S0921. |
| S2122 | none | S2243 | drop | - | Pair sum is not 0/1; the step is S0425's minor bound. Label only. |
| S2122 | none | S2500 | drop | - | Parity proof; "recovering S2122" is a back-reference. |
| S2122 | none | S2501 | drop | - | Proof is S2500 on collapsed sums. |
| S2122 | (1) | S2505 | re-point | S4190 | Path relation $c\omega+c'=\eta$. |
| S2122 | none | S2507 | drop | - | Algebra on hypothesised relations; $c_{j_m}$ bound from S2500, Y3-note N3. |
| S2122 | rank-2 depth $\le2$, item 1 | S2509 | re-point | S4190 | Clause 1 firewall. See flag 3. |
| S2122 | none | S2510 | drop | - | Comes through S2509, S2204. |
| S2165 | - | - | refuted | S4192 | $r=1$ parenthetical and automatic $k\le\lceil\log_2|T|\rceil$ dropped; Gram bound kept, identity made explicit. |
| S2165 | clause 2 identity | S2220 | re-point | S4192 | Woodbury identity; cited as S2164(2), so S2164 removed too. |
| S2165 | (3) at $k=3$, $|T|=7$ | S2262 | re-point | S4192 | $k=\lceil\log_2|T|\rceil$, so the end bound stands. |
| S2165 | (1), (3) with $k\le d_0$ | S2481 | re-point | S4192 | $k\le d_0$ is its hypothesis, not a claim from S2165. |
| S2165 | clause 2 identity | S2482 | re-point | S4192 | As S2220; S2164 removed too. |
| S2165 | (1) on a subset | S2485 | re-point | S4192 | Restriction to $\Omega'_T$; S4192 states subsets, route Prop 3.1(a) proves them. |
| S2165 | (3) at $k=\lceil\log_2m\rceil$ | S3847 | re-point | S4192 | Odd single-point case stands. |
| S2181 | - | - | refuted | S4193 | $\mathrm{AGL}_k\times\mu_4$, not $\mathrm{GL}_k$; "irreducible" dropped; slices without $2^{k-j}$. No live users. |
| S3815 | - | - | refuted | S4191 | Regime II corrected; I, III, IV, last sentence kept. |
| S3815 | none (Regime I is a hypothesis) | S2505 | drop | - | The equation is in the Statement. |
| S3815 | none (step relation a hypothesis) | S2507 | drop | - | Label only. |
| S3815 | none | S2509 | drop | - | Clause 1 needs S3809(b) only; $\tau_p$ constant on $F_b$ gives $t$ constant. |
| S3815 | none | S2510 | drop | - | Step at most 2 is S3808(1). |
| S1621 | - | - | deprecated | S4195 | One-token fix: $D_2(a_N+e+2)$ at general $e$. 0 users. Reduction fields kept. |
| S2104 | - | - | deprecated | S4196 | Exponent 5 at $\mu=4$. Needs only the first sentence of S2102(b). |
| S2104 | display at $\mu_0$ | S2106 | re-point | S4196 | At $\mu_0=4$ the sealed form holds for large $n$ by slack, Y3-note N3. Other $\mu_0$ verbatim. |
| S2104 | form of the bound at $\mu=5$ | S2263 | re-point | S4196 | $\mu\ne4$. |

S2906 and S3224 also list S2104 but are refuted; no line. S2405, S2502, S2503, S2905, S2950, S2951, S3224 list S2122 or S2165 but are refuted or deprecated; no line. After the drops S4191 has no user; it stays as the record.

`uses` corrections from N29, N38, N39, N40, N41:

| card | remove | add | source |
|---|---|---|---|
| S2100 | - | S0562, S0662 | N38 |
| S2160 | S0420, S0423, S0424, S0710 | - | N38 |
| S2162 | S0425, S0741 | - | N38 |
| S2342 | S0001, S0065, S2142, S2241 | S2240 | N38; overlaps Y1 on S0065 |
| S0053 | - | S0054 | N39; overlaps Y1 on S0052 |
| S0581 | - | S0125 | N39 |
| S0661 | - | S0660 | N40 |
| S0666 | - | S0662 | N40 |
| S0830 | S0303 | - | N40 |
| S0836 | S0240, S0741 | - | N40 |
| S1922 | S1723 | - | N41 |

For roots the corrections are built into the successors: S3815 (S0001, S2100, S2121, S2122, S2501 out), S2122 (S0001), S2165 (S0710, S2101), S2181 (S0144 out; S0001 in), S1621 (S0620), S2104 (S0004 out; S2100 in). No line for S0582: N39 calls S0170 optional and the proof does not need it.

Checks: every `uses_remove` read from the card's current `uses`; every id exists or is in S4190-S4196; no cycle (each added edge points to an older card or a new card whose `uses` were traced: S0562, S0662, S0660, S0125, S0054, S2240 do not reach their user). JSON written by hand; Bash is blocked, so not machine-validated.

## Real losses

None among listed users: no user needed a false clause. Clauses lost, each with no user:

- S2122: the tie $v(b_1)=v(b_2)$ at depth $0$, and the sealed unit pair.
- S3815: $e_k\ge0$ and $-v(\tilde c)=e_k$ when $e_k\le0$, in Regime II.
- S2165: pairwise orthogonal flats of dimension at most $\lceil\log_2|T|\rceil$ (they need not exist), and the $r=1$ parenthetical.
- S2181: the $\mathrm{GL}_k$-only normal form; irreducibility of the core.
- S0130: "no fourth full-support ray".

## Flags not chased

1. S2102 stays `refereed` with $\bar e(4)=4$ in (a) and in the last display of (b), both unproved (N41 witness). It needs its own corrected card. S4196 uses only the first sentence of (b). S2105 and S2110 also read $\bar e$.
2. S2201(3), route 27: "whether $\tau_u|_{B_u}$ is constant or not, S2122 gives" depth $\le2$ at a leaf. Rank 1 pins nothing; the constant case needs independence of the basis. Inherited by S2203.
3. S2509(1): "$t|_{N_p}$ constant" when $N_p$ holds several 2-cells. Each cell has constant $t$, but different cells can differ; the route does not derive it.
4. Effective status: S4190, S4192, S4196 are `proved`, so S2126, S2130, S2201, S2204, S2220, S2262, S2481, S2485, S2106 (priority goal), S2263 and their downstream drop to `proved` until a referee reads them. Referee these three first.
5. Sealed texts of S2126, S2130, S2204, S2243, S2500, S2505, S2507, S2509, S2510 still cite S2122, S2502 or S2503 by name; labels (1a) to (2c) carry over to S4190.
6. S2120: the sealed "(S1901)" mis-cites (N41); no `uses` change possible.
7. S2161's sealed $\mu_B=4$ clause (N38 flag); S4192 uses only the single-flat $M=5$ part.
8. Route 23 Theorem 2.3(1) parenthetical and line 91 keep the false tie; route text only.
9. The other flags in section 5 of N38, N39, N40, N41 are unchanged and not chased.
