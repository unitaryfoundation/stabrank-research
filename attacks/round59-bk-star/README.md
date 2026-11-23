# Round 59: kill or merge on an optimal W-tower decomposition (2026-11-23)

Brief: `00-brief.md`. The user chose "Round on BK$^*$" after round 58 (`attacks/round58-tower-growth/README.md`).

Target: BK$^*$ (S38501, round 58 `cards-08/`). The chain is BK$^*$ ⇒ TG$'$ (S38502) ⇒ S0023 (S38191, refereed). Weaker linear form: BK$^*_{\dim}$ (brief, remark 1).

Rules for the round:
- Rounds 57 and 58 are not adopted. Nothing goes into `ledger/` without the user's OK.
- Pure reasoning only: no Bash, no 2-adic depth.

## Wave 1

| line | file | ids | status |
|---|---|---|---|
| 01 | `01-linear-merge-law.md` | S38600–S38639 | done (S38600–S38614), BK$^*$, BK$^*_{\dim}$ and TG$'$ not proved, window unchanged. Remark 1 correct: $\chi(F\Theta)\le\dim F(V)$ (S38600), so BK$^*_{\dim}$ ⇒ TG$'$ (S38601–S38603). **Linear kernel law** $\dim V\ge q\chi(\Psi)+\mathbb E\dim(V\cap\ker F)$ for any distribution of admissible maps (S38604); RB and S38252 are its kill part. Merges under $C$-bras need overlapping $R$-slice spaces (S38605) and stay at the kill scale (S38606). **Code-skeleton law** for arbitrary bases of the span (S38607). Stall rigidity: good maps $\Delta$-injective, skeleton mass bounded (S38609). $T\otimes T$ calibration (S38608). Open: BK$^*_\theta$ (S38610) ⇒ PG$_\theta$ (S38611), SK$_\theta$ (S38613) ⇒ BK$^*_\theta$ (S38614); a counterexample must be a near-magic skeleton across every block. **Referee 07:** S38600, S38603, S38605–S38609, S38611, S38612, S38614 correct (S38606's Pauli-partner rate exact at $m=1,2$; optimal span of $T^{\otimes2}$ is unique); S38601, S38602, S38610, S38613 correct with fixes; **S38604 (iv) false as written** ($\delta'$ unquantified; fails for $\delta'\le0$ or $V=0$), superseded by S38820 (all uses covered). **Line-04 remark applies verbatim:** BK$^*_\theta$ ⇔ PG$_\theta$ ∧ high part, SK$_\theta$ likewise, so the smallest open statement is PG$_\theta$ (S38299), not BK$^*_\theta$ (§1.11) |
| 02 | `02-entangled-regime.md` | S38640–S38679 | done (S38640–S38647), BK$^*$ not proved, window unchanged. At a stall every rank-preserving admissible map (also on $R$) has kernel $\le\Delta$ on the span; the W identities give one kernel vector only (S38640). **Heredity:** a stall makes the same terms nearly absorb $W_l$ for every $l\le m$; growth under a fixed $W_l$ implies TG$'$ ($l=3$, $j=1$ is $\lambda(3)$), so a proof must use $\omega(1)$ units at once (S38641). Twist coordinates: the vanishing is a polynomial identity of signed twisted products (S38642). Single-frame decompositions collide at every non-unit point and have Schmidt mass $\ge\lceil m/2\rceil\chi(\Psi)$ (S38643). The block-permutation re-signing of S38414 violates the weight-3 vanishing (S38644). **Barrier, mod-4 wall:** $f_4=\sum_{\vert x\vert\equiv1(4)}\vert x\rangle$ has rank $\le4$ and agrees with $W_m$ on weights $\le4$; every round-58 kill argument reads weights $\le3$ only, so the W-specific input must be the vanishing at weight $\ge5$ or a large-$m$ scalar property (S38645). Open: CG, a weight-local relaxed rank still grows (S38646) ⇒ TG$'$ (S38647); main risk: imitation rank $\iota_r(m)=O(1)$; $\iota_4\le4$, $\iota_5$ open. **Referee 08:**
- Correct, no new cards needed: S38640, S38642, S38644, S38647.
- Superseded:
  - S38641 → S38850 ("same constants" fails when $m_0<l$; the $\lambda(3)$ identification is right).
  - S38643 → S38851 (clause (b) false when some $c_t=0$).
- **S38645, the mod-4 wall, is weakened to a calibration.**
  - $\chi(f_4)=2$ exactly.
  - $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)$, so growth under $f_4$ follows from growth under $W_3$, which is a $\lambda(3)$-type statement, not $T$-type absorption.
  - RB reads the vanishing at all weights.
  - Consequence: an argument that reads only weights $\le4$ must also prove $f_4$-growth, which is open but not known to be false.
