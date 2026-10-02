# Round 23 coordinator report

Labels: **Verified** (coordinator re-derived), **Plausible**, **Doubtful**, **Refuted**.

## Status
**2026-09-28, route 53 hand-back ($E(h)$ numerics; box `e-sa` deleted, `brev ls` empty).** All claims checked exactly over $\mathbb Q(i)$ by `ptcap_verify.py`. Coordinator: Plausible pending a referee.
- **$E(6)\le7<8$** (Thm 53.1). Seven real Clifford phases on $\mathbb F_2^6$ span $\delta_0$ with coefficients $1/8$ (six phases) and $1/4$ (one phase). Equivalently, there is a quadratic $F:\mathbb F_2^6\to\mathbb F_2^6$ with $F(0)=0$ and $\lvert F(x)\rvert=4$ for all $x\ne0$.
- **Sharp predictions fail.**
  - 04 Conj 3.2 (the sharp $p^2$ prediction) is **Refuted**.
  - Route 48's "$\sigma=2$" equivalences are **Refuted**: $\Gamma_{7^t}(6t)=1$ gives $\sigma\ge6/\log_27\approx2.137$. Further violations: $p=7$ gives $A=64>49$; $p=8$ gives $65.5$; $p=16$ gives $262$.
  - 39 Conj 6.5 is **Refuted** ($m(6)\le6$).
  - Route 27's claim that $c_N$ does not depend on $h$ is false.
  - 39 Conj 2.5 and 47.1($\epsilon$) are **not affected**: $\log A(p)$ stays $O(\log p)$.
- **Lemma 53.2.3:** a constant-weight family with independent pm vectors needs $h$ even, $v_2(2k)=h/2$, and $m\ge\frac23(1-2^{-h})2^{h/2}$. S6 is tight for this bound.
- **Values:**
  - $E(1..4)=2,2,4,4$;
  - $4\le E(5)\le7$;
  - $E(6)\le7$;
  - $E(7),E(8)\le14$;
  - $E(6t)\le7^t$.
  
  Superlinearity of $E$ (what the programme needs) is untouched. The minimal $h=6$ families have $\rho=3$, so $f\le2$ in 52 Conj 6.3 is ruled out, but $f=o(p)$ is not refuted.
- **Consequence:** the single-flat core survives, but with exponent $\sigma>2$ rather than $2$, which worsens every threshold derived from it. This is one more reason to prefer $k=5$.

2026-09-27 (evening): the user said "continue this line of attack". Agents 27–31 were launched on (C1), (C2), (W), the (C1) numerics and a referee of 25.

Earlier the same day: ROUND PAUSED after 26 agents, all done. Brev box deleted. Papers: W paper updated (user-approved); Dicke paper edits pending (`19-paper-edits.md` Part II).

**Final residual (after routes 21, 24, 25):** one-shot capture bounds with $a=1+o(1)$ now cover every structured family tried, including explicit crowded, drifting, covering families at $M=n^{2+\epsilon}$ (route 25 Thm 5.2). What remains is:
- (C1) creeping drift: relative Gauss rank $\le2$ at short range;
- (C2) distinct-phase hubs;
- (W) the radical window.

The experiment finds $a=1.00$ at $k=3$ up to $n=28$, and its power test shows the search would detect amplification. Next steps, in order of cheapness:
1. The (C1) Gram computation (tiny).
2. A $\lambda_{\min}$ bound for creeping chains using the Gauss phases (transfer matrix / Toeplitz).
3. The hub case (C2) with Prop 2.1 at $s>1$.
4. A radical-shell argument for (W).
5. Referees for routes 18, 23, 25, 26.

**Round-23 net result (for the user):**
- **Proved and refereed:**
  - Robust linear bounds $\chi_\delta(W_n)\ge\tfrac{3(1-\delta^2)}8\,n/(\log_2n+3)$ and $\chi_\delta(D^n_k)\ge(1-\delta^2)n/(32k^2)$ at every $\delta<1$. The W paper has been updated.
  - $\rho_3=225/8$.
  - $\chi(D^n_3)\le\binom n3/14$.
  - A large family of one-shot class theorems with capture exponent $a=1+o(1)$ (routes 03, 04, 10, 20, 21 and their referees), including superquadratic bounds on the class "all terms of dimension $\le n^{1-2/k-\epsilon}$".
- **Not achieved:** a superquadratic bound for all approximants, so nothing transfers to $T$. The residual is the CCP for high-dimensional pieces (crowded wild clusters (K) plus the radical window (W)), the same core as round 21.

**Round synthesis so far:**
- **No bound for all approximants yet**, so nothing transfers to $T$.
- **Every structured adversary has amplification exponent $a=1$ on the layer.** This covers single-flat clusters (polylog, refereed), Kerdock duals, chains, webs with Kraft slack, and bounded pairwise intersections.
- **The only open configuration** is high-dimensional pieces ($\ge n^{1-2/k}$) Kraft-covered by phase-agreeing near-duplicates or triply covered regions. The phase-free half of it is the flat-arrangement problem (route 10).
- **Byproduct (Verified):** $\chi(D^n_3)\le\tfrac1{14}\binom n3(1+o(1))$.

