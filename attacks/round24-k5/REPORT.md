# Round 24 coordinator report ($k=5$)

Labels: **Verified** (coordinator re-derived), **Plausible**, **Doubtful**, **Refuted**.

## Status
**2026-09-29, ROUND PAUSED (user: "take a break once the current agents finish").** Agents 01–11 are all done. No agent is running and no brev box was used.

**Net result:**
- **No bound for all decompositions**, so nothing transfers to $T$ yet.
- **Proved and refereed:**
  - The closure lemma (02).
  - 43 Conj 6.5 and 41 Conj 4.7.
  - The $K=2$ class at $n^5/\mathrm{polylog}$.
  - The $K\ge3$ classes (03 + referee 08).
  - The 2-adic closure for shallow exact decompositions (04 + referee 07).
  - The exact classes (10 + referee 11).
  - Retirement of $\Lambda^+$ (05).
- **The exact rank suffices (Prop 07.1).** The goal is now exact $\chi(D^n_5)\ge n^{2+\epsilon}$. In the exact setting the residual is deep 2-adic webs; the deep chain (Prop 10.7) shows depth alone is cheap.
- **Unrefereed:** 09's cell closure ($n^{5/2}$ class; residuals (R1) locally deep crowded points and (R2) low triple intersections).
- **Paper items awaiting the user:**
  - add Prop 07.1 (exact transfer) to the Dicke transfer section;
  - the $\F_2$-shadow corrections P1–P5 (referee 11 §5).
- **Next if resumed:**
  - a referee for 09;
  - an exchange/optimality lemma for rank-attaining decompositions;
  - (with user OK for Bash/brev) numerics on the depth of optimal decompositions.

Earlier: launched agents 01–05 (all pure reasoning), then referees and follow-ups 06–11.

## REFEREED (route 07 on 04): no Gaps; one Wrong sentence (the $T$ reading)
- **Correct:**
  - **Lemma 4.1** (Ax–McEliece in $(1+i)$-adic form; sharp, including odd valuations).
  - **Thm 4.2, Cor 4.3.** Minimal decompositions have a unique solution, so the depth is well defined.
  - Props 2.1, 2.2, 3.1, 3.2, 5.1, 6.1.
  - Thm 7.1, Cor 7.2.
  - Thm 7.4 given GPC.
- **Fixes:**
  - Prop 1.1: $T\ge16$.
  - Prop 1.2: constants.
  - Several "Proved" labels should be Sketch.
- **Wrong:** "counts toward $\chi(T^{\otimes m})$ for its class". Nothing in the transfer controls the depth, and Cor 4.3(c) says cheap decompositions are deep. So it is an exact-rank class theorem only.
- **Q 4.4, the $k/2$ gap:** it comes from the method (XOR-type separators). Props 07.2 and 07.3 show there is no loss with no low pieces, or with product/quadric separators.
- **GPC:** consistent with all data, but strong (it implies exponential $E(h)$). Its multi-flat part is a genuine extra hypothesis. Remark 07.4: the weak multi-flat form gives only a geometric ladder.
- **KEY STRATEGIC POINT. Prop 07.1, the exact transfer: coordinator-VERIFIED.**
  - Construction: prepare $\ket+^{\otimes n}$ and compute a saturating weight counter with $O(n)$ Toffolis, each $7$ $T$ gates. Inject every $T$ gate from a $\ket T$ via CNOT, postselecting on outcome 0. Project the counter onto $\ket5$.
  - Postselection and Cliffords map stabilizer states to stabilizer states or 0. So **$\chi(D^n_5)\le\chi(\ket T^{\otimes m})$ with $m=O(n)$.**
  - **Consequence: the EXACT rank suffices.** $\chi(D^n_5)\ge n^{2+\epsilon}$ gives $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ with no robustness needed. The paper's transfer section uses only the robust route via $\tau_\epsilon$.
  - For exact decompositions, the high part restricted to $U^c$ equals $\mathbf 1_{\Lambda\setminus U}$ EXACTLY. So near-kernels, leakage, conditioning and doubling of errors all disappear, and the closure-lemma tools apply directly. The residual becomes **deep 2-adic webs**. Agent 10 has been launched on the exact setting.

