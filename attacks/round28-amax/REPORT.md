# Round 28 report: the growth of A(M), from both sides

Written 2026-10-07 by the coordinator. Brief `00-brief.md`. Wave 1: three route agents (01 adversary, 02 bounds, 03 target-relative), all handed back; 23 cards S0540 to S0546, S0560 to S0565, S0580 to S0589; ledger rebuilt clean. Wave 2 (referees) launched after this report, see "Wave 2".

## Headline

- **S0426 ($A(M)\le2\log_2M$) survives, with much more evidence and no proof.** No exact value above $2\log_2M$ anywhere: $M=5$ never gave $5$, $M=6$ never gave $6$, on $\le5$ qubits (beam searches over all stabilizer states on 3 and 4 qubits, $\mathbb Z_4$-character families, sieve-cube sub-spans, sieve square plus one state, 250k realisations of deep thin patterns). The mechanisms the brief named are now either provably closed or collapse on realisation (route 01).
- **New deep spans with bounded multiplicity.** Route 02's *sign chains* (S0562): multiplicity-3 families with $a_{\max}=4$ at $M=6$ and $a_{\max}=6$ at $M=12$ (S0560, S0561, exact). The $K\le3$ lattice lemma S0388 is refuted in its $C=2$ form; $C\ge6$; whether any constant works is open ($505$ exact four- and five-level chains never exceeded $6$, the stabilizer lattice "catches up" by $2$ per level beyond the third, unexplained).
- **The reduction to rigid spans is blocked.** $a_{\max}(V)$ is not bounded by the rigid sub-spans of $V$ (S0564, exact 5-dim example on 4 qubits), so S0131 does not obviously imply S0426; the gap is the question $A_{\mathrm{rig}}(M)=A(M)$ (S0565). Positive tools: Pauli-symmetric splitting costs $2$ (S0563), products and disjoint sums are closed (S0543 with S0104; route 01 Prop: $L_{V\otimes W}=L_V\otimes L_W$ for every pair of factors).
- **The sieve tower square is rank-attaining.** $\chi(u\otimes u)=4$ and $\chi(t_2^{\otimes2})=4$ for every base $n_0\ge4$ (S0580, S0581): S0134 is answered yes at $m=2$, S0170's open clause at $d=2$ in the tensor case (S0582). Proof by exact 4-qubit enumeration (S0583: $u'\otimes u'$ has exactly two rank-attaining spans) plus the slice lemma S0373 and an exhaustive check that neither span lifts; independently confirmed by the exhaustive 5-qubit search on the box (`data/r28_03_five_upu.log`, 2922 orbit representatives, no witness).
- **The 0/1 lever is exactly the growth of $A_{01}$.** Definition card S0585; $A_{01}(M)=A(M)$ for $M\le3$ (S0584, S0589: every 0/1 target on $\le4$ qubits has $\chi\le3$, fully classified with its rank-attaining spans); the first possible gap is at $M=4$ and is decided by S0588 (is $e^{\min}(t_2^{(n_0)\otimes2})=4$ for $n_0\ge7$?). Reduction S0587: a polynomial bound on $A_{01}$ gives S0112. Lossless restriction never raises $e^{\min}$ (S0586).

## Route summaries

