# Y15 report (round 37, successors and re-pointing)

Id block S4310-S4319; S4319 is unused. Date 2026-10-31. Plan: `attacks/round37-referee/plan-Y15.jsonl`, 19 lines. Cards: `attacks/round37-referee/cards-Y15/`, 9 files. Proofs not in another file: `attacks/round37-referee/Y15-note.md`.

No card outside this list has any root in `uses`, except S2220 (grep of the `uses` lines of `ledger/cards`).

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0387 | none | none | refuted, successor | S4310 | "Resolves to a stabilizer state" fails at Example 4.3, $|Z_2|=10$. Exact target and depth bound kept; setting written out. |
| S0158 | none | none | refuted, successor | S4311 | Deep web misses $C_y$ at $n=6$, $T=0$. Inequality and parenthetical kept for any decomposition; replacement at $T\ge10$ off $\mathrm{cl}_5(U)$. |
| S2482 | none | none | refuted, successor | S4313 | Orthogonality dropped; $d_{\min(q,m)}$ unproved. Hypothesis restored where needed; $C_\psi$ and $d_q$ bounds replace the end bound; clauses 2, 4 unchanged. |
| S2220 | none | none | refuted, successor | S4312 | Confirmed Wrong: display off by $2^{k-c}$ ($4=6$), and $\tau,-\tau$ break full rank. Distinct linear parts, corrected identity. |
| S2220 | clause 2, end bound | S2481 | re-point | S4312 | Clause 3 applies it on a pairwise separating $W$, with distinct linear parts and $|T|=\rho_T$. The bound stands. |
| S2220 | none invoked | S2482 | nothing | none | R10: listed, never invoked. Root is refuted; S4313 does not list it. |
| S2220 | any | S2905, S3224, S2950 | nothing | none | Already refuted or deprecated. |
| S0480 | none | none | deprecated, corrected | S4314 | Three conditions of S4234(4) added. Levels written out as $0\le j<e$. S0100 added. |
| S3612 | none | none | deprecated, corrected | S4315 | First clause restated for $R_k$. At $k=1$ it is sealed $r=2$. Consequences and $c_F\le3/8$ kept. S3613 added. |
| S0340 | none | none | deprecated, corrected | S4316 | Sfc bound kept. Consequence formalised for arbitrary $\Phi$. PSV clause moved to Description, for PSV's own targets. |
| S0050 | none | none | deprecated, corrected | S4317 | Last clause dropped. "Equivalent" becomes two one-way statements, shift $n$. Ranges written out. |
| S0059 | none | none | deprecated, corrected | S4318 | $2^{0.2285m}$ becomes $\xi(T)^m$, factor $\epsilon^2/(1+\epsilon^2)$; both propositions written out. S0040 added. |

## Confirmation of S2220

Wrong, on two independent counterexamples, written out in `attacks/round37-referee/Y15-note.md`, N1.

- New, not in R10: the sealed display of clause 2 has $v^\top M_S^\top\widehat y_0$ where $2^{-(k-c)}$ of it belongs. At $n=2$, $T=\{1\}$, $F=\mathbb F_2^2$, $S=\{x_2=0\}$, $c_1=1$ it reads $4=6$. The `## Proof` on the card ends with the right display. This needs no reading of "distinct".
- R10's flag: at $n=3$, $s_1=\mathbf 1$, $s_2=-(-1)^{x_3}$, $s_3=\delta_0$, $F=\{x_3=0\}$, $c=2$, "full column rank" fails. This one rests on "distinct" not meaning "up to sign".

Which clause S2481 invokes: only the end bound of clause 2, in its clause 3. That bound is proved in S4312 under what S2481 has. S4312 also removes the restriction repair of round 35, since $S$ is any subflat $F\setminus\Omega_T$, and it covers $\mu_4$ constants on $W$.

## Overclaimed cards: why a corrected card each

All five took a change of one clause or one hypothesis, and each corrected card has a proof in the Description, resting on the cited route and referee files. None was left. S4317 is the largest change: it writes out the ranges and definitions the root left loose, which is more than one line of text but one logical change.

## Real losses

No live user lost anything. S2481 keeps all clauses.

Claims withdrawn, none used by any card:

- S0158: the "However" barrier, and "the deep web meets $C_y$" outside S4311(3). At $\mathrm{thr}_T\ge0$ with low pieces in the cone it is a Gap, not refuted.
- S2482: the end bound with $d_{m(\psi)}$ at $1<m(\psi)<q$. No proof and no counterexample. S4313's $C_\psi$ form is the replacement.
- S2220: the end bound when $T$ holds $\tau,-\tau$ on $F$. No proof and no counterexample.
- S3612: $\chi(F^{\otimes8l+r})\le8^l\chi(F^{\otimes r})$ at general $r$. Open; it would follow from $\chi(F^{\otimes8})\le8$.
- S0340: "certifies $\Omega(n)$" at $\delta_{n,k}$.
- S0050: "no bounded-multiplicity class theorem lifts".

Effect on status: S2481 was `refereed` on `refereed` S2220. It now rests on S4312, `proved`, so its effective status falls to `proved` until a referee passes S4312. S4312 and S4313 carry a fresh proof by me, so they need a referee other than me. The other seven restate what a round 37 referee re-derived.

## Flags not chased

- `attacks/round30-structure/28-referee25-general-mu-cells.md` section 2.1 carries the same $2^{k-c}$ error in its cancellation equation, and "at most $2^c$ distinct characters" has the same up-to-sign slip. The round 31 referee passed it.
- `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Theorem 2.1 has the $d_{\min(q,m)}$ gap even with orthogonality; Theorem 1.2(3) still names S2220.
- S2481's sealed clause 3 names S2220. It cannot change, so the plan note carries the re-reading.
- S0340's `proofs` point into `attacks/dicke-program/`. I did not open them; S4316 does not need them.
- S3613's Description still says "not re-verified in this repository"; R27 hand-verified the identity.
- R08 reading note on S0387: the plan line carries it as a `doubt`.
