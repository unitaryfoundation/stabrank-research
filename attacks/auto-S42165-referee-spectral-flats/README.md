# Claim: referee OAI26 Theorem 1.2, existence of spectral flats (S42165)

Agent D, 2026-12-02. Card ids reserved: S42166 to S42199 (rest of agent D's block S42160-S42199).
Stacked on claim pull request 26 (branch `auto/S41801-referee-oai26-prices`), which adds S42165;
this branch merged that branch and should be read after it.

## Card

- S42165: for every $D\ge1$ there is a spectral flat of dimension $D$ over $\mathbb C$ (preprint
  Theorem 1.2, "Existence of spectral flats", OpenAI, "Euclidean geometry in the asymptotic
  spectrum of tensors", github.com/openai/math commit 3344da5, November 24, 2026).

## Why

S42165 is the one unrefereed input left under S41801 and S41562, and through them under the
whole explicit-exponent chain of S41810 (S41802-S41823, the record S41816, S42163/S42164) and
Liu-Zhou's $c_T>0$ (S41565-S41570). Refereeing it makes that chain refereed end to end. A Gap
is also a result: it names exactly what the $c_T$ chain rests on.

## Method

1. Map Parts II-III and Section 4 of the preprint (about 4,100 lines of LaTeX): the statement
   of each section's main result, what it uses, and how `diagonal.tex` assembles the
   contradiction. Decide whether the crossing appendix's citations of recent unrefereed work
   (\cite{Anthropic}, Hexagon 2610.00577, a claimed $2^{o(n)}$ 3-SAT algorithm; \cite{Khoruzhii},
   November 2026) carry weight in the proof.
2. Fresh-context referees, one per unit of the map, each given its section, the statements it
   may assume, and the card, never my opinion. A unit that rests on an external unrefereed
   claim is carded as a conditional (reduction) instead of being called refereed.
3. S42165 becomes `refereed` only if every unit is Correct. Otherwise the gap is recorded in
   History, and the conditional structure gets new cards from the reserved block.

## Log

- 2026-12-02: claim opened (draft pull request 31). Map agent started, writing `00-map-flats.md`.
  Next: read the map, decide the units, launch referees.
- 2026-12-02: map done (`00-map-flats.md`; line numbers approximate, labels reliable). Findings:
  - Route: if Thm 1.2 fails, Lemma 7.1 gives a finite prime field $F$ with a largest flat
    dimension $k\ge1$ and a uniformly excluded $(k+1)$-cube. Compressor branch (port graphs,
    motifs, compressor, exact descent) and routing branch (protocol, cheap tags) meet in
    `thm:collapse`; `lem:lens` + `lem:trace` give $H(Z-\widehat Z)<H(I)$ and the controller
    forces $Z-\widehat Z=I$: contradiction. Char 0 (so $\mathbb C$) via a mod-$p$ limit over
    $\mathbb Q$ and Lemma 2.3. Secs 5-6 are not used for Thm 1.2.
  - \cite{Anthropic}, \cite{Khoruzhii}, \cite{falseeth}, \cite{nine}: credit or related work
    only; Thm 4.1 is proved in full in the crossing appendix. Thm 4.1 is load-bearing only
    through Lemma 4.2 -> Thm 4.3 (CAT(0)), used in both branches. Referees must confirm.
  - Steps the map flags as asserted: signs and unimodularity in the crossing appendix; the
    25/27 step of `lem:motif` (31/16); the pin/star bound of Sec 8; existence of samplers.
  - No shorter route for $\mathbb C$ or for dimension 2.
- 2026-12-02: wave 1 of referees launched (fresh context, LaTeX read verbatim in the browser
  pane): U1 crossing, U2 curvature + filling, U3 Secs 7-8, U4 port graphs, U5a motifs +
  shrink/refresh, U5b compressor iteration + descriptors (files 01-06). Wave 2 still to do:
  U6 exact descent, U7a/U7b protocol, U8 width, U9 amortized simulation, U10 diagonal + trace.
- 2026-12-02: U5b (`06-referee-S42165-U5b.md`): Correct (recursion, unrolling, field lengths,
  descriptors at $O(P\log^2n)$; six minor/expository notes). Wave 2 launched: U6, U7a, U7b,
  U8, U9, U10 (files 07-12).
- 2026-12-02: U1 (`01-referee-S42165-U1.md`): Correct. Thm 4.1 redone in full (Wick signs,
  $C_{IJ}=\pm\det[\binom{i+j}{i}]$, unimodularity via $M=PP^{\mathsf T}$ and Cauchy-Binet,
  $\log_2D(H)\sim c\sqrt H$ with $c=\pi/(\sqrt3\ln2)$), integral over $\mathbb Z$, hand checks.
  \cite{Anthropic}, \cite{Khoruzhii} attribution only: Thm 1.2 does not rest on the 3-SAT claim.
- 2026-12-02: U2 (`02-referee-S42165-U2.md`): Correct. Lemma 4.2, Thm 4.3 (sector map,
  dyadic CN), Lemma 4.4 with equality, `eq:cur-quad`, rectangle and cube filling recomputed;
  six expository notes (dyadic step and cube induction written out; BH I.5.53 for geodesic
  ultralimits).
- 2026-12-02: U4 (`04-referee-S42165-U4.md`): Correct. Grassmann gap, equality case gives the
  $(k+1)$-cube corners (exactly what cube exclusion forbids), uniform $\eta$ by compactness,
  sparse matrices, one-map lazy-walk bound ($C_0=48$), amplification ($C_1=36$). RVW and
  Mendel-Naor attribution only. Minor notes only.
- 2026-12-02: U3 (`03-referee-S42165-U3.md`): Correct. Lemma 7.1 char 0 filled in (scales in
  $[\operatorname{diam}S,L]$, values $\le\prod n_j$, diagonal subsequence, limit spectral point
  over $\mathbb Q$, then Lemma 2.3 to $\mathbb C$); cube exclusion uniform; pin/star bound and
  `lem:substitution` written out. Note for later units: over $\mathbb F_2$ a closed wire is $2=0$.
- 2026-12-02: U5a (`05-referee-S42165-U5a.md`): Correct. `lem:motif` redone (coefficients sum
  to $31/12$ per group, masses $4/3$; Cauchy-Schwarz constant exactly $25/27$ with slack);
  strict spectral comparison used under its exact hypothesis in `thm:conversion`; shrink
  $\rho=H'/(2(1-\delta_0))<1$, refresh $C_*=d_0+2H'$; slot counts $Q=3K/4$, $dQ$ per role.
  Wave 1 complete: U1-U5b all Correct.
- 2026-12-02: U9 (`11-referee-S42165-U9.md`): Correct. Lens telescoping exact ($2R$ per rail,
  $C_k=18(k-1)$, uses $R\ge 6g+2$ implied by $R\ge8g$); `lem:reuse` with explicit
  $R=\lceil 8g+4C_kEg^2/D\rceil=V^{o(1)}$; `thm:collapse` constants check with slack $w^{a/4}$, $w^3$.
- 2026-12-02: U7b (`09-referee-S42165-U7b.md`): Correct. `lem:subdivision`, samplers (miss bound
  filled in), `lem:protocol-local` (orthogonal axes by the midpoint inequality, BH II.2.14
  splitting into $\mathbb R^k\times Y$, cube exclusion makes $Y$ a point), altimeter tail,
  gain and probe fee. `lem:tag-shorter` is in width.tex (covered by U8), not in two.tex.
- 2026-12-02: U6 (`07-referee-S42165-U6.md`): Correct. Columnsort lifting with counts, sort/lookup
  cost via one Tag call, stacking ($d=h^{O(1)}$, stronger than stated), choice of $a<0.02$ not
  circular, wire matching, hardwired table of $\le\sqrt N$ rows, exactness for $G^{\otimes d}$.
  Routine fill-ins: enable bit for unselected templates, pinned zero padding, 0/1 principle.
- 2026-12-02: U10 (`12-referee-S42165-U10.md`): Correct. All asymptotic conditions satisfiable in
  the order $A,m,Q,D_*,P,X,B,g,R,\ell,U,s,a$ (explicit $g=\lceil(B/P)2^{\sqrt w}\rceil$,
  $R=\max(8g,Eg^22^{\sqrt w}/D)$); $H(Z(a)-\widehat Z(a))<2RE=H(I)$ from `lem:lens`;
  $Z(a)=\widehat Z(a)+I$ exactly over $F$; `lem:trace` proved; passage to $\mathbb C$ via Lemma 7.1.
  Note: the per-map cost $(1+M_0)w^{O(1)}$ used in the appendix follows from the proof of
  `thm:conversion`, not its statement.
- 2026-12-02: U7a (`08-referee-S42165-U7a.md`): Correct. Potential argument line by line (box
  optimality, stock cap, failed-test identity via strict comparison with $C(b_0)$ copies and
  histogram selector, rounds with $O(\alpha^2)$ remainder, half-reserve feed, final $S\le6<10$).
  Its Issue 1 (activation hypothesis must hold along subsequences, uniformly in $w$ and the
  permutation) is met by U7b's verification, whose lower bound $cW^{-4}/(64kN)$ depends only on
  fixed parameters (file 09, "Assembly"). Remaining: U8.
- 2026-12-02: U8 (`10-referee-S42165-U8.md`): Correct. Width and compaction: amplification gap
  $sD/(2h)$, compaction, the packing bound forces $r_*=0$, gap $2^h2^{-C(\log 2h)^2}$;
  `lem:tag-shorter` checked here. All twelve units Correct. The Sec 2 inputs of Thm 1.2 (Lemma
  2.3 field comparison, Sec 2.4 limits of spectral spaces) were checked Correct in pull request
  26, file `auto-S41801-referee-oai26-prices/01-referee-S41563.md`, Secs 3 and 5.
- 2026-12-02: interface referee launched (fresh context, file 13): coverage of the whole route
  by the twelve units, and every result one unit assumed matched against the form another unit
  proved. S42165 becomes `refereed` only if it returns Correct.
- 2026-12-02: interface referee (`13-referee-S42165-interfaces.md`): Correct. Every route piece
  from intro.tex to the end of the proof of `thm:flats` is covered; Secs 5-6 are cited only in
  the completion of Thm 1.1, after the proof of Thm 1.2 ends. All 35 cross-unit inputs match.
  Three are supplied by checked proofs, not statements (expository): the linear per-map cost of
  `thm:conversion`, the subsequence reading of `eq:protocol-activation`, the reserved lane
  coordinates of `thm:compressor`. No closed-wire problem over $\mathbb F_2$. Field route to
  $\mathbb C$ confirmed. S42165 set to `refereed`. Result: the $c_T$ chain under S41801/S41562
  no longer rests on an unrefereed input from OAI26.