- S38646 (CG) correct with fixes.
  - TG$_3$ ⇒ TG$_{r_0}$ ⇒ CG ⇒ TG$'$.
  - Its check (1) is unproved and its check (7) is wrong.
  - $\iota_4=2$, and $\iota_5(m)\to\infty$ by Ramsey (useless rate).
- Proposed cards: R1 $\rho_r\ge\chi(W_r\otimes\Psi)$, R2 the $f_4$ sandwich, R4 $\iota_5\to\infty$ (§1.6–1.7). |
| 03 | `03-choice-of-decomposition.md` | S38680–S38719 | done (S38680–S38687), BK$^*$ not proved, no regime where the choice of $T$ provably collapses. Span form and remark 1 checked; $\Phi$-fixing maps and exchange add no freedom (S38680). Sub-web calculus and witness hierarchy (S38681). Operator lemma: $FA=\mu F$ gives kernel $(A-\mu)\{v\in V:Av\in V\}$ (S38682). **Barrier:** rigidity profile of collapse-free spans; every kill-type stall consequence transfers to a BK$^*_{\dim}$ counterexample (S38683). No CZ-invariant optimal span in a stall (S38684). Open multi-block form BK$^*_{\dim,\ell}$ (S38685) ⇒ TG$''$ (S38686), implied by BK$^*$ (S38687). Sufficient conditions S1–S4 on one span (§2.3). **Referee 06:** no Statement wrong, no new cards. S38680, S38681, S38684, S38686, S38687 correct; S38682 correct with fixes (the killed space need not be stabilizer-spanned, so (S1)'s kill form is a Gap; the kernel form stands); S38683 correct with fixes (transfer principle right in its precise form, but every rank-drop bound fails to transfer; the meta-claim is SKETCH); S38685 well posed but, like S38721, an $\ell$-stall admits no witness, so it is TG$''$ plus a high-step part and never easier than TG$''$; S38684 strengthened to all $\epsilon\in(0,1]$ for $m\ge33$ |
| 04 | `04-calibration-adversary.md` | S38720–S38759 | done (S38720–S38726). **BK$^*$ is not the right target as stated** (S38721): a spanning set smaller than $(1+\delta)\chi(\Psi)$ never collapses, so at stall steps BK$^*$ is TG$'$ itself; BK$^*$ = TG$'$ ∧ BK$^*_{\rm high}$, and the high-growth part includes $j=1$; recommended target: TG$'$ in stall form plus a move law. Composite descent: one map kills many terms of one decomposition at descent-tight steps, capped at $m^2/8$ (S38720, NORM-BASED). Products across $C\vert R$ grow by $\ge\frac32-\frac{61}m$ and satisfy BK, so the $\mathbb Z_q$-gons are no adversary (S38724). Untwisting: Pauli-symmetric twisting collapses under the code projector (S38722). Open: BK$^*_{\dim}$ at $j=1$ (S38723); **SML, stall move law** (S38725) ⇒ TG$'$ (S38726). No collapse-free construction; for generic $\Psi$, $\chi(W_m\otimes\Psi)$ equals a spanning number (proved). **Referee 05:**
- S38721, S38722, S38724, S38726 correct; the generic-$\Psi$ claim is proved (an instance of S0335).
- S38723, S38725 correct with fixes.
- S38720 has a Gap in the edge range $N>\frac{mg}2$; superseded by S38760.
- The overshoot finding is genuine but not a refutation: every known decomposition passes.
- **SML is not the smallest finishing statement.** The pure rank law PBIL and its move form SML$_\exists$ are weaker and imply TG$'$ by restart telescoping. The coordinator carded them from the referee's §1.6 as S38761 (PBIL), S38762 (SML$_\exists$) and S38763 (chain lemma), in `cards-05/`, using the referee's free ids. |

Referees: S38760–S38939, files 05 onward, 30 ids each (05–08 used; S38880–S38939 unused).

**Wave 1 conclusion.** Every collapse-witness form is the growth statement itself at stall steps (S38721; referees 05–07). BK$^*$ overshoots TG$'$ and is retired as a target. Usable per-stage target: PBIL (S38761–S38763). A stall needs a near-magic skeleton span. The W-specific input must be the weight-$\ge5$ vanishing or a large-$m$ scalar (mod-4 wall).

## Wave 2 (brief `00-brief-wave2.md`)

| line | file | ids | status |
|---|---|---|---|
| 09 | `09-imitation-rank.md` | S38940–S38979 | done (S38940–S38948).
- **$\iota_5(m)>\frac14\log_2\log_2m-2$** (S38945), reading only weights 1 and 5. It rests on a mod-4 normal form for $k$ stabilizer states on a large coordinate set (S38943) and zero-sum 5-cliques with $2^{k+1}+2\le\mathrm{ZS}(k)<2^{(k+1)(2^{k+1}+3)}$ (S38944).
- Imitators (S38946): zero-sum-free colourings give rank $2^{q+1}$; Cayley colourings force rank $\ge\sqrt m$. No imitator of rank $o(m)$ is known.
- Sandwich $\max\{\chi(\Psi),\iota_r,\chi(W_r\otimes\Psi)\}\le\rho_r\le\iota_r\chi(\Psi)$ (S38942). $\iota$ is monotone and subadditive (S38941).
- CG is viable for $r_0\ge3$ and false for $r_0\le2$. The imitation rank caps the per-block factor that a weight-$\le r$ argument can prove: 1, then 2, then $\iota_r$.
- An argument must read weight 3 for any growth and weight 5 to separate $W_m$ from bounded-rank imitators.
- Open: the order of $\iota_5(m)$ (S38947); whether ZS is single exponential (S38948).

**Referee 16:**
- Correct: S38940–S38945. Questions S38947 and S38948 well posed. S38946 correct with fixes.
  - Its "rank $\ge\sqrt m$" bounds only the certificate $2^{q+1}$, not the rank; the same slip appears in S38947 and S38948.
- The headline **$\iota_5(m)>\frac14\log_2\log_2m-2$ is confirmed**. It beats the trivial bound 3 only for $m\ge2^{2^{20}}$.
- Sharper form: $\gamma\le\iota_5\le2\gamma$, where $\gamma$ is the least rank of a vector that is 1 on units and 0 on 5-sets.
- CG confirmed: false for $r_0\le2$, and TG$_3$ ⇒ CG$_{r_0}$ ⇒ TG$'$ for $r_0\ge3$. CG$_3$ and CG$_4$ are false for $\delta>1$.
- 11 fixes (§3); none touches a Statement. |
| 10 | `10-shared-moves.md` | S38980–S39019 | done (S38980–S38986). No move on $O(1)$ block qubits with kernel $\ge c_0g/m$ was found, and none was excluded; PBIL and TG$'$ unproved. **PBIL$_\eta$** (S38980): the hypothesis $f(c)\le2g$ weakens to $f(c)<(1+\eta)g$, so every stage is itself a partial-block stall (PBIL ⇒ PBIL$_\eta$ ⇒ TG$'$, S38981). SML$_{\rm loc}$, bounded width at those stalls (S38982 ⇒ S38983). Width-two normal form on parity-projected spans: kernel $\{v:v_{00}=\lambda Pv_{11}\}$ (S38984). Unit-slice conservation: restriction kernels share one budget, full for $W$, empty for $T\otimes T$, so the mechanism needs concentration, not budget (S38985). Forest group moves aggregate R5 kill sets; certified width must be $\ge\log_2(g/m^2)$, and $\log_2(g/m)$ at the top (S38986, NORM-BASED part). A barrier at stalls is the contrapositive of the target. R5 and group moves use the weight-$\ge5$ vanishing. **Referee 13:**
- Correct (S38983 correct as an implication): S38980, S38981, S38983–S38986.
- **PBIL$_\eta$ is a genuine per-stage rank law**, not the S38721 tautology. It is strictly weaker than PBIL, and at a partial-block stall every witness has $r<\eta m/c_0$.
- S38982 is wrong as stated: no admissible $r_0$ exists for $m\le7$. It is superseded by S39100, with S39101 ⇒ PBIL$_\eta$.
- The flat-stretch risk is real: a staircase $f$ satisfies PBIL$_\eta$ and every known constraint but fails SML$_{\rm loc}$.
- Scope fixes:
  - S38984 covers the R5/two-qubit-bra class, and its WLOG rests on S38680(3).
  - S38985's shared budget covers unit parts only.
  - S38986's barrier covers certified Pauli kills only.
  - The CC threshold bites from $g\ge(m/96)^2$.
