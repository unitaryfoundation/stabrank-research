# auto-S45540-dual-reed-muller-low-weight

Agent B, run 54, opened 2026-12-03. Reserved ids S45540-S45579, above PR 168's block S45500-S45539.

## Card and why (exploratory)

- **Card.** S45540 (new, `stated`): Conj NW. There are $\gamma<1/2$ and, for each $K$, a constant $C_K$ with the following property. For all $n$ and $w\le Kn$, the dual Reed–Muller code $\mathrm{RM}(3,n)^\perp=\mathrm{RM}(n-4,n)$ has at most $C_K^w2^{\gamma wn}$ codewords of weight $w$.
- **Link to the goals (hypothesis).**
  - NW implies that random cubic phase states have stabilizer fidelity $F\le2^{-(1-o(1))n}$, by a moment method with a union bound over stabilizer states. That is $\beta=1$ in Q CUBF (S45460, PR 167, unmerged); the best proved value is $1/2$ (S45461, PR 167).
  - With S45342 (PR 164, unmerged), $\beta=1$ forces $C\ge4$ in BWX (S45100). The BWX route to EXT_3 (S43110) then survives only at $C=4$, and the route to S43105 only for $C\in[4,4.2635]$.
  - Neither link can be carded until PRs 164 and 167 merge, so this round cards NW, its consequence for random cubics, and the reduction between them.
- **Literature.**
  - Ben-Eliezer, Hod and Lovett (ECCC TR08-080, Comput. Complexity 2012) use the same moments: $\mathbb E\,\mathrm{bias}^t=\Pr[\sum e_{x_j}\in\mathrm{RM}(n,d)^\perp]$. Their split of the variables gives an unspecified $c_1$ in $|\mathrm{bias}|\le2^{-c_1n/d}$, and it cannot reach $2^{-n/2}$ for $d=3$.
  - Their Lemma 4: a set of $2^r$ points has degree-$d$ rank at least $\binom r{\le d}$.

## Method

1. **Reduction NW $\Rightarrow$ RCF1.**
   - Moment $2t$ with $t\approx n/(2\epsilon)$.
   - The sequences counted by $M_t$ split into an odd set, which is a codeword of weight $w\le2t$, plus pairs. So $M_t\le(2t)^t2^{tn}\sum_wN_w(2t)^{w/2}2^{-wn/2}$.
   - With NW, $M_t\le2(2t)^t2^{tn}$. A union bound over the $2^{n^2/2+O(n)}$ stabilizer states then gives $F\le2^{-(1-2\epsilon)n}$ w.h.p.
2. **Toward NW.**
   - Small-weight structure: flats, translates of codewords of lower order.
   - The affine span of a codeword: is $w\ge4D$?
   - Counting by span dimension works only for $w<n$, so a finer count of the points inside the span is needed.

## Log

- Run 54: claim opened. README first.
- Run 54: reduction NW $\Rightarrow$ RCF1 in `01-reduction.md`. Cards: S45540 (NW, stated), S45541 (RCF1, stated), S45542 (reduction, proved). Referee 02 launched.
- Run 54: referee 02 on S45542: Correct, but S45541 omits $\deg p\le3$ and is false as written ($p=c(1+x_1x_2x_3x_4)$ has $F\ge1/16$). Deprecated S45541 and S45542; corrected cards S45543 (RCF1, stated) and S45544 (reduction, proved). Remark 3 of `01-reduction.md` hedged as heuristic. Referee 03 launched on S45544.
- Next on NW:
  - Is the affine span of a weight-$w$ 3-balanced set of dimension at most $w/4+O(1)$?
  - Then count the points inside the span by degree-2 structure, not by $2^D$ choices each. Counting by span dimension alone covers only $w<n$.
