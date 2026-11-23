# Round 53: the polynomial group lemma below 3/2 (2026-11-22), closed

Brief: `00-brief.md`. Target [[S35211]]: every vector supported on the weight-3 layer has $\chi\ge c|\mathrm{supp}|^{1/\beta}$ for some $\beta<\frac32$, which gives the goal through [[S35212]]. Pure reasoning, no code, no 2-adic depth. Nothing is in `ledger/` until the user's OK.

## Wave 1 (lines 01–04)

| line | file | ids | status |
|---|---|---|---|
| 01 | `01-pg-from-E-structure.md` | S35220–S35259 | done (S35220–S35232); referee 05: all correct, 11 fixes (F1–F11), S35220 duplicates S0317/S33171 (do not adopt), minimum-degree normalisation corrected in 05 Section 2 |
| 02 | `02-support-rank-adversary.md` | S35260–S35299 | done (S35260–S35269), every construction linear, third proof of $N(K)=O(K^3)$ (S35260, $384K^3$), Q3W$_2$ $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ implies the goal (S35263–S35265); referee 08: main claims correct; S35260 exponent chain only for $k\ge2$ (S35470); S35266 "free coefficients do not help" is SKETCH; open cards out of `uses` on S35264, S35265, S35269 |

Referees 05–08 could not open most round-53 card files (no directory listing without Bash) and judged the Statements in the attack files: check each card against its attack file at adoption.
| 03 | `03-low-dimension-normal-form.md` | S35300–S35339 | done (S35300–S35315), LD collapses to the bounds it gives (S35310); referee 07: main results correct; S35311(c) false when a coefficient is 0, replaced by S35440; S35310 and S35313 need fixes; 1.5(i) is a survey, drop PROVED; S35305 sharpens to 10 pairs; adopt only S35304, S35305, S35310, S35440, S35312 |
| 04 | `04-layer-ladder.md` | S35340–S35379 | done (S35340–S35358); referee 06: all correct with fixes; S35357 sharpness clause fails for $k\ge2$, superseded by S35410; S35346 trim to $S_1,N_1$ (bound is S33171); $T_k$ vs $S_k$ open only from $k=5$ |

Duplicates to merge at adoption (keep the first): S35343/S35223, S35344/S35224, S33171/S35346/S35220, S35347/S35225, S35349+S35350/S35226.

## Wave 2 (`00-brief-wave2.md`): first rungs not blocked by layer 2

| line | file | ids | status |
|---|---|---|---|
| 09 | `09-superlinear-third-layer.md` | S35500–S35539 | done (S35500–S35512), no superlinear bound; block dimension reach S35500, junk budgets one power lower S35501/S35502, cap S35505 (must use exact cancellation of $E$-junk of high-dimensional terms), open core RD$_3(\theta)$ S35506; Pascal S35511: any bound above $n^2$ at layer 3 implies S1125; referee 11: all 13 Statements correct, fixes F1–F9 (the 8-term product sieve does NOT satisfy the $W^{\otimes3}$ counts, S35504 Description; cap proof repaired with $\log_2(1+|E|)\ge n-6$; JB$_3\Rightarrow$RD$_3$ needs the sieved decomposition); S35500 is new beyond $r=1$ |
| 10 | `10-triple-product.md` | S35540–S35579 | done (S35540–S35549), no superlinear bound; junk localization S35540 (power lives only where all three block weights are heavy), S34138 is exactly JP3 $\chi(\mathbf 1_{E_m}^{\otimes3})\ge m^{1+\epsilon}$ in the open regime (S35541, S35546); open S35548 (linear $\gamma$ forces near-linear triple?); referee 14: nothing refuted; S35542 and S35549 overclaim exponents, replaced by S35690, S35691; S35548 degenerate as posed (non-degenerate form U: $\Gamma(m)\le m^{o(1)}\gamma(m,m)$, not carded); "only open regime" overclaim in S35540/S35541/S35546; one false sentence in Section 1.4 Reading (no card) |

## Wave 3 (`00-brief-wave3.md`): uncertainty in the giant-web regime

Face-dimension target UD (terms covering a triple have dimension $\le C\sqrt{K\log K}$) would give $\chi(D^n_3)\ge n^{3/2-o(1)}$ via S35500; lever is S2303(2), which bites once dimension exceeds $\sqrt{K\log K}$.

