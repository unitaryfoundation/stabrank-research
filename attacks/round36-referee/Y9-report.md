# Y9 report: successors and re-pointing (round 36, second step)

Date 2026-10-31. Id block S4250-S4259; used S4250-S4254. Plan: `attacks/round36-referee/plan-Y9.jsonl`, 27 lines (5 roots, 5 new cards, 17 users). Cards: `attacks/round36-referee/cards-Y9/`. No `Y9-note.md`: every proof is in a route, a referee file or the card's Description.

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S1642 | - | - | refuted | S4250 | (2)'s last inequality reversed. Replaced by the $\frac18$ form for $q\ge k$. (1), (3) verbatim. S1641 moved to `related`. |
| S1642 | (1), Hamming cosets | S1644 | re-point | S4250 | (ii) reuses dimension and $\sigma=1$ of the cosets. |
| S2121 | - | - | refuted | S4251 | Item 2 rewritten in route's $\kappa i^\lambda(-1)^q$. Items 1, 3 kept. S2100 out; S0001 kept for the normal form. |
| S2121 | none | S2204 | drop | - | Only in route remark (iib), which the sealed (3b) omits. |
| S2121 | none | S2500 | drop | - | Parity mod $\varpi$; "recovering S2121" is a back-reference; S2500 also covers integral targets, which S2121 does not. |
| S2124 | - | - | refuted | S4252 | Chain now $\min(s(\rho_T),e(B^{\rm cell}))$; bullet $\le0$. Clauses 2, 3 verbatim. |
| S2124 | preamble, $e_{\rm loc}\le e(B^{\rm cell})$ | S2125 | re-point | S4252 | Notation only, pass 4 Correct. |
| S2124 | clause 2, preamble | S2130 | re-point | S4252 | $T=K_T$ on pure cells. False links unused. |
| S2124 | clause 1 with $s(2)=2$ | S2201 | re-point | S4252 | Description cites it; depth comes through S4253, and the used link stands. |
| S2124 | none | S2203 | drop | - | Theorem 2.5 pins through S2126, S2201 only. |
| S2124 | none | S2204 | drop | - | Theorem 3.1 pins through S4190 and holonomy. |
| S2124 | none | S2205 | drop | - | Theorem 3.2 uses S2201(2), S0921. |
| S2124 | preamble, $e_{\rm loc}\le e(B^{\rm cell})$ | S2206 | re-point | S4252 | Theorem content comes from S2125. |
| S2126 | - | - | refuted | S4253 | Setting replaced by S2200; route Theorem 2.3 items 1-4; tie parenthetical dropped. |
| S2126 | route Theorem 2.3 items 1-3 | S2201 | re-point | S4253 | Route 27 cites exactly these, in the S2200 setting, with $N_p\ne\emptyset$ internally. |
| S2126 | none | S2202 | drop | - | Theorem 2.4 regroups by hand; S0921 Lemma 2.1 only. |
| S2126 | route Theorem 2.3(1) | S2203 | re-point | S4253 | Pinning on non-constant $N_p$ is item 1. |
| S2126 | none | S2205 | drop | - | Its "pinned edge" clause is unsealed; sealed text never reaches it. |
| S2126 | none | S2510 | drop | - | Route 11 never cites it; N69 agrees. |
| S2180 | - | - | refuted | S4254 | $\sigma^{-1}$, $\dim U$ by Parseval, $d$ by the support's direction, $\beta$ relative to a section. S0144 to S0001; S1320 out. |
| S2180 | clause 2, $\alpha$ on support | S2183 | re-point | S4254 | Parenthesis of clause 2. Verdict Gap unaffected. |
| S2180 | clause 2, Pauli slices | S2280 | re-point | S4254 | Route 31 already uses $\sigma_l^{-1}$. |
| S2180 | clause 2, $U_l$, $\alpha_l$ | S2281 | re-point | S4254 | No dimension formula used. |
| S2180 | clause 2 | S2282 | re-point | S4254 | Slices, $U_l$, inverse transform. |
| S2180 | none | S2283 | drop | - | Corollary of S2282; only $s'_l$ notation in the Description. |
| S2180 | clause 2, Pauli slices | S3728 | re-point | S4254 | Pass 4 Correct; its count is now sealed in S4254. |
| S2183 | none | S2282 | drop | - | Route 31 Theorem 3.1 proves its own fibre law; "repairs S2183" is a back-reference. |
| S2183 | none | S2283 | drop | - | "Removing" hypotheses of S2183 is a back-reference. |

S2183 itself (Gap): left in place, no corrected card. A repair needs more than one line: $M=4L+2$ and $e$, the atom list, clause 2's proof by S4181, and clause 1, whose sealed form is empty and is an open case of S1546.

S2503, S3815 (S2121), S3530 (S2180) are refuted, and S2126 (S2124) is refuted here; no line. S2509 (S2126) and S3729 (S2180) are Wrong in pass 4 and not in my list; no line. N69 lists S2126 as never invoked by S2509.

Checks: every `uses_remove` read from the card's current `uses`; every id exists or is in S4250-S4254; no cycle (S4250 to S4254 use only older cards, and each user reaches its new card without a path back). JSON written by hand; Bash is blocked, so not machine-validated. S4251 has no user after the drops; it stays as the record.

## Real losses

None: no listed user needed a false clause. Clauses lost, each with no user:

- S1642: $(\frac14-o(1))((k-1)!!/\epsilon)^{2/k}$; now $\frac18$, for $q\ge k$.
- S2124: $s(\rho_T)\le e(B^{\rm cell})$; equality $-v(b_l)=0$ on private cells.
- S2126: every edge clause in the half-flat setting (F1)-(F3). S4253 gives the route's version.
- S2180: $\dim U=k-d$, $2^d=|\sigma|^2$; normalisation $2^{-k}$. The cylinder form is S3728.

## Flags not chased

1. Effective status: S4250 to S4254 are `proved`, so S1644, S2125, S2130, S2201, S2203, S2206, S2280, S2281, S2282, S3728 and their downstream drop to `proved` until a referee reads them. Referee S4252, S4253, S4254 first.
2. N72 flags S2281(1), (2) and S2282(2) as false or unsupported (Example K, $L=3$), and S2283 as resting on them. I re-pointed only the S2180 edge. These three stay `refereed` with a false clause on record.
3. S2183 stays `refereed` under verdict Gap and has no users after this plan; coordinator to decide (`doubt` in the plan).
4. S2203's proof, route 27 line 246: the level-cut step assumes cell-constancy on pinned blocks in the sentence "$t|_{F_b}$ is still constant". Not checked.
5. Route 27 Remark 2.2 calls S2126's half-flat presentation equivalent to S2200; N64's forest shows it is not. Route text only.
6. Sealed texts still naming refuted cards: S2130 (S2124), S2500 (S2121), S2280 (S2180). The labels carry over to S4252, S4251, S4254.
7. Route 02 Prop 2.2(2) keeps the reversed inequality; route 23 Theorem 2.1(1) keeps the false link; route 26 Lemma 1.1 keeps the $2^{-k}$ form. Route text only.
8. The other flags of N53, N64, N68 are unchanged and not chased.
