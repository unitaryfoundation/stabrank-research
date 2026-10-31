# Y10 report: successors and re-pointing for S2323, S2340, S2341

Round 36, second step. Agent Y10. Id block S4260-S4269; used S4260, S4261, S4262. Date 2026-10-31. Plan: `attacks/round36-referee/plan-Y10.jsonl`, 30 lines. Cards: `attacks/round36-referee/cards-Y10/`. No note: every proof is in a route file or a referee file. Step 4 skipped, as the list says.

## Which clause each user needs

- No user reads clause 1 of S2323 at $\psi=0$. Every target is $\mathbf 1_{\Lambda_k}$ or its transform.
- No user reads the middle link of the S2340 chain. They read the forms, $\dim\mathcal C$, or the outer members.
- No user needs S2341 Part 3. S2682(3) names Branch 1 but states the hypothesis in its own parenthesis. No user reads the strict bound.
- S2341(1) is used on subflats, not only on $A_l\cap A_{l'}$. So S4262(1) is stated on any flat $F$, for any two pieces.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2323 | - | - | deprecated | S4260 | Fails only at $\psi=0$; N65 recommends deprecated. Same text, "every nonzero $\psi$", $n\ge1$. S0101 added. |
| S2323 | none | S2324 | drop | - | N65: nothing used; $s\le2r-1$ comes from S2322. Moved to `related`. |
| S2323 | notation, (3) | S3502 | re-point | S4260 | N44 kept the edge: source of $D_B$; clause 3 is the general identity. |
| S2323 | reduction | S3508 | re-point | S4260 | Names the reduction of $D^n_k$, nonzero. |
| S2323 | reduction | S3513 | re-point | S4260 | N110: S2323 stays. Nonzero target. |
| S2323 | none | S3518 | drop | - | N110: decomposition is a hypothesis, never invoked. Moved to `related`. |
| S2323 | $M'\le2M-1$ | S3519 | re-point | S4260 | Nonzero target. Stays `stated`. |
| S2323 | notation, (2) | S4202 | re-point | S4260 | "Notation of S2323" and the independent reduction; both in S4260. |
| S2340 | - | - | refuted | S4261 | Middle link false at $n=1$, $s_1=s_2=\lvert0\rangle$. One term corrected, plus "sign function"; S2240 removed from `uses`. |
| S2340 | form $\widetilde B$ | S2860 | re-point | S4261 | Clause 1 reads the form and its rank. |
| S2340 | (1),(2), outer chain | S2864 | re-point | S4261 | Merged dimension and $\lvert\langle s\vert s\rangle\rvert^2=2^{-(c_1+c_2)}$; both stand. |
| S2340 | none | S2926 | drop | - | One quadratic form, Dickson; route 32 never cites it. |
| S2340 | none | S2927 | drop | - | Computation on one form; route 32 never cites it. |
| S2340 | (1),(2) | S3066 | re-point | S4261 | Route 39 Thm 4.1 cites them; stands. Stays `stated`. |
| S2340 | (1), notation | S3904 | re-point | S4261 | Forms and sign kernel; N24: does not use the false display. |
| S2340 | form of $r_{ll'}$ | S4123 | re-point | S4261 | N07 asked for this edge on S2685. |
| S2340 | (2) dimension | S4155 | re-point | S4261 | Clause 1 proof quotes the dimension formula; stands. |
| S2341 | - | - | refuted | S4262 | Part 3 false; strict bound false. Density hypothesis $\le\frac1{16}$, $\le$ for $<$, clause 1 on any flat. |
| S2341 | Branch 1, by name | S2682 | re-point | S4262 | Sealed parenthesis is the hypothesis; Branch 1 is S4262(3)(a). |
| S2341 | (1) | S2781 | re-point | S4262 | Clause 3: atom $\le\frac34$ on $F$, now sealed on a flat. |
| S2341 | (1) | S2782 | re-point | S4262 | Route table names it for $b^*(2)=2$. |
| S2341 | none | S2926 | drop | - | As for S2340. |
| S2341 | none | S2927 | drop | - | As for S2340. |
| S2341 | none | S2962 | drop | - | Route 34 never cites it; support via S3854, S2781, S2782. |
| S2341 | none | S2963 | drop | - | Same. |
| S2341 | (1) | S3066 | re-point | S4262 | Route 39 line 206 uses the atom bound. Stays `stated`. |
| S2341 | none | S3381 | drop | - | N84: listed, never invoked. Route 07 uses minimum distance of degree 2. |
| S2341 | none | S3382 | drop | - | N84: same. |
| S2341 | (1) | S4123 | re-point | S4262 | $\lvert Q_{123}(+1)\rvert\le\frac34$ on $A_{123}$, and $r_{ll'}$. |
| S2341 | (1) | S4140 | re-point | S4262 | Z7 note, $m=2$: density $1$ or at most $\frac34$. |
| S2341 | none | S4141 | drop | - | N89: its $\frac34$ is for one pair atom; Z7's degree-2 argument replaces it. Moved to `related`. |

Plan lines: 3 roots, 3 new cards, 24 users. S2926, S2927, S3066, S4123 have one line each for both roots.

## Real losses

None. No user moves to `stated`. S3066 and S3519 were already `stated`.

What is lost is text only:

- S2341(3) under $\dim A_l>T_*+2$ alone. It is false. S4262(3) needs $|A_l\cap U_{\le T_*}|\le\frac1{16}2^{\dim A_l}$, for example $16|L|2^{T_*}\le2^{\dim A_l}$.
- Route 03 Theorem 2.1(3), Branch 2: the mass claim $\frac18 2^{\dim A_l}$ in $\mathrm{Ov}_3$. It was never sealed, and N52 finds it unproved. S4262 does not state it.
- S2341's strict $r_{ll'}<2\log_2(\cdot)$, now $\le$.

## For the coordinator to decide

- **S2323 is `deprecated`, not `refuted`**, on N65's treatment: the statement is at fault, not the proof, and N65 says the row becomes Minor if $\chi(0)$ is ruled undefined. S2340 and S2341 are `refuted`: explicit counterexamples in N52. The `doubt` on S2323 says so.
- **Pass-4 users dropped, not re-pointed:** S2324, S3518, S3381, S3382, S4141. The list says re-point only, but each referee file says the edge is never invoked, and a drop gives no status line either. The uses agent may emit the same removals; each such line carries a `doubt`. If you prefer edges kept, use S4260 or S4262 as target.
- **S4262(1) is wider than the root**, on purpose: any two pieces, any flat $F$ in the intersection. N07 and N10 both record that the root is used on subflats. The proof is the same; S4261(2) applies to $\tau_l\mathbf 1_F$, $\tau_{l'}\mathbf 1_F$.
- **S4261's preamble** also fixes Hermitian lifts and says "sign function", after N52's note that $\varepsilon$ is no character. Delete that phrase if you want the strict one-term fix; nothing else depends on it.
- **S3066**: both edges re-pointed, not dropped. Route 39 Theorem 5.2 does not name them, but sections 3 and 4, which feed the card, do, and the sealed text names the range. It stays `stated` either way.
- Sealed texts of S2682, S2860, S2864, S3066, S3508, S3513, S3904, S4123, S4202 still name the roots (immutable). The History notes point to the successors.

## Flags not chased

- **S3383** lists S2341; it is in list Y12, not mine. N84: never invoked. Its plan or successor should drop the edge, or it is tainted by the refuted root.
- $\chi(0)$ is fixed only in S1160, not in S0001 (N65 flag). Other cards saying "every $\psi$" may have the same edge. S2320 clause 2 was read for $k\ge1$ by N65.
- Route 02 line 18: $2-2^{-n}<2^{n+1}/(2^n+1)$ is false at $t_0=0$. Not sealed in these cards.
- Route 25 line 289 miscites S2341(1) for the gap-1 set of S4141(3); Z7's note has the right argument.
- S2340's unsealed proof has $2^{-|G_1|-|G_2|}$, sizes where logs are meant. The route is correct; the root is `refuted` anyway.
- S4262 rests on S2242, which rests on S2241. Both were last refereed in `attacks/round31-argon/15-referee-round30-waves22-31.md`; not rechecked here.
- S0100 is a definition card with `status: stated`; S4260 lists it, as S2323 did.
