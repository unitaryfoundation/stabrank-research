# auto-S41810: triorthogonal completion of good codes

Agent D (parallel run of 2026-12-02). Card id block reserved: S42160 to S42199.

## Card

S41810 (goal): prove $c_T\ge 7/500$ for the exact stabilizer rank of $T^{\otimes n}$.
Best carded: $c_T>0.0134620017$ (S41816). S41817 caps RM(2,7) punctured glue below 0.0135
and compressed RM(2,8) below 0.013446.

## Why this card, and what is different from the Attempts

The three attempts on S41810 (round 66) all stay inside one code family (RM(2,7),
RM(2,8)) or change the magic seed (CCZ, CS, Ramond). None asks what the rate formula
S41807/S41813 gives for the best *unstructured* code, nor how much magic it costs to
make an arbitrary code usable. Observation (to be checked): in S41804 the only role of
the code's 8-divisibility / mod-2 triorthogonality is to make the leftover phase
$z\mapsto\omega^{|z|}$ on the parity word Clifford. An arbitrary code $H$ can be used if
extra $T$ gates on linear forms of the information bits cancel the non-Clifford part of
that phase. So the cost of a code is $2K+L+L'$ with $L'$ the T-count of the diagonal
$\omega^{-|G^Ta|}$ modulo Cliffords (a punctured-RM decoding distance, Amy-Mosca).
Equivalently: a triorthogonal code with zero-weight coordinates ($b_i=0$).

Method: (1) compute the random-code ceiling of the rate formula as a function of the
weights; (2) look for codes whose weighted enumerator is close to random and whose
triorthogonal completion is cheap (small extra columns), beyond RM(2,7).

## Log

- 2026-12-02 Random code with uniform weight $B$ in S41807 (cost $2B+1$, ignoring
  triorthogonality): best $c=0.0141446$ at $B=3$, $u\approx0.605$. Doubled random code
  (cost $2B+2$, always triorthogonal): best $0.012445$ at $B=4$. So 0.014 sits just
  under the unstructured ceiling at $B=3$; the gap from S41816 is the price of structure.
- 2026-12-02 **Pre-empted.** Round 66 already did the completion idea: line 03 Thm 1 (general
  Z-checked encodings, exact condition $Z^{\star2}\subseteq(Z+V)^\perp$), line 02 Thm 5
  ($b_i=0$ padding and AND-gadget completion, +1 dimension per 4 T), and the universal
  ceilings 0.01414467 (disjoint odd groups, any code) and 0.016342 (all Z-checked). None of
  these ceilings is carded (`git grep` on cards finds no 0.01634 / 0.014144). To reach 0.014
  in the disjoint layout a code must be within 1% of the uncoded ceiling; a barrier below
  0.014 would need a coding-theory theorem on binary codes with $C^{\star2}\subseteq C^\perp$
  and near-GV weighted enumerators. MacWilliams + dimension counting alone gives only
  $I\le L-\dim C^{\star2}$ (checked: trivial).
- Geometry variations (R^d, q-ary, other 4-leg operators, N copies) were closed by round 66
  lines 05, 06, 07, 10 (files removed, summaries in round66 README).
- Next: the Ramond/Dicke route (S41821, S41822). It needs $\tau_{\mathrm{Dicke}_2}<1.6417$;
  current 4. Idea to test: the crossing identity is a sum over Dicke weights $q$; if the
  $q$-dependence can be reweighted by local maps, $T^{\otimes K}=\sum_q\omega^q\delta_{K,q}$
  (1 T per qubit) could replace the Dicke slice. Must read line 21 Thm 2.1 to see which
  party holds the indicator string $S$.
- 2026-12-02 Read line 21 Thm 1.1/2.1. The Clifford building the witness is diagonal on the
  Dicke register $C_2$, so a diagonal local filter on $C_2$ can reweight or delete weights.
  Consequence (01-ball-cover-reduction.md, cards S42160 proved, S42161 question, S42162
  reduction into S41810): any state nonzero on the Hamming ball of radius $t_K\approx0.197K$
  with support at most $2^{0.7166K}$ works in place of the Dicke slice. $T^{\otimes K}$ itself
  fails only because its support is everything: the reduced state of $C_2$ is
  $\mathrm{diag}|\psi(x)|^2$, so support size is what the cap sees (checked: with full support
  the gain $1.97(e_1\cdot A)+e_2\cdot B$ is below the cap $2|A|+|B|$).
- Literature (2026-12-02, web): "T-count Dicke state preparation Hamming weight threshold" finds
  only general T-count state preparation (Gosset-Kothari-Wu 2411.04790, sparse-state 2608.00414);
  "multiplicative complexity threshold" finds Boyar-Peralta (Hamming weight MC $n-H(n)$, symmetric
  functions TCS 2008). Nothing on ball-cover states or on S42160's relaxation.
- On S42161: AND-based comparators cost $4\cdot\mathrm{MC}$, and MC of a threshold function is at
  least $\deg-1$, so AND circuits stay above about $2K$; beating $1.6415K$ needs non-AND support
  shaping. Rank cannot close it: closing needs $\chi\ge2^{0.6505K}$ for every ball cover
  (via $c_T\le0.3963$), far beyond known lower bounds.
- Next: two fresh referees on S42160/S42162 (running); then attack S42161 (upper bound below 4K, or a
  lower bound on $T$-cost of support shaping that closes the route).
- 2026-12-02: referees A, B: Gap on the rounded-up constant; restated as S42163/S42164 with
  $0.02298134$. Referees C, D (files 04, 05): both Correct. Attempts lines added on S41810 and S42161.
  PR 17 marked ready as `[result]`. Claim closed; S42161 is left for a new claim.