## REFEREED (route 11 on 10): no Wrong, no Gap
- **Correct:**
  - Thm 10.1, Cor 10.2.
  - The whole exact dictionary. In the exact setting padding reappears as "decoration", which raises depth.
  - Props 10.3, 10.4, 10.5, Cor 10.6.
  - **Prop 10.7 (deep chain).**
  - Props 10.7b, 10.9, 10.12.
  - The junk reformulation, improved to $\lceil n/2\rceil+4$.
- **Fixes:**
  - Lemma 10.0(b): odd denominators; use $\Z[i]_{(1+i)}$.
  - The exact 03 Cor 4.4/4.5 needs a column basis.
  - Decoration depth is $\ge2L-v(b)$.
  - Prop 10.8 assumptions.
- **Thm 10.13: Correct.** The paper's $\rho_2$ (main.tex l. 1527) is the same quantity. $\rho_2(\mathbf 1_{\Lambda_2})\ge(1-o(1))n^2/(4\log_2^2n)$, so **rem:noevidence (l. 1543–1545) is refuted.** Thm F2cap is correct, but the subsection title (l. 1525) and intro l. 150 are false as worded.
  - $\rho_2$ bounds $\chi$ only for 2-integral decompositions (Prop 11.3), so the shadow must not be read as evidence FOR a quadratic $\chi$.
  - Exact LaTeX corrections P1–P5 are in `11-referee-10.md` §5. **Not applied; awaiting the user.**

## Route 09 (doubling / ladders), hand-back: cell closure bypasses doubling; residual (R1)+(R2)
- **Plausible, unrefereed (no referee launched; the user asked to pause):**
  - **Lemma 1.1:** pure merging ladders cannot double at constant dimension.
  - **Prop 1.2:** growth 1 already gives leakage $\Gamma\ge2^{(L-b-1)/2}$ at $K=3$. So no $K\ge3$ class theorem can come from $\Gamma$ alone. The chain itself is harmless for capture.
  - **Lemma 2.1 + Thm 2.2, cell closure (amplitude-free):**
    - Every small phase cell has an exact $\Z[i]$ inclusion–exclusion identity, equal to $4^{\lvert J\rvert-1}\mathbf 1_\alpha$ off $U$, built from high Clifford pieces.
    - With 02 Lemmas 5.1–5.2 this gives $N\mathrm{cap}\le3+6r\sum_uD_{k+r-1}(t_u)$, with $r=2K_\Lambda-1$ and $U$ including the minimal low $\ge3$-fold intersections.
    - To check: that the dropped low terms vanish off $U$, and that 02 Lemma 5.2 extends to $\Z[i]_{(1+i)}$ coefficients.
  - **Cor 2.3:** if $K_\Lambda\le c\log n/\log\log n$ and $M_{\ge3}\le n^{5-2c-\eta}$, then $M\ge n^{5/2-c-o(1)}$. The class contains 02's $K=2$ class, doubling chains, crowded ladders, and bounded-depth ladders and Kerdock clusters.
  - **Thm 2.4 / Cor 2.5 (exact):** layer points are certified by LOCAL 2-adic depth (no $k/2$ gap).
    - A cheap exact decomposition needs either $\ge n^{4+2\epsilon+\eta}$ low triple intersections, or $N/2$ layer points each covered by $\gtrsim\log n/\log\log n$ locally deep high pieces.
    - This sharpens 04 Cor 4.3(c).
  - Thm 3.1: dyadic-gap certification.
  - Prop 4.1: near-kernels capture only through small cells with many covers.
  - §4.3: padding lands in (R2), consistent with the barrier.
- **Residual:**
  - (R1) phase-split cells with many covers ($\Z_4$ ladder / Kerdock type), which in the exact setting must be locally deep: a multi-point $E(h)$ question;
  - (R2) $\ge N/\mathrm{polylog}$ low triple intersections, which is where padding lands.

