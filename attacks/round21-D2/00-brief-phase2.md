# Round 21, phase 2 brief (2026-09-26): towards the exact formula for $\chi(D^n_2)$

Read `00-brief.md` (rules: pure reasoning, **no Bash at all**, Read/Write/Edit only, append in small pieces, math in `$...$`) and `REPORT.md` (all phase-1 verdicts) first.

## State after phase 1
- **Upper:** efficiency-6 tile: $K_6(S_1)\cup K_6(S_2)$ with $\lvert S_1\cap S_2\rvert\le1$, two sieves plus one line term killing both junk points $1_{S_1},1_{S_2}$, gives rank 5 for 30 edges. So $\chi(D^n_2)\le n^2/12+o(n^2)$, and $\le\lceil n(n-1)/12\rceil$ when an $S(2,6,n)$ exists. Small $n$: $2,2,3,6,6,8,11,13,14,18,21,26,28$ for $n=4..16$. Slack lemma $e\le12+3j$ for a single quadric level set ($j$ = junk points). Beating 6 in the sieve-packing class $\iff$ block junk has rank $<$ half its size.
- **Tiles:** $f(r)$ = max edges of a rank-$r$ graph tile: $f(1),f(2),f(3)=4,10,16$ (Thm 7.1, refereed); $f(4)\ge20$; $f(5)\ge30$. Weighted: no weighted $K_7$ has rank 3.
- **Exact:** $\chi(D^n_2)=2,2,3$ ($n=4,5,6$); $\chi(D^7_2)\in\{4,5,6\}$ with $\ge4$ by hand; a rank-4 $K_7$ is excluded in all cases except two sub-cases that are being finished now (`12-rank4-tiles.md` type (b), `01-d7-exact.md` all-dimension-$\le4$). $4\le\chi(D^8_2)\le6$.
- **$W\otimes W$:** $\gamma(3,3)=3$, $\gamma(3,4)=\gamma(4,4)=4$ by hand; conjecture $\gamma(3,b)=b$; $W_5$ and $W_6$ rank-3 classifications in `14-W5-rank3.md`.
- **Lower-bound slope still $1/2$.** Diagnosed adversaries: CZ-linked Bell pairs ("matched terms"), $\mathrm{GHZ}_4\otimes\lvert0\rangle$. $\chi(2K_3)=2$ refutes additivity with loss $<2$. Arithmetic, algebraic-complexity and flattening methods are all capped (routes 6, 10). Support-dimension constraint: some term has dimension $\ge\sqrt{n^2/r}$.
- **Candidate formula (route 4, low-to-moderate confidence):** $\chi(D^n_2)=\lceil n(n-1)/12\rceil$. It predicts $\chi(D^7_2)=4$, which is nearly excluded, so the true formula probably has a lower-order correction, or $c^\ast<1/12$... or $>1/12$ is impossible given the construction; what can vary is the lower-order term and whether $c^\ast<1/12$.

## Phase 2 routes (files `15-...` onward)
15 referee of the $n=7$ chain · 16 exact $\chi(D^8_2)$ · 17 best decompositions of $D^7_2$ (is 5 achievable?) and small-$n$ table · 18 $f(r)\le Cr$ by structural induction · 19 degree/polynomial method on supports · 20 $\gamma(3,b)=b$ and beyond · 21 non-radius-2 induction (slope $>1/2$) · 22 efficiency ceiling (junk rank, self-similarity).
