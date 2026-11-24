# Round 60: skeleton uncertainty (2026-11-23)

Brief: `00-brief.md`. After round 59 and a literature check, the user chose direction 1 of the brainstorm: an uncertainty principle for the sums a stall forces, strong enough to beat the quadratic wall (exponent $\gamma<\frac12$ in place of Sinha–Lovitz's $\frac12$). Line 05 takes the AND case of the quadratic uncertainty exponent itself.

Literature check (2026-11-23, web, generic queries): no published polynomial lower bound for Dicke states; best for $T$ is Sinha–Lovitz $\Omega(n^2/\log n)$; the quadratic uncertainty principle for AND is open (Williams' Hypothesis 1, Hatami).

Rules: pure reasoning, no Bash, no 2-adic depth; nothing into `ledger/` without the user's OK.

## Wave 1

| line | file | ids | status |
|---|---|---|---|
| 01 | `01-formulation.md` | S39400–S39439 | done (S39400–S39409). Goal and TG$'$ not proved, window unchanged. **Verdict: direction 1 does not separate from direction 2.** SUP splits into QUP (exactly the AND case) and a W-specific compression CMP; CMP at stalls is TG$'$ modulo QUP.
- PROVED:
  - point reduction $A(s)\le U(s)\le A(s)+1$: support uncertainty is the AND case (S39401);
  - flat-relative support bound via S36660 (S39402);
  - calibrations: count forms false at $J=1$, compression false at $J\le2$ (S39403);
  - QUP ∧ CMP$_{\rm abs}$ ⇒ S0023 (S39406); QUP ∧ CMP$_{\rm stall}$ ⇒ TG$'$ (S39408); S0067 ⇒ QUP (S39409).
- Exponent needed: $\gamma<1/(2a)$, with $a$ the compression exponent.
- OPEN: QUP$_\gamma$ ⇔ superquadratic AND (S39404); CMP$_{\rm abs}$ (S39405, vacuous under the tower bound); CMP$_{\rm stall}$ (S39407, equivalent to TG$'$ given QUP). Definitions S39400.
- SKETCH: QUP alone moves the window bottom to $m^{2/(1+\gamma)}$ only.
- Lead for line 02: Z-codimension $\le c\log m$ in $O^{j+1}$ at a stall would finish with $\gamma<1/(2+c)$ (SKETCH).

**Referee 06** (`06-referee-01.md`):
- Correct: S39401 (re-derived; (i) is Valiant–Vazirani isolation; (ii) is weaker than S4483, which charges $Q(c)$ per term), S39402, S39403, S39406, S39408 ($\gamma<1/(2a)$ exact), S39409 (its `assumes` names a question card; check build.py).
- Correct with a fix: S39400 (only $U\le A+1$ is proved).
- Open cards' restatement checks confirmed. Report §1.4(d) (on no card) is wrong: the cap is $m^{O(\delta^{-1}\log(1/\delta))}$. Line 01's unchecked step holds: Lemma Q uses S2303 only in support form.
- **Strategic disagreement.** Support uncertainty is exactly AND, but direction 1 *can* separate from direction 2. The point reduction discards the gain $G(m)=\mathrm{fs}(W_m)/Q(m-1)\in[1,m/2+2]$, the "identity on many flats at once".
  - New cards in `cards-06/`: FSW, $\mathrm{fs}(W_m)\ge m^{2+\epsilon}$ (S39600, OPEN; implied by QUP and by $G(m)\ge m^{\epsilon'}$); gain relations (S39601, PROVED); CMP$^Q_{\rm stall}$, Q-priced compression on $O^{j+1}$ (S39602, OPEN); FSW ∧ CMP$^Q_{\rm stall}$ ⇒ TG$'$ (S39603, PROVED).
  - So the stall form is TG$'$ modulo FSW, not modulo AND.
- Fixes 1–9 in §3.

**Referee 11** (`11-referee-06-cards.md`), on referee 06's cards and the 06/07 disagreement:
- Card verdicts:
  - S39601: correct with fixes; (b)'s last clause and (c) duplicate S39522. $\frac12\rho_1\le G\le2\rho_1$, so the gain is EMB (S39526) at $J=1$; $G(4)=1$.
  - S39603: correct (needs $\epsilon\le\epsilon_1$, $\epsilon<\epsilon'$, no $\gamma$-condition; dominated by S39752).
  - S39600 (FSW): restatement check correct with fixes. It is exactly round 39's question at $k=1$, open and not carded before. S4484 does not block polynomial gains. No implication with the tower bound is known either way.
  - S39602: vacuous under TG$'$, and equivalent to TG$'$ given FSW.
- **Strategic verdict: both sides are right, in different senses.**
  - Logically (referee 06): the stall routes need only FSW, and FSW ⇔ QUP or a polynomial gain $G(m)\ge m^\eta$.
  - Strategically (lines 01/04/05, referee 07): on every decomposition the FSW route certifies at most $m+1$ times what the AND route does (S39753), and nothing known gives even $G\to\infty$.
- Smallest open statements not implied by QUP:
  - the compression S39660 (if QUP holds);
  - FSW ∧ S39751 (S39752, without QUP);
  - on the uncertainty side, GAIN$_\eta$: $\mathrm{fs}(W_m)\ge m^\eta Q(m-1)$ (S39526 at $J=1$).
- New cards in `cards-11/`:
  - PROVED: S39750 (marginal pricing lemma: $\mathrm{fs}$ of the block target $\le2\times$ the $Q$-price of the block marginals, any base); S39752 (FSW ∧ SBP$^{\rm fs}_a$, $a<\epsilon'$ ⇒ TG$'$); S39753 (shape and AND certificates of a W block agree within one power of $m$).
  - OPEN: S39751 (SBP$^{\rm fs}$ at capped stalls).
- Recommendation: no compression line. If direction 1 continues, run one line on GAIN: prove $G\to\infty$, or refute it with a decomposition of the radius-1 Hamming ball into $m^{o(1)}Q(m-2)$ phases. |
| 02 | `02-full-support-reduction.md` | S39440–S39479 | done (S39440–S39447). No exponent moved; TG$'$ and S0023 not proved.
- PROVED:
  - **exact price**: a term of support codimension $c$ costs exactly $Q(c)=\mathrm{fs}(|0^c\rangle)$ full-support phases, so $K_{\rm eff}/K=\mathbb E_tQ(c_t)$. Codimension = hull-type missing units + $X$-part of the twists; $Z$-twists are free (S39440).
  - tower slice $\sum_t\pi_t\ge Q(n-2J)$ (S39441).
  - partial-Hadamard frames (S39442).
  - **single-block bound** $\sum_t\sigma_t\ge\frac12Q(m-2)$ for every base $\Psi$ (S39443).
- OPEN, with reduction PROVED: SBP$_a$ (mean block price $\le m^a$ at stalls, S39444) ∧ AND$_A$ ($Q(N)\ge cN^A$, S39445) with $A>2+a+\epsilon$ ⇒ TG$'$ (S39446); needs $\gamma<1/(2+a+\epsilon)$.
- Barrier: first-moment stall facts allow hull-type missing units and spread small-support terms that void the price (S39447).
- Novelty checked only against S9040/S9041.

**Referee 08** (`08-referee-02.md`), every PROVED claim re-derived:
- Correct with fixes:
  - S39440: $Q$ must be the $\mathbb Z_4$ version of S4483; part (a) is S9041.
  - S39441: at fixed $u$ it is S39520; "exact for complete terms" unproved.
  - S39443: holds for every $\Psi$; the factor 2 is tight for pairs only; new as a form but numerically only the per-block order $m^2/\log m$.
  - S39447: (a), (c), (d) proved; (b)'s barrier reading is SKETCH.
- Correct: S39442 (extends S2322); S39446 (in fact gives TG, S38019).
- Gap: S39444 lacks the cap $\chi(W^{\otimes(j+1)})<m^{2+\epsilon}$, so under AND$_A$ it is false at cap-crossing stalls. Superseded by S39660.
- Duplicate: S39445 is S39404 at $\gamma=1/A$; merge.
- New cards in `cards-08/`: S39660 (SBP$_a$ with cap, OPEN); S39661 (S39660 ∧ S39445 ⇒ TG$'$, PROVED); S39662 (under AND$_A$ every decomposition below the cap has expensive marginals on every block, so S39444 ∧ S39445 ⇒ TG; PROVED).
- **Strategic verdict.** Under AND$_A$, the corrected SBP$_a$ is equivalent to TG$'$, i.e. "TG$'$ modulo AND", the same type as S39407 and S39524. It is cleaner (one block, no twist cost, base-uniform), but no ledger fact reaches it. The only lever on the exponent is AND. |
| 03 | `03-structured-elimination.md` | S39480–S39519 | done (S39480–S39487). No exponent below $\frac12$. The step-cost lever is closed by two barriers; the code-dimension lever reduces to one open card.
- PROVED:
  - elimination calculus: step factor $1+\kappa r^{-\beta}$ gives $\gamma=1/(2+\beta)$; code bound $\log M\le Cr^aL$ gives $\gamma=a/(1+a)$ (S39480).
  - **barrier**: fixed postselection identities cost $\ge2(1-2^{-h})/(1+2^{1-N})$, so the Sinha–Lovitz factor 2 is optimal (S39481).
  - adaptive step cost bounds $2(1-\mathrm{coll}/2)^2\le\rho\le1+4\sqrt{1-p_{\max}}$ (S39482).
  - **barrier, NORM-BASED**: sparse targets pay the full factor 2 in every Pauli-average step; depth-$L$ certificates cost $\ge2^{L-1}$ (S39483).
  - free symmetric elimination is stall-capped at $\Delta$, and the tower's only Pauli symmetries are block parities (S39484).
  - calibration on $t_\pi$ and path families (S39485).
- OPEN: RC$_a$, rich clusters with hull dimension $\le(2s)^{C\vert I\vert^a}$, $a<1$ (S39486); RC$_a$ ⇒ $\mathrm{fs}(W_m^{\otimes J})\ge n^{(1+a)/a-o(1)}$ (S39487).
- SKETCH: the stall inputs act at scale $\Delta$, far above the cluster scale.

**Referee 09** (`09-referee-03.md`): every PROVED claim holds, but **the step-cost barrier is narrower than claimed**, and RC$_a$ restates the absolute form.
- Verdicts:
  - Correct: S39482, S39483 (re-derived (a)–(d)), S39484.
  - Correct with fixes: S39480, S39481, S39485, S39487.
  - S39483's Description must say the barrier covers only trees with one adaptively chosen Pauli group per node, combined by the triangle inequality.
  - S39481 covers only identities fixed by the cluster group $H$.
- S39486 (RC$_a$): $a=1$ is S2300(2). The restatement check fails: the hull bound S39487 uses is equivalent to its own conclusion (S39691). The small-cluster growth law RC$_a$ adds is unused and doubtful (chains and sunflowers have hull $4^{q-1}$).
- New PROVED cards in `cards-09/`:
  - S39690 (NORM-BASED): S39481's bound is already reached on one stabilizer residual (2-design).
  - S39691: RC$_a$ at the stop scale ⇔ the absolute uncertainty bound for the tower.
  - S39692 (NORM-BASED): one node of any code-valued identity, adaptive or not, costs $\ge(1-\vert Pf\vert^2/\vert f\vert^2)\min\vert U'\vert/\sigma_{U'}(f)$; at $\delta_0$ this is $2(1-\vert P\delta_0\vert^2)$, attained by Sinha–Lovitz.
- **Scope.**
  - Closed: $H$-fixed identities against stabilizer residuals; Sinha–Lovitz Pauli-average trees on sparse targets; all code-valued identities at one node.
  - Open: multi-level trees of other identities, pieces in codes with $Z$-type stabilizers (SKETCH), adaptive code charging (SKETCH), jointly bounded pieces, and arguments that do not use extent (leverage, orthogonality). |
| 04 | `04-embedding-adversary.md` | S39520–S39559 | done (S39520–S39526). **Skeleton uncertainty is not easier than QUP in any support-only form; in class form its only extra content is tower rank.** No exponent gain, no adversary.
- PROVED:
  - **slice lemma**: one bra per block maps every parity-projected tower decomposition onto a decomposition of $\delta_0$ on $J(m-2)$ bits, so QUP embeds at cost 1 (S39520);
  - point reduction, the same as line 01's S39401 (S39521);
  - **creation sandwich** $\max\{\chi,a\}\le F_J(m)\le2^J\chi a$, $a=\mathrm{fs}(|0^{J(m-2)}\rangle)$ (S39522);
  - stall incoherence caps clusters only in codes of dimension $<m$, which leaves the Sinha–Lovitz factor 2 untouched (S39523);
  - a Sinha–Lovitz-tight skeleton would be an AND decomposition beating $7^{N/6}$.
- OPEN:
  - slice concentration SC (S39524), with SC ⇒ S0023 (S39525). SC is superquadratic AND plus concentration (line 02's question).
  - EMB: is the creation ratio $F_J/a$ at most $m^{o(1)}$? (S39526)
- Recommendation: drop direction 1 as an independent route; the effort goes to lines 05 and 02/03.

**Referee 07** (`07-referee-04.md`):
- Correct: S39520 (slice lemma, re-derived; cosmetic fixes), S39521 (duplicate of S39401; adopt S39401), S39523 (stronger than stated: even codes of dimension $<m$ only exclude clusters of more than $5\Delta$ terms, and Sinha–Lovitz clusters have about $\sqrt K$), S39525.
- Correct with fixes: S39522 ($F_J$ defined via restrictions; readings are interpretive; $\rho_1(3)=\rho_1(4)=1$); report §1.5 ("strictly harder" should be "at least as hard"; the $t_\pi$ calibration has a Gap, its slice cost depends on the bra on $R$).
- S39524 (SC) restatement check correct with fixes: false at $J=1$ and $J=2$; contains AND beyond quadratic; no product decomposition witnesses it. S39526: the dichotomy is right.
- New PROVED card S39630 (`cards-07/`): summed slice inequality $|T|\ge m^Ja/\max_t\Lambda_t$, tight on products; the extra lever is slice-multiplicity covering (S37976), which is tower-rank content.
- **Endorses dropping direction 1 as an independent route**; no conflict with line 01. The remaining stall question is line 02's cross-block codimension, best posed as a dichotomy: wide terms (AND does the work) versus narrow terms (covering does).
- Ten fixes in §3. |
| 05 | `05-and-exponent.md` | S39560–S39599 | done (S39560–S39567). No bound beyond $\mathrm{fs}(|0^n\rangle)=\Omega(n^2/\log n)$.
- PROVED:
  - the point target is universal for support uncertainty, to within one bit, so the AND case is the whole support-exponent question (S39560; same as S39401, S39521).
  - pinned restriction: terms of codimension $\le\tau$ in a domain give $K\ge E'(\cdot,\tau)$ (S39561).
  - **conversion barrier**: a polynomial full-support conversion of $W_m^{\otimes J}$ would make $\mathrm{fs}$ subexponential. Under an exponential AND conjecture, every optimal tower decomposition has a term of support dimension $O(J\log m)$ (S39562).
  - twisted-translation recursion: every Pauli with nonzero $X$-part moves $\ge\mathrm{fs}(n-1)/2$ terms; no new count (S39563).
  - EXT$_\gamma$ ⇒ S0023 (S39566).
  - tower-step slice transfer: near-full, low-twist terms force $E'$ many terms; the twist $r_t$ is what blocks the AND case (S39567, partly NORM-BASED).
- OPEN: AND$_{2+\epsilon}$ (S39564; possible duplicate of S39404, S39445) and EXT$_\gamma$, rank–extent exponent below $\frac12$ (S39565).
- Loss analysis: the square root comes from cluster gains linear in the remaining budget; even lossless merging gives order $n^2$; coefficient-free methods are capped at $n^2$. The peak half (AND) and the extent half (EXT) are separate, and no implication between them is known.

**Referee 10** (`10-referee-05.md`). No card is Wrong; one barrier reading is.
- Verdicts:
  - Correct: S39562 (its conclusion is anti-QUP, not anti-AND; item (1) is dominated by S39441(a)), S39561 ($E'$ = round 51's S9004).
  - Correct with fixes: S39560 (only "$\le w^*+1$"; duplicate of S39401, merge); S39563 ($\phi_*$ unimodular; add S4454); S39566 (exponent bookkeeping right; robust version now proved via S2305(1); duplicate of round 51's S9877).
  - S39567: the theorem is correct, but **the reading "twists block the AND transfer" is Wrong**. The twist cost comes from pairing with one fixed bra.
- New PROVED cards in `cards-10/`:
  - S39720, twist-free slice transfer: averaging over Hadamard–diagonal frames on $R$ gives $\vert T\vert\ge E'(m-2,\tau_0+\lfloor\log_2\vert T\vert\rfloor+1)$ with no condition on twists. Only terms with thin $C$-marginals block the transfer.
  - S39721: a non-vacuous SBP$_a$ forces $Q(m-2)<2(1+\delta)m^{2+\epsilon+a}$, so SBP is TG$'$ modulo AND.
  - S39722: TG$'$ implies SBP$_a$ vacuously.
- Duplicates:
  - S39564 = S39404 = S39445 ($\exists A>2$). Merge, stating $\mathbb Z_4$ phases.
  - S39565 = round 51's target (`91-rank-extent.md`, S9877); a weaker fidelity form FID$_\gamma$ also suffices.
- S39562 is consistent with S39446.
- S0023 does not need EXT$_\gamma$ (it is only sufficient). "AND is the peak half" overstates: the peak form is the fidelity-$\frac12$ point problem, which implies AND. |

Referees: S39600–S39899, files 06 onward, 30 ids each.

## Second-level referee

**Referee 12** (`12-referee-referee-cards.md`): second check of the eleven referee-written cards. Every PROVED claim was re-derived. No card is Wrong or has a Gap.
- Correct: S39720 (frame averaging checks; fixes: (b) assumes the support-dimension form of AND, and the consequence labels skip (c)), S39722 (so referee 08's Gap on S39444 holds only at fixed constants), S39661, S39690–S39692.
- Correct with fixes: S39721, S39662 (its Meaning overclaims), S39660 (restatement confirmed; "does not imply TG$'$ alone" is SKETCH).
- Duplicate: S39630 = S39441(a),(b), so merge.
- New cards in `cards-12/`:
  - S39780 (PROVED): cut refinement; only incomplete terms through $e_u$, or linear thin crossing mass, block the transfer.
  - **S39781 (PROVED): TG and TG$'$ are equivalent as existential conjectures.**
  - S39782 (OPEN): INC$_\eta$.
  - S39783 (PROVED): INC$_\eta$ ∧ E-AND$_A$ ⇒ TG$'$, and TG$'$ ⇒ INC vacuously.
  - S39784 (OPEN): E-AND$_A$, the support-dimension form of AND, which implies S39445.
- The excluding statement INC$_\eta$ is TG$'$ modulo AND again, the fourth instance after S39407, S39524 and S39660. A non-vacuous lever would charge through-terms by covering, which is tower-rank content.

## Outcome (2026-11-23, one wave, 5 lines, 7 referees; closed)

**No exponent moved. S0023, TG$'$ and the AND exponent are open, and the window $[m^{4/3},m^{2+\epsilon})$ is unchanged.** The round answered its question: **skeleton uncertainty does not give an independent route.**

- **Support uncertainty is exactly the AND case** (S39401, proved three times independently: S39401, S39521, S39560; referees 06, 07, 10). Restricting to a flat through one support point loses at most one bit.
- **AND is an exact slice of every W-tower decomposition** (S39520, referee 07), and conversion to full support costs exactly $Q(c)$ per term (S39440, referee 08). The single-block bound $\sum_t\sigma_t\ge\frac12Q(m-2)$ holds for every base (S39443).
- **Every W-specific completion is TG$'$ modulo AND.** Each of the following, assumed together with AND, is equivalent to TG$'$, and TG$'$ implies it vacuously:
  - CMP$_{\rm stall}$ (S39407);
  - SC (S39524);
  - capped SBP$_a$ (S39660, S39721, S39722);
  - INC$_\eta$ (S39782, S39783).
- **The W-specific gain over AND is at most one power of $m$ on every decomposition** (S39753, referee 11). FSW ($\mathrm{fs}(W_m)\ge m^{2+\epsilon}$, S39600) is round 39's $k=1$ question and is open; nothing known gives the gain $G(m)\to\infty$.
- **Twists do not block the AND transfer** (S39720, S39780; referees 10, 12). Only incomplete terms through a unit, or linear thin crossing mass, do.
- **Elimination barriers** (line 03, referee 09, scope corrected):
  - The Sinha–Lovitz factor 2 is optimal for identities fixed by the cluster group, for Pauli-average trees on sparse targets, and for any code-valued identity at one node (S39481, S39483, S39690, S39692).
  - Open: other multi-level identities, $Z$-type codes, adaptive charging, and arguments that do not use extent.
  - RC$_a$ restates the absolute form (S39691).
- **Structural:** TG and TG$'$ are equivalent as existential conjectures (S39781).
- **The live targets are the common root:**
  - AND$_{2+\epsilon}$ (S39404 = S39445 = S39564; merge, stating $\mathbb Z_4$ phases explicitly);
  - its support-dimension form E-AND$_A$ (S39784);
  - EXT$_\gamma$ / FID$_\gamma$ for $T$ (S39565 = round 51's S9877);
  - GAIN$_\eta$ ($\mathrm{fs}(W_m)\ge m^\eta Q(m-1)$, S39526 at $J=1$).

Duplicates to merge at adoption: S39521 → S39401; S39560 → S39401; S39445, S39564 → S39404; S39630 → S39441. Superseded: S39444 → S39660. Adoption waits for the user's OK.
