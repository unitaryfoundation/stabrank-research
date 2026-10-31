# Y1 report: successors of S0052 and S0065, and re-pointing

Round 36, second step. Group Y1, id block S4170-S4179. Used S4170, S4171; S4172-S4179 are free. Referee file: `attacks/round36-referee/referee-N35.md`. Plan: `attacks/round36-referee/plan-Y1.jsonl`, 80 lines. No note was needed: every proof is in a repository file.

| new card | replaces | what changed |
|---|---|---|
| S4170 | S0052, Wrong | $k\ge2$; threshold of Theorem 4.2; exceptional set; "sharp" made exact; rationality remark sealed |
| S4171 | S0065, Wrong | last clause at $k\ge3$ with explicit $\epsilon'$; first inequality of Cor 2.2 sealed; S0044 added |

Clauses of S4170: (1) Gauss sums, (2) rationality, (3) closure off $E$, (4) Theorem 4.2. Clauses of S4171: (1) Lemma 2.1, (2) Cor 2.2, (3) the class at $k\ge3$.

**Do S0620, S3621, S3783, S4060 already hold the theorem?** Not whole.

- S3783 at $F=\mathbb F_2^n$, $S=\Lambda_k$ is clause (3), in the same ceiling form. It is the nearest, and its proof is one of S4170's pointers. It lacks (1), (2), (4).
- S3621 has the closure off $E$ at the exact threshold, per piece. Its hypothesis is a congruence, and it has no count over low flats.
- S4060 has the count with flats and no closure clause, which is why Z5 kept S0052 on S2669.
- S0620 is the span form only.

None holds Lemma 4.1, and all four rest on S0052 for it, so none can carry `superseded_by` without a cycle. So S4170 is one new card, and the four stay as they are. S3783 stays the citation for closure on a proper flat: S2143 and S3024 are re-pointed to it.

Sealed S0052 at $k\ge2$ follows from S4170: (3) takes a real $T$, and $e$ may be replaced by $\lfloor e\rfloor$.

## Table

