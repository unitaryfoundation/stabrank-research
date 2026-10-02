# Round 21 brief (2026-09-26): the exact stabilizer rank of $D^n_2$

**User's goal.** Find the exact value of $\chi(D^n_2)$, $D^n_2=\sum_{\lvert x\rvert=2}\delta_x\in\mathbb C^{2^n}$, as was done for $D^n_1=W_n$ ($\chi(W_n)=\lceil n/2\rceil$, round 3-W).

**Hard rule: pure reasoning only.** No Python, C++, shell arithmetic or any other computation. Hand calculations written out in the log are fine. Reading repo files and (route L only) web search are fine.

**Status labels:** **Proved** (full proof written) / **Sketch** / **Conjecture** / **False**. Say explicitly when a step is a hand check vs. a proof.

## What is known (all in the repo; do not re-derive)

- Exact: $\chi(D^n_2)=2,2,3$ for $n=4,5,6$ (the mod-4 sieve $\tfrac12(\mathbf 1_A-(-1)^{e_2(x)}\mathbf 1_A)$ on the even-weight subspace is optimal for $n\le6$). $\chi(D^7_2)\in\{4,5,6\}$: $\ge4$ rests on a **computer** exclusion of rank 3; rank 4 undecided (a solver reached orbit 110/117 without finding one).
- Upper constructions: $2,2,3,6,7,8,11,14,15$ terms for $n=4..12$ (round 4-D, `attacks/round4-D/01-computation-constructions.md`). Tiling theorem: $c^\ast=\lim\chi(D^n_2)/n^2=\inf_G\chi(\Psi_G)/(2\lvert E(G)\rvert)$ over graphs $G$, $\Psi_G=\sum_{ij\in E}\delta_{e_i+e_j}$. Record tile: $K_6$ plus a pendant edge, $\chi\le3$, 16 edges, so $c^\ast\le3/32$ (`writeup/dicke/main.tex` Thm `thm:tile16`, merge family `prop:merge`).
- Rank-1 graph tiles have $\le4$ edges; rank-2 graph tiles have $\le10$ edges (equality only $K_5$), proved (`writeup/dicke/main.tex` §"Tiles of small rank", lines ~1177-1260).
- Lower bound: $\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$, so $\chi(D^n_2)\ge\lceil(n-1)/2\rceil$. Radius-2 ball class: $\chi\ge\max(\lceil n'/2\rceil,\lceil\nu/3\rceil,\lceil\Delta/2\rceil)$ ($\nu$ matching number, $\Delta$ max degree of the edge graph).
- **Reduction:** $\chi(D^n_2)\ge\chi(W_A\otimes W_B)$ for every partition (restrict to $\lvert x_A\rvert,\lvert x_B\rvert$ odd) and $\chi(D^{2m}_2)\le2\chi(D^m_2)+\chi(W_m\otimes W_m)$; so the exponent of $\chi(D^n_2)$ = exponent of $\gamma(m,m)=\chi(W_m\otimes W_m)$. Computer values $\gamma(3,3)=3$, $\gamma(3,4)=4$, $\gamma(4,4)=4$; $\gamma(a,b)\le\lceil a/2\rceil\lceil b/2\rceil$; $\gamma(a,b)\ge\lfloor(a-1)/2\rfloor+\lfloor(b-1)/2\rfloor+1$.
- Fidelity $F(D^n_2)=\tfrac{225}{32}\binom n2^{-1}$; maximisers = even-weight subcubes of 6-sets. Conjecture H on this family $\iff\chi(D^n_2)=\Theta(n^2)$.

## Tools (see `attacks/round3-W/01-restriction-linear.md`, `attacks/round4-D/REPORT.md`)

- **Lemma A (projection–separation):** $\chi(\psi)\ge\min(\lvert\mathrm{supp}_{L_0}\psi\rvert,\,1+\min_{q\notin L_0,\pm}\chi(\Pi_{\pm W_q}\psi))$. Sharp form (opus5 review): $\min_L\max_{q\in L\setminus L_0}$; Lemma A$^+$: may choose any $Q$ in the killed term's stabilizer group.
- Restrictions $x_i=\beta$, Cliffords, tensoring stabilizer states: do not increase $\chi$.
- Merging rule (round 4-D Thm 2): under $\Pi_{\epsilon Q}$ with $X$-weight 2 the Pauli-sum description merges $n-2$ pairs (edge contraction).

## Known barriers (do not walk into them)

- **One-term-per-step cap:** any argument that kills one term per Pauli projection and pays via restrictions is capped at $n/2+O(1)$ for $D^n_2$: $\Pi_{-X_jX_l}(D^m_2+\gamma\delta_0)=\tfrac12(\lvert00\rangle-\lvert11\rangle)\otimes(D^{m-2}_2+(\gamma-1)\delta_0)$ exactly (Bell-pair adversary).
- Flattenings/local invariants certify at most tensor rank (linear here). Linearity-blind (pointwise) arguments cap at $O(\log n)$ for $W$. Fibre-counting / 2-design arguments cap at $O(m)$ for $W_m\otimes W_m$. $\mathbb F_2$-shadow capped at $n/2$. Amplitude accounting reduces to conditioning of the Gram matrix; no target-independent conditioning bound exists.
- Therefore **a quadratic lower bound needs a genuinely new idea**: something that makes a single projection/restriction step cost $\Theta(n)$ terms, or a global count.

## Routes (one agent each; file `attacks/round21-D2/NN-name.md`)

1. `01-d7-exact.md` — decide $\chi(D^7_2)\in\{4,5,6\}$ (and $\chi(D^8_2)$) by hand: structure of rank-4 decompositions, restrictions to $x_7=0/1$ ($D^6_2$, $W_6$), support/flat combinatorics.
2. `02-many-terms.md` — break the $n/2$ cap: a projection–separation variant killing many terms per step / paying $\Theta(1)$ vertices per term against the Bell-pair adversary; target $\chi(D^n_2)\ge(1/2+\epsilon)n$, ideally $n-O(1)$.
3. `03-WxW.md` — lower bounds on $\gamma(a,b)=\chi(W_a\otimes W_b)$ beyond $\lfloor(a-1)/2\rfloor+\lfloor(b-1)/2\rfloor+1$; hand proofs of $\gamma(3,3)=3$, $\gamma(4,4)=4$; any multiplicativity mechanism.
4. `04-constructions.md` — upper bounds: tiles of efficiency $>16/3$, better exact decompositions for $n=7..12$, and a conjectured exact formula consistent with all lower bounds.
5. `05-rank3-tiles.md` — prove a rank-3 graph tile has $\le16$ edges (so $16/3$ is optimal at rank 3), and a bound for rank 4; general $\lvert E\rvert\le f(r)$.
6. `06-arithmetic.md` — arithmetic obstructions: amplitudes are $2^{-k/2}i^q$, targets are $0/1$; 2-adic valuations, Galois conjugation, the $\{\pm1,\pm i\}$-cancellation structure (generic weights give full rank, round 4-D Thm 3); can cancellation-counting give a super-linear bound for all-ones weights?
7. `07-recursion.md` — recursive inequalities $\chi(D^{n+c}_2)\ge\chi(D^n_2)+k$ with $k/c>1/2$, via structure of optimal decompositions (restriction to $x_n=0$ gives $D^{n-1}_2$, to $x_n=1$ gives $W_{n-1}$; both simultaneously).
8. `08-literature.md` — literature: stabilizer rank / extent / approximate rank of Dicke states, $W\otimes W$, multiplicativity; LIMDD numerics; anything giving exact values or $n^{1+\epsilon}$ lower bounds for explicit states.
9. `09-graph-rank.md` — the graph invariant $\chi(G)=\chi(\Psi_G)$: exact values for families (paths, cycles, stars, matchings, trees, $K_{2,m}$, $K_{3,m}$, complete multipartite), a graph-theoretic formula/potential, and what it predicts for $K_n$.

## Working rules for agents

- Write only to your own file. **Append in small pieces** (one Edit per entry, entries of at most ~60 lines) so nothing is lost if you are cut off. Start the file with a plan in your first minutes.
- Use the Read/Write/Edit tools only. Do not use Bash (no shell at all; this avoids permission prompts and enforces the no-computation rule).
- Math in `$...$` (Obsidian vault); no Unicode math symbols.
- End with a `## Summary` section: results with labels, what failed and why, the most promising next step.