## Route 04 (Fourier / global), hand-back
- **Verified, Lemma 2.1 (polynomial rigidity):** $\lvert A\cap\Lambda_k\rvert\le\binom{d}{\le k}$ for every $d$-flat. Proof: pivot coordinates give an injective projection, and layer points go to the radius-$k$ ball.
- **Verified, Cor 2.2 (coverage):** $\mathrm{cap}_S\le\binom nk^{-1}\sum_l\min(\binom{d_l}{\le k},\sqrt{\rho_k}2^{d_l/2})$. The reason is that $P_S\psi$ is supported on $\bigcup A_l$, so no conditioning enters.
  - Consequence: every approximant whose terms all have dimension $\le n^{1-2/k-\epsilon}$ needs $n^{2+\epsilon'}$ terms.
  - That is $n^{1/3}$ at $k=3$ and $n^{3/5}$ at $k=5$, extending the paper's $O(\log n)$ class.
  - **Caveat:** a restricted-class theorem does not transfer to $T$. The approximant coming out of a $T$ decomposition by teleportation can have terms of any dimension.
- **Plausible (rests on round 21 route 42 Thm 18.2, refereed): Thm 4.2/4.3.** A cluster on one flat amplifies only by polylog ($O(\log^kN)F$), because $2^d\lesssim N^2$ flats hold only polylog many layer points. The resulting overlap-component class reaches $\tilde\Omega(n^k)$, including arbitrarily ill-conditioned Kerdock/DG clusters.
- **Plausible (§5):** nested chains, few-generator families, far-apart pairs and bounded near-equal clusters all have polylog amplification.
- **Residual:** coherent cancellation among high-dimensional terms on different flats meeting in intermediate codimension (drifting chains). Conj 7.3: $\mathrm{cap}_M\le C_kM\log^k(M+1)F$, which would give $\chi(T^m)=\tilde\Omega(m^3)$.
- To referee: Lemma 3.1 (Warning fibres), Thm 4.2 and §5. Referee 06 launched.

## Route 01 (experiment), interim (from `01-experiment.md`)
- **Validation passes:**
  - $\chi(D^6_3)=2$ and $\chi(D^7_3)=3$ are reproduced.
  - At $n=10$ the search finds $\rho=28.125$ and $\mathrm{cap}_2/F=32/15$, matching routes 02 and 14.
  - $R_M=\mathrm{cap}/(MF)\le32/30$ everywhere so far, i.e. no amplification observed.
- **Rigid 3-dimensional subspace, answering 05 (exhaustive over 3-qubit states):**
  - 5,160,960 triples with $\lambda_{\min}(G)=(3-\sqrt3)/4$, all rigid.
  - $\lambda_{\min}(M_V)$ depends only on the dimension pattern. The worst is $(0,3,3)$, with $0.598107$.
  - **So the $\mu$ tower exponent is $\beta_\mu=\log_3(1/0.598)=0.468<1/2$.** The known obstructions do NOT exclude the layer-weighted straightening route at $k=3$ (needs $\beta<1/2$) or at $k=4$. Contrast the paper's $\Lambda^+$ route, excluded for $k\le4$.
- Running: dense $n=11..14$ and a sparse large-$n$ search.

## REFEREED (route 13 on 11): no Wrong verdicts
- **Lemma 1.4, bounded-size SCNC without pure-Z: CORRECT, fully re-derived.**
  - Windows go on the pairwise $k_{jl}$. A Clifford reduction brings each strong component to $\le D$ qubits, then the Gaussian-integer determinant applies.
  - It is independent of $n$ and of the dimensions, because support dimension is not Clifford-invariant.
  - It generalises round 21 route 42 Lemma 25.1 (quantitatively weaker). Referee improvement (Proved): $s$ windows suffice, giving $f'(s)=2^{-s^{O(s)}}$.
- **Correct:**
  - Cor 1.5.
  - Thm 3.2: rows 1, 3, 4 are exactly 03 Thm 2.2 and Cor 6.2. **Row 2 is a Gap:** only a weaker variant of 03 Thm 6.4. Nothing downstream uses it.
  - Thms 3.1, 3.3.
  - Lemma 2.1, Thm 2.2 (wording: "agreement-class").
  - Lemma 4.0, Cors 4.1–4.2.
  - Examples 1.1, 1.2, Prop 1.3.
- **Correct after wording fixes:**
  - Thm 4.3: triple cover survives as propagation, so Q 7.3 carries the content. Route 10 Prop 6.3 answers Q 7.3 negatively, pending referee 15.
  - Prop 5.1: $1-ks/(n-k+1)$.
  - Prop 5.2: beyond its first bullet, it is Remark/Sketch.
- **New observation:** if the route-40 plane chain carries $(1,1,i,-i)$, a nondegenerate phase, then $H^{\otimes d}$ gives $\mu$ full-support phases on one flat with exponentially small $\lambda_{\min}$, confirming 11's Conj. The sign used in routes 40/47 needs checking.

## Route 14 ($\rho_3$), done: $\rho_3=225/8$ exactly
- **Verified, except the deletion lemma, which is not re-derived:** $\rho(\Lambda_3)=225/8$ for every $n$. The unique maximisers are odd-weight subcubes of 10-sets with constant phase.
  - The proof reduces to $f(r)$ = the maximum number of weight-3 words in a binary code of dimension $\le r$.
  - It uses a deletion lemma, $N\le f(r-1)\,r/(r-3)$, the induction $f(r)=\binom r3$ for $r\ge6$, and a small-rank case check ($f(3..6)=4,8,12,20$).
- **So $F(D^n_3)=\tfrac{225}8\binom n3^{-1}$ for $n\ge10$.** This replaces the $n\le8$ computer claim in `thm:fidelity`, and is a candidate `prop:rho3` for the Dicke paper.
- **Route 02's 16/15 example therefore refutes $\mathrm{cap}_M\le MF$ at $k=3$** (confirmed).
- **Also:**
  - The pivot bound alone peaks at $33.79>30$, so this argument was needed.
  - For odd $k$ the same lemmas reduce $\rho_k$ to one base case.
  - Conj: $\rho_5=\binom{17}5^22^{-16}\approx584.3$.

## Route 57 (Target 4.2, Schur-cube exponent), hand-back: open; proved barriers
- **Best exponent unchanged:** $\alpha(\gamma)=\min\{3,1+2/(3\gamma)\}$ (Prop 5.1). This gives $\alpha\ge2$ in the tiling regime, i.e. only linear $M$.
- **Proved, unrefereed:**
  - Prop 2.1: the rational-normal-curve cone is $2^s$-divisible, has every proper hyperplane section heavy, yet $h_Q(k)\le(c+1)D_k(L)$.
  - **Cor 2.2:** flag recursion with ANY mass-based section bound is capped at $\alpha\ge2$. The cone refutes the "light section" and "low-weight basis" lemmas.
  - **Prop 3.1:** local richness is insufficient (random sets reach $\alpha=3$); a proof must use the exact global congruences.
  - **Prop 3.2:** Delsarte / weight counting is capped (concatenated GV+RM codes).
  - Lemma 1.1: dual form $h_Q(k)\le\sigma_{L-1-k}(Q)$.
  - **Lemma 1.2 (shape of a counterexample):** $\gamma\le4/3$, $\delta\ge c^{1/2}$, $\lvert Q\rvert$ polynomial in $\delta$. So every algebraic set is useless.
  - Prop 4.1: the $q$-ary cone divisibility criterion, and a mod-2 obstruction.
  - Prop 5.2: a sufficient condition (light sections of some basis).
- **Remaining template, Question 4.2:** is there a projective $q$-ary code with weights divisible by $2^j$, $s\ge j/2$, length $\le2^{3j}$, dimension $\ge N^{1/3}$, that is "cubically generic"? A yes refutes Target 4.2 at $k=3$. It may be in the Honold–Kiermaier–Kurz literature.
- **Suggested:** bound $\lvert P\cap\Lambda_3\rvert$ directly using the TILING structure (a narrower class than all divisible sets).

## REFEREED (route 58 on 52): all Correct (two text fixes)
- **Correct:**
  - Lemma 4.1 ($\Z_4$ linear parts handled; $c_j^2=1$).
  - Thm 4.2, extended: $E(11..14)\ge8$, $E(15)\ge9$.
  - Cor 4.3 (simpler via a character of $R$).
  - Thm 2.2.
  - Lemma 3.1 / Thm 3.2 (sharp for odd $h$ too).
  - Prop 5.3, §6.1.
- **Fixes:**
  - The gadget identity sign.
  - §5.4 "$C\supseteq\mathrm{RM}(1,n)$" is false, but $m\ge4$ still holds.
- **New (Proved by the referee):** $r(e)\le h-1$ always, so Conj 6.3 has content only in the window $h/2<p<h^{1/(1-\epsilon)}$. **Conj 6.3 is essentially a restatement of superlinearity** (a structural witness), not a weaker target. For $h\le7$, $\rho\le2$ is weak evidence; a minimal family with $\rho\ge3$ would be informative.

## Route 52 ($E(h)$, exact spanning of $\delta_0$), hand-back: $E(h)\ge h/2+1$; still linear
- **Proved, unrefereed (referee 58 launched):**
  - **Lemma 4.1 (radical splitting):** $p\ge2E(h-1-r(e))$ for admissible $e$ (with $B_j(e,e)=0$ for all $j$). Sharp on the gadget.
  - **Thm 4.2:** $E(h)\ge h/2+1$ (was $h/3+1$); $E(7..10)\ge5,6,7,8$.
  - **Thm 2.2:** $E(h)\ge4$ for $h\ge3$, so $E(3)=E(4)=4$ for all families.
  - **Thm 3.2 (image size):** the phase-value vector takes $\ge2^{\lceil h/2\rceil}-1$ distinct values off $0$; sharp for the gadget.
  - Dual formulation: $X$-free stabilizer states spanning $\lvert+\rangle^{\otimes h}$.
  - $\F_2$ shadow: exterior-algebra reformulation of 39 Problem 6.4. RM duality gives only $m\ge4$.
  - Real phases: $s_2(\mathrm{OR}_h)$.
  - Closure frameworks are capped at linear (Sketch, via Hegedűs).
- **Single next statement, Conj 6.3 (cheap radical):** every minimal family spanning $\delta_0$ has an admissible $e$ with $r(e)\le f(p)$.
  - $f=p^{1-\epsilon}$ gives superlinear $E(h)$ (enough for 47.1 with some $\epsilon<1$).
  - $f=O(\log p)$ gives $2^{\Omega(\sqrt h)}$.
  - Obstacle: Warning gives value coincidences, while $r(e)$ needs coincidences of the linear maps.
- **Numerics wanted (route 53):** minimal spanning families at $h\le7$, their $\rho=\min_er(e)$, and whether any has fewer than $2^{\lceil h/2\rceil}$ phases.

## REFEREED (route 56 on 55): no theorem Wrong
- **Correct:**
  - **Thm 1.2** (constant $\log_2e$; projectivity and $\mathbf 1\in C$ unnecessary; beats trivial only for $e\ge4$).
  - Cor 1.3.
  - The $R_d$ family (exactly the even-weight code).
  - Lemma 2.1, Cor 2.2.
  - Lemma 4.3, Prop 4.4, Cor 4.5.
  - Prop 3.1 (add $\lVert g\rVert_1\lesssim M2^L$).
  - The signed-case reduction.
  - Graphs of quadratic maps upgraded to Proved ($h\le D_{2k}(\log_2\ell)$).
  - Down-closed sets satisfy Conj 5.5 outright.
- **Wrong (harmless side remarks):**
  - "$\mathrm{RM}(k,L)$ has $\approx2^{L-L/k}$ weights" (false at $k=2$).
  - "average weight $\gtrsim c^{1/2}/L$"; the correct condition is $\mathbb E\binom{\lvert q\rvert}3\gtrsim c^{1/2}$.
- **Gap:** "$c=2^{o(L)}$" in the necessary shape; only $c\le2^{(2+o(1))L}$ follows.
- **Wording:** $M$ is a tile count; the $\chi_\delta$ consequence goes through the 43/41/37 chain.
- Parity version at $k=1$: tight at $L=3$ ($4c$), $\lesssim5.33c$ at $L=4$ (Sketch), open in general.

## Route 55 (Schur powers of divisible codes), hand-back: $k=1$ proved; the needed exponent is $\alpha<k/2$
- **Proved, unrefereed (referee 56 launched):**
  - **Thm 1.2 ($k=1$ of Conj 5.5, constant 2):** a $2^e$-divisible binary code of length $\ell$ has $\dim C\le(\ell/2^e)(e+1.443)$. Proof: at most $\ell/2^e$ distinct nonzero weights, then Delsarte's $s$-distance bound. Coordinator sanity check: consistent with $2^{\ell H(2^{-e})}$.
  - Question 4.3 as literally stated is refuted for $L\gg\mathrm{polylog}$.
  - The $R_d$ family beats the $\mathrm{RM}(1)$-sums at $L=2$, within factor 2.
  - Lemma 2.1: Schur powers inherit divisibility $2^{\lceil L/k\rceil-1}$. Too weak by itself.
  - **§3 exponent bookkeeping:** $h_Q(k)\le c^\alpha\,\mathrm{polylog}$ gives $M\ge n^{k/\alpha}$. Superquadratic needs only **$\alpha<k/2$** (Target 4.2: $<3/2$ at $k=3$, $<5/2$ at $k=5$). Only $\alpha=k$ is proved (Prop 4.1). $k=2$ can never give superquadratic this way.
  - Tools: flag recursion (Lemma 4.3), **shadow bound** (Prop 4.4) $h_Q(k)\le\sum_{j\le k}2^{j-L}\sum_q\binom{\lvert q\rvert}j$, cover plus shadow (Cor 4.5).
  - Refuted (counting sketch): "every divisible set has low-weight coordinates", so a proof must combine covering and divisibility.
  - **Integer case:** $g\ge0$ carries over with $c=\lVert g\rVert_1/2^L$. The signed case reduces to a parity version, open even at $k=1$.
- **No counterexample:** RM/Veronese, Gold maps, quadratic graphs, products, the 8-point set, Golay/QR/triply even, unions of flats, twisted fibrations, Hamming balls.
- Literature (Ward, Liu, Betsumiya–Munemasa, Honold–Kiermaier–Kurz) was recalled by the agent. **Coordinator web check (2026-09-28):**
  - X. Liu, *Binary divisible codes of maximum dimension*, IJICOT 1(4) (2010) 355–370: an exact dimension bound for level $e\ge3$ plus uniqueness under a weight hypothesis. It exists, and is consistent with Thm 1.2 being off by at most a constant.
  - The survey S. Kurz, *Divisible Codes*, arXiv:2112.11763, is the place to check for Schur-power results.
  - The exact form of Liu's bound was not verified from the text.

## REFEREED (route 54 on 49b): theorems Correct; one overclaim Wrong; scope gap
- **Correct:**
  - **Thm 5.4, Lemmas 5.1–5.3** (the length can be halved to $(1+s)2^{L-1}$).
  - Lemma 1.1, Cor 1.2 (threshold $\lceil\log_2\lvert P\rvert\rceil$).
  - Props 2.1, 3.1, 3.2, 3.3 (3.3 needs the splits to be unions of whole blocks).
  - Lemma 4.1, Cor 4.2.1–4.2.4.
  - The 8-point set.
- **Scope gap:** 49 treats honest partitions only. 43's Conj 6.5 allows overlapping low flats, so read "the disjoint-tiling case of Conj 6.5 is implied by Conj 5.5". Conj 5.5 is strictly stronger and unrefuted (it survived $\mathrm{RM}(\rho,m)$, Kasami–Tokura, unions of flats).
- **Wrong:** "the whole divisible-set question lives at $k=1$". The product reduction is one-way.
- **Fixes:**
  - The PDT exclusion only excludes $o(N/\log^2n)$ tile-leaves.
  - §6(b) "typical weight" does not follow.
  - §6 items 3–5.
- **Next:** extend Thm 5.4 to integer $g$ with $\hat g\in2^L\Z$ (the overlapping case); Liu literature; Schur numerics.

## Route 49b (tiling Conj 6.5), hand-back: no efficient tiling; reduces to a Schur-power bound for divisible codes
- **Verified, Lemma 1.1 (big tiles are invisible):** $Q=P\cup(\text{tiles of dim}<L)$ has $\mathbf 1_Q=1-\sum(\text{big tiles})$, so all Fourier coefficients lie in $2^L\Z$ ($2^L$-divisible). Route 43's escapes (even coset, block parity) are big tiles and never help.
- **Proved, unrefereed (referee 54 launched):**
  - $k=1$ settled: Prop 2.1 gives $\lvert P\cap\Lambda_1\rvert\le M+\log_2\lvert P\rvert+1$, tight up to a log (Prop 3.3, about $n\log n$ flats).
  - Props 3.1–3.2: tilings refined by a parity decision tree satisfy Conj 6.5 ($M\gtrsim N/\log^2n$ at $k=3$), so a counterexample must be non-hierarchical.
  - Lemma 4.1 (divisibility criterion) and the weight bound. Refuted: "divisible implies a union of $L$-flats".
  - **Thm 5.4:** $\lvert P\cap\Lambda_k\rvert\le\dim C_Q^{*k}$, the Schur $k$-th power of a projective binary code of length $\le(1+s)2^L$ with all weights divisible by $2^{L-1}$. It uses Lemma 5.1 ($\lvert Q\cap\Lambda_k\rvert\le\dim E_k(Q)$, generalising 04 Lemma 2.1).
- **Conj 5.5 (coordinate-free, layer-free):** $\dim C^{*k}\le(\ell/2^L)\,D_k(\log\ell)\,\mathrm{polylog}$ for such codes; sums of $\mathrm{RM}(1,L)$ meet it. The $k=1$ case is the divisible-code maximum-dimension problem (Liu, unverified). Route 55 is on it.
- **A counterexample would need** a non-hierarchical partition, high-weight junk, and a divisible code with an abnormally large Schur cube.

## REFEREED (route 51 on 48b): no Gaps, no Wrong mathematics
- **Correct:**
  - **Thm 1.3** (the proof actually gives $2^{-0.27}2^{h_0-d}$).
  - **Cor 1.2** (no side condition needed).
  - Prop 1.5 and all the equivalences ($\sigma=2$ has constant 1 at powers of 2 and 4 in general). Any $p$ works for $\sigma\ge2+\eta$.
  - Cor 3.2 (a real gain).
  - §4.2: $E(h)\ge(h/2)^{1/\epsilon}$; Chevalley–Warning actually gives $E(h)\ge h/3+1$.
  - Prop 4.3.
- **Fixes:**
  - Cor 1.4 rounding.
  - Cor 2.2 / 4.1 integrality (constant $(16p)^{t+1}$) and an arbitrary reference form.
  - §2.3 needs Cor 1.2 inside the restriction-closed class of the counterexample.
- **Novelty claim Wrong:** Cor 3.1's superpolynomial cost for near-full families already follows from the definition of $h_0$ plus 47 Cor 4.3. Bootstrapping adds nothing there; it matters only where decay rates matter (clusters, Cor 3.2).

## Route 48b (single-flat point capture), hand-back: everything rests on one base number
- **Proved, unrefereed (referee 51 launched):**
  - **Thm 1.3 (sharp bootstrapping):** $\Gamma_p(h_0)\le\tfrac18$ implies $\Gamma_p(d)\le2^{h_0-d}$ for $d\ge h_0$.
  - Cor 1.2: base $1-\eta$ at $h_0$ implies base $\tfrac18$ at $h_0+4\log_2^2(8/\eta)$. So 47.1($\epsilon$) follows from ruling out near-exact spikes at $h=p^\epsilon$.
  - **Cor 1.4 / Prop 1.5:** $h_0(p)=\log_2A(p)+O(1)$ with $A(p)=\sup_d2^d\Gamma_p(d)$ supermultiplicative, and the exponent $\sigma=\lim\log_2A(2^t)/t\in[2,\infty]$ exists.
    - 04 Conj 3.2 is equivalent to $\sigma=2$ (then with constant 1).
    - 39's weak form is equivalent to $\sigma<\infty$.
    - 39 Conj 2.5 is equivalent to $\log_2A(2^t)$ growing polynomially in $t$.
  - Class bound: form span $t$ mod rank $\rho$ gives $c\le(8p)^{t+1}2^{(t+1)\rho}2^{-d}$.
  - Cor 3.1/3.2: near-full families need $2^{n^{1/C}}$ terms under Conj 2.5 (was $n^{1/\epsilon}$).
  - §2.3: counterexamples concentrate.
  - §4.4: failed routes, with reasons.
- **Necessary exact sub-problem (§4.2):** 47.1($\epsilon$) implies $E(h)\ge(h/2)^{1/\epsilon}$, where $E(h)$ is the number of Clifford phases needed to span $\delta_0$ exactly. **Only $E(h)>(h-1)/3+1$ is known** (Chevalley–Warning). Even the exact form is open beyond linear.
- **Next:**
  - Prove $E(h)\ge h^{1+c}$ (route 52, theory).
  - Compute $E(h)$ for $h\le8$ and test the sharp prediction $2^hc\le p^2$ (route 53, numerics, one brev box).

## REFEREED (route 50 on 47): no Wrong verdicts, no Gaps
- **Correct (all recomputed):**
  - Prop 2.1 / Cor 2.2 (refutes 43's $\lambda_{\min}$ conjecture only; the $\kappa$ half is untouched).
  - Prop 2.3 (KMS($2^{-1/2}$), $\kappa\le11.66(2m+1)N^22^{-(n-1)}$).
  - Lemma 3.0, Props 3.1–3.2.
  - Lemma 4.1, Thm 4.2, Cor 4.3, Thm 4.4.
  - Cor 5.1 (as inequalities), Thm 5.2 (conditional), Prop 5.3, Prop 5.4.
  - It also bounds route 11's $f(s)\le2^{-\lfloor s/2\rfloor}$.
- **Fixes:**
  - The coset lemma TRADES $N$ for $\lceil2\log_2N\rceil+1$ dimensions; this is decisive when only a constant $\Gamma$ is known. Use the BCH subspace in Thm 4.2.
  - Cor 5.1 gives capture below $1-\delta^2$, not exponentially small.
  - "47.1(1) true" should read "true for $\epsilon>1$" (Warning).
  - 39 Thm 2.3 does apply with growing $h_0$.
- **Open input unchanged:** 47.1($\epsilon<1/2$), which needs certificates beyond single rank balls (Prop 5.3).

## Route 47 (hyperplanes, Q 2.5), hand-back: $\lambda_{\min}$ form FALSE; $\kappa$ form reduces to single-flat point capture
- **Refuted (Proved, unrefereed): the $\lambda_{\min}$ form of Q 2.5.** $2m$ full-support $\Z_4$ phases have $\lambda_{\min}=2^{-m}$ exactly (rank-one cross block, the Clifford image of 37's double Haar chain). Tensored into hyperplanes, $\lambda_{\min}=2^{-(n-1)/2}$. The dimension ladder hides in the $\Z_4$ phases.
  - This also proves route 11's conjecture: $\mu$ phases on one flat can have $\lambda_{\min}=2^{-\mu/2}$.
  - Re-basing closes it (Prop 2.3).
  - **Read "ill-conditioned after every re-basing" as $\kappa$ / $\Gamma$, never as a presented $\lambda_{\min}$.**
- **Proved, unrefereed:**
  - Prop 3.1: hyperplane families are equivalent to full-support families, $K^{\rm full}(\lfloor M/2\rfloor)\le K^{\rm hyp}(M)\le K^{\rm full}(2M)$. Codimension-$c$ pieces cost a factor $2^c$.
  - **Thm 4.2 / 4.4 (coset lemma):** with cosets of a subspace avoiding $\Lambda+\Lambda$, $\max_\sigma\mathrm{cap}\le\Gamma_{M2^c}(n-\lceil2\log_2N\rceil-1)$, with no factor $N$; mixed version with low pieces. Only a constant $\Gamma<1-\delta^2$ is needed.
  - Cor 5.1: unconditional classes (small rank diameter or low form-span).
  - **Thm 5.2 (conditional on Conj 47.1($\epsilon$): $\Gamma_p(\lceil p^\epsilon\rceil)\le1/8$):**
    - hyperplane-only families need $M\ge n^{1/\epsilon-o(1)}$;
    - the class "dimension $\le n^{1-2/k-\eta}$ or codimension $\le C\log n$" is superquadratic once $\epsilon<1/(2+C)$.
  - Prop 5.3: rank-ball certificates cannot prove 47.1 for $\epsilon<1/2$.
  - Prop 5.4: 43 Conj 5.2 as written fails far outside the relevant range (restated as 5.2').
- **What is left of (R\*\*):** multi-hull arrangements and the middle band. Bounded and logarithmic codimension reduce to **single-flat point capture on the whole cube** (the same core as 39's Conj 2.5; $\epsilon<1/2$ suffices).

## Route 27 (numerics), final hand-back — box `c1-sa` deleted
- **(C1) is not real.**
  - Lemma 1.1 (Proved, private corners): sliding-window chains have $\lambda_{\min}\ge1/4$ for any phases (thickened $\ge1/8$). Sharp numerically ($0.25026$).
  - Route 28's four limits match to 4 digits.
  - Capture ratio $\le1.1$.
- **Product lattices:** $\lambda_{\min}\ge4^{-D}$ for any phases (Proved, sharp). Glued lattices decay like $3^{-D}$, but their capture falls.
- **Nested ladders (PCC test, $m\le18$):** no violation candidate; peeled $\lambda_{\min}\ge0.095$.
- **(C2) hubs:** Lemma 4.1 (Proved) gives $\lambda_{\min}\ge1-2^{-c}$ for disjoint extensions. The dependent-triple star is $\Theta(1/p)$, not exponential.
- **Q 6.2 (phased layers, $k=3$, $n\le20$):** for every $\sigma$ tried (random, sign, $T$-type, controlled-$T$, adversarial), $\mathrm{cap}_M(\psi_\sigma)\le\mathrm{cap}_M(D^n_3)$ with $a\approx1$. $\sigma=1$ is a fixed point of the phase-blind adversary, and no phased layer is cheaper at $n=7,8,9$. **No barrier found (search evidence).**
- **$\Gamma_N(h)$ ($h\le12$):** point capture never exceeds $N^22^{-h}$; $h_0\approx2\log_2N+3$. $m(5)=8$.
- **Hyperplanes (Q 2.5, $n\le12$):** no exponential ill-conditioning modulo exact dependences. Known exponential families all use a dimension ladder.

## Route 43 addendum: Conj 4.7 is forced by the programme; its core is a flat-TILING question
- 41 Prop 2.1 is re-derived independently: Correct.
- **Prop 6.1 (Proved):** layer-dense pockets violating 41 Conj 4.7 would also refute 37 Conj 6.1, so Conj 4.7 is a necessary condition of the programme.
- **Prop 6.2 (Proved):** the simplest case is **cube carving**. Take the uniform state on $\F_2^n$ plus disjoint high and low flats tiling $\F_2^n$ minus a pocket $P$. Then Conj 4.7 says $\lvert P\cap\Lambda\rvert\le C(1+\#\text{flats})\,\mathrm{polylog}$.
- **Partial results (Proved):**
  - Lemma 6.3: RM parity.
  - Prop 6.4: coordinate-subcube tilings satisfy it with a factor $n$ to spare.
  - General flats escape, but every tiling built so far uses $\ge N$ flats.
- **Conj 6.5 (open core):** $\lvert P\cap\Lambda_k\rvert\le M\cdot D(\log_2\lvert P\rvert+C)\cdot\mathrm{polylog}$ for any tiling by $M$ flats. A tiling of $\F_2^n$ minus most of $\Lambda_3$ by $n^{2+\epsilon}$ flats would refute 41 Conj 4.7 and 37 Conj 6.1 at once. Route 49 is on it.

## REFEREED (route 46 on 41): nothing Wrong; new unconditional multiplicity-two class
- **Correct:**
  - **Prop 2.1** (the dense-cell budget refutation), fully re-derived.
  - Def 3.0, Thm 3.1, all five rooting mechanisms, Thm 3.3, Cor 3.4.
  - Lemmas 4.2–4.4 (divisibility).
  - Cor 4.8 (as a conditional).
- **Fixes:**
  - $\lvert U\rvert\le M2^T$ is used silently.
  - "equivalent" should read "implied by".
  - §0 constants need harmonising.
- **Gap:** the §5 Kerdock row (use the single-flat bound).
- **Conj 4.7:** quantifiers missing. Use the weaker **Conj 4.7'** ($\sum_{\rm Anc}\lvert P_j\cap\Lambda\rvert\le\mathrm{polylog}(M+\sum\deg)$), which still gives Cor 4.8.
- **Padding barrier:**
  - Rooting mechanisms (a)–(d) are cell-based, so padding kills them.
  - Mechanism (e), global conditioning, is the only non-cell slot, and it is exactly 43's Q 2.5 / R\*\*(c).
  - **§4 ($K=2$) is immune to padding.**
- **New (Proved by the referee):**
  - Prop 46.1 (tether): every anchored component contains a piece of dimension $\le2T+O(k\log n)$.
  - **Cor 46.2 (UNCONDITIONAL CLASS):** if every point of $\F_2^n$ lies in $\le2$ supports and all dimensions are $>C_k\log n$, then $M\ge(1-\delta^2)N/(8D(T))=\tilde\Omega(n^k)$. This holds for any overlap graph, any Clifford phases and no conditioning, strictly beyond the paper's known classes. A dimension-gapped variant allows low pieces.

## Route 43 (exclusion counting), hand-back: cell/incidence counting is DEAD; residual is a Gauss-sum question
- **Verified, Prop 2.1:** $n$ hyperplanes with independent normals have an injective cover-set map, so every cell is a single point, for every $U$ and any phases (automatically heavy). Capture stays tiny (constant phases $<2N2^{-(n-1)}$; prefix-ladder $\lambda_{\min}=1-\cos(\pi/(n+1))$).
- **Proved, unrefereed:**
  - **Padding barrier (Lemma 3.1, Prop 3.2, Cor 3.3):** the coarsest cellwise rank-one superspace depends only on the span. Adding $n$ hyperplane pieces makes all cells singletons, and the bound goes vacuous. So on any class closed under adding pieces, the cell goal is equivalent to the lower bound itself.
  - **Thm 4.2 / Lemma 4.1:** refutes 36 Prop 2.4's $K=2$ dense-part budget at $k=3$ (two randomly relabelled Miquelian inversive planes plus shield flats, $M\approx4n^{1.5}$, every point of weight $\ge3$ in $\le2$ heavy flats, every layer point in a dense cell). Capture is $2^{-\Omega(\sqrt n)}$ for all Clifford phases. So 36 Cor 2.3 ($K=1$) is the exact limit of cell arguments.
  - **Prop 5.1 (support Gershgorin, phase-free, cell-free):** $\kappa_U\le\sum_j\lvert A_j\cap\Lambda\setminus U\rvert^2/\lvert A_j\setminus U\rvert/(1-\theta)$.
- **Correction:** "Residual is now PHASE-FREE" (after referee 40) is WRONG. The residual (R\*\*) is support-crowded ($\theta_R\ge1-o(1)$) and ill-conditioned below $2^{-T}/\mathrm{polylog}$ after every re-basing: **a Gauss-sum question.**
- **Open:**
  - Conj 5.2: support-crowded arrangements have $\kappa\le M\,\mathrm{polylog}\cdot\max c^2$ for all phases.
  - **Question 2.5 (first case):** can $\mathrm{poly}(n)$ stabilizer states on hyperplanes with Clifford phases have exponentially small Gram $\lambda_{\min}$? A $2^{-o(n)}$ bound closes all hyperplane arrangements. Numerics requested from 27.

## Route 41 (shattering hybrid), hand-back: dense-cell budget REFUTED; amplitude hybrid; $K=2$ reduced to Conj 4.7
- **Prop 2.1 (Proved, unrefereed; referee 46 launched): the phase-free dense-cell budget is FALSE.**
  - Construction: $\tilde O(n^{3/2+3\epsilon})$ random coordinate $m$-cubes ($m=n^{1/2-\epsilon}$), each doubled by a $\pm1$ twist.
  - A $(1-o(1))$ fraction of $\Lambda_3$ lies in cells of $\le8$ points (dense), yet capture is $2^{-\Omega(n^{1/2-\epsilon})}$.
  - Density is necessary, not sufficient; a density budget gives at most $n^{k/2}$. (Route 43 redirected.)
- **Proved, unrefereed:**
  - Cor 1.1: small cells are deep, near-low, or carved by higher-multiplicity points.
  - **Thms 3.1–3.3, amplitude hybrid:** sparse cells, plus rooted pieces (private cell, rigid trace, propagation, $\mu_4$ holonomy, or conditioning $\ge S2^{-T}$), plus coverage. Frame-free.
  - Cor 3.4: anatomy.
  - $K=2$: Lemmas 4.1–4.4, including the divisibility lemma (stabilizer Fourier sums on $m$-flats lie in $(1+i)^m\Z[i]$). Thm 4.5: the $K=2$ residual is exactly the $U$-anchored unrooted components.
- **Conj 4.7 (anchored carving):** layer-rich private pockets of anchored pieces carry $\le CM\,\mathrm{polylog}$ layer points (an Alon–Füredi-type cube-carving question). Under it, $K=2$ families need $\tilde\Omega(n^{k/2})$, superquadratic at $k=5$. $K\ge3$ is open.
- **Tests:** every known family is absorbed.

## REFEREED (route 45 on 42): all theorems Correct; two interpretive sentences Wrong
- **Correct:**
  - **Thm 2.3 (squaring):** error propagation re-derived. The window $\delta\lesssim N^{-1/4}$ is genuinely needed (spike example). It works at polynomially small error on both sides.
  - Prop 1.1 (a)–(e).
  - Props 3.2, 3.3(a)–(d) (all values recomputed), 4.1–4.3, 5.1, 6.1.
- **Fixes:**
  - Cor 2.4: $\tfrac12\beta_D^{\rm const}\le\beta_{\rm pb}\le\beta_D^{\rm small}$. The $k=5$ claim needs the ROBUST hypothesis $\chi_{\delta_0}(D^n_5)\ge n^{4+\epsilon}$, not exact Conj H.
  - Prop 3.1: allow any representation.
  - "$n^{1/3}$ blocks" should read $n^{1/3-\epsilon}$.
- **Wrong:**
  - Reading 2 after Prop 1.1 ("strictly stronger than Conj H"): Conj H implies it.
  - §6's final $k=5$ sentence: it contradicts only the capture-form conjecture at $a<5/4$.
- **New (Proved by the referee): Lemma R1 (fidelity transfer).** $F(\psi_\sigma)\le F(D)$, and similarly for phased sub-layers. So under Conj H every phased layer is also expensive. The Q 6.2 barrier lives exactly in the gap between "a bound for $D$" and "a bound for all states with fidelity $\le F(D)$".

## Route 42 (phased-layer barrier Q 6.2), hand-back: NO barrier found; move the phase-blind program to $k=5$
- **Verified: squaring lemma core.** $s\bar t=i^{q_1-q_2}\mathbf 1_{A\cap B}$ is a stabilizer state or 0, so $\lvert f\rvert^2$ has rank $\le M^2$.
- **Proved, unrefereed (referee 45 launched):**
  - Prop 1.1: Q 6.2 is equivalent to the growth of $K_n(M)=\sup\kappa$. $K$ is superadditive and survives subcube embedding.
  - **Thm 2.3:** $\chi_{\delta'}(D)\le\chi_\delta(\psi_\sigma)^2$ for $\delta\lesssim N^{-1/4}$, so $\beta_D/2\le\beta_{\rm pb}\le\beta_D$.
    - **At $k=5$:** if $\beta_D(5)>4$ (much weaker than Conj H), every phased layer is superquadratic, so the barrier does not bite.
    - At $k=3$ only $3/2$ follows, so the barrier is open there.
  - Props 3.1–3.3 (diagonal transfer $r_\Lambda(\sigma)$): $T$-type product phases change $\chi(D^n_3)$ by at most a factor 4. A cheap $k=3$ phased layer needs $r_\Lambda\gtrsim n$.
  - Props 4.1–4.3: the Gram matrix is phase-independent; single-flat clusters give $\kappa/M=O_k(1)$ for the worst phase.
  - Prop 5.1: random phases.
  - Prop 6.1: phase-blindness at most doubles the exponent for flat $\kappa$-amplifiers.
- **Recommendation (adopted as a direction):** the phase-blind program is essentially unrestricted at $k=5$. At $k=3$ it needs a phase-sensitive ingredient, e.g. squaring.
- **Numerics requested (27):** $\min_\sigma\chi$ for $k=3$, $d\le9$, over $\pm1$ / $\Z_4$ patterns modulo Clifford patterns.

## REFEREED (route 44 on 39): all proved inequalities Correct
- **Correct:**
  - **Lemma 2.1 (averaging)**, re-derived and tight.
  - The doubling inequality, **Thm 2.3** (bootstrapping; the constant 16 can be 8), Cor 2.4.
  - Lemma 3.1, Cors 3.2–3.4.
  - Thm 4.1, Cor 4.2.
  - Lemmas 6.1–6.2, Cor 6.3.
  - Remark 7.3 (tensor stability).
- **Fixes:**
  - Conj 2.5 needs $d\ge h_0\ge2\log_2N+3$.
  - "(C1\*) closes under Conj 2.5" is overstated: loops are a Sketch and hub-recursion termination is open.
  - "Iterated Warning, no other tool on $Z$" is wrong as stated.
  - Remark 5.3: paths ARE covered by Cor 3.2. "Creeping chains pass weighted Gershgorin" is unproved and becomes a Conjecture.
- **Decisive test family:** non-product "Kerdock growth at every scale" with rank radius $>(1-\epsilon)d$.

## Route 39 (weak Nikolskii on one flat), hand-back: reduced to ONE scale
- **Proved, unrefereed (referee 44 launched):**
  - Lemma 2.1 (averaging): $c_V(x)\le(\mathbb E\gamma_S)^2+p\,\mathbb E\gamma_S$.
  - Doubling: $\Gamma_N(d)\le\Gamma_N(h)^2+2^{h-d}\Gamma_N(h)$.
  - **Thm 2.3 (bootstrapping):** $\Gamma_N(h_0)\le1/8$ implies $\Gamma_N(d)\le\tfrac122^{-d/h_0}$ for all $d\ge h_0$. Cor 2.4: single-flat and single-hull clusters then cost $O_k((h_0\log h_0)^k)$.
  - Class results, all with $a=1$: coset rank-ball lemma; small rank diameter ($N2^{-\epsilon d}$); low form-span ($N2^{-\lfloor d/(t+1)\rfloor}$, linear parts free); subflat supports; cluster Gershgorin Thm 4.1; rank-metric creeping chains.
  - §6: 2-adic principal-minor structure for exact containment ($m(3)=m(4)=4$).
- **Conj 2.5 (what (C1\*) and the single-flat residue now need):** $N$ Clifford phases on a flat of dimension $\mathrm{polylog}(N)$ never capture $1/8$ of a point. It is weaker than 04 Conj 3.2 and must fail below $h_0=2\log_2N$ ($\delta_0$ gadget).
- **Open:** families whose rank-metric balls grow like $2^{r/2}$ at every scale, with $d/6\le N\le2^{\eta d}$. These must be non-product.
- **Numerics requested (27):** $\Gamma_N(h)$ for $h\le8$ (does any $N<2^{h/2-1}$ capture $\ge1/8$?), and $m(5)$, $m(6)$.

## REFEREED (route 40 on 36): Thm 2.1 Correct (for $H_t=\emptyset$); key new lemma — phases cannot shatter
- **Correct:**
  - Thm 2.1 (1)–(3), usable inside 30 Thm 2.1. The $b_\alpha$ need not be stabilizer states. It combines with the $U$ split but NOT with tame classes.
  - Cor 2.2, Prop 2.4 (1)(2), the 3/4 lemma.
  - Props 3.1, 3.2, Lemma 1.1, Prop 4.3, Lemma 1.2.
- **Framing correction:** "conditioning half proved for every family" is a tautology (any orthonormal basis gives $\lambda^\perp=1$). The content is the explicit cells.
- **Wrong:** "the radical ladder shatters". Its cells have $\ge3^{(m-k)/2}$ points, so Thm 2.1 closes it (Prop 6.1).
- **Gap:** Prop 2.5 / the complementarity claim for route 25's family (a Sketch suggests large cells). The $K=2$ count is a Sketch.
- **New (Proved by the referee):**
  - **Cor 2.2\* (density anatomy):** $\mathrm{cap}\le3(\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert/N+2MF+F)$, where $Y_{\rm dens}$ is the union of cells with layer density $>F/(6M)$. No count and no local finiteness needed.
  - **Lemma 3.1 (Warning's second theorem):** a nonempty joint level set of $r$ Clifford phases on a $d$-flat has $\ge2^{d-3r}$ points ($2^{d-2r}$ for $\pm1$). **So small cells come only from high-codimension exclusions (holes cut by other flats and $U$), never from phases alone.**
- ~~Residual is now PHASE-FREE~~ **(corrected by routes 41 and 43: cell counting cannot work; see the Route 43 entry).**

## Route 37 ($\ell^1$ peel), hand-back: the framework is PHASE-BLIND; new barrier question Q 6.2
- **Proved, unrefereed:**
  - Props 1.1–1.2: **every round-23 bound holds for every target $N^{-1/2}\sigma\mathbf 1_\Lambda$ with $\lvert\sigma\rvert\le1$.** The worst-phase capture is exactly $\kappa_U(W)/N$ with $\kappa_U=\sup\lVert f\rVert_{1,\Lambda\setminus U}^2/\lVert f\rVert^2$.
  - Thm 1.3: frame-free hybrid, $\mathrm{cap}\le(\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt{\kappa_U/N})^2$. All certificates are bounds on $\kappa_U$.
  - Prop 2.4: the peel must be spatial, not spectral.
  - §3: referee 35's PCC gadgets pass with exact charges and $L=\emptyset$. PCC at tolerance $2^{-(T+1)}/\mathrm{polylog}$ is not refuted.
  - **Prop 4.1 refutes "spread part automatically conditioned":** the double Haar chain has $\lambda_{\min}=2^{-(L-T)}$. It is closed by re-basing, so re-basing is essential.
  - **Thm 5.2: coarse/shattered hybrid** (spatial subadditivity; 36's open cross term is not needed). It closes every listed test.
- **Residual (R\*):** $\Omega(N)$ layer points in cells of size $n^{O(k)}$ where tame groupings are $2^{-T}$-ill-conditioned and no re-basing absorbs the charges. Heuristically 21's (K) localised.
- **Conj 6.1:** $\kappa_U\le CM\,\mathrm{polylog}$ gives $\chi(T^m)=\tilde\Omega(m^3)$.
- **BARRIER QUESTION Q 6.2 (contrapositive Proved):** if some phase $\sigma$ on $\Lambda_k$ has $\chi_\delta(N^{-1/2}\sigma\mathbf 1_{\Lambda_k})\le n^2$, then no phase-blind (round-23-style) method can beat $m^2$. Non-Clifford $\sigma$ are untested. **Numerics requested from 27.**

## Route 36 (PCC'), hand-back: conditioning half PROVED for every family; the problem becomes SHATTERING
- **Verified (core), Thm 2.1 (proportionality re-basing):**
  - Cells of $U^c$ with the same covering heavy pieces and the same pairwise phase ratios carry each piece as a multiple of one unimodular $b_\alpha$.
  - The $\{b_\alpha\}$ are orthonormal (disjoint supports) and span a superspace, so $\lambda^\perp=1$.
  - Charge: $\Psi=\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/(\lvert\alpha\rvert N)$ by Cauchy–Schwarz. Small cells are exactly 35's $\ell^1$-localised directions.
- **Proved, unrefereed (referee 40 launched):**
  - **Cor 2.2 (anatomy):** a $\delta$-approximant must shatter: $\lvert\Lambda\cap(U\cup Y_{<s_0})\rvert\ge((1-\delta^2)/3-2MF-F)N$, with $s_0=n^{O(k)}$.
  - Cor 2.3: disjoint heavy supports outside $U$ ($K=1$) satisfy PCC$'$.
  - Prop 2.4: $K$-locally finite families reduce to a dense-part budget, open for $K\ge2$.
  - §3: nested ladders solved exactly ($\Z_4$ ladder $1/(L-T+1)$, Haar $2^{-(L-T)}$), all closed.
  - §4: (C2') star pairs closed: sheet model $\lambda_0=1$; what survives is shattering.
  - Lemma 1.2: iterated hole closure stays below dimension $T+\log_2M+2$.
- **Proved examples:** route 25's family and the radical ladder shatter but are closed by Fourier/KMS costs. So shattering is necessary, not sufficient.
- **Core now:** a hybrid of tame classes on the shattered region plus proportionality re-basing elsewhere. Also the $K=2$ dense-part budget and a density lemma for joint level sets of Clifford phases. Route 41 is on the hybrid.

## REFEREED (route 38 on 33): no displayed inequality wrong
- **Correct:**
  - Lemmas 2.1, 2.2 (the inequality), 2.4.
  - Lemma 3.1 / Cor 3.2.
  - Lemma 4.1(1)(2)(4).
  - Lemma 5.1, Cor 5.2, Prop 5.3.
  - Props 1.2, 1.3 (general phases $\lambda_{\min}\ge1/(4(p+3))$).
- **Fixes:**
  - Lemma 2.3 weight typo.
  - Thm 4.2's charge per zigzag becomes $(T+2)^{k+1}+8$ (a terminal flat repeats a dimension).
  - Thm 5.4 must use 28 Lemma 2.1, not Lemma 2.2's empty remainder.
- **Wrong or overstated:**
  - "Lemma 2.2 strictly stronger than 28 Lemma 2.1" (wrong).
  - "beats iterated peeling" (wrong; Lemma 2.2 is idempotent).
  - "lossless" should read "condition-free".
  - "any phases" for mixed chains holds only with polylog load per zigzag cell.
  - Loops are a Sketch.
  - Prop 1.2 refutes only the literal (global) structure lemma.
- **New (Proved by the referee):** peeling closes stars **without any Nikolskii input**: $\mathrm{cap}\le\frac{8M\Lambda_P}{\pi\lambda_{\min}(G_Q)}\cdot\frac{D(m)^22^{-m}}N$. Dependent-trace stars with few well-conditioned hubs are negligible. The real residual is a large ill-conditioned self-covered core ((C2)-type), which is where 04 Conj 3.2 / CCP enters.

## Route 33 ((C1*): loops, dependent traces, mixed zigzags), hand-back
- **Refuted:** 28's structure lemma (dependent-triple star: pairwise codimension $\le2$, not interval, not Harris, hull excess $3q$). **Proved harmless:** $\lambda_{\min}\approx3/(p+7)$, linear capture.
- **Proved, unrefereed (referee 38 launched):**
  - Lemmas 2.1–2.4: lossless splitting over partitions and flats; private mass at cost $F^\sharp/\pi$ unconditionally; peeling.
  - Lemma 3.1 / Cor 3.2: window levels.
  - **Thm 4.2 / Cor 4.3: mixed zigzag chains, any phases**, $\mathrm{cap}\le16\sum F^\sharp+O_k(L\log^{k+1}M)/N$.
  - Lemma 5.1 / Cor 5.2: Warning single-hull bound.
  - Thm 5.4: hub reduction for separated dependent-trace stars and short loops.
- **Conj 6.1 (cell form)** has two halves: a cell count of $O(M\,\mathrm{polylog})$, proved for interval chains, stars and short loops; and **04 Conj 3.2 (Nikolskii on one flat)**, the only missing input for (C1*). The layer needs only the weak form $N^a2^{-\epsilon d}$. Route 39 is on it.

## REFEREED (route 35 on 30): Thm 2.1 CORRECT; PCC as stated REFUTED; PCC' open
- **Correct:**
  - Lemma 1.2 (exactly sharp on 16/15).
  - **Thm 2.1, all five steps re-derived** ($Z_0=L^2(U)\oplus\mathbf 1_{U^c}E_{\rm t}$).
  - Lemma 2.3, Cor 2.2, Props 3.1–3.3.
- **Wrong:**
  - §3.4's "any $\pm1$ linear phases give the same moduli": the Haar chain on $U^c$ has $\lambda_{\min}=2^{-(L-T)}$ unless re-based.
  - §3.5 "whatever the signs" (only for $U=\emptyset$).
  - "Low pieces enter only through $\lvert\Lambda\cap U\rvert$": they also enter both conditioning numbers.
- **PCC REFUTED (Verified):** $g$ uniform on a $(T+1)$-flat $A$ plus low flats partitioning $A\setminus\{p\}$. On $U^c=\{p\}$, $g$ has squared norm $2^{-(T+1)}$, so either choice fails. The family is harmless for capture. A second gadget defeats the naive repair.
- **New (Proved by the referee):**
  - $U$ may be any superset of the low supports; only $\lvert\Lambda\cap U\rvert$ is paid.
  - Doubled tolerance: $\lambda^\perp\ge2^{-T+O(\log(MD(T)))}$ suffices.
  - Sharper Lemma 1.2.
  - **Lemma 7.2:** $\lambda^\perp\le q2^{-(T+1)}\min_{f\in W}\lVert f\rVert_1^2/\lVert f\rVert^2$, so the obstructions are $\ell^1$-localised directions, whose capture is trivially small.
- **PCC$'$ (Conj 7.3):** PCC with $U$ optimised at layer cost $\le CMD(T+\log_2M)$. **Open.** It survives every test so far, but no evidence combines low covers with high pieces, which is where the counterexamples live.
- **Next:**
  - **$\ell^1$ peel (PCC$''$):** charge the $\ell^1$-localised part by coverage, and require conditioning only on the spread part. Route 37 is on it.
  - Test with low covers plus incompatible Haar chains.

## Route 30 (radical window (W)), hand-back: ALL residuals collapse to one conjecture (PCC)
- **Verified, Lemma 1.2 (exact orthogonal peeling):**
  - $\mathrm{cap}(Z_0+\mathrm{span}B')=\mathrm{cap}(Z_0)+\mathrm{cap}(W)$ with $W=P_{Z_0^\perp}\mathrm{span}B'$;
  - $\mathrm{cap}(W;w)\le\sum_b(\lvert\langle b,w\rangle\rvert+\sqrt{\mathrm{cap}(Z_0;w)})^2/\lambda^\perp$, by Cauchy–Schwarz with $\lVert P^\perp Ba\rVert^2\ge\lambda^\perp\lVert a\rVert^2$.
- **Proved, unrefereed (referee 35 launched):**
  - **Thm 2.1, window-free hybrid.** It splits the pieces into private, low, tame and bad (bad = ANY piece of dimension $>T$). The conditioning numbers $\lambda_0$ (tame) and $\lambda^\perp$ (bad modulo tame) multiply only exponentially small Fourier costs and charges. So no angle gaps are needed: the $2\log_2M$ radical gap, uncrowdedness and the dimension gap all disappear.
  - Lemma 2.3: formula for $\lambda^\perp$ on $U^c$ (the radical-shell form of 04 Cor 5.2).
  - Cor 2.2: if $\lambda_0,\lambda^\perp\ge2^{-X}$ with $2X\lesssim T$, then $M=\Omega_k(n^k/T^k)$. It tolerates conditioning as bad as $2^{-n^{1-2/k-\epsilon}/2}$.
  - Props 3.1–3.3: contains 21 Thm 3.3 / Cor 3.3' ($X=2$) and 25 Thm 4.1(b). Restricted-Gram criterion.
  - Tests: radical ladder $\lambda^\perp\ge1/3$; nested chains across $T$ $\lambda^\perp>0.17$.
- **Refuted as methods:** pigeonholing an empty radical shell; shell-by-shell peeling (compounds); integrality.
- **CONJECTURE 5.1 (Peeled-Conditioning Conjecture, PCC):** every family admits tame classes plus a re-basing of the rest by stabilizer states of dimension $>T$ with $\lambda_0,\lambda^\perp\ge2^{-cT}$.
  - At $T=\mathrm{polylog}$ it gives $\chi(T^{\otimes m})=\tilde\Omega(m^3)$; at $T=n^{1-2/k-\epsilon}$ it is superquadratic.
  - Rated Plausible: no known violation; fattening produces tame families, so no BG-hardness transfer is known.
  - A violation needs exponentially deep near-dependence among the pieces restricted to $U^c$.

## REFEREED (route 34 on 29): lemmas correct; the headline reduction has a Gap
- **Verified (re-derived):**
  - Lemma 2.1 (rank transport).
  - **Prop 3.2 (high-dimensional hubs are tame stars).**
  - Prop 3.1.
  - Lemmas 2.2–2.5, Prop 4.1, Thm 4.2, Cor 4.3, Prop 4.4, Cor 4.8, Lemmas 5.2–5.3.
  - **Thm 5.4** after adding a negligible distance-$\ge m$ tail term (row sum $0.676$, constant $146.7$).
- **Fixes:** Remark 4.5 (span containment, not equality); Thm 4.6 (block multiplicity, threshold $1/2$); §5.2(iii) perturbation is $O(DL3^{D-1}2^{-m})$.
- **Gap:** Cor 4.7 gives only $\mathrm{rk}_Z<2(z-m)+O(\log M)$ with the hull excess $z-m$ unbounded. The residual therefore gains **(C2′): star pairs whose hull intersection exceeds the member dimension by $\gg\log M$** (the extension-span obstruction). So (C2) reduces to (C1$^+$), (W), unbalanced hubs and (C2′).
- **Coordinator note:** in route 30's framework (Thm 2.1, PCC) (C2′) pieces are simply "bad" pieces. They matter only through $\lambda^\perp\ge2^{-cT}$, so PCC still absorbs them (pending referee 35).

## Route 29 (hubs (C2)), hand-back: (C2) is NOT an independent obstruction
- **Proved, unrefereed (referee 34 launched):**
  - Lemma 2.1 (rank transport) gives Prop 3.2: high-dimensional hubs are **tame stars**, capture $\le\sum D(r_l)2^{-r_l}$ by Thm 1.4, with no conditioning.
  - Prop 3.1: Kerdock-type hubs are low-dimensional (polylog coverage regime).
  - Lemma 2.2: excision over partitions.
  - Lemma 2.4: Warning hull, $c_V\le2^{\sum(c_l+3)-h}$.
  - Prop 4.1: collision number $\nu$ replaces 25's $s$.
  - Thm 4.2 / Cor 4.3 / Thm 4.6: star-class Gershgorin. Cor 4.8: class-private hubs $\le2\eta^{-1}MF$.
  - **Thm 5.4:** the Grassmannian distinct-phase family (genuine (C2) hubs, $M\le22n^{2+2\epsilon}$, covers $\ge N/3$) captures $2^{-\Omega(\sqrt n)}$.
  - Lemma 2.5: tensor thickening is free in general.
- **Residual:**
  - (C1$^+$) (Conj 5.5): stars on a graph with frames drifting by rank $\le2$ and non-decaying signed rows;
  - (W) shifted up by $O(\log M)$;
  - unbalanced hubs, which fall under (R1)/(W).
- **The key open question is now a sign question:** is $\tfrac12I+\tfrac12(\text{signed }K^{\otimes D})$ uniformly positive for stabilizer-realisable sign patterns, including $\Z_4$? Positive signs give $\lambda_{\min}\ge\tfrac12+\tfrac12 3^{-D}$ (Proved).

## REFEREED (route 32 on 28)
- **Thm 2.2's "Hence" sentence is WRONG as written:** it drops the non-nesting hypothesis. Counterexample: nested hyperplanes with phase 1 give KMS($2^{-1/2}$), $\lambda_{\min}\to0.1716<1/4$. **Fix:** the exceptional pieces are "zigzag OR nested". The body of the theorem is Correct, with an exhaustive case split. (The coordinator's earlier check had also assumed proper traces.)
- **Correct:**
  - Cor 2.3 (fix: $\pi_i\ge1/4$, equality iff unit steps; width $\ge2$ needed).
  - Cor 2.4.
  - Bloch-wave identity.
  - **Thm 2.5 (Harris–Kraft):** FKG applies (traces are down-sets, blockers up-sets).
  - All §1 numbers re-derived.
  - Thm 3.1 and **Cor 3.3** (route 25's family, any drift or thickening, capture $\le10n^2m^32^{-m}$).
  - Prop 4.1.
- **Fixes:**
  - Prop 4.2 is correct with one line added; its "Consequence" is a Sketch.
  - Prop 4.3 needs end-cell terms $+2F_1+2F_L$.
  - "(C1) never seeds" is conditional on Cor 3.2 (Sketch).
- **Net:** (C1) is closed for non-nested interval chains. Nested ladders are the (W) window, which route 30 addresses via peeling (PCC).

## Route 28 (creeping drift (C1)), hand-back: (C1) as posed is CLOSED, phase-free
- **Verified, Thm 2.2 (interval chains):** $A_i\cap A_k\subseteq A_j$ for $i<j<k$ means the other traces on $A_j$ lie in the two neighbour traces. Each is a proper subflat, so their union is $\le3/4$ unless they are complementary hyperplanes (a zigzag). Hence private fraction $\ge1/4$, so $\lambda_{\min}\ge1/4$ for every phase pattern (03's private Gram lemma) and $\mathrm{cap}\le4\sum F$.
- **Proved, unrefereed (referee 32 launched):**
  - §1: exact chain Grams. Stalled rank-2 gives $\lambda_{\min}\to2/3,0.4748,1/3$ by sign class; rank-1 $\Z_4$ is a KMS matrix with ratio $(1+i)/4$, $\lambda_{\min}\to0.4776$.
  - Cor 2.3–2.4: monotone coordinate windows have no zigzags; cluster level with arbitrary thickenings.
  - **Thm 2.5 (Harris–Kraft via FKG):** private fraction $\ge\prod(1-2^{-\lvert D\rvert})$, so Kraft sums of order $m$ are affordable in coordinate geometry.
  - Thm 3.1: coordinate super-classes.
  - **Cor 3.3:** route 25's covering family captures $\le10n^2m^32^{-m}$ with any drift, no markers and any thickening.
  - Prop 4.1–4.3: polynomial ill-conditioning is harmless; pure zigzags are the path basis ($\mathrm{cap}\le7\sum F$).
- **Residual (C1\*):** creeping with loops (non-interval), dependent traces ($\ell_1,\ell_2,\ell_1+\ell_2$), mixed zigzag chains. Conj 4.4: these reduce to single-hull clusters plus nested chains. Route 33 is on it.

## REFEREED (route 31 on 25): no Wrong theorem
- **Correct:**
  - **Prop 2.1**, re-derived. It is exact on EVERY pair of single pieces (nonzero Gauss sum): Prop 1.1, the sliding cycle $4^{-2d}$, 16/15, 32/31, nested and Kerdock pairs.
  - Thm 4.1(a)(b).
  - Lemma 4.2, including $G=G_{\rm chain}\otimes G_L$ with $\lambda_{\min}(G_L)=1/2$.
  - **Prop 5.1 / Thm 5.2 (family 4.9, arithmetic re-done):** row sum $0.338+o(1)$, capture $\le4n^2m^32^{-m}$.
  - Prop 1.1 and Lemma 1.2 (21 Conj 5.3 refuted).
- **Fixes:**
  - Cor 4.3/4.4: entries $2^{-m}$ for $d\ge m$; "closes iff" becomes "closes if"; product thickenings only.
  - Cor 4.5 needs $e_C\le2$; the referee's sharper $b^2\le2^{-c-\kappa_C}$ is Proved.
  - Prop 3.1 needs a nonzero boundary Gauss sum.
  - §7's "Conj 5.4 not viable" is only a Remark.
- **Thm 6.1:** "empty seed for the §5 family" is WRONG at threshold 1/4 (rows $0.276$). **Fix: seed threshold 1/2**, after which the seed is empty for every admissible drift.
- **Framing:** family 4.9's "no global frame works" rests only on the base drift (Sketch); with constant drift it is globally tame.
- **New (Proved):** positive-sign stalled chains have $\lambda_{\min}\ge2/3$. **So (C1) is purely a question of phases:** only patterns near $\epsilon_{ij}=-\bar u_iu_j$ can drive $\lambda_{\min}$ to 0. (Relayed to 27/28.)

## Route 25 (cross-frame / family 4.9), hand-back
- **Refuted (Verified for the degenerate example):** 21 Conj 5.3 as stated. A single uniform piece is tame for two frames with a full-rank difference, predicted cosine $2^{-m/2}$ but $\epsilon=1$. The right quantity is each piece's cross-radical; corrected Conj 1.3.
- **Proved, unrefereed:**
  - Prop 2.1: sharper cross-frame bound. $Z\supseteq U_1\cap U_2$ suffices, and cores replace per-block sums. It is exact on the sliding cycle, removing referee 24's square-root loss.
  - Prop 3.1: adjacent segments of 4.9 genuinely cannot be separated (cosine $\ge2^{-1-\rho/2}$), so segments are the wrong unit.
  - Thm 4.1: cluster-level Gershgorin with any number of frames.
  - Lemma 4.2: thickened coordinate-window clusters have exact entries; Kraft-full thickening costs nothing.
  - Cor 4.3–4.5: drifting chains close unless the drift stalls at rank $\le2$; (K') contact is priced.
  - **Prop 5.1 / Thm 5.2: family 4.9 made explicit on $\Lambda_3$** ($M\le8n^{2+\epsilon}$, every piece crowded, covers $\ge N/3$ layer points). **Capture $\le2^{-\Omega(\sqrt n)}$: NOT a counterexample.**
  - Thm 6.1: cluster-closure anatomy (empty for the §5 family and all of 21 §4).
- **Residual:**
  - (C1) creeping drift (relative Gauss rank $\le2$ at short range);
  - (C2) distinct-phase hubs;
  - (W) the radical window.
  
  Conj 6.2: (C1)/(C2) give no amplification. Conj 5.4 is replaced by cluster covering (Conj 7.1, Plausible).
- **Cheap computation requested (not run; box deleted):** $\lambda_{\min}$ of stalled rank-2 and rank-1 $\Z_4$ sliding-window chain Grams, $m\le14$. It decides whether (C1) is real.

## Route 01 (experiment), final hand-back
- **$k=3$: amplification exponent $a=1.00$.**
  - $R_M=\mathrm{cap}_M/(MF)\le32/30$ for $n=6..28$. The sparse Gram-matrix code covers $M\le40$ up to $n=28$, where $1/F=116$.
  - $M_{1/2}\approx0.65/F$, with slope 1.00.
  - **Power test passed:** the search does find $M^2$ amplification where it exists (point-mass target).
- **Structure of the best sets:**
  - They are packings of mod-4 sieve pairs on 9–10-sets, nearly orthogonal ($\lambda_{\min}\approx0.9$).
  - At small $n$ they are single-flat clusters.
  - No drifting covers and no multi-flat coherence appeared.
- **$k=5$:** only $n\le14$ is reachable ($1/F\le4.1$), so there is no asymptotic window.
- **New exact bounds:** $\chi(D^8_3)\le6$, $\chi(D^{10}_3)\le10$, $\chi(D^{11}_3)\le13$, $\chi(D^{12}_3)\le18$.
- **Rigid sets:**
  - $V_4$ is NOT rigid (5 rays; best basis $\lambda_{\min}(M)=1.397$).
  - An exhaustive search of rigid $\mathrm{span}(\delta_0,s,t,u)$ on 3 qubits finds $\min\lambda_{\min}(M)=0.4753$, i.e. $\beta_\mu\ge0.5365>1/2$. **If the tower mechanism applies, this kills the universal $\mu$ route at $k=3$ (not at $k=5$).**
- **Box `cap-sa` deleted 2026-09-27** after the results were archived locally (`results01.tgz`).

## Route 26 (ill-conditioned directions / Conj 2.3), hand-back: Conj 2.3 IS the goal, retire it
- **Proved, unrefereed:**
  - The spectral split is Markov's inequality for the capture measure over the frame spectrum (first moment $E\le m_+F$). It extends to any stabilizer frame of $V$.
  - Coefficient form: $\ell^2$ rank bound $m_+\lVert c\rVert_2^2\ge(1-\delta)^2N/\rho_k$.
  - **On approximant spans, Conj 2.3 is equivalent to the lower bound itself.** Its target-free version is BG-hard, so any proof must use the layer.
- **Refuted:**
  - The per-direction / presented-basis form: a difference chain of line states has $\lambda_{\min}\le3/a^2$ while its ill-conditioned directions capture $1-o(1)$. Re-basing removes it.
  - For high pieces, capture is forced into ill-conditioned directions (3.3), so the question is the CCP again.
- **Recommendation (adopted):** retire Conj 2.3 and 18's Conj 4.2 as independent targets. The real residual is unchanged: route 21's (K) crowded wild clusters and (W) radical window, i.e. the CCP for high pieces. Progress must come from route 25 plus a shell argument for (W).

## Route 23 ($k=5$ $\mu$ bound), hand-back: universal $\mu$ not proved; new spectral dichotomy
- **Verified, Thm 2.1 (spectral dichotomy):** in any stabilizer basis $V=V_{\ge\tau}\oplus V_{<\tau}$ orthogonally (Gram eigenvectors map to orthogonal vectors), so $\mathrm{cap}(V)=\mathrm{cap}(V_{\ge\tau})+\mathrm{cap}(V_{<\tau})\le M_+\rho_k/(N\tau)+\mathrm{cap}(V^S_{<\tau})$ by Cauchy–Schwarz with $\lVert c\rVert^2\le1/\tau$.
  - Cor 2.2: either $r^{1+\beta}\gtrsim N$, or the $r^{-\beta}$-ill-conditioned directions capture at least half.
  - **Conj 2.3:** some basis has $\mathrm{cap}(V^S_{<r^{-\beta}})\le(1-\delta^2)/2$. This would give $n^{k/(1+\beta)}$. No known family violates it for any $\beta>0$.
- **Plausible, unrefereed:**
  - Thm 1.3: the plane chain is a coordinate subspace whatever its phases, so $\mu^+\ge1$ and it is NOT an obstruction.
  - Thms 3.1–3.2: every $\mu$ argument needs a polynomial low/high angle bound, i.e. route 05's band.
  - Prop 4.1: a tower obstruction at $k=5$ needs rigid $V_0$ with $\Lambda^+\le v^{-3/2}$; measured $\Lambda^+(4..6)=0.175,0.134,0.109$ are all above.
  - Prop 4.4: no BG-hardness transfer to $\mu$.
- **Convergence:** Conj 2.3 is where the web residual (routes 10/11/20/21) and route 05's band meet: "ill-conditioned eigen-directions capture little".

## REFEREED (route 24 on 21): no Wrong verdicts
- **Correct:**
  - **Radical lemma, re-derived.** The Gauss modulus is constant on one coset, including the $\Z_4$ diagonal; transverse blocks cost exactly $2^{-r_t}$.
  - Lemmas 1.1/1.2 and Thm 3.1 / Cor 3.2. The 16/15 and 32/31 cases are exactly sharp. The sliding cycle is the KMS matrix with spectrum $[3/5,5/3]$. Example 4.3 is block-diagonal.
  - Thm 3.3 / Cor 3.3'.
  - Prop 3.4, Lemma 3.5.
  - **Thm 3.6: its Sketch sentence is now Proved by the referee.**
- **Fixes:**
  - The radical lemma *sidesteps* referee 15's gap (enough for capture); localised Q 7.3 is still unproved.
  - "Crowded" has two definitions; use §5.1's Gauss-weighted one.
  - Cor 3.3' is **incomparable** with, not a superset of, 17 Thm 3.2 and 10 Thm 5.3.
  - Embedded Kerdock members can fall in the radical window.
  - Frame hypothesis counterexample for non-global gluings: $(-1)^{x_1x_2x_3}$.
- **Residual list incomplete:** a third obstruction (K'), uncrowded wild pieces in near-duplicate contact with crowded, window or near-$T'$ low pieces. Repaired by the referee's **closure form of Thm 5.1 (Proved):** after closing under row-sum $>1/(8M)$, capture $\ge1-\delta^2$ forces the closure set to cover $\Omega(N)$ layer points. This is a single-alternative anatomy.
- **Family 4.9:** the arithmetic is inconsistent. With the corrected numbers, segments two apart separate only for per-step rank $\rho\ge3$.

## Route 21 (wild-piece charge), hand-back: sharpest reduction yet, does not close
- **Proved, unrefereed (referee 24 launched):**
  - Lemma 1.1: $\mathrm{cap}\le\sum\kappa_i/(1-\lVert B\rVert)$.
  - Lemma 1.2: a wild piece is charged $\le\min(\rho_k,D(z)^22^{-z})/N$, which is automatic.
  - **Lemma 2.1 / Cor 2.2, radical lemma:** in a global stabilizer frame $Q$, $\cos^2(s,\text{tame class})\le\sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap R(s))}$. Kraft-full near-duplicate covers do not enter, and transverse blocks cost $2^{-r_t}$, not 1. This fixes referee 15's gap.
  - Thm 3.1, bad-block Gershgorin: exactly sharp on 16/15.
  - Cor 3.2, Gauss–Kraft singleton theorem: $\gamma_j<1$ gives $\mathrm{cap}\le\sum F_j/(1-\gamma)$ for any geometry, holonomy or frustration. The sliding cycle (Gram $(4^{-\lvert i-i'\rvert})$) and Example 4.3 close.
  - Thm 3.3 / Cor 3.3': global-frame hybrid with **any number of uncrowded $Q$-wild pieces** gives $a=1+o(1)$.
  - Prop 3.4 / Lemma 3.5 / Thm 3.6: multi-frame. Tight clusters are nearly orthogonal to other frames or merge into them. One sentence of Thm 3.6 is a Sketch.
  - Thm 5.1: sharpened anatomy.
- **Residual, for every global frame $Q$:**
  - (W) the radical window;
  - (K) crowded $Q$-wild clusters, modelled by family 4.9: long Kraft-full drifting chains whose Hessian drifts by near-full rank.
  - (R2)/(R3) matter only through (K).
- **Closing conditions:** Conj 5.3 (local cross-frame bound, a two-frame problem strictly smaller than CCP), Conj 5.4 (frame covering) and (W) together would give $\mathrm{cap}\le C_kM\,\mathrm{polylog}\,F$, i.e. $\chi(T^m)=\tilde\Omega(m^3)$. **Route 25 is on Conj 5.3.**

## Route 18 ($\mu$ / layer-weighted straightening), hand-back
- **Proved, unrefereed:**
  - $\mu(S)^{-1}=\lambda_{\max}(W^{1/2}G^{-1}W^{1/2})$.
  - $\mathrm{cap}(V)\le M_+/(N\mu)$, so the $\mu$ route is capture with $a=1+\beta$.
  - Fattening does NOT transfer BG-hardness to $\mu$, and no embedding does.
  - Target-relativity does NOT escape towers: the shifted $(0,3,3)$ tower gives $\mu^+_{\inf}(r)\le r^{-0.468}$ for the target-relative $\mu$.
  - Every rigid 3-dimensional $V$ has $\lambda_{\min}(M_V)\ge2-\sqrt2$ (tower exponent $\le0.487$); with a point state exactly $0.598$.
  - The $\mu$-tower exponent is at most the $\Lambda^+$-tower exponent, so no known tower obstructs $k=5$.
- **Decisive open check (asked of 01):** $V_4=\mathrm{span}(\delta_0,\mathbf1,i^{\lvert x\rvert},i^{2x_1+2x_2+x_3+2x_1x_2+2x_1x_3})$ on 3 qubits has $\lambda_{\min}(M)\le0.3845$. **If $V_4$ is rigid, $\beta_\mu\ge0.690$ and the universal $\mu$ route dies at $k=3$.** It would survive at $k=5$ ($n^{2.96}$, i.e. $\chi(T^m)=\tilde\Omega(m^{2.96})$ conditionally) and at $k=4$ ($n^{2.37}$).
- **Thm 4.1 (capture-direction refinement)** and **Conj 4.2** (ill-conditioned eigen-directions capture little). Conj 4.2 is the natural common target with the web residual of routes 10/11/20.

## Route 20 (Q 7.3, localised exceptional set), hand-back
- **Plausible, needs referee (launched as 22):**
  - Lemmas 1.1/1.2: resistance modulo an exceptional set $Z$, measured in the test piece's own support.
  - Thm 2.3: localised Prop 6.3 (glued classes by Fourier, singletons by Gauss sums, exceptional pieces by coverage).
  - Thms 3.1–3.3: "private mass" becomes "resistant mass on disjoint cells", containing 03 Lemma 2.1 and Thm 6.4.
  - Lemma 5.0: coherent nesting collapses.
- **Q 7.3 is answered "no" except for two local obstructions:**
  - (B) frustration inside one flat;
  - (L) an incoherent covering ladder of $n^{\Omega(1)}/\log n$ generations.
  
  Route 11's propagated category disappears. The residual becomes (K) web members, local (R2) and local ladders.
- **REFEREED (route 22): machinery Correct.**
  - Lemmas 1.1/1.2, Lemma 2.2 and Thm 2.3 are Correct. In Lemma 2.2 the class–singleton price is exact by Parseval, and the transverse-block gap is closed.
  - Thms 3.1–3.3 are Correct, with full containment of 03 Lemma 2.1 / Thm 6.4. Props 4.1–4.4 are Correct. Lemma 5.0 is Correct.
  - Thm 6.1 is Correct after three fixes: the trichotomy per class choice; (B) is "no good grouping", **not proved** to be local frustration.
  - **§5.2 "exact" is WRONG:** the truth is in $[1/16,3/32]$; piece 1 alone gives $1/16$.
  - §5.3: far pieces cost a factor 2.
  - §6.2 "proved negative" is only a Remark.
  - New (Prop R.1): nested chains with pairwise-disagreeing characters are orthogonal (capture $<3\cdot2^{-\rho/2}$). The open test becomes mixed interleaved chains. (L) is partly an artefact of the closure procedure.
- **Adversary tests (as originally reported; corrections above):**
  - Referee 15's frustrated cycle is captured at most $1/8$ (not exact).
  - Complete nested chains with coherent phases: $\le5.5\cdot2^{-\rho/2}$.
  - Point contacts cost $2^{-f}$.
  - Kerdock is harmless for $p\ll2^{f/2}$.
- **Remark (downgraded by referee 22):** a large exceptional set costs pieces but no layer coverage, so it cannot be excluded by 20's own counts.

## Route 17 (hybrid: kill engine + webs + private mass), hand-back: does NOT close
- **Plausible, needs referee:**
  - Steerable kills: averaging over any subgroup still halves the error, so the X-part can be confined to a subspace of dimension $\ge(2k+3)\log_2n$.
  - No free kills in a global frame (Prop 1.3).
  - What survives a kill step: dimension and coverage fully; global-Q gluing with rank $+2$. Arbitrary-$\Phi$ gluing, private mass and Kraft sums do not survive (Example 2.3).
  - Two hybrid class theorems at constant $\delta$ giving $n^{2+k\epsilon}$: Thm 3.2 (global frame) and Thm 3.3 (steered kill with a $\Phi$-glued web).
- **Negative results:**
  - Prop 4.1: a counterexample has $\ge cN/D(d_w)$ wild pieces, so the linear kill budget suffices only if $d_w\gtrsim n^{1-1/k}$.
  - Prop 2.5: kills pass phase disagreement on to neighbours rather than removing it.
  - Example 4.3: disjoint translates of the sliding-window cycle need $\omega(n)$ kills.
- **Remaining:** heavy wild pieces of dimension in $[n^{1-2/k-\epsilon},n^{1-1/k}]$ (automatically $\gg n$ of them), or wild near-duplicates inside glued webs ((R2)/(R3)), plus the window (R1).
- **Next step:** a one-shot charge of $O(F)$ per wild piece via a deletion-monotone potential on incompatible pairs, e.g. 10 Thm 5.3 cut along incompatible pairs.

## REFEREED (route 15 on 10): class theorems stand; three overclaims
- **Correct:**
  - Cor 1.5 (exact threshold $2^{D_0}\ge MND(D_0)/\rho_k$).
  - Prop 2.3.
  - Lemma 3.2 and Thms 3.3/3.5: piece types combine additively in $\sqrt{\mathrm{cap}}$.
  - Cor 3.4 for glued webs (cosmetic: constant $6M$, $D(T)+3\rho_k$).
  - Thm 5.1 after de-circularising "wild".
  - Prop 5.2 / Thm 5.3 (Gauss-sum modulus including the $\Z_4$ diagonal).
  - Obs 5.4.
  - Prop 6.3 / Cor 6.4.
- **Thm 2.4 (holonomy) needs three fixes:**
  - (F1) $\gamma_E\le M$ is WRONG (Sidon-set counterexample). The correct bound is $\gamma_E\le1+\binom{\lvert I(E)\rvert}2$, so thresholds use $2\log_2M$.
  - (F2) Gauge-normalise and sum only over flats with nonzero Möbius weight.
  - (F3) The lattice sum can be $\binom Pw$ for $P$ pieces crossing a cut.
  - Holonomy webs with deep lattice flats are NOT in Cor 3.4's class.
- **Lemma 5.5 gap, fixed by the referee (directional version, strictly stronger).** The length bound is $L\ge(w'-r_\ast-2q)/(2\lambda)$, which is polynomial only for near-duplicate overlaps. A hand-built drifting frustrated cycle shows (R2) is nonempty, though coverage kills it as a capture adversary.
- **Q 7.3 "no" is a Gap:** $\kappa_F$ gets contributions of 1 from transverse blocks. It needs a localised exceptional-set version of Prop 6.3.
- Prop 2.5 is a Sketch.
- **Net:** glued webs are closed. Holonomy webs with deep lattice flats and transverse small intersections remain in (R3).

## REFEREED (route 16 on 08): ROBUST LINEAR BOUNDS CORRECT
- **Thm 3.3 Correct:** $\chi_\delta(W_n)\ge\tfrac{3(1-\delta^2)}8\,n/(\log_2n+3)$ for every $\delta<1$.
- **Thm 4.2 Correct:** $\mathrm{cap}_M(D^n_k)\le32k^2M/n$, so $\chi_\delta(D^n_k)\ge(1-\delta^2)n/(32k^2)$ for $n\ge n_0(k)$.
- **Thm 4.3 Correct.**
- **Details:**
  - Lemma 2.1 (i)–(iv) and Lemmas 2.2–2.3 are Correct.
  - Lemma 3.1 is Correct after a one-sentence fix (case $e_p\notin E$).
  - The error budget holds: $\epsilon^2\le1-\kappa/2$ at every stopping time.
  - No small counterexample can exist: the theorem is vacuous for $n\le16$, and the second-moment identity is exact.
- **Paper errors confirmed (sentence-by-sentence list in `16-referee-08.md` Hand-back):**
  - W paper: lines 105/111/346/362/369, abstract, `prob:approx`.
  - Dicke paper: `thm:nu1` italic conclusion, lines 1651/1697/1853/1877, `prob:approx`, `prob:restated` (b), abstract line 81, intro 140/150.
  - Softening needed: `thm:robusteff`, lines 1619/1641.
  - Unsupported (not refuted): line 1699 and brief fact 6.
  - Unchanged: `thm:etastar`, `thm:alpha`, `thm:beta`, the transfer principle.
- **W paper UPDATED 2026-09-27 (user approved the W paper only).** Applied W1–W10 of `19-paper-edits.md`: new Thm `thm:approxlin`, new §`sec:constdelta` with 4 lemmas, and 2 remarks. The coordinator re-checked every step of the proof. Labels and refs are checked; **not compiled** (pdflatex is not allowlisted).
- **Dicke paper NOT edited** (Part II of `19-paper-edits.md` awaits the user; includes the D19 citation drift).

## Route 08 ($k=1$ calibration), hand-back: robust LINEAR bounds at constant $\delta$ (major if it holds)
- **Claimed (Proved in file, not refereed):**
  - Thm 3.3: $\mathrm{cap}_M(W_n)\le\tfrac83(\log_2n+3)M/n$, so $\chi_\delta(W_n)\ge\tfrac{3(1-\delta^2)}8\,n/(\log_2n+3)$ at every $\delta<1$.
  - Thm 4.2: $\chi_\delta(D^n_k)\ge c_{k,\delta}n$ for every $k\ge2$, the first unconditional constant-$\delta$ linear bounds for Dicke layers.
  - Thm 4.3 (mixed class): at most $\eta n/(k+1)$ terms of dimension $\ge D$ plus any low terms give $M\ge c\binom nk/\binom D{\le k}$, i.e. $n^{2+k\epsilon}$ at $D=n^{1-2/k-\epsilon}$.
- **Coordinator check of the engine (Verified at the level of the key identities):**
  - $\mathbb E_{g\in G_s}\tfrac12(I-g)=\tfrac12(I-\lvert s\rangle\langle s\rvert)$, so an adaptively chosen killer halves the error in expectation.
  - X-part weight $\ge2k+1$ maps $\Lambda_k$ off itself, so the target norm halves exactly.
  - Antisymmetry makes the next restriction halve both exactly.
  - Not yet re-derived: the $X$-part-avoidance averaging (factor $1-\lvert B\rvert2^{-d}$), the case analysis of Lemma 3.1, the induction and end-game bookkeeping.
- **Refutes if correct (do NOT edit the papers until refereed):**
  - W paper line 362, "factor 2 per step intrinsic";
  - Dicke paper's reading of `thm:nu1` / `thm:robusteff`, line 1697;
  - `prob:approx` and §transfer, "constant $\delta$ unattainable";
  - brief fact 6.
  - `thm:etastar` stands.
- **Consequence for the round:** the engine is inductive and capped at linear (Efficiency Principle). The round's problem reduces to ruling out $\omega(n)$ terms of dimension $\ge n^{1-2/k-\epsilon}$ in a sub-$n^{2+\epsilon}$ approximant.
- **Referee launched: 16.**

## Route 10 (webs), hand-back
- **Verified, Lemma 1.3 (layer uncertainty) and Thm 1.4 (twisted Fourier frame).**
  - For any unimodular $\Phi$: if $\bar\Phi\tau_j$ has Fourier support on a coset $\xi+R_j^\perp$, then $\mathrm{cap}\le\sum_jD(r_j)2^{-r_j}$.
  - No conditioning, overlap or branching hypotheses: coset projections are commuting Fourier multipliers, and each coset of $R$ is an $r$-flat, so rigidity applies.
  - A glued piece on a $d$-flat has $r=d$.
- **Cor 1.5 (follows from the above):** phase-consistent webs of flats of dimension $\ge k\log_2n+\log_2M+O(\log\log n)$ capture less than one $\rho_k$, i.e. **no amplification**.
- **Plausible, needs referee (launched as 15):**
  - Thm 2.4: holonomy via Möbius inversion on the intersection lattice, $\mathrm{cap}\le\sum_E\gamma_ED(\dim E)2^{-\dim E}$.
  - Lemma 3.2 (directional Kraft, Schur test).
  - Thms 3.3/3.5 (one-shot hybrid) and Cor 3.4: heavy pieces low or glued with a $2\log_2M$ gap give $\Omega_k(n^k/T^k)$. The class contains all glued webs, drifting covers and route 47's interlacing example.
  - Thm 5.1 (anatomy).
  - Prop 5.2 / Thm 5.3 (multi-class Gershgorin).
  - Obs 5.4 / Lemma 5.5 (frustrated cycles need length $n^{\Omega(1)}/\log n$).
  - Thm 6.1 (near-agreement at codimension $c$ costs $c$ in dimension).
  - Prop 6.3 / Cor 6.4: **answers route 11's Q 7.3 negatively**, so webs cannot approximate a non-agreeing piece.
- **Residual now:**
  - (R1) the directional window (nested dimension ladders between the low and glued parts);
  - (R2) frustrated long cycles of near-duplicate flats (quadratic holonomy);
  - (R3) many small disagreeing overlaps or deep lattice flats covering a constant fraction of the layer.
- **Next idea:** charge a "wild block" at $O(F)$ instead of its Fourier cost.

## Route 12 (consolidation), done
- `12-consolidated.md`: paper-ready, every item labelled [Ref]/[Ref+fix]/[Coord]/[New]/Open. No new errors in refereed items.
- **Correction (Verified):** the 16/15 ratio is exactly $30/\rho(\Lambda_3)$. So it refutes $\mathrm{cap}_M\le MF$ at $k=3$ iff $\rho(\Lambda_3)<30$; known only $\ge28.125$. Route 14 is launched to determine $\rho_3$ exactly.
- **Minor:** 04 Lemma 3.1's $\Gamma\cong\Z_2^a\times\Z_4^b$ should allow arbitrary cyclic factors; the bound is unaffected.

## Route 11 (multiplicity / $\mu$-piece agreement), hand-back
- **Refuted (Verified for Example 1.1):** the naive $\mu$-piece agreement lemma. On a 1-flat, $(1+i)(1,1)+(1-i)(1,-1)=2(1,i)$. A real 4-piece example exists; 3 real pieces cannot cancel (Prop 1.3).
- **Plausible, needs referee, strong: Lemma 1.4.** Bounded-size SCNC without the pure-$Z$ hypothesis: $s$ independent stabilizer states have $\lambda_{\min}\ge2^{-s^{O(s^2)}}$, in any number of qubits. The proof is route 42's window split plus a Clifford reduction to $\le(s-1)T$ qubits, then integrality.
  - Cor 1.5: $\mu$ phases on a flat are either dependent or have $\lambda_{\min}\ge f(\mu)$.
- **Plausible:**
  - Thm 2.2: exact $\mu$-fold relations decompose into pairwise agreements on cosets of $H$ with $\dim H\ge(w-\mu+1)/\mu$.
  - Thms 3.1–3.3: a $\gamma$-weighted Kraft / Schur private-mass theorem containing 03's class theorems.
  - Cor 4.1: multiplicity $\mu$ with relative rank $r\ge2\log_2(2(\mu-1))$ gives $\mathrm{cap}\le2MF$.
  - Thm 4.3: the anatomy of a counterexample is sharpened. The triple-cover case disappears, leaving intrinsically heavy near-agreeing pairs at codimension $<2\log_2(4M)$, plus propagated pieces.
  - Props 5.1–5.2: layer multiplicity is not a usable parameter; the Gram is decided off the layer.
- **New core, Q 7.3 (propagation):** can the span of a near-agreeing web approximate a non-agreeing stabilizer piece on a constant fraction of that piece's support? A "no" reduces the whole residual to near-agreeing webs at codimension $O(\log M)$, i.e. route 10's problem.
- **Referee needed:** Lemma 1.4 and Thm 3.2. Launched as 13.

## REFEREED (route 09 on 03): the class theorems are sound; no Wrong verdicts
- **Correct:**
  - Lemma 2.1 and Thm 2.2, for every family. They use only that restricting a piece keeps its overlap $\le\sqrt F$, which holds for flat targets but not signed ones.
  - Cor 2.3. The 32/31 sharpness needs two balanced phase types.
  - Thm 3.1: any phases, any overlap graph. Descriptive fix: pieces of dimension $>(n+t)/2$ must be disjoint.
  - Cor 6.2 (Kraft).
  - Lemma 6.3 (add the $\Z_4$ restriction line), Thm 6.4. Cor 6.5's $3.41MF$ is correct, but it does not contain the paper's Cor cluster(ii).
  - Lemma 4.3, Thm 4.4, Cor 4.5.
  - Prop 7.1 after a definitional fix (radical of the derived symmetric form), Prop 7.2.
  - Thm 6.1 items 1–3.
- **Gap:** Thm 6.1 item 4 is informal. Restate it with Cor 4.5's threshold, $M\le(1-2^{-1/2})(1-\delta^2)/(8F)$ for §6.3.
- **Not reached by any class theorem:** hub-like webs with about $2^c$ partners at codimension $c$, i.e. heavy, high-dimensional, phase-agreeing near-duplicate webs. This is the residual (routes 10, 11).

## REFEREED (route 07 on 05): no exponent changes
- **Correct:**
  - Thm 2.1 and the gap corollary (useful only for polynomial $\ell_1$ in the high part).
  - Prop 2.3, junk dichotomy (exhaustive; wording fix).
  - Thm 2.2: $V_L$ may be any re-chosen low basis.
  - Prop 2.5(ii) (needs $T\ge T_0$, all basis states of dimension $>T$).
  - Nested chain and plane chain (both straighten to orthonormal bases).
  - The flat-fattened leakage chain of route 47 §4.4 also straightens, so the only known band adversary has no witness after re-basing.
  - Prop 3.1: FCYBC is not even needed.
  - Prop 3.2 (with explicit qubit counting).
  - Prop 3.4: $0.2177$ for the target-free $\mu_k$.
  - Prop 3.5.
- **Fix, Prop 2.5(i):** fattenings need $D\gtrsim(3-5s)\log_2n$.
- **Cor 2.4:** cosmetic fixes; the $s=o(1)$ case loses $(\log n)^5$.
- **Thm 3.3 WRONG as stated (Verified).**
  - Counterexample: the point basis has $\mu^+\ge1$, but $\chi(D^n_k)\le\lceil N/2\rceil$ by pairing into lines.
  - Fix: $\chi_\delta\ge((1-\delta)/(1+\delta))^2N\inf_{\dim V=\chi_\delta}\mu^+(V)$, as in the paper's proof. Downstream uses are unaffected.
- **§3.3 Sketch wrong as stated:** the correct form is $\lambda_{\min}(G)/\rho_k\le\mu_k\le\lambda_{\min}(G)$. "$\beta_\mu\ge0.2177$" is a statement about $\mu_k$, not about the target-relative $\mu$.
- **Still needed:** the dimension profile of the $\Lambda^+(3)$ extremiser ($\Lambda^+(3)=(3-\sqrt3)/4$). A profile like $(0,3,3)$ is possible. Asked of 01.
- **For any band adversary:** it must stay ill-conditioned in every stabilizer basis. Rigid spans are the place to look.

## REFEREED (route 06 on 04): 04's main conclusion stands
- **Correct:**
  - Lemma 3.1: group span = fibre functions by Pontryagin duality; fibres via Warning with degree sum $\le2\log_2N$; sharp.
  - Lemma 4.1: only point capture is transferred, by the triangle inequality.
  - Thm 4.2 ($C_0=1$ for groups, 4 for post-R5).
  - Thm 4.3: components have disjoint supports, so capture adds exactly.
  - Lemma 5.1, Lemma 5.4.
- **Post-R5 point capture:** 06 gives a direct proof. Post-R5 pairs on one flat have overlap $0$ or $2^{-d/2}$; Gershgorin then gives $c\le2N2^{-d}$ or $4N^22^{-d}>1$. Cite this instead of route 42. On the layer, "post-R5" is a hypothesis on the approximant.
- **Fixes:**
  - Cor 5.2: $N$ per shell; codimension-1 refinement keeps groups but not post-R5; the bound is $t\,g_k(N)$.
  - Prop 5.3: "union of fibres".
  - Prop 5.5: holds for groups only.
  - **Props 6.1/6.2 thresholds wrong**; fix to $d\ge k\log_2n+a\log_2M+\log_2C+2$, still $O(\log n)$ for $M\le n^{2+\epsilon}$.
  - Remark 2.4 is overstated: mixed components, such as route 47's interlacing example, lie in no proved class.
- **New (Proved by 06):** any $N$ Clifford phases on a $d$-flat have point capture $\le2^{3N-d}$, with no group or R5 hypothesis. Hence every single-flat cluster has $\binom nk\mathrm{cap}=O_k(N^k)$, so Thm 4.3(a) holds unconditionally for clusters of size up to polylog $n$.
- PCCP$_a$ needs $a\ge2$ (tensored $\delta_0$ gadget).

## Route 03 (cluster capture bounds), hand-back
- **Plausible, needs referee.** All are one-shot: no conditioning, no compounding across scales.
  - **Thm 2.2, private-mass theorem:** $\mathrm{cap}\le(\sqrt{\lvert\Lambda\cap R\rvert/N}+\sqrt{M_LF/\eta})^2$ for every family.
  - **Cor 2.3:** private fraction $\ge\eta$ for all pieces gives $\mathrm{cap}\le MF/\eta$; sharp on 32/31.
  - **Thm 3.1:** pairwise support intersections of dimension $\le t$ give $\chi_\delta=\Omega_k(n^k/(t+\log n)^k)$, for pieces of any dimension, any phases and any overlap graph. That is superquadratic for $t\le n^{1-2/k-\epsilon}$.
  - **Thm 4.4:** common-support clusters with overlaps $\le2^{-(\sigma-r)/2}$ capture $\le2^{1+r/2}pF$. That is linear on the layer, against $p^2$ on flats.
  - **Cor 6.2, Kraft criterion:** $\sum_{l\ne j}2^{-\mathrm{codim}}\le1-\eta$ gives $G\succeq\eta I$. This closes drifting chains and webs with intersections of codimension $\ge\log_2(2\Delta)$ at every scale.
  - **Lemma 6.3 / Thm 6.4, agreement lemma:** cancellation requires constant relative phase. With no triple points and no agreeing pairs, $\mathrm{cap}\le3.41MF$.
  - **Thm 6.1, anatomy of a counterexample:** it must contain pieces of dimension $\ge c_knM^{-1/k}$, covering a constant fraction of the layer, with more than half of each support triply covered or in phase-agreeing overlaps.
- **04 Conj 3.2 is equivalent to round 21's CCP for relatively nondegenerate pieces (Prop 7.1).** So it is the old core. The layer needs only the weak form $N^a2^{-\epsilon d}$, and only for $N\ge d/6$ with large radicals.
- **Residual, now concrete:** high-dimensional pieces Kraft-covered by phase-agreeing near-duplicates or by triply covered regions.
- **Two attacks:**
  1. **Phase-consistent webs**, a phase-free inclusion–exclusion problem on flat arrangements: can the span of $M$ high-dimensional flat indicators give $f$ with $\lVert f\vert_\Lambda\rVert_1^2\gg M\rho\lVert f\rVert_2^2$?
  2. A $\mu$-piece version of the agreement lemma.

## Route 02 (adversary zoo), hand-back
- **Answer to the central question (Plausible, across all families tested):** amplification exponent $a=1$ at $k=3$ and $k=5$. The best constants are $\mathrm{cap}/(MF)=16/15$ ($k=3$) and $1$ ($k=5$). Kerdock-type amplification does not transplant: round 21's $N^2$ is measured against per-dimension fidelity, not the global $F$.
- **Verified: new exact tile, efficiency 14 at $k=3$.**
  - The sieve pair on a 7-set is $\tfrac12(1+i\cdot i^{\lvert x\rvert})$ on the odd coset. It gives all 35 triples plus junk at $1^7$.
  - Two 7-sets sharing $\le2$ points, plus one line state cancelling both junk points, give 5 terms for 70 triples.
  - With $S(3,7,n)$ designs, $\chi(D^n_3)\le\tfrac1{14}\binom n3(1+o(1))$; the paper had $\tfrac1{12}$. Also $c^\ast_5\le19/1680$ (not checked).
- **Plausible (arithmetic checked):** the sieve pair on a 10-set gives $\mathrm{cap}/(MF)=16/15$, refuting $\mathrm{cap}_M\le MF$ at odd $k$ by a new mechanism. It assumes $\rho(\Lambda_3)=\binom{10}3^2/2^9=28.125$ (parity subcube optimal; proved only for $n\le8$).
- **Plausible, needs referee:**
  - Fourier clusters: $\gamma\le\min(\rho N^2,D(d),D(d)^2N^22^{-d})$.
  - Private-mass lemma: $\mathrm{cap}\le\sum_jF_j/\pi_j$, equivalently $\lambda_{\min}(G)\ge\min_j\pi_j$, with no conditioning hypothesis. It closes sliding windows, drifting chains with steps of codimension $\ge2$, and fat paths.
  - Hull reduction, conditional on 04 Conj 3.2.
- **Residual: "drifting covers"**, i.e. polynomial-dimensional flats each almost covered by about $2^c$ neighbours at codimension $c\approx\log M$, with the hull drifting. No construction is known.
- Conj 6.8: $\mathrm{cap}_M\le C_kMF$ with $C_3\ge16/15$.
- **Suggested calibration:** test every argument at $k=1$ first. Is $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$? It appears open.

## Route 05 ($k=5$: junk-priced coverage and layer-relative straightening), hand-back
- **Information-set lemma, independent rediscovery of 04 Lemma 2.1 (Verified).** Polynomial dimension–coverage: $n^{2+5\epsilon}$ at $k=5$ for all terms of dimension $\le n^{3/5-\epsilon}$, at constant $\delta$ (Verified; same argument as 04 Cor 2.2).
- **Observation (Plausible, straightforward):** every known adversary lives in dimension $O(\log n)$: tensor towers, path basis, plane chains, short nested chains, $O(\log n)$-dimensional Kerdock. So none of them counters the Dicke bound. The $\beta^\ast\ge1.0458$ tower caps the $\Lambda^+$ method, not the problem.
- **Plausible, needs referee:**
  - amplitude-priced deletion of high terms;
  - the junk dichotomy (exponential $\ell_1$ in the high part, or a polynomial-norm low part whose junk the high part cancels);
  - angle-priced coverage $M\pi_k(T)\ge N[((1-\delta)/(1+\delta))^2(1-\cos\theta(V_L,V_H))-\mathrm{cap}(V_H)]$, with $\mathrm{cap}(V_H)$ small for fattenings and for high parts conditioned $\ge2^{-n^s}$.
- **Plausible:** the layer-weighted straightened inequality $\chi_\delta\ge((1-\delta)/(1+\delta))^2\binom nk\,\mu^+(V)$, which contains the paper's straightening theorem. The tower exponent drops to $0.2177$ for $V_\ast$. Fattening shows universal $\Lambda^+$ stays Bravyi–Gosset-hard.
- **Open cores:**
  1. target-relative capture for high-dimensional spans, $\mathrm{poly}(M)\,\omega_k(T)$;
  2. the band: dimension $(T,T+O(\log M)]$ cancelling junk of dimension $\le T$ (round 21 route 47 §4.4, now at polynomial scales).
- **Computation requested:** $\lambda_{\min}$ of the integral Gram $M_V$ of the paper's rigid 3-dimensional subspace, which decides whether the $\mu$ route has any known obstruction. Forwarded to 01.