- The other fixes, F1–F10, are in §3 of the report. |
| 11 | `11-weight-five.md` | S39020–S39059 | done (S39020–S39026). No gain law beyond the $2^{-r}$ scale; TG$'$, PBIL and CG not proved. **Three channels** (S39020): a term complete on a unit set is determined by its slices at weights 1 and 3 (cube lemma). So kills, merges, entanglement, frames and twists are all weight-3 data, and weight $\ge5$ enters only through which maps are legal or through which spans contain $\Phi$. Maps legal for $W$ but collapsing $f_4$, with a $\frac19$ gain law that is no better than S38252; kill counts through them stay at $2^{-r}$ (S39021). **Mass law** $\sum_ts_U(t)\ge\iota_r(m)s_U(\Psi)$ in every stabilizer basis $U$ of $R$, which a stall can absorb by frame misalignment (S39022). Relaxed growth below $r^{4/3}$ (S39023, NORM-BASED, below the window). Open: CG$_\theta$, identities kept up to weight $m^\theta$ (S39024) ⇒ TG$'$ (S39025); CG ⇒ CG$_\theta$ (S39026). **Referee 14:**
- No Statement wrong, no new cards. Correct: S39021, S39022 (tight at $m=3$), S39025, S39026. Correct with fixes: S39020, S39023, S39024.
- **The "three channels" reading overreaches.** It holds for terms complete on the units a map reads, and for terms missing at most 2 units (proved by the referee). Terms missing $\ge3$ units carry weight-$\ge5$ data that their weight-$\le3$ slices do not fix (explicit CZ and controlled-X examples), and such terms can be typical at a stall.
- S39024 (CG$_\theta$) splits as TG$'$ ∧ relaxed growth at high steps, so it is never easier than TG$'$. It is the exact target of weight-$\le m^\theta$ arguments. Its check (8) is false for $\Pi=GL_m(\mathbb F_2)$, but that family lies outside the window.
- Fixes are listed in §3 of the report. |
| 12 | `12-large-m-scalars.md` | S39060–S39099 | done (S39060–S39066), NORM-BASED throughout. No growth law; TG$'$, PBIL and PG$_\theta$ not proved.
- **Fidelity is exactly multiplicative across $W_m$:** contracting with $\hat W_m$ shrinks the atomic norm of every stabilizer state by $\nu(W_m)=\frac3{2\sqrt m}$. So $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$ for every $\Psi$, and the extent is pinned to $[\frac{4m}9,\frac{m+1}2]\,\xi(\Psi)$ (S39060).
- $f_4=\frac12(s_1+s_2)$, so its rank and fidelity scalars are constant (S39061).
- The orthogonality scalar and moments of order $\le4$ are not W-inputs. A Born-weighted RB has no $\frac{40}m$ loss, but is still capped by S38334 (S39062).
- **Pinning barrier** (S39063): amplitude accounting on the tower is a restatement of rank growth, and is blind to near-magic skeletons.
- **Transfer barrier** (S39064): $T^{\otimes k}$ with $k\approx4.4\log_2m$ carries the same scalars as $W_m$, so a scalar-only growth law uniform in the base is circular.
- Open: AT$_3$ (S39065) ⇒ TG$'$ (S39066). It is stronger than the height-3 bound, so it is not progress; it only records what the norm route needs.