## Route 10 (exact setting), hand-back: exact residual = deep layer points; depth alone is cheap
- **Plausible, unrefereed (referee 11 launched):**
  - **Thm 10.1 / Cor 10.2:** pointwise exact closure at three rates. The residual is the set of deep layer points; a decomposition with $\le n^{2+\epsilon}$ terms has $(1-o(1))N$ of them at every $T\le n^{3/5-\epsilon}$.
  - Dictionary: in the exact setting leakage, near-kernels, conditioning, silent points, padding and GPC are vacuous. Every class theorem reduces to a depth bound.
  - **New exact classes giving $\Omega((n/\log n)^5)$:**
    - multiplicity $\le2$ off $U$ (Prop 10.3; depth $\le2$);
    - peelable-from-private-roots systems (Prop 10.4; includes 03's doubling chain);
    - no extra $\F_2$-dependence (Prop 10.5, Smith normal form).
  - **Prop 10.7, deep chain:** $2L+1$ high pieces at multiplicity 3 represent a $T$-flat indicator with depth exactly $2L$. This realises 06 Remark 06.3, so depth by itself is cheap.
  - Conj 10.7a (depth $\le CM^{\theta}$, $\theta<3/10$, for rank-attaining decompositions) would imply the goal, but it is as hard as the goal.
  - Q 4.4 is localised to cone configurations (Props 10.8–10.9). Remark 10.10 (Sketch): it cannot be closed by choosing better separators.
  - Multi-level peeling gives only two usable levels (Prop 10.11).
  - Odd primes give nothing (Prop 10.12: Clifford Gauss sums are units at odd $p$).
  - **Thm 10.13 ($\F_2$ shadow):** $\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)=\Omega((n/\log n)^k)$. This refutes the paper's rem:noevidence ($\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$); the paper's $n/2$ cap applies only to the derivative recursion.
  - Junk reformulation: $\lvert\chi(D^n_5)-\chi(J)\rvert\le n+4$, where $J=\mathbf 1\{\lvert x\rvert\equiv1\ (4),\ \lvert x\rvert\ge9\}$.
- **Next:**
  - Optimality (an exchange lemma for rank-attaining decompositions), not depth alone.
  - Numerics: the depth of known optimal decompositions (small $D^n_k$, and the images of $T^{\otimes6}$, $T^{\otimes7}$ under Prop 07.1). This needs computation, i.e. the user's OK for Bash/brev.

## REFEREED (route 08 on 03): no Wrong, no Gaps
- **Correct:**
  - Lemma 1.1, Lemma 2.1, Cor 2.2.
  - **Prop 3.1** (the $K=3$ doubling chain; all cells rechecked).
  - **Thm 4.1** (silent-point factor $K$, kernel dimension $>1$ via $Y^{(r)}_k(U)$).
  - Cors 4.2–4.5, Lemma 4.3a, Thm 6.1.
  - The §5 adversaries.
- **Fixes:**
  - Cor 4.4: $5K$ in place of $3K$.
  - The Cor 4.5 range.
  - Remark 4.7 must be used in flat-cost form: shell cost $\approx\frac83rn^4$. With $\max(M,M_U)$ it is vacuous.
- **New (Proved by the referee):**
  - **Thm 08.1:** capture form with the nonlinear leakage $\gamma^\ast\le\Gamma$.
  - **Cor 08.2:** mixed certificates per component.
  - **Check 08.4:** doubled subcubes with $m=n^{3/5+\epsilon}$ are closed by Cor 4.3 plus the shell.
- **No transfer:** padding pushes every family out of every class.
- **Next:** a "no doubling at constant dimension" lemma for $K=3$ flat systems, or a flat realisation of 06's deep web.

