# Y8 report: successors and re-pointing (round 36, second step)

Date 2026-10-31. Id block S4240-S4249; used S4240-S4244. Plan: `attacks/round36-referee/plan-Y8.jsonl`, 36 lines. Cards: `attacks/round36-referee/cards-Y8/`. No note file: every proof is in a route, a referee file, or the card's Description. Step 4 (`uses` corrections) skipped as the list says; corrections for the roots are built into the successors.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2102 | - | - | refuted | S4240 | $e_4\le\bar e(4)=4$ false for a cutoff; $e_*(4)=5$, sealed 4 kept on clean pairs; everything else verbatim. |
| S2102 | numbers $\bar e$ | S2105 | re-point | S4240 | S4240 defines $\bar e$ identically; the sealed link is a label. |
| S2102 | (b) dimension; $\bar e$ at true multiplicity | S2110 | re-point | S4240 | (c) has $\mu$ the true multiplicity, so clean. Pass 4 Minor, no status. |
| S2102 | none | S2143 | drop | - | Route 24 Theorem 2.2 never cites it. Not on my list; live, so line added with `doubt`. |
| S2102 | $V_\mu^{\rm cell}(W)$, dimension | S2260 | re-point | S4240 | (c) needs the closure and its dimension, not $\bar e(4)$. |
| S2102 | none | S2262 | drop | - | Route 30 section 4 goes through S2260; S2102 never invoked. |
| S2102 | $V_5^{\rm cell}$; $\bar e$ in a minimum | S2263 | re-point | S4240 | At $\mu=4$ the minimum is $\bar e_{\rm acell}(4)=4$ anyway. |
| S2102 | truncated Moebius step | S4082 | re-point | S4240 | Exponents come from S2100(ii), not $\bar e(4)$. |
| S2102 | truncated Moebius step | S4104 | re-point | S4240 | Clause 2 identity. Pass 4 Correct, no status. |
| S2102 | truncated Moebius step | S4115 | re-point | S4240 | Pass 4 Minor, no status. |
| S2102 | (b) first sentence | S4196 | re-point | S4240 | Exactly what stands. |
| S2108 | - | - | refuted | S4244 | No clause stands; known small-$\mu$ cases and the counterexample carded. No `uses`; S2109 assumes it. |
| S2161 | - | - | refuted | S4241 | $\varpi^4L_V\subseteq L_{B^{\rm cell}}$ false at $\mu_B=4$; exponent 5 there; first display and $\mu_B=5$ verbatim. |
| S2161 | first display | S2260 | re-point | S4241 | (c) at $\mu=5$. |
| S2161 | first display, $e\le6$ at $\mu=5$ | S2261 | re-point | S4241 | Flat cells of rank 5; both kept. |
| S2161 | first display | S2263 | re-point | S4241 | Through $V_5^{\rm cell}$ only. |
| S2161 | none | S2462 | drop | - | Card's proof and route 09 Theorem 2.2 never cite it. |
| S2161 | none | S2465 | drop | - | Route 09 cites it under S2460 only; Theorem 4.1 does not. Stays stated. |
| S2161 | $M=5$ dual reduction, first display | S2485 | re-point | S4241 | (1) only; data of Theorem 1.4 kept. |
| S2161 | none valid | S2488 | drop, `stated` | - | (3) reads S2161 for punctured $|T|=5$ cells; it covers flat cells only. See real losses. |
| S2161 | none | S3024 | drop | - | $a_{\rm full}$ is notation; slicing uses rank $\le3$ rays (R12, W2-A, W2-F). |
| S2161 | $M=5$ | S3463 | re-point | S4241 | Stays stated. |
| S2161 | first display | S3793 | re-point | S4241 | $a_{\max}(V_5)\le4$. |
| S2161 | first display | S4192 | re-point | S4241 | Clause 1 at $|T|=5$, $\rho_T=5$. |
| S2164 | - | - | refuted | S4242 | Sub-cell bullet and "constant" false; iterated partition, pairwise-equal atoms; size, isotropic ceiling, chains kept. |
| S2164 | (2) isotropic ceiling | S2262 | re-point | S4242 | (1), (2) use only affine $q_l|_F$ and S0424. |
| S2164 | (2) isotropic ceiling | S2481 | re-point | S4242 | Route 10 cites it with S0423, S0424 for separation on $F_{\rm iso}$. |
| S2221 | - | - | deprecated | S4243 | One-line fix: bound 8 at $\mu=8$. $L_{\rm char}$ form sealed; S2109 out, S0420, S0425 in. |
| S2221 | none | S2485 | drop | - | (2) rests on S2162 alone; "$|T|\le7$" never reaches $M=8$. Overclaim not read. |
| S2221 | dual sets of the script | S2901 | re-point | S4243 | Clause 2 data; 294, 454 are the script's. |
| S2221 | (2), $L_{\rm char}$ form | S2902 | re-point | S4243 | Case A at $M=8$. |
| S2221 | none | S2904 | drop | - | Route 31 Theorem 3.2 never cites it; clause 1 is S2902. Stays stated. |
| S2221 | none | S3024 | drop | - | As for S2161. |
| S2221 | (1), (2) | S3463 | re-point | S4243 | Stays stated; its sealed 8 at $\mu_0=8$ is not given by S4243. |
| S2221 | none | S3564 | drop | - | Route 16 never cites it. Stays stated. |
| S2221 | (1) $s_{\mathbb R}(8)=10$ | S3840 | re-point | S4243 | (R) at $\bar e=s_{\mathbb R}(\mu_0)$. |
| S2221 | (2), $L_{\rm char}$ form | S3882 | re-point | S4243 | Exactly N32's repair, now sealed. |

