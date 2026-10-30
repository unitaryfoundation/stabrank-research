# W2-B report (round 35, wave 2)

Id block S3800-S3819; used S3800-S3815. Cards in `attacks/round35-repair/cards-W2-B/`, proofs not in a route in `attacks/round35-repair/W2-B-note.md`. Nothing edited in `ledger/`.

## Report table

Roots first. `superseded_by` takes one id, so the first successor listed is the one to enter; the others go in `related` or History.

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S2484 | Wrong | S3801, S3800, S3802, S3803, S3804 | refuted, `superseded_by: S3801` | - | - | Rank clause false, unused, no successor. Strict bounds need $|T|<\mu$. Other clauses true, one card each. |
| S2483 | Overclaimed | S3805, S3806, S3807 | deprecated, `superseded_by: S3805` | - | - | Three side clauses false, none used. Conclusion true; restated for any ambient flat. |
| S2502 | Wrong | S3809, S3808 | refuted, `superseded_by: S3809` | - | - | Real-phase disjunct false at $e_k=1$; corrected to $e_k\ge2$. Clause 1 true. |
| S2504 | Wrong | S3810 | refuted, `superseded_by: S3810` | - | - | Clause 2 false, no use, repair is a tautology: no successor. Clause 1 true. |
| S2506 | Overclaimed | S3812, S3811 | deprecated, `superseded_by: S3812` | - | - | Clauses 1, 2 true. Clause 3 undefined and unproved, no real use: no successor. |
| S2520 | Wrong | S3814, S3813 | refuted, `superseded_by: S3814` | - | - | Fixed $\tau_0$ with $\ell$ forms false. True after re-extending $q_0$ off $A_0$; proof in note N2. |
| S2503 | Wrong (found here) | S3815 | refuted, `superseded_by: S3815` | - | - | Regime II fails at $c_i\zeta_{ij}+c_j=0$; explicit example in note N3. Everything else true. |
| S2484 | Wrong | - | - | S2485 | (a) S3801 | Needs only $c^*_l\ge2$ and the set identity; rank is its own hypothesis (R03). |
| S2484 | Wrong | - | - | S2486 | (b) drop | Proof invokes neither S2484 nor S2481 (R03). |
| S2484 | Wrong | - | - | S2488 | (b) drop | Uses only the definition of $F_*$; no codimension or rank fact. |
| S2484 | Wrong | - | - | S2784 | (a) S3800 | Clause 1: $E=C_T^H\setminus U_{\le T_*}$, $G=A_l$. |
| S2484 | Wrong | - | - | S2801 | (a) S3800 | Clause 1 on in-layer $\Omega_T^\circ$. (2), (3) are self-contained double counts. See flag F1. |
| S2484 | Wrong | - | - | S2802 | (b) drop | Not cited in route 26 Section 3 or the card; codimension reaches it through S2801. |
| S2484 | Wrong | - | - | S2842 | (b) drop | Route 28 Thm 3.1 proves (2) directly; no citation. |
| S2484 | Wrong | - | - | S2843 | (a) S3801, S3802 | Hull punctures of codimension $\ge2$, and Kraft sum $\ge\frac14$ from the identity on $F_*$. |
| S2484 | Wrong | - | - | S2844 | (b) drop | Codimension law comes from S2842(2), already in `uses`. |
| S2484 | Wrong | - | - | S2905 | (c) demote to stated; S2484 to S3805 | Citation is to a nonexistent Theorem 3.3. Clause 1 has no source; last sentence of (2) false. See F2. |
| S2484 | Wrong | - | - | S2944 | (a) S3800 | Clause 1 on $\Omega_T^\circ$, $\Omega_{T,a}^\circ$ with $G=B_l,D_{l'}$. (2), (3) self-contained. |
| S2484 | Wrong | - | - | S2950 | (b) drop | Not cited in route 33 Theorem 6.1; Kraft input is S2905. R09 faults stand separately. |
| S2484 | Wrong | - | - | S2957 | (b) drop | Comes through S2944(3) and S2345(2). |
| S2484 | Wrong | - | - | S2964 | (b) drop | Not in route 34; codimension is cited to S2801, S2842. |
| S2484 | Wrong | - | - | S2980 | (a) S3800 | Route Thm 1.1(c), hull law on $\Omega_T^\circ$. S2980 itself is with W2-E. |
| S2484 | Wrong | - | - | S2982 | (b) drop | Route Thm 3.1 takes $c_j\ge2$ from S2842(2), S2801(1). |
| S2484 | Wrong | - | - | S3121 | (b) drop | Not in route 42; $\rho_{l'}\ge2$ comes from S2842. |
| S2484 | Wrong | - | - | S3224 | (b) drop | Part 2 is S2905 restated; inherits S2905's status. See F2. |
| S2484 | Wrong | - | - | S3363 | (b) drop | Not in krypton route 06; uses S3121 and S2842. |
| S2484 | Wrong | - | - | S2983, S2984, S2985 | none | Wrong cards held by W2-E. |
| S2483 | Overclaimed | - | - | S2486 | (a) S3805, S3806 | Slice $F$, then $\mathrm{codim}_F\ge c_l-r$ for meeting punctures. S2480(2) is already in `uses`. |
| S2483 | Overclaimed | - | - | S2488 | (a) S3805, S3807 | Point-anchored coset and slicing inside $F_*$. |
| S2483 | Overclaimed | - | - | S2784 | (b) drop | Cited only in route 25 Sections 0, 3, for S2782; not in Theorem 5.1. |
| S2483 | Overclaimed | - | - | S2801 | (b) drop | Used only in route Thm 2.1(3), a clause not sealed. |
| S2483 | Overclaimed | - | - | S2842 | (b) drop | Not in route 28. |
| S2483 | Overclaimed | - | - | S2944 | (b) drop | Not in route 33. |
| S2483 | Overclaimed | - | - | S2782 (not listed) | (a) S3805, S3806 | Route 25 Thm 3.2(3): anchored at $x_0$, bound $\ge c_l-r_{\mathrm{low}}$ on meeting punctures. |
| S2483 | Overclaimed | - | - | S2963 (not listed) | (a) S3805, S3806 | Same use inside $E_0$. |
| S2483 | Overclaimed | - | - | S3165 (not listed) | (a) S3805 | One hyperplane through $x_0$ missing $A_{T'}$. |
| S2483 | Overclaimed | - | - | S2487, S2780, S2783, S3240 (not listed) | (b) drop | No invocation in the proofs; S2783 gets it through S2782. |
| S2483 | Overclaimed | - | - | S2985 | none | Held by W2-E. |
| S2502 | Wrong | - | - | S2503 | (d) refute; S3815 | S2502 to S3808, S3809. Refutation is on its own account, not from S2502. |
| S2502 | Wrong | - | - | S2505 | (b) drop | Proof is S2122(1) and S2204 only. S2503 to S3815. |
| S2502 | Wrong | - | - | S2506 | (b) drop | Clause 2 proof is direct mod $\varpi^3$; S3811, S3812 do not list it. |
| S2502 | Wrong | - | - | S2507 | (b) drop | Step relations are hypotheses. S2503 to S3815 (label only). |
| S2502 | Wrong | - | - | S2509 | (a) S3809 | Clause 1 needs disjunct (b), $e_k\ge1$, gap $\ge2$. S2503 to S3815. |
| S2502 | Wrong | - | - | S2510 | (a) S3808 | Step at most 2 is S3808(1). S2503 to S3815. |
| S2502 | Wrong | - | - | S3522 | (b) drop | Top tie is direct parity; route cites S2502, S2506 only as a closing remark. |
| S2502 | Wrong | - | - | S3524 | (b) drop | Clause 1 is S2501(2); add S2501 to `uses`. Otherwise with succ-14. |
| S2502 | Wrong | - | - | S3521, S3523, S3533 | none | Already refuted, with wave 1. |
| S2504 | Wrong | - | - | S2683 | (b) drop | Route 20 names only the range S2500-S2507 as background; the proof is a direct reduction mod $\varpi^3$. |
| S2504 | Wrong | - | - | S3521 | none | Already refuted. |
| S2506 | Overclaimed | - | - | S3522 | (b) drop | See above; no clause of S2506 used. |
| S2506 | Overclaimed | - | - | S2667, S3520 (not listed) | (b) drop | Their proofs redo the S2506(2) argument in place and do not cite it as a step. |
| S2506 | Overclaimed | - | - | S3526 (not listed) | (b) drop | Per-edge $\delta\in\{1,2\}$ is not in S2506; it comes from phantom reduction. |
| S2506 | Overclaimed | - | - | S3523, S3533 | none | Already refuted. |
| S2520 | Wrong | - | - | S2521 | (a) S3814 | Needs $\deg q\le2$, unit modulus, $\ell_j$ forms; all hold for $q_0'$. Sealed bound stands (note N2). |
| S2520 | Wrong | - | - | S2860, S2864, S2865 | (b) drop | Route 29 names S2520 only in its focus line; proofs use S2340, S2522, S2524. |
| S2520 | Wrong | - | - | S3060 | (b) drop | Not in route 39 or the card. R13 faults stand separately. |

## Wrong cards

- **S2484.** Rank clause: false when $\rho_T<|T|$, never proved, and no route or card uses $N_T|_{F_*}$ outside S2484 itself, so it has no successor. S3800 states the hull law for any set $E$ and any flat $G$, because most dependents apply it to subsets of a cell, which S2484 never covered as sealed.
- **S2502.** Only the third disjunct of clause 2 is false. S3808 is clause 1, S3809 is clause 2 with (c) reading $e_i>e_k\ge2$. No dependent needs $e_k=1$: the real-phase sentence of S2503 needs only $e_k\ge3$.
- **S2504.** S3810 is clause 1. Its proof never used S2502.
- **S2520.** S3813 is clause 1, with $\ell_y$ linear. S3814 is the corrected clause 2. The route's span step is false; the proof in note N2 is new but elementary and follows the repair in `referee-R04.md`.

## Overclaimed or Gap cards

- **S2483.** Sealed text is false in three side clauses, so deprecate. All dependents anchor at a point of the cell or in a kernel flat and use $r\le|S|$ and $\mathrm{codim}_F\ge c_l-r$ on meeting punctures; none uses a false clause. I checked for $m_{\mathrm{low}}$ in the cards: none.
- **S2506.** Sealed clause 3 is not a usable statement, so deprecate. S3811, S3812 are clauses 1, 2. The hypothesis of S3812 is weakened to cells meeting $W_{\max}$, which is what the proof uses. The $2\Delta+2$ bound is lost as a general theorem; S2510 proves its own bound on loopy cluster hypergraphs and does not rest on it.

## Dependents

Summary of real losses. S2484 has 22 `uses` entries, 19 live once S2983-S2985 are set aside. Of those only S2485, S2784, S2801, S2843, S2944, S2980 really invoke it, and S2905 by a wrong citation; all but S2905 go through. Of the 15 `uses` entries of S2483, S2486, S2488, S2782, S2963, S3165 invoke it and go through (S2985 is with W2-E, S2484 is refuted). S2502 is really invoked by S2503, S2509, S2510, and all go through. S2504 and S2506 have no live invoking dependent. S2520 has one, S2521, which goes through. No listed dependent needed a false clause of a root. The losses are S2506(3) (unproved, unused), S2504(2) (false, unused) and the rank clause of S2484 (false, unused).

Status caution: re-pointing a `refereed` card (S2782, S2784, S2801, S2843, S2905) onto S3800-S3815, all `proved`, drops its effective status to `proved` until these cards get a referee. They are short; S3814 and S3815 are the two to check first, since their proofs are new.

## Notes

- **F0, S2503 (found here).** Sealed Regime II fails when $c_i\zeta_{ij}+c_j=0$: S2122 assumes non-zero coefficients, S2503 does not. $n=2$, $s_1=(-1)^{x_1}$, $s_2=(-1)^{x_1\oplus x_1x_2}$, $s_3=\mathbf 1_{x_2=0}$, $c=(-\frac12,\frac12,1)$, $t=(1,1,0,1)$, $T=\{1,2,3\}$. Note N3 gives the correct clause, and S3815 carries it. S2503 was not in any referee batch of this round.
- **F1, S2801.** The last clause of (3) (an unpunctured subflat of codimension at most 1 in $F_*(T)$ under density $\le2^{-s}$) is in no proof, and density alone cannot give it (note N4). I have no counterexample inside a decomposition of $\mathbf 1_{\Lambda_k}$, so this is a gap, not a refutation. I found no card using the clause. Coordinator: record in History. A demotion would cascade through S2802, S2944, S2957, S2964, S2980, S2982, so that is your call, or a successor without the clause.
- **F2, S2905.** Not caused by S2484. (1) cites S2485(1) for a ceiling $c_1(M_0)+2(k-1)$ that no card states, and the route's "Theorem 3.3 (S2484)" does not exist. The last sentence of (2) asserts $K\le(2^k-1)2^{-(r-1)}$, false for two independent hyperplanes at $d=6$ ($K=1$) (note N5). The first sentence of (2) follows from S3805, the restriction from S2481(1), and (3) from S2165, S2220. Demotion lowers S2950 and S3224(2), including its $k=1$ branch. Referees did not cover S2905 this round.
- **Beyond my list.** S2483 and S2506 are deprecated, so their dependents outside the brief's list would taint: S2487, S2780, S2782, S2783, S2963, S3165, S3240, S2667, S3520, S3526. Rows above cover them.
- **Citation errors with no effect.** Route 14 cites S2504 for a constant ratio on a 2-cell (it is S2122). The proof sketch of S2801(2) cites S2486(1) for a double count that needs no citation.
- **Not done.** I did not re-referee dependents beyond the invoking step. S2802 against route 26 is with W2-E.