**Referee 15:**
- Correct: S39060, S39061, S39066. Correct with fixes: S39062–S39065. No new cards.
- **S39060 holds for $m\ge3$** (checked by hand at $m=1,2,3$). Its method is the Bravyi et al. alignment argument. Novelty for $m\ge4$ is unchecked.
- New results in the report:
  - $\nu(\phi)^2=\sup_\Psi F(\phi\otimes\Psi)/F(\Psi)$.
  - $\xi(W_m)=\frac{4m}9$ when $3\mid m$, so extent is exactly multiplicative across $W_m$ in that case.
- S39063's headline is a meta-claim (SKETCH): it covers only span-independent scalars.
- S39064: the true count is $k\approx4.82\log_2m$, the match is one-sided, and one argument was a non sequitur. The repair uses $W_3^{\otimes b}$ with $b\approx2.41\log_2m$, which matches all four scalars, so the transfer barrier stands for W-tower bases of any block size.
- Proposed cards P1–P3; fixes F1–F12 are in §3 of the report. |

Referees of wave 2: files 13–16, ids S39100–S39219.

## Wave 3 (brief `00-brief-wave3.md`)

| line | file | ids | status |
|---|---|---|---|
| 17 | `17-incomplete-terms.md` | S39220–S39259 | done (S39220–S39224). No gain law counting incomplete terms beyond the unit rate and the $2^{-r}$ scale; TG$'$, PBIL$_\eta$ and CG$_\theta$ not proved.
- Support code (S39220): $P_t=(\mathbb F_2^{S_t}\oplus B_t)\cap O$, where $B_t$ is a code with no weight-1 words. Hull-type terms are complete cores tensored with $\vert0\rangle$.
- Pointwise determinacy, sharp (S39221): weight-$\le3$ slices fix the slice at any point that meets at most 2 missing units.
- Budget (S39222): at a weight-$w$ point at most $\binom w3(K-g)$ terms carry free data on average. So referee 14's channel is real but only an $O(\Delta)$ perturbation at fixed weight, and becomes essential only at weights $\gtrsim\delta^{-1/3}$.
- Near-fullness forces no common complete set larger than $O(1/\delta)$ (SKETCH).
- Open: SG$_5$, shadow growth with the weight-5 identity kept on the determined part (S39223). Reduction chain CG$_4$ ⇒ SG$_5$ ⇒ CG$_5$ ⇒ TG$'$ (S39224).

