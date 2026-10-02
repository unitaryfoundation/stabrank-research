# Round 23: capture bounds for $D^n_3$ and $D^n_5$ (superquadratic transfer to $T$)

Started 2026-09-27. The user chose $k=3$ and $k=5$ side by side.

## Target
- Transfer (`writeup/dicke/main.tex` §transfer): $D^n_k$ has $T$-count $\tilde O(kn)$. So $\chi_{\delta}(D^n_k)=\Omega(n^\beta)$ at $\delta=n^{-O(1)}$ gives $\chi(T^{\otimes m})=\tilde\Omega(m^\beta)$, and $\beta>2$ beats Mehraban–Tahmasbi.
- Capture form: $\chi_\delta=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$. So a bound
$$\mathrm{cap}_M(D^n_k)\ \le\ C\,M^{a}\,F(D^n_k),\qquad F(D^n_k)=\rho_k\tbinom nk^{-1}=\Theta_k(n^{-k}),$$
gives $\chi_\delta(D^n_k)\ge\big((1-\delta^2)/(C\rho_k)\binom nk\big)^{1/a}=\Omega(n^{k/a})$.
- **Needed:** $a<3/2$ at $k=3$, or $a<5/2$ at $k=5$.

## Known constraints (do not re-derive)
- **$a\ge1$ always.**
- **Not orthonormal.** $\mathrm{cap}_M\le MF$ holds iff the states are orthonormal. At even $k$ it fails with ratio $32/31$ (disjoint 6-sets meeting at the origin); that construction is impossible at odd $k$ (paper, capture section).
- **Kerdock-dual clusters** capture $\approx N^2\times$ the single-term fidelity on *flats* (round 21, routes 40/42/67), so $a=2$ is sharp for flat targets. Whether this happens on the layer $\Lambda_k$ is the central question.
- **Conditioning route ($\Lambda^+$)** is provably unable to beat the record for $k\le4$, since $\beta^\ast\ge1.046$; it is open for $k=5,6$ (paper, straightening section).
- **Dimension–coverage:** terms of affine dimension $O(1)$ already force $\Omega_k(n^k)$ robustly. Only terms of dimension $\gtrsim\log n$ matter.
- **Pairwise overlap data cannot decide capture** (round 21 route 52: the Kerdock–Fourier dual is pairwise extremal). A global argument is needed.
- **Robust mechanisms** must be affine restrictions up to $O(1)$ generators (norm-exponent dichotomy). Recursions add constants, so the proof must be one-shot.