## Route 03 (bounded multiplicity, $K\ge3$), hand-back: new classes; one obstacle (doubling)
- **Plausible (referee 08 launched):**
  - **Thm 4.1 (any $K$):** a leakage condition plus a 2-adic depth $<2r$ condition gives $\max(M,M_U)\ge(1-\delta^2)N/(16rD_{k+r-1}(T))$. It recovers 02 Thm 5.3.
  - **Cor 4.3, scale-rooted families** (amplitudes bounded at each piece's own scale; non-expanding rooting): $\tilde\Omega(n^k)$. At $k=5$ this is superquadratic for $K\le n^{3/5-\epsilon}$.
  - **Cor 4.4, kernel-free components of size $n^\tau$ with arbitrary conditioning:** $n^{5-5\tau}$, superquadratic for $\tau<3/5$ (uses the $k=5$ slack).
  - **Cor 4.5, bounded-rank components:** $n^k/\mathrm{polylog}$. Lemma 4.3a gives integral conditioning.
  - **Remark 4.7:** $U\supseteq\{\lvert x\rvert\le k-1\}$ is free, so multiplicity only matters at weight $\ge k$. This closes 41's doubled subcubes, 01's half-cubes and 43's random blocks via Cor 4.3.
- **Where $K\ge3$ breaks:** non-additive propagation and non-unit kernels.
  - Prop 3.1: the $K=3$ doubling chain is harmless at each piece's own scale.
- **Anatomy, Thm 6.1:** at $K=2$, triple intersections must be $D_6$-rich. This is not a reduction, since padding satisfies it cheaply.
- **Next, Q 4.6:**
  - (i) Can bounded-multiplicity flats double at constant dimension over $\gg T$ steps while reaching dense layer points?
  - (ii) Can 06's depth-$2L$ unit system be realised by flats?

## REFEREED (route 06 on 02): no Wrong, no Gaps
- **Correct:**
  - Lemmas 2.1, 2.2 and Cor 2.3.
  - Thm 3.1, Cor 3.2(1), Cor 3.3.
  - Lemma 4.0, Thm 4.1, Cor 4.2.
  - Lemmas 5.1, 5.2, **Thm 5.3**.
  - The §6 adversary table.
- **Therefore Proved:**
  - 43 Conj 6.5 (tiling, both forms).
  - 41 Conj 4.7 / 4.7'.
  - 41 Cor 4.8 unconditional ($n^{k/2}$ for $K=2$).
  - $K=2$ class theorem with $a=1+o(1)$.
- **Fixes:**
  - Cor 3.2(2) charges only the blue flats of dimension $\le\lceil\log_2\lvert P\rvert\rceil+k$ plus the low flats.
  - The complement of a $p$-flat needs a tile of dimension $\le p$.
  - The $I_q$ scope sentence.
  - The §7.2 quasi-polynomial claim is wrong.
- **New (Proved by the referee):**
  - **Cor 06.1:** if the points of multiplicity $\ge3$, together with the low supports, are covered by $M'$ flats of dimension $\le C_k\log n$, then $\mathrm{cap}\le30\max(M,M')D_{k+1}(T)/N$.
  - Remark 06.2: bounded $K$ gives polynomial kernel-web support off $U$.
  - Remark 06.3: unit systems with $\le3$ entries per row can force 2-adic depth $2L$. Open question: can bounded-multiplicity flat arrangements realise this?
- **No transfer:** padding forces multiplicity $\ge3$, so the hypothesis cannot be lifted (43 Cor 3.3).
- **What breaks for $K\ge3$:**
  - (A) non-additive (Haar-doubling) propagation;
  - (B) 2-adic depth;
  - (C) unbounded $K$.

## Route 04 (global slack), hand-back: 2-adic closure for exact decompositions; loss-$M$ mechanisms capped
- **Plausible (needs a referee), Thm 4.2 + Lemma 4.1:**
  - Statement: take an exact decomposition $\mathbf 1_{\Lambda_k}=\sum b_l\tau_l\mathbf 1_{A_l}$ with $b\in\mathbb Q(i)$, where the pieces above $T$ have $\varpi$-adic valuation $\ge-e$ and $T\ge\log_2N+(k/2)(e+3)$. Then $\Lambda\setminus U\subseteq\mathrm{cl}_k(U)$, so $M\ge N/D_k(T)$.
  - Lemma 4.1 (a twisted Gauss sum over a $d'$-flat has $\varpi$-valuation $\ge2d'/k$) is Ax–Katz-flavoured and believable.
  - **Coordinator correction:** 04 says this "counts toward $\chi(T^{\otimes m})$". That holds only if the decompositions transferred from $T$ are 2-adically shallow, which is not known. Read it as an exact-rank class theorem.
  - Gap (Q 4.4): a factor $k/2$ in the valuation.