**Referee 19:** no Statement wrong, no new cards.
- S39220 and S39221 are correct. A fourth type of free data exists (a weight-3 codeword direction with a disjoint edge).
- S39222, S39223 and S39224 are correct with fixes. The $O(1/\delta)$ SKETCH is sharp: the referee proved its converse, so near-fullness forces a common complete set of $\Theta(1/\delta)$ units.
- SG$_5$ ⇔ TG$'$ ∧ relaxed growth at high steps, so it is never easier than TG$'$. CG$_5$ is weaker and also finishes.
- Window lemma proved: CG$_r$ on the window implies it for all $j$.
- Proposed cards: (W) and (Θ). |
| 18 | `18-uniformity-in-Psi.md` | S39260–S39268 | done. **Uniform capped TG (UTG, S39261) is neither refuted nor proved; no base of known rank absorbs $W_m$.**
- Growth is uniform in the base below $m^{4/3}2^{-C\sqrt{\log m}}$ (S39260, NORM-BASED).
- UTG is equivalent to its subspace form, so a "linear absorption" would refute it without any rank lower bound (S39262). UTG ⇒ TG$'$ (S39263).
- **UTG at $T$-power bases alone gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$** (S39264). So a proof of TG$'$ that never uses tower structure would prove the goal for $T$ directly.
- Re-rooted descent: $\gamma(m,M)\ge(1+\delta)\lceil M/2\rceil$ for $M\le m^{2-o(1)}$ (S39265, NORM-BASED). $\gamma(m,M)\ge\max\{\lambda(3),c^{**}m\}M$, so refuting UTG at a $W_M$ base would refute S0338 (S39266).
- Absorbers are closed under rank-preserving maps, are hereditary, and factor only near-multiplicatively (S39267).
- $S(W_3\otimes\mathbb C^2)=4$ (by hand).
- Open: GTG, the generic slice $S(W_m\otimes\mathbb C^{2^n})\ge(1+\delta)2^n$ (S39268).