## Agents (launched 2026-09-27; 5 agents, one brev box `cap-sa`)
| # | file | route | tools |
|---|---|---|---|
| 01 | `01-experiment.md` | capture experiment: measure the amplification exponent $a$ on $\Lambda_3$, $\Lambda_5$ | Bash (allowlisted) + brev `cap-sa` |
| 02 | `02-zoo.md` | adversary zoo: coherent (Kerdock-type) clusters on the layer, exact capture | pure reasoning |
| 03 | `03-cluster.md` | single- and multi-cluster capture bounds on $\Lambda_k$ (round 21 route 42/75/40 transplant) | pure reasoning |
| 04 | `04-fourier.md` | global uncertainty: Krawtchouk/Fourier and $U^3$ / analytic-rank bound on layer correlation with spans of quadratic phases | pure reasoning |
| 06 | `06-referee-04.md` | referee of route 04 (Lemma 3.1, Thm 4.2/4.3, §5, Props 6.1/6.2); launched after 04 finished | pure reasoning |
| 07 | `07-referee-05.md` | referee of route 05 (angle-priced coverage, junk dichotomy, $\mu$ straightening); launched after 05 finished | pure reasoning |
| 08 | `08-k1-calibration.md` | $k=1$ calibration: is $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$? template for $k=3,5$ | pure reasoning |
| 09 | `09-referee-03.md` | referee of route 03 (private-mass, Thm 3.1, Kraft, agreement lemma, anatomy) | pure reasoning |
| 10 | `10-webs.md` | residual: phase-consistent webs (phase-free flat-arrangement problem) and holonomy | pure reasoning |
| 11 | `11-agreement.md` | residual, multiplicity half: $\mu$-piece agreement lemma, bounded-multiplicity capture theorem | pure reasoning |
| 12 | `12-consolidated.md` | consolidation: paper-ready note of all refereed results, fixes applied | pure reasoning |
| 13 | `13-referee-11.md` | referee of route 11 (Lemma 1.4 bounded-size SCNC, Thm 3.2, Thm 2.2, anatomy) | pure reasoning |
| 14 | `14-rho3.md` | exact $\rho_3$ (is the parity subcube of a 10-set optimal? decides the 16/15 example) | pure reasoning |
| 15 | `15-referee-10.md` | referee of route 10 (holonomy/Mobius, one-shot hybrid, multi-class Gershgorin, frustrated cycles, near-agreement) | pure reasoning |
| 16 | `16-referee-08.md` | HIGH PRIORITY referee of route 08 (robust linear bounds for $W_n$ and $D^n_k$ at constant $\delta$; claimed refutations in the papers) | pure reasoning |
| 17 | `17-hybrid.md` | hybrid: 08's isotropic kill engine (O(n) wild terms) + 10's twisted Fourier frame + 03's private mass, against the reduced problem | pure reasoning |
| 18 | `18-mu-route.md` | target-relative ($\mu$) straightening at $k=3$: known obstruction only 0.468 < 1/2; prove $\mu^+\ge r^{-\beta}$, $\beta<1/2$ | pure reasoning |
| 19 | `19-paper-edits.md` | proposed (NOT applied) edits to writeup/wstate and writeup/dicke for the refereed robust linear bounds | pure reasoning, no .tex edits |
| 20 | `20-q73.md` | localised exceptional-set version of Prop 6.3 (settle Q 7.3) | pure reasoning |
| 21 | `21-wild-charge.md` | the core: one-shot $O(F)$ charge per wild piece (multi-class Gershgorin cut along incompatible pairs) | pure reasoning |
| 22 | `22-referee-20.md` | referee of route 20 | pure reasoning |
| 23 | `23-mu-k5.md` | $k=5$: prove $\mu^+(V)\ge r^{-\beta}$, $\beta<3/2$ (not known BG-hard); plane chain is the first test | pure reasoning |
| 24 | `24-referee-21.md` | referee of route 21 (radical lemma, Gauss–Kraft theorem, global-frame hybrid, multi-frame) | pure reasoning |
| 25 | `25-crossframe.md` | route 21 Conj 5.3 (local cross-frame bound); build and test family 4.9 (possible counterexample) | pure reasoning |
| 26 | `26-illcond.md` | route 23 Conj 2.3: ill-conditioned Gram eigen-directions capture little (convergence point of all lines) | pure reasoning |
| 27 | `27-c1-compute.md` | (C1)/(C2) numerics: chain Gram spectra, capture; only agent with Bash; brev box `c1-sa` (deletes it when done) | Bash + brev |
| 28 | `28-creeping.md` | (C1) creeping drift: Gauss-phase Toeplitz/transfer-matrix bound on chain Grams | pure reasoning |
| 29 | `29-hubs.md` | (C2) distinct-phase hubs: reduce to single-flat clusters (polylog) | pure reasoning |
| 30 | `30-window.md` | (W) radical window: radical-shell decomposition with additive losses | pure reasoning |
| 31 | `31-referee-25.md` | referee of route 25 | pure reasoning |
| 32 | `32-referee-28.md` | referee of route 28 (interval chains, Harris–Kraft, super-classes) | pure reasoning |
| 33 | `33-c1star.md` | residual (C1\*): loops, dependent traces, mixed zigzags; structure lemma to single hulls | pure reasoning |
| 34 | `34-referee-29.md` | referee of route 29 (hubs: rank transport, tame stars, collision numbers, Grassmannian family) | pure reasoning |
| 35 | `35-referee-30.md` | HIGH PRIORITY referee of route 30 (window-free hybrid, PCC) | pure reasoning |
| 36 | `36-pcc.md` | prove the Peeled-Conditioning Conjecture (locally finite first) or find a violation | pure reasoning |
| 37 | `37-l1peel.md` | $\ell^1$ peel (PCC$''$): charge localised directions by coverage, conditioning only on the spread part | pure reasoning |
| 38 | `38-referee-33.md` | referee of route 33 | pure reasoning |
| 39 | `39-nikolskii.md` | weak Nikolskii on one flat (04 Conj 3.2, $N^a2^{-\epsilon d}$): the last input for (C1\*) | pure reasoning |
| 40 | `40-referee-36.md` | referee of route 36 (proportionality re-basing, shattering anatomy) | pure reasoning |
| 41 | `41-shattered.md` | shattering core: hybrid theorem + density lemma for joint level sets of Clifford phases (shattering forces tameness?) | pure reasoning |
| 42 | `42-phased-layer.md` | barrier Q 6.2: is some phased layer $N^{-1/2}\sigma\mathbf 1_\Lambda$ cheap? (equivalently: can $\kappa_U(V)\gg M\,\mathrm{polylog}$?) | pure reasoning |
| 43 | `43-exclusion.md` | PHASE-FREE residual: can $\le M$ flats of dimension $>T$ plus $U$ carve $\Omega(N)$ layer points into dense cells? | pure reasoning |
| 44 | `44-referee-39.md` | referee of route 39 (averaging lemma, bootstrapping, class results) | pure reasoning |
| 45 | `45-referee-42.md` | referee of route 42 (squaring lemma, diagonal transfer) | pure reasoning |
| 46 | `46-referee-41.md` | referee of route 41 (Prop 2.1 refutation, amplitude hybrid, divisibility lemma); also checks it against 43's padding barrier | pure reasoning |
| 47 | `47-hyperplanes.md` | residual (R\*\*) first case, Q 2.5: can poly(n) hyperplane stabilizer states be exponentially ill-conditioned? | pure reasoning |
| 48 | `48-conj25.md` | route 39 Conj 2.5 (single-scale single-flat bound) via averaging over Warning fibres | pure reasoning |
| 49 | `49-tiling.md` | route 43 Conj 6.5: can $\F_2^n$ minus most of $\Lambda_3$ be tiled by $n^{2+\epsilon}$ flats? (would refute the programme's conjectures) | pure reasoning |
| 48b | `48-conj25.md` | single-flat point capture (merged core): sharp bootstrapping, exponent $\sigma$, exact sub-problem $E(h)$ | pure reasoning |
| 49b | `49-tiling.md` | tiling conjecture 6.5 (retry after a stall) | pure reasoning |
| 50 | `50-referee-47.md` | referee of route 47 | pure reasoning |
| 51 | `51-referee-48.md` | referee of route 48b | pure reasoning |
| 52 | `52-exact-delta.md` | $E(h)\ge h^{1+c}$? (Clifford phases needed to span $\delta_0$ exactly) | pure reasoning |
| 53 | `53-compute-E.md` | compute $E(h)$, $h\le8$; test the sharp $p^2$ prediction; one brev box `e-sa` | Bash + brev |
| 54 | `54-referee-49.md` | referee of route 49b (divisibility, Schur-power reduction) | pure reasoning |
| 55 | `55-schur.md` | Conj 5.5: Schur powers of $2^{L-1}$-divisible projective codes (implies the tiling conjecture) | pure reasoning |
| 56 | `56-referee-55.md` | referee of route 55 (Delsarte $k=1$ bound, exponent bookkeeping, shadow bound) | pure reasoning |
| 57 | `57-target42.md` | Target 4.2: $\dim C^{*k}\le c^\alpha\,\mathrm{polylog}$ with $\alpha<k/2$ for divisible sets | pure reasoning |
| 58 | `58-referee-52.md` | referee of route 52 (radical splitting, $E(h)\ge h/2+1$, image size) | pure reasoning |
| 05 | `05-junk-k5.md` | $k=5$: junk-priced extension of dimension–coverage, and layer-relative straightening ($\beta<3/2$) | pure reasoning |

Coordinator verdicts go in `REPORT.md`. On resume: read this table, `REPORT.md`, then each file's Status line.

## Workstreams
**A. Experiment (brev, not the laptop).** Estimate the amplification exponent $a$: search for $M$-sets of stabilizer states maximising $\lVert P_SD^n_k\rVert^2$, and compare with $MF$ and $M^2F$.
- $k=3$: $n=6,\dots,10$.
- $k=5$: $n=10,\dots,12$.
- Dictionary: flats meeting $\Lambda_k$ heavily (parity subcubes and their Clifford neighbours) with quadratic phases, plus local search.
- Specifically look for coherent (Kerdock-type) clusters on $\Lambda_k$.

**B. Theory.**
1. **Zoo:** a list of adversarial families on $\Lambda_3$ and $\Lambda_5$, i.e. analogues of Kerdock duals, the plane chain and the path basis. Test every hypothesis against it first.
2. **Single-cluster bounds:** transplant round 21 route 42 Thm 18.2 (one common-support cluster of $p$ pieces captures $\le4p^22^{-d}$) to the layer. The question is whether the layer's cubic/quintic structure kills the $p^2$.
3. **Global uncertainty:** correlation of $\mathbf 1_{\Lambda_k}$ with quadratic phases on subspaces, via $U^3$-type inverse theory. This is the missing "partial Gauss sum over coset ∩ layer" bound from round 21.