- **Proved (unrefereed):**
  - Leakage split (Thm 7.1).
  - Squaring/positivity reduce to the phase-blind $\kappa$ problem, so a phase-free $L^1$ route would need $\chi(D^n_5)\ge n^{4+}$ (Props 2.1–2.2).
  - Per-piece loss-$M$ statements are refuted (Prop 3.1, chain tiling). Equal-dimension families lose at least $M^{1.137}$ ($E(6)$ gadget), which is within the $k=5$ budget.
  - Dual certificates and Fourier arguments are capped at the extent, $\Theta(N)$ (Prop 5.1).
  - Random restriction cannot gain (Prop 6.1).
- **Conditional, Thm 7.4 (under GPC($\sigma$), the multi-flat form of $\sigma<\infty$):** a cheap approximant must contain a crowded dimension ladder spanning $[C\log n,n^{3/5-2\epsilon}]$ with gaps $\le(1+\sigma)\log_2M$. Every non-ladder configuration is closed.
- **Residual:** crowded ladders, the common residual of the exact result and the GPC reduction.

## Route 05 (straightening), hand-back: retire $\Lambda^+$; one weighted conjecture WHC
- **Verified:**
  - **Prop 1.2.** Even target-relative $\Lambda^+$ is BG-hard. Take $\phi_\epsilon=(D^n_5+\epsilon\ket{1^6}\ket T^{\otimes m})/\mathrm{norm}$; the off-layer block keeps extent $\ge\epsilon^22^{0.2285m}/2$ via the witness $\ket{1^6}\otimes y_0$.
  - Prop 1.3: with a dimension cap the statement is goal-equivalent.
  - So the $\Lambda^+$ route is **retired**. Only layer-weighted quantities escape; off-layer blocks drop out.
- **Verified, Lemma 2.1:** two non-orthogonal stabilizer states span a third stabilizer ray iff the overlap is $2^{-1/2}$ or $1/2$.
  - Cor 2.2 (Plausible): rigid spans have all nonzero overlaps $\le2^{-3/2}$.
  - No obstruction $\ge3/2$ is known. Best: $\Lambda^+$ 1.0458, $\mu$ 0.5365, and none of them is relevant to $k=5$ approximant spans.
- **Plausible (unrefereed):**
  - **Thm 3.1, weighted restricted spectral frame:** $\mathrm{cap}\le\lvert\Lambda\cap U\rvert/N+\lvert H\rvert/(N\tau)+\mathrm{cap}(R^\nu_{<\tau})$. It is phase-blind, has no angle term, and gives $\kappa_U\le\lvert H\rvert/\kappa_{\min}(K)$.
  - **Cor 3.3:** polynomial ill-conditioning of the restricted high part, of any exponent, gives $n^5/\mathrm{polylog}$. So $\beta$ is the wrong parameter at $k=5$; only $2^{-T}$-deep ill-conditioning matters.
- **Conj 3.7 (WHC):** for every family of $\le n^{2+\epsilon}$ states, some basis and some $T\le n^{3/5-2\epsilon}$ make the weighted restricted matrix $K$ have no eigenvalue in $(0,n^{-3+2\epsilon})$.
  - WHC implies the goal.
  - Coordinator's caution: like round 23's Conj 2.3, this is close to a restatement of the goal (the residual (R\*\*) in spectral form). The concrete open parts are (E1), band near-cancellation, and (E2), $2^{-T}$-deep dependence among uncarved high pieces.

## Route 02 (Schur/tiling), hand-back: the closure lemma bypasses Target 4.2
- **Verified, Lemma 2.2 (closure lemma).** Hypotheses: $\mathbf 1_O\perp\mathrm{RM}(D,n)$, $P=O\setminus U$, and $D\ge k+\lceil\log_2\lvert P\rvert\rceil$. Conclusion: $P\subseteq\mathrm{cl}_k(U)$, hence $\lvert(P\cup U)\cap\Lambda_k\rvert\le h_U(k)\le\sum_{\text{flats covering }U}D_k(\dim)$.
  - Proof: multiply a separating degree-$k$ polynomial by $\lceil\log_2\lvert P\rvert\rceil$ affine forms that isolate the point.
  - The layer points are independent, because the monomials $x^S$ with $\lvert S\rvert=k$ separate them.