Range gives the $k$ the card applies at. "route" names the file checked for a citation.

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0052 | (1), (4) | S0053 | re-point | S4170 | $k=5$. |
| S0052 | (1) | S0054 | re-point | S4170 | $k=5$; Thm 10.1 rests on Lemma 4.1. |
| S0052 | (4) | S0155 | re-point | S4170 | $k=5$. |
| S0052 | (4) | S0620 | re-point | S4170 | $k\ge2$; this card's threshold is now sealed. |
| S0052 | (4) | S0621 | re-point | S4170 | $k\ge3$. |
| S0052 | (4) | S0740 | re-point | S4170 | $k\ge2$; card already excludes $k=1$. |
| S0052 | (3) | S1120 | re-point | S4170 | $k\ge2$; $E$ the exempt union, $x+v\ge3$ implies the ceiling form. |
| S0052 | (1) | S1303 | re-point | S4170 | Only $v\ge d'$, which has no $k$. |
| S0052 | (3) | S1307 | re-point | S4170 | $k\ge4$; analyses the pairing. |
| S0052 | (1) | S1344 | re-point | S4170 | $j\ge2$; Lemma 4.1 in the rerun pairing. |
| S0052 | none | S2141 | drop | - | Route 24 Thm 1.2 uses S0047 and Lemma 2.1 only, so its $k\ge1$ is safe. |
| S0052 | closure on $A_T$ | S2143 | re-point | S3783 | Route says $k\ge1$; proved at $k\ge2$ only. See real losses. |
| S0052 | none | S2150 | drop | - | $k>2\mu_0$; display is S4104(3). |
| S0052 | none | S2240 | drop | - | Route 29 Thm 2.1 is valuations and counting. |
| S0052 | none | S2486 | drop | - | Route 10 never cites it. |
| S0052 | (3) | S2669 | re-point | S4170 | $k\ge2$; closure clause of (2), which S4060 does not state (N06). |
| S0052 | none | S2687 | drop | - | $k\ge3$; route 20 never cites it; display is S3000(3). |
| S0052 | none | S2705 | drop | - | $k=3$; clause 1 is S4060. |
| S0052 | none | S2724 | drop | - | $k\ge2$; S2240(1), S2400 (R06); route 22 never cites it. |
| S0052 | none | S2880 | drop | - | $k\ge2$; last step is S3783, already in `uses` (N14). |
| S0052 | (3) | S2941 | re-point | S4170 | $k\ge2$; route 33 applies closure with an exception set. |
| S0052 | none | S2948 | drop | - | S2683(1), S2240(1) and a direct count (R08). |
| S0052 | none | S2958 | drop | - | Valuation-free; clause 2 only compares. |
| S0052 | (3) | S3000 | re-point | S4170 | $k\ge2$; route 36 Thm 2.1, last step. |
| S0052 | none | S3002 | drop | - | S3000, S2401, dimension counts (R11). |
| S0052 | closure on $F_m$ | S3024 | re-point | S3783 | Setting of S2880, $k\ge2$; route 37 ends (2) with closure on a subflat. |
| S0052 | none | S3025 | drop | - | Route 37 Thm 4.1 never cites it; S3881, S3882, S4119 carry closure. |
| S0052 | none | S3221 | drop | - | $k\ge3$; enters only through S4147 (N10). |
| S0052 | none | S3269 | drop | - | Closure is S3621, already in `uses`. |
| S0052 | none | S3275 | drop | - | $k=9$; closure is S3621. |
| S0052 | none | S3276 | drop | - | $k\ge7$; closure is S3621. |
| S0052 | none | S3277 | drop | - | $k=5$; closure is S3621. |
| S0052 | none | S3278 | drop | - | $k=7$; a count over pair flats. |
| S0052 | none | S3369 | drop | - | $k=5,7,9$; route 06 never cites it. |
| S0052 | none | S3460 | drop | - | Three clauses need no closure; the writeup cites S0052 as motivation only. |
| S0052 | (3) | S3560 | re-point | S4170 | $k\ge2$; stated card, clause 3. |
| S0052 | (1) | S3620 | re-point | S4170 | $k\ge2$. |
| S0052 | none | S3621 | drop | - | $k\ge2$; enters only through S3620 (N15). |
| S0052 | (2) | S3628 | re-point | S4170 | $k=7$. |
| S0052 | (3) | S3640 | re-point | S4170 | $k\ge2$; $e=e_{\mathrm{sh}}+4$. |
| S0052 | (2) | S3643 | re-point | S4170 | $k=7$. |
| S0052 | (2) | S3646 | re-point | S4170 | $k=5$. |
| S0052 | (3) | S3651 | re-point | S4170 | $k\ge2$; reruns the pairing, which is not in S3640's Statement. |
| S0052 | (3) | S3693 | re-point | S4170 | $k\ge2$; $e=e_{\mathrm{sh}}+2$; does the job of N30's S3783, on the whole cube. |
| S0052 | (1) | S3783 | re-point | S4170 | $k\ge2$. |
| S0052 | (3) | S3832 | re-point | S4170 | $k\ge2$. |
| S0052 | (3) | S3840 | re-point | S4170 | $k\ge2$; replaces N26's S4060 addition. |
| S0052 | (3) | S3846 | re-point | S4170 | $k\ge2$. |
| S0052 | (3) | S3851 | re-point | S4170 | $k\ge2$; union form. |
| S0052 | (3) | S3853 | re-point | S4170 | $k=7$; union form. |
| S0052 | (1) | S3881 | re-point | S4170 | $k\ge2$ (N31). |
| S0052 | (1) | S3882 | re-point | S4170 | $k\ge3$. |
| S0052 | (1) | S3886 | re-point | S4170 | Setting of S2880, $k\ge2$. |
| S0052 | (4) | S3906 | re-point | S4170 | $k\ge2$. |
| S0052 | (2) | S3911 | re-point | S4170 | $k=7$; W2-G note line 7. |
| S0052 | (3) | S4060 | re-point | S4170 | $k\ge2$; no point pieces needed now. |
| S0052 | (3) | S4093 | re-point | S4170 | $k\ge2$. |
| S0052 | (3) | S4104 | re-point | S4170 | $k\ge3$. |
| S0052 | none | S4119 | drop | - | $k\ge2$; reached only through S3783 (N27). |
| S0052 | (4) | S4121 | re-point | S4170 | $k\ge3$. |
| S0052 | (3) | S4147 | re-point | S4170 | $k\ge2$. |
| S0065 | (1) | S1640 | re-point | S4171 | Route 02 line 16. |
| S0065 | (1) | S1641 | re-point | S4171 | Stability form of Lemma 2.1. |
| S0065 | (2) | S1643 | re-point | S4171 | First inequality of Cor 2.2, now sealed (N41). |
| S0065 | (1) | S2141 | re-point | S4171 | Proof, line 90. |
| S0065 | (1) | S2143 | re-point | S4171 | $a_T\le\lceil\log_2D_k(\dim A_T)\rceil$. |
| S0065 | none | S2342 | drop | - | N38: never invoked. Same removal in Y3's batch. |
| S0065 | none | S2343 | drop | - | No layer count on the card; route cites S0065 only for $D_k$. |
| S0065 | none | S2365 | drop | - | The bound cited is not in S0065. See flags. |
| S0065 | (1) | S2561 | re-point | S4171 | $E_{2p}\le D_{2p}$ (N04). |
| S0065 | none | S2687 | drop | - | Route 20 line 393 means $h_{A_T}(k)=D_k$, which is S0047. |
| S0065 | none | S2702 | drop | - | Own RREF count; route 21 never cites it. |
| S0065 | none | S2703 | drop | - | Pair-disjointness count; route 21 never cites it. |
| S0065 | (1) | S2882 | re-point | S4171 | Route 30 line 186. |
| S0065 | none | S2941 | drop | - | Route 33 never cites it. |
| S0065 | none | S2958 | drop | - | Route 33 never cites it. |
| S0065 | none | S3020 | drop | - | Route 37 Thm 1.1 never cites it; count is S4090. |
| S0065 | none | S3066 | drop | - | Route 39 never cites it; stays stated. |
| S0065 | none | S3142 | drop | - | Route 43 never cites it. |
| S0065 | none | S3242 | drop | - | Route 48 never cites it. |
| S0065 | none | S3560 | drop | - | Route 16 never cites it. |
| S0065 | (1) | S4119 | re-point | S4171 | Low-flat count, route 37 line 145 (N27). |
| S0065 | (1) | S4124 | re-point | S4171 | Layer-section bound. |