| line | file | ids | status |
|---|---|---|---|
| 12 | `12-uncertainty-giant-webs.md` | S35610–S35649 | done (S35610–S35617), no superlinear bound; UD as stated is global, equivalent to $\Omega(n^2/\log n)$ by padding (S35610; the brief's "UD + S35500" was wrong, S35500 counts all terms); face lemma S35611 (NORM-BASED); group lemma with linear atom dimension S35612 ($N(2)\le177$); cap S35613: random staircases limit the lever to $\max(\chi(D^{n-1}_2),O(n\log n))$; open ST S35616; referee 15: all Statements correct, fixes F1–F12 (S35612 replaces only the $|G|\le K$ clause of S34730; the lever alone is capped at $O(n\log n)$; 2.4(c) "strictly stronger than S35505" repaired unconditionally by F3) |
| 13 | `13-giant-web-adversary.md` | S35650–S35689 | done (S35650–S35662), agrees with line 12: padding collapses UD to NQ$_3$ $\chi(D^n_3)\ge cn^2/\log n$ (S35650, S35653, S35654); staircase lift S35655; flat dichotomy S35660 (uses S2303); aligned partners S35661 (NORM-BASED); open UDcov$(\gamma<\frac23)$ S35657 gives $n^{3/(1+3\gamma)}$ (S35658); referee 16: S35657 is degenerate (UDcov iff the bound, S35751; structural target over optimal decompositions S35750); UDmin false for $\gamma<\frac13$ (S35752); S35662's "at most the layer-2 value" holds only for the support-level forms (line 12's expansion form forces $n^2/\log n$ on that family); S35653 proof step fixed; duplicates with line 12: S35650+S35653(a)+S35654 = S35610, S35658 = S35615 |

Unrefereed so far: lines 01 and 04 independently prove $N(K)=O(K^3)$ (01: $\frac{2048}3K^3$, S35223; 04: $16K(K+1)(2K+1)$, S35343), replacing $72\cdot2^KK^{3K}$ of S34730. Corollary for both: decompositions whose cancelling groups have at most $n^{1/2-\epsilon}$ terms need $|T|\ge cn^{2+2\epsilon}$ (S35224, S35344). Support form at every layer (S35341), ladder (S35345), weighted W law $\chi\ge\lceil m/2\rceil$ (S35220 = S35346, already in the W paper). PG$_2$ is equivalent to DL$_2$: weighted dense graph vectors on $m$ vertices have $\chi\ge m^{1+\epsilon}$ (S35227/S35228); unit-weight $K_m$ is S1125. Line 01: the ladder stops at $\beta_3\le\frac32\beta_2$, so S35211 needs a genuinely three-dimensional argument.

## Outcome (2026-11-22, all three waves refereed, 18 agents)

No superlinear lower bound for $\chi(D^n_3)$ and no progress on S35211. The round localised the wall further; every new lever is capped.

**New and refereed.**
- Polynomial group lemma $N(K)=O(K^3)$, three independent proofs; best $16K(K+1)(2K+1)$ (S35343), with $N(2)\le177$ from the linear atom dimension (S35612). It replaces the $72\cdot2^KK^{3K}$ of S34730 (its $|G|\le K$ clause). Layer 2: $N_2(K)\le32K^2$. PG$(\beta)$ is now open exactly for $\beta<3$.
- Class result: decompositions whose $E$-components have at most $n^{1/2-\epsilon}$ terms need $n^{2+2\epsilon}$ terms (S35344; S34731 reached only components of $\log n/\log\log n$ terms).
- Structure: support form at every layer (S35341) and ladder (S35345); S35211 implies S1125 (S35349); Pascal subadditivity (S35511): any $\chi(D^n_3)\ge n^{2+\epsilon}$ implies S1125. **So every layer-3 route to the goal passes through the superlinear second layer.**
- Tools: random-phase shadows (S35221), block dimension reach $|H|\le\frac94\sum(d_s+2)^2$ (S35500), junk budgets one power lower (S35501, S35502), junk localization for $W$ products (S35540), face lemma via S2303 (S35611), flat dichotomy (S35660).
- Collapses and caps: LD is equivalent to the bounds it gives (S35310); UD is equivalent to $\chi(D^n_3)\ge cn^2/\log n$ by padding (S35610 = S35653/S35654); UDcov is equivalent to the bound (S35751); UDmin is false below $\gamma=\frac13$ (S35752); counting plus reach is capped at the layer-2 value (S35505); the face-uncertainty lever is capped at $\max(\chi(D^{n-1}_2),O(n\log n))$ (S35613).

**Open cores that are not restatements.** PG$_2$ = weighted dense graph vectors need rank $m^{1+\epsilon}$ (S35347, gives S1125); JP3 $\chi(\mathbf 1_{E_m}^{\otimes3})\ge m^{1+\epsilon}$ (S35546, exactly S34138 when $\gamma$ is near-linear); ST (S35616) and UDcov over optimal decompositions (S35750); RD$_3$ (S35506). All say the same thing: the exact cancellation of the $E$-junk of high-dimensional terms must cost terms.

**Adoption (waits for the user's OK).** 102 attack cards plus 8 corrected cards (S35410, S35440, S35470, S35690, S35691, S35750–S35752). Referee files 05–08, 11, 14–16 list the fixes. Duplicates to drop: S35220 (= S0317/S33171), S35223, S35224, S35225, S35226, S35650/S35653(a)/S35654 (keep S35610), S35658 (keep S35615); superseded: S35357 → S35410, S35311 → S35440, S35542 → S35690, S35549 → S35691. The adoption script needs Bash (file listing and `build.py`).