- **Verified, Thm 3.1: 43 Conj 6.5 is TRUE at every $k$,** in both the disjoint and the overlapping (parity) form.
  - Proof: $\mathbf 1_O=1+\sum_{\rm big}\mathbf 1_{B_i}$ lies in $\mathrm{RM}(n-L,n)$.
  - Cor 3.3: $\F_2^n$ minus a pocket holding most of $\Lambda_5$ needs $M=\Omega((n/\log n)^5)$ flats. This settles audit 01's top target, with $\alpha=1$.
  - The whole 49 → 55 → 57 chain (Conj 5.5, Target 4.2) becomes a side question.
- **Verified in its core; Lemma 4.0 depends on 41's definitions, so it is Plausible pending referee 06. Thm 4.1: 41 Conj 4.7 is true in the strong form $\sum_{\rm Anc}\lvert P_j\cap\Lambda\rvert\le MD_k(T)$.**
  - Proof: $\mathbf 1_{O_J}=\sum_{j\in J}\mathbf 1_{A_j}\perp\mathrm{RM}(T,n)$, and the odd-cover set off $U$ is small.
  - So 41 Cor 4.8 is unconditional: $K=2$ families need $\tilde\Omega(n^{k/2})$, which is $n^{2.5}$ at $k=5$.
- **Plausible (referee 06), Thm 5.3.** Every family with at most 2 high supports through each point off the low supports needs $M\ge c(1-\delta^2)n^k/\log^{k+1}n$. Phases and low pieces are arbitrary.
  - Tools: a mod-$2^r$ closure (Lemma 5.1), and exact $\Z[i]$ kernel webs of bounded 2-adic depth (Lemma 5.2).
  - This is a class theorem; it does not transfer to $T$.
- **Next ($K\ge3$, Sketch §7.2):** silent points of kernels of dimension $>1$, and non-exact near-kernels.

## Route 01 (audit), hand-back
- **Verified (arithmetic):**
  - Every known amplifier is subcritical at $k=5$: Kerdock $a=2$ gives $n^{2.5}$, and the $E(6)$ gadget's $\sigma=2.137$ gives $n^{2.34}$. A counterexample needs an unseen mechanism with exponent $\ge5/2$.
  - Pair cells are free below $n^{5/2}$ ($M^2D(T_2)=o(N)$). So 43's Miquelian refutation is $k=3$-only.
  - Tiling bookkeeping: $\alpha(\gamma)=\min\{5,1+4/(5\gamma)\}$. The layer-sized regime has $\gamma\in[1/5,2/5]$, which gives only $\alpha\ge3$. The need is $h_Q(5)\le c\,2^{(3/5-\eta)L}$, while Delsarte is stuck at $4/5$.
- **Plausible (not re-derived):**
  - Universal $\Lambda^+(r)\ge r^{-\beta}$ for any finite $\beta$ is Bravyi–Gosset-hard (via $\Xi(r)\le r/\Lambda^+(r)$). So the "$k=5$ opening" of straightening is illusory; only $\mu^+$ or class forms remain. Agent 05 is asked to check.
  - Near-full families are $k$-blind under the coset lemma. So a global proof needs 47.1($\epsilon<1/2$) or a new layer-sensitive ingredient.
  - $O(\log n)$ doubled random half-cubes put all of $\Lambda_k$ into dense cells at capture $2^{-\Omega(n)}$ (§3.5(b)). Needs a referee.
- **New classes:**
  - Trivial class: some stabilizer basis with $\lambda_{\min}\ge M^{-\beta}$, $\beta<3/2$.
  - Conditional: $n^{2+}$ for $K=2$ under the weak, globally charged Conj 4.7$_5$.
- **Ranked targets:**
  1. The exact tiling case $P=\Lambda_5$: if $\F_2^n\setminus\Lambda_5$ is partitioned into $M$ flats, is $M\ge n^{2+\epsilon}$?
  2. Weak Conj 4.7$_5$.
  3. $\mu^+\ge r^{-\beta}$ with $\beta<3/2$.
  4. PCC at $T=n^{3/5-\epsilon}$.
  5. 47.1($\epsilon<1/2$).