Checks: every `uses_remove` read from the card's current `uses`. Every id exists or is S4240-S4244. No cycle: S4240-S4244 use only S0100, S0101, S0420, S0425, S0562, S0662, S0710, S0741, S0820, S0821, S0424, S2100, S2101, S2103, S2160, S2162, S2163, whose `uses` reach none of the users. JSON written by hand; Bash is blocked, so not machine-validated. Non-live users of the roots (refuted or deprecated) get no line.

## Real losses

1. **S2488(3)**, at $\mu_4$ phases, $|T|=5$, $\mu\in\{6,7,8\}$. Not the root's false clause. Route 10's proof says "unconditional bounds for $|T|\le5$ ($\mu_4$, S2161)", but S2161 bounds unpunctured flats only, and the hypothesis of (3) starts at $|T|\ge6$. The step $\epsilon_T(V)\le6$ is what N48 says fails at $\mu=6$. Missing step: a bound on $r$ that avoids $\epsilon_T(V)$ on those cells. Set `stated` with `doubt`; (1), (2) stand; no user.
2. **S2108 itself**, hence the forward direction of S2109: (L1) and (L2) no longer give S1908. No `uses` edge, but the reduction S2109 stays in the graph with a refuted hypothesis.

Clauses lost with no user:

- S2102: $e_4\le4$ for every cutoff family. Unknown, not refuted: $r(V,V_+^{\rm cell,\le4})\le4$ and $\chi_R(\varpi^4t)$ at $\mu=4$.
- S2161: $\varpi^4L_V\subseteq L_{B^{\rm cell}}$ at $\mu_B=4$.
- S2164: non-affine differences on every level subflat of $\mathcal L_{T,a}$, and "all $q_l$ constant".
- S2221: reading $\le2\lceil\log_2\mu\rceil=6$ at $\mu=8$. Nothing live reads it: S2485 does not, S2906, S2950, S3224 are not live. S3463 carries its own sealed 8.

## Flags not chased

1. S2109 keeps `assumes: [S2107, S2108]` with S2108 refuted. The builder accepts it (kind is checked, not status), but its Weights entry is now vacuous. Coordinator's call.
2. S2143 is a live user of S2102 absent from list Y8. Line added; if another group also removes that edge, merge.
3. Effective status: S4240-S4244 are `proved`, so refereed users (S2110, S2260, S2261, S2262, S2263, S2481, S2901, S2902, S3840, S3882, S4192, S4196) drop to `proved` until a referee reads them. Referee S4240, S4241, S4243 first; they carry the most.
4. S4241 first display and S4243 clause 2 rest on script outputs quoted, not re-run (N48).
5. Sealed texts of S2105, S2260, S2262, S2263, S2901, S2902, S3463 and others still name S2102, S2161, S2164 or S2221. Labels carry over; (a), (b) keep their letters in S4240.
6. S3024's sealed $a_{\rm full}(\Delta\rho_j)$ is defined on no card as a function of rank. The display is empty unless read as a supremum; W2-A and R12 read it as notation.
7. `attacks/round30-structure/28-referee25-general-mu-cells.md` audits statements that do not match S2160-S2165; its S2164 row is titled "Single-Ray Character Gram Matrix". It is the only referee of S2163 and S2164.
8. Route 25 line 179 says $s_{\mathbb R}(8)=12$ and Section 2.1 says "equivalently $\Omega_T=A_T$"; route text only, the cards are right.
9. N48: route 25 cites S0500 for "$a_{\max}\le3$ on 3 qubits", which S0500 does not state; other uses of that citation are unchecked.
10. N48: cards that apply (L2) with bound 6 at $\mu=6$ or real $\mu=8$ need the S2108 counterexample applied; I checked only the listed users.