| route | status | main results | cards |
|---|---|---|---|
| 01 adversary | done, no refutation | adjoining a state adds at most its congruence depth $k_0$ (S0540), $k_0\le2$ unless the state is constant on the atoms (S0541); sieve square plus one state $\le5$, $\le4$ outside one family (S0542); disjoint sums take the max (S0543); deep $|P|=M$ patterns need non-flat atoms, $2^{\dim A}\ge3M$ (S0544); real $M=6$ single-flat on $\le4$ qubits $\le5$ (S0545); $A(4)=4$ on 4 qubits by $V_4$, towers $4m$ on $4m$ qubits (S0546) | S0540 to S0546, all `proved` |
| 02 bounds | done, S0388 refuted at $C=2$, $\mu_4$ $M=5$ open | sign chains (S0562), $a_{\max}=4$ at $M=6$ (S0560), $6$ at $M=12$ (S0561); Pauli-symmetric splitting (S0563); rigid sub-spans do not bound $a_{\max}$ (S0564); question $A_{\mathrm{rig}}=A$ (S0565); Lemmas 3.1, 3.2 (dual description, affine-pullback reduction) proved, enumeration finished on the box but the non-injective case is not closed, no card | S0560 to S0565 |
| 03 target-relative | done | $\chi(u'\otimes u)=4$ (S0580), $\chi(u\otimes u)=4$ and the sieve square (S0581), $\chi(Q_2)=4$ (S0582), two spans of $u'\otimes u'$ (S0583), $A_{01}(3)=2$ (S0584), definition $A_{01}$ (S0585), lossless restriction (S0586), reduction to S0112 (S0587), question S0588, classification of 0/1 targets on $\le4$ qubits (S0589) | S0580 to S0589 |

## Ledger actions at review (2026-10-07)

- Build clean, 23 statements sealed, no tainted chains, no new conditional cards.
- S0426, S0388, S0386: `claimed` back to `stated` with History lines summarising the round's outcome. S0134 and S0170: Evidence/History appended by route 03 (statements untouched; S0134 stays open for $m\ge3$, S0170 stays `proved`, its open clause now settled at $d=2$ in the tensor case).
- S0587 is a reduction card (`assumes: [S0386]`, `concludes: [S0112]`); its statement names the first question of S0386 as the hypothesis.
- Coordinator spot-checks: card statements match the hand-backs; S0542 states only the proved part (the $3000$-sample evidence stays in the route file); S0560 says $C\ge4$ and S0561 strengthens to $C\ge6$, consistent.
- Protocol notes from the agents: the watchdog's `--floor 10` killed first runs on the laptop (9.5 GiB free), relaunched with `--floor 4` to `6`; one laptop run of route 03 took 1220 s; route 02's box jobs finished before this report, all logs copied to `data/`.

## Wave 2 (referees, launched 2026-10-07)

| # | file | referees | ids |
|---|---|---|---|
| 04 | `04-referee-r25-02.md` | round 25 route 02 (`attacks/round25-exchange/02-rigid-spans.md`): S0122 to S0133, S0136 (S0123/S0124 are load-bearing for S0421, S0542, S0546) | S0500 to S0519 |
| 05 | `05-referee-r25-04.md` | round 25 route 04 (`attacks/round25-exchange/04-F2-dependence.md`): S0161 to S0170, S0173 to S0176 | S0480 to S0499 |
| 06 | `06-referee-r28.md` | round 28 routes 03 and 02: S0580 to S0584, S0586, S0587, S0589; S0560, S0561, S0563, S0564 | S0600 to S0619 |

Deferred to a later wave: referee of round 25 route 05 (S0180 to S0185; ids S0520 to S0539) and of round 28 route 01 (S0540 to S0546).

### Wave 2 verdicts (all three handed back 2026-10-07)

- **04, round 25 route 02 (rigid spans).** Correct and refereed: S0122, S0123, S0124, S0125, S0126, S0127, S0130, S0133, S0136 (S0136's `uses` now lists S0122). Wrong: **S0128** (the $\Sigma(V)$ formula drops the atom-constant $\mu_4$ twist, the matrix is $\mu_4$-valued, and the Smith exponent only bounds $a_{\max}$: one-qubit counterexample $\{\mathbf 1,(-1)^x\}$), deprecated, superseded by S0500 which keeps clauses (a), (c); **S0129** wrong in its last clause ("every pair can be made rigid": the top pair of a depth-$2L$ chain shares its support), deprecated, superseded by S0501. S0544 (round 28 route 01) used S0128 for (a), (c) only and was repointed to S0500; no taint. Own enumerator in `scripts/r28_04_*.py`.
- **05, round 25 route 04 ($\mathbb F_2$-dependences, towers).** Correct and refereed: S0162, S0163, S0166, S0169, S0170, S0175, S0176; Correct after fixes (recorded in Description/History, statements unchanged): S0161 (height bound needs $D$ extra), S0165 (clause (1) needs $t$ integral), S0173 (undefined symbol defined). Wrong in form: **S0167** (gloss "$\{q=c\}$ flat iff $q+c$ is a product of two affines" is off by one, correct is $q+c+1$; criterion and conclusion correct), deprecated, superseded by S0481. Gap: **S0174** (carry rank-attainment proved for the actual decomposition, claimed for the minimal-depth off-$U$ solution; dichotomy vacuous), status unchanged, repaired full-cube form S0480 proved. Side finding: S0110(iii) has the same off-by-one gloss, conclusions unaffected, History note added. S0167 was used only by the already refuted S0168; S0174 by nobody.
- **06, round 28 routes 03 and 02.** All twelve cards Correct and refereed: S0580, S0581, S0582, S0583, S0584, S0586, S0587, S0589, S0560, S0561, S0563, S0564 (S0562, S0565 well-formed). Everything recomputed with independent code (`scripts/r28_06_*.py`, logs `data/r28_06_*.log`): own ray enumeration and span enumeration for S0583 and S0589, independent $65^3$ lift test for S0580, chains rebuilt and evaluated for S0560/S0561. Corrections recorded in History, statements unchanged: route 03 cites S0374 for $\chi(u'\otimes u')\ge3$ but the rank-2 exclusion is needed (re-done); S0560's $M=6$ chains live on 5 qubits (the 6-qubit statement holds by embedding); S0563 needs a Hermitian Pauli (fix $P\to iP$); S0582 also covers elliptic blocks via Witt index $\ge2$. Effective status of S0581 and S0584 stays `proved` through the unrefereed S0125, S0378, S0183.

Ledger after wave 2: 291 cards, no tainted chains, no new conditional cards; refereed 75 to 100.

## Next if resumed

1. **S0588** (decides $A_{01}(4)$): route 03's lift chain reduces it to the complete list of 4-dimensional stabilizer spans containing $u'\otimes u'$ on 4 qubits (about $3\cdot10^7$ exact quotient passes, about $10^2$ core-hours in C unless pruned); then lifts and depths are cheap.
2. **Sign chains:** explain why $L_S(V)$ catches up after three levels (cross-level rays of the four-level depth-6 chains, `scripts/r28_02_chain_rays.py`); prove or refute "sign chains have $a_{\max}\le6$". A five-level chain with $a_{\max}=10$ at $M\le30$ would refute S0426.
3. **$\mu_4$, $M=5$:** finish route 02's Computation 3.3 (non-injective fibres; images of quadratic maps); this also closes S0542's last family.
4. **$A_{\mathrm{rig}}=A$** (S0565): exhaustive test at $M=5,6$ on 3 qubits.
5. **Thin patterns:** exhaust the 6- and 7-row deep classes on $\mathbb F_2^5,\mathbb F_2^6$ by cell structure; prove round-26 Conjecture 3.3 for $|P|=M$ (route 01 Lemma 3.4 plus the observed flood of rays). Route 01's Question 3.7: is $a_{\max}\le n$ on $n$ qubits?