**Referee 20:**
- Correct: S39260, S39263, **S39264 (headline confirmed: the cap never binds and there is no overclaim)**, S39266. Correct with fixes: S39261, S39262, S39265, S39268.
- S39260 and S39265 are corollaries of S37700 (not new; cite it).
- S39267 has a scope Gap: $I\otimes F$ need not be admissible, e.g. $F=\langle T\vert$. Superseded by S39330 (completely admissible maps).
- New lemma N (proved): stabilizer nullity is monotone under postselected stabilizer maps, so a transfer needs $\ge m-1$ $T$'s per $W_m$ and S0302 is optimal up to a factor 4.
- GTG drops UTG's cap, so UTG ⇒ GTG only with an $\epsilon$-shift. $\mathcal S(W_3\otimes\mathbb C^2)=4$ is confirmed. |

Referees: files 19–20, ids S39300–S39359.

## Outcome (2026-11-23, three waves, 10 lines, 10 referees; closed)

**TG$'$ is not proved, and the open window $[m^{4/3},m^{2+\epsilon})$ is unchanged.** BK$^*$ is retired as a target. The round mapped which routes can still finish, closed three by refereed barriers, and found one strategic fact.

- **Witness forms are the growth statement at stalls.** A spanning set smaller than $(1+\delta)\chi(\Psi)$ never collapses below $\chi(\Psi)$. So at a stall, BK$^*$, BK$^*_{\dim}$, BK$^*_\theta$, SK$_\theta$ and BK$^*_{\dim,\ell}$ are exactly TG$'$, PG$_\theta$ or TG$''$, and they overshoot at high steps (S38721; referees 05, 06, 07).
- **Per-stage targets that finish, with reductions.** PBIL (S38761, S38763) and PBIL$_\eta$, a genuine per-stage rank law at partial-block stalls (S38980, S38981; referee 13). Also SML$_{\rm loc}$ (S39100, S39101), CG$_\theta$ (S39024, S39025), CG$_5$/SG$_5$ (S39223, S39224), and UTG (S39261, S39263).
- **Structure of a stall** (refereed).
  - The optimal span is a near-magic skeleton across every block, and every rank-preserving admissible map is $\Delta$-injective on it (S38609, S38683, S38640).
  - Stalls are hereditary across sub-block sizes (S38850).
  - Most terms share a complete set of exactly $\Theta(1/\delta)$ units (S39222, referee 19).
  - Products across the new cut grow by $\frac32$, so code trees and $\mathbb Z_q$-gons are no adversary (S38724). Pauli-symmetric twisting collapses (S38722).
- **Barriers** (refereed).
  - Shared moves need coherent Pauli groups of width $\ge\log_2(g/m^2)$ (S38986).
  - Scalar laws are circular, by pinning (S39063) and transfer: $W_3^{\otimes b}$, $b\approx2.41\log_2m$, carries $W_m$'s scalars (S39064 as repaired by referee 15).
  - Weight-$\le3$ data fixes complete terms (cube lemma S39020). Legal weight-5 maps stay at the $2^{-r}$ kill scale (S39021). Incomplete terms are an $O(\Delta)$ channel at fixed weight (S39222).
  - The mod-4 wall is a calibration only: $\chi(f_4)=2$ and $f_4$-growth follows from $W_3$-growth (referee 08).
- **Strategic fact (S39264, referee 20).** Capped growth uniform in the base, applied to $T$-power bases alone, gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ directly. So a proof of TG$'$ that never uses the tower structure of $\Psi$ would be a direct superquadratic bound for $T$. Lemma N: a transfer needs $\ge m-1$ $T$'s per $W_m$ (referee 20).
- **Side results** (refereed; novelty unchecked).
  - $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$ for every $\Psi$, $m\ge3$ (S39060).
  - $\xi(W_m)=\frac{4m}9$ for $3\mid m$ (referee 15).
  - $\iota_5(m)>\frac14\log_2\log_2m-2$ (S38945; useless rate, calibration only).
  - $\mathcal S(W_3\otimes\mathbb C^2)=4$.

**Superseded:** S38720 → S38760, S38604 → S38820, S38641 → S38850, S38643 → S38851, S38982 → S39100, S39267 → S39330.

**Adoption** waits for the user's OK, together with rounds 57 and 58. Coordinator cards S38761–S38763 are in `cards-05/`. Proposed but not carded:
- R1, R2, R4 (referee 08);
- P1–P3 (referee 15);
- (W) and (Θ) (referee 19);
- Lemma N (referee 20).

Fixes are listed in §3 of every referee file.