## Real losses

**S2143 at $k=1$. This is the only one.** Route 24 Theorem 2.2 is stated for $n\ge k\ge1$, the sealed card has no range, and its 2-adic branch applies S0052 at every $k$.

- Check: $k=1$, $n=11$, $M=2^{11}$, all pieces $i^{\epsilon\cdot x}$ on the full cube, $T=[M]$. Each coefficient is $(i-1)^{-11}$ times a sum of 11 units, so it has $v=-11$ and is non-zero.
- Then $U_T=\emptyset$, $a_T=4$, $e_T\le11$, $d_{\mathrm{cap}}(T)\le10$ and $\dim A_T=11$. Clause 1 gives $\Lambda_1\subseteq\mathrm{cl}_1(\emptyset)=\emptyset$, which is false. Clause 2 fails too.
- The sealed $e_T$ (in $v_2$, with the gcd) is $11$, and the route's is at most $11$. Only a hybrid reading, $\varpi$ units with the gcd, gives $22$ and avoids this. So I did not mark it refuted; the plan line has a `doubt`.
- What stands at $k=1$: the polynomial branch. The 2-adic branch holds there at the $k=2$ threshold, by $v\ge d'$. That form is on no card.
- Cost: none live. S2143's three users are S2144, S2145, S2483, all dead.

No other live user applies S0052 at $k=1$. Cards with no stated range either sit in the setting of S2880 ($k\ge2$) or do not invoke S0052 (S2141, S2240, S2486, S2958, S3002, S3269, S3460).

No live card takes the last clause of S0065, at any $k$. The 22 users take Lemma 2.1, Cor 2.2, or nothing.

## Flags not chased

1. **S2365 clause 1 looks false.** It bounds $F(D^n_k)$ by $\binom nk^{-1}\max_r2^{-r}\binom kr$, citing S0065 and S1641, which do not contain it. At $k=1$, $(\lvert e_1\rangle+\lvert e_2\rangle)/\sqrt2$ gives $F\ge2/n$ against $1/n$. At $k=2$ the uniform state on a 6-subcube gives $F\ge\frac{225}{64}\binom n2^{-1}$ against $\binom n2^{-1}$. `status: proved`, no users. Plan line carries a `doubt`.
2. S2342: the removal of S0065 duplicates Y3's N38 correction. S0620 also has a line from Y2. S0053 has N39's addition of S0054 in Y3's batch.
3. N26 asks to add S2952 to S3840. Not handled here. Its addition of S4060 to S3840, S3846 and N30's of S3783 to S3693 are replaced by S4170(3).
4. S4060 keeps S0620 in `uses`, cited only for the threshold, now in S4170(4). Harmless.
5. N05's possible gain: $\min(k,\cdot)$ in place of $a_N$ is in S3621 and not claimed in S4170.
6. N01: cards with an $M$-based $a_N$. S4170(3) needs $|\Lambda_k\setminus E|\le2^a$. Not rechecked for those cards.
7. S3631 and S1364 keep S0052 in `related`. Sealed texts that name S0052 cannot change; S2669's does.
8. N35's flag on S0044 stands: $\rho_k$ depends on $n$. S4171 defines it that way.
