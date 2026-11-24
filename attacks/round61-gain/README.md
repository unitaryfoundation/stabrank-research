# Round 61: the gain of $W_m$ over a point (2026-11-23)

Brief: `00-brief.md`. After round 60 closed (skeleton uncertainty is not an independent route; every W-specific completion is TG$'$ modulo AND), the user chose "GAIN line for $W_m$": is $G(m)=\mathrm{fs}(W_m)/Q(m-1)$ unbounded, or polynomial in $m$?

GAIN$_\eta$ gives FSW, $\mathrm{fs}(W_m)\ge m^{2+\eta-o(1)}$, a superquadratic full-support bound. S0023 then still needs the compression S39751, which is TG$'$ modulo FSW.

Rules: pure reasoning, no Bash, no 2-adic depth; nothing into `ledger/` without the user's OK.

## Wave 1

| line | file | ids | status |
|---|---|---|---|
| 01 | `01-formulation-small-cases.md` | S39900–S39939 | done (S39900–S39909). GAIN, FSW and TG$'$ not proved; no lever for $G\to\infty$.
- Definitions S39900.
- OPEN: GAIN$_\eta$ (S39901; only $\eta\le1$ possible; the "no" answer to S39526 at $J=1$); GAIN$_\infty$ (S39902); lossy LGAIN (S39903).
- PROVED:
  - GAIN$_\eta$ ⇒ LGAIN, GAIN$_\infty$ (S39904); LGAIN ⇒ FSW, also along sequences with bounded gaps (S39905). The gain matters only where AND fails, and there it is all of FSW.
  - **Small cases** (S39907): $\mathrm{fs}(W_3)=4$ (new case analysis); $G(1..4)=2,1,2,1$; the radius-1 ball costs exactly $Q(n-1)$ for $n\le5$; $G(5)\in[1,2]$, $G(6)\in[1,\frac85]$, $G(7)\in[1,\frac{16}5]$. The only $G>1$ for $m\ge2$ is the parity factor at $m=3$.
  - Splitting and regularity: $\frac12\rho\le G\le2\rho$, $\beta(n)\le2\beta(n-2)$, $G(m)\ge G(m-1)/2$, $G(m)\le2G(m-2)$ (S39906).
  - Calibration (S39908): S4484 at $k=1$ blocks nothing new; charging units to disjoint phase sets fails for $m\ge5$; symmetric phases never span $W_m$ for $m\ge5$; the gain lives on weights $5,9,13,\dots$
- Obstruction: Q-BALL, does the radius-1 ball always cost exactly $Q(n-1)$ (S39909, OPEN; first open cases $n=6,7$). Yes refutes GAIN and makes FSW ⇔ AND.
- Not done: $\mathrm{fs}(W_5)\ge5$.

**Referee 05** (`05-referee-01.md`): every PROVED claim re-derived by hand. No card is Wrong and none has a Gap.
- $\mathrm{fs}(W_3)=4$ is correct; the full case analysis was redone.
- The values used are confirmed: $Q(0..4)=1,2,2,4,4$; $5\le Q(5)\le Q(6)\le7$; $\beta(n)=Q(n-1)$ for $n\le5$; the intervals for $G(5),G(6),G(7)$.
- Novelty: not on any card read; a Grep check is advised before adoption.
- Correct: S39900, S39904, S39906.
- Correct with fixes:
  - S39905: "AND fails" wording overstates.
  - S39907: add S4575.
  - S39908: S4484 blocks nothing new only for large $m$; disjoint charging fails for every $m\ge2$.
- Open cards:
  - S39901: the range is $0<\eta<1$; it is not a duplicate of S39526 at $J=1$.
  - S39902: "weakest no to EMB" is wrong; a $\log m$ gain satisfies both.
  - S39903 and S39909 confirmed. A yes to S39909 is more than needed: EMB at $J=1$ already gives FSW ⇔ AND.
- New PROVED card S40100 (`cards-05/`): GAIN$_\eta$ ⇒ not EMB at $J=1$; LGAIN is closed under bounded gaps; EMB at $J=1$ ⇒ $G\le m^{o(1)}$.
- LGAIN is the target, and BALL at $n=6,7$ is the finite test; it needs the exact $\mathbb Z_4$ values of $Q(5)$ and $Q(6)$. |
| 02 | `02-direct-sum.md` | S39940–S39979 | done (S39940–S39944). **No direct-sum lower bound**; nothing beyond $\mathrm{fs}(W_m)\ge Q(m-1)$. Instead, an exact barrier for restriction arguments.
- PROVED:
  - S4484 at $k=1$ blocks only the full $m$-fold direct sum (S39940).
  - Definitions: isolating families, restricted rank $\mathrm{fs}_U$, W-content $\kappa$ (S39941).
  - **Trace theorem**: every direct-sum argument certifies at most $4\kappa\,Q(D+2+\lfloor\log_2t\rfloor)$. The sharing is a greedy flat shadow times $f_4$ times a low-degree polynomial in $\vert x\vert$, and groups of four units are free (S39942).
  - The certified gain is $\le39\kappa t^{0.468}$; a gain $m^\eta$ needs $\kappa\ge m^{\eta/2}/4$. Random lossy flats are clean; the canonical family reproduces GAIN exactly (S39943).
  - **Weight-window cap**: $f_4\,p_R(\vert x\vert)$ uses $4\binom m{\le R}$ phases and equals $W_m$ except at weights $4R+5,\dots$, so any FSW proof must read a weight $\equiv1\pmod4$ that is $\ge13$ (S39944).
- Obstruction: the lossy GAIN itself (S39903); its direct-sum form is equivalent to it.
- Unchecked: whether round 39's certificate barriers (S4455, S4476, S4517) cap certificate proofs for $\mathrm{fs}(W_m)$ at order $m^2$.

**Referee 06** (`06-referee-02.md`): the trace theorem S39942 is correct, re-derived by hand; no Statement changes.
- Verdicts:
  - Correct: S39940, S39941, S39942, S39944 (Krawtchouk count checked; the report's WIN$_{16}$ should be WIN$_{13}$).
  - Correct with fixes: S39943 (the "$O(1)$ if $Q$ polynomial" remark is unproved; true: ratio $\le Q(\ell)$).
  - "Groups of four are free" holds at $R=0$, but pairs do better.
- The §2 restatement holds. "Direct-sum argument" is not a restricted class; what restricts is the W-content $\kappa(U)$ of the read set.
- **Certificate question: yes.** S4455, S4476 and S4517 are target-free, so stabilizer certificates, Pauli elimination and Gauss covers cap $\mathrm{fs}(W_m)$ at about $0.66m^2$ and cannot prove FSW or GAIN.
- Scope of S39942: arguments that use the identity only on a read set $U$; it bites when $\kappa(U)$ is small. Not covered: $U=O$, $U=\mathbb F_2^m$, global norm arguments, relative reductions.
- New PROVED cards in `cards-06/`:
  - S40130: $\mathrm{fs}_U(W_m)\le2\kappa(U)Q(m-1)$ for every $U$; clean read sets certify nothing beyond $Q(m-1)$. Upper bounds: $\mathrm{fs}(W_m)\le\frac m2Q(m-3)$ when $4\mid m$, $G(5)\le\frac{11}4$, $G(6)\le\frac{13}5$.
  - S40131: certificate barriers are target-free and cap at order $m^2$. |
| 03 | `03-many-flats-norm.md` | S39980–S40019 | done (S39980–S39984). GAIN$_\eta$ and $G\to\infty$ not proved; a method barrier and one open door.
- PROVED (NORM-BASED):
  - **Norm profile**: $P(W_m)=2^m/m$, $F_{\rm fs}(W_m)=m2^{-m}$, $\Lambda_{\rm fs}(W_m)\le\sqrt m$. In every scalar, $W_m$ is no larger than a point (S39980).
  - **Scalar-certificate barrier**, with any envelope (S39981): peak and fidelity certify gain $\le1$; full-support extent, Clifford extent and Walsh $\ell^1$ certify $\le2$; modulus-only scalars $O(\log m)$. The same holds through tensor powers, $S_m$-symmetrization, translations and flat vectors. Reason: the scalars do not grow under direct sums.
  - Pinned leverage is a restatement of counts, so S39063 applies (S39982).
- OPEN:
  - **SOFT-LEV** (S39984): the smallest phase span with leverage $2^m/m$ at every unit has size $\ge m^\eta Q(m-1)$. It implies GAIN$_\eta$, is not pinned, and is not capped by S39981. It is false for $\eta\ge1$ (block construction $2\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$). Even $v(m)\ge Q(m-1)$ is open.
  - UNIT-SEP (S39983): the pinned count version.
- Not covered: Gram-type quantities (S4461) and restricted envelope classes.

**Referee 07** (`07-referee-03.md`): every PROVED claim re-derived by hand; no conclusion is wrong.
- Verdicts:
  - Correct: S39980; S39983's restatement (exact, not circular).
  - Correct with fixes:
    - S39981: "every location-free scalar" overclaims. The real reason is that the point is extremal for each of these scalars; the direct-sum explanation is a consequence.
    - S39982: "exactly when" fails for non-strict $\Psi$.
    - S39984: the block bound holds without the factor 2. Missed: $q\le v\le mq$, so it contains a robust-versus-exact point-rank comparison.
- New cards in `cards-07/`:
  - S40160 (PROVED, NORM-BASED): point extremality caps all five Sinha–Lovitz scalars, and $\lambda_{\min}$/frame Gram certificates, at $Q$ of the ambient dimension.
  - S40161 (PROVED): $q\le v\le mq$.
  - S40162 (OPEN, NORM-BASED): RDS, a robust direct sum $v(m)\ge m^\eta q(m)$. It is implied by SOFT-LEV and gives FSW directly.
- Not covered: the unit Gram $P_UP_VP_U$; Sinha–Lovitz run on a particular decomposition; envelopes restricted to a class. S4461 caps uniform $\lambda_{\min}$ bounds at linear.
- Recommendation: RDS is the norm line's target; UNIT-SEP belongs with line 02. |
| 04 | `04-constructions.md` | S40020–S40059 | done (S40020–S40025). GAIN neither proved nor refuted.
- PROVED:
  - $\mathrm{fs}(W_3)=4$, an independent second proof (duplicate of S39907) (S40020).
  - Ball gain $H$ with $H/2\le G\le2H$; $H(N)=1$ for $N\le5$ via explicit products of two quadric indicators; $\mathrm{ph}(B_6)\le8$ (S40021).
  - **Chevalley–Warning barrier**: quadric-product constructions need $2^K\ge2^{N/2}/\sqrt{N+1}$, a loss $\ge2^{0.032N}$ against $Q$ (S40022).
  - **Block-recursion barrier**: the gain is at least the number of blocks; pairs sit exactly on it (S40023).
  - **Translate-sharing identity** $\mathrm{fs}(W_m)\le\sum_j\mathrm{fs}((\sum_iX_i)\varphi_j)$. Invertible polar matrices cost $\ge\lceil m/2\rceil$, the tower loses $\ge m/4$, and $\mathrm{fs}(\vert x\vert)\ge\lceil n/2\rceil-1$ (S40024).
- OPEN: TS$_{o(1)}$, a near-optimal point decomposition on which $\sum_iX_i$ acts cheaply; it refutes GAIN$_\eta$ for every $\eta$, not $G\to\infty$ (S40025). Unchecked on the S4532 gadget (a finite hand calculation).
- SKETCH: coefficient extraction is blind beyond weight mod 4; tensor-power decompositions should fail TS$_{o(1)}$.

**Referee 08** (`08-referee-04.md`): every PROVED claim re-derived by hand; nothing false.
- Verdicts:
  - Correct: S40020 (duplicate of S39907(a); keep S39907 and cite line 04 §1.2 as the second proof), S40021 (with $Q(5)\ge5$, $G(6)\le\frac85$; items (1), (4), (5) duplicate S39906/S39907), S40023, S40024.
  - Correct with fixes: S40022 (not sharp; sharp form cost $\ge2^{\lceil(N-1)/2\rceil}$ = tower value; cite S4525/S4497; covers products of indicator factors and group-shaped decompositions, not sums or S4532).
  - S40025: restatement correct. Description: TSB$_c$ as stated is false (the Fourier decomposition of $\delta_0$), and four gadget phases are degenerate, not two.
- **S4532 gadget under translate sharing (PROVED):** polar ranks 0,4,6,6,4,2,6; $18\le\mathrm{TS}\le22$ against $\mathrm{fs}(W_6)\le8$; tensor powers lose $\mathrm{TS}(V_t)\ge7^t(m/14-1)$.
- SKETCHes: coefficient extraction is blind (a generic node costs the whole symmetric space, Vandermonde). Tensor powers fail TS$_{o(1)}$, now PROVED for products of fixed blocks, so **no known point decomposition witnesses TS$_{o(1)}$**.
- New PROVED cards in `cards-08/`: S40190 (sieve barrier, sharp tower rate), S40191 (projection lemma: translate sums of product decompositions lose linearly), S40192 (the gadget computation). |

Referees: S40100–S40399, files 05 onward, 30 ids each.

## Second-level referees

**Referee 09** (`09-referee-referee-cards.md`): second check of S40100, S40130, S40131, S40160, S40161 and S40162. Every PROVED claim was re-derived; no card is Wrong and none has a Gap.
- Correct: S40100 (matches S39526 at $J=1$, since $F_1(m)=\beta(m-1)$), S40160.
- Correct with fixes:
  - S40130: the identities check at $m=3,4,5,6,8$, but $G(5)\le\frac{11}4$ and $G(6)\le\frac{13}5$ are weaker than S39907's $2$ and $\frac85$. "No AND branch" holds for GAIN only.
  - S40131: the Gauss-cover clause covers only flat read sets; clause (b) is the new part.
  - S40161: both upper bounds improve (S40220).
  - S40162 (RDS): the range is $0<\eta<1$. About as plausible as GAIN. It can fail harmlessly (if $q$ is superquadratic, or via cheap approximate twisted $W$'s).
- New cards in `cards-09/`:
  - S40220 (PROVED): $v\le m(q-1)+1$, $v\le\lceil m/(\lfloor\log_2m\rfloor+1)\rceil Q(m-\lfloor\log_2m\rfloor)$.
  - S40221 (OPEN, NORM-BASED): RFSW, $v(m)\ge m^{2+\epsilon}$. It holds if RDS holds or $q$ is superquadratic, and it implies FSW.
- Strategic note:
  - The only cheap mechanism known in all three routes is a flat, which serves only the units it contains.
  - Most promising: RDS in the RFSW form (gives FSW). For GAIN proper the target is LGAIN.
  - Most likely false: a yes to Q-BALL, then TS$_{o(1)}$; among the GAIN-provers, SOFT-LEV.

**Referee 10** (`10-referee-08-cards.md`, second check of S40190–S40192) was **stopped mid-work on the user's pause (2026-11-23)**. Its file may be partial; on resume, re-run it.

## Status at pause (2026-11-23)

GAIN is neither proved nor refuted, and FSW, TG$'$ and S0023 are open. All four lines and referees 05–09 are done; only the second check of referee 08's cards (S40190–S40192) is missing.
- **Barriers (refereed):**
  - restriction arguments are capped by the W-content of the read set (S39942, S40130);
  - scalar norm certificates certify gain $\le2$ (S39981, S40160);
  - certificate methods cap at order $m^2$ (S40131);
  - quadric-product constructions cost at least the tower value (S40022, S40190);
  - translate sharing loses linearly on product decompositions (S40191).
- **Exact values:** $\mathrm{fs}(W_3)=4$ (two independent proofs); the ball costs exactly $Q(n-1)$ for $n\le5$; $G(5)\le2$, $G(6)\le\frac85$.
- **Any FSW proof must read a weight $\ge13$** (S39944).
- **Open targets:** LGAIN (S39903), RFSW (S40221) and RDS (S40162) are the most promising; Q-BALL (S39909), UNIT-SEP (S39983), SOFT-LEV (S39984) and TS$_{o(1)}$ (S40025) are also open.
- Duplicates at adoption: S40020 → S39907; parts of S40021 → S39906/S39907.
- Nothing adopted or committed.
