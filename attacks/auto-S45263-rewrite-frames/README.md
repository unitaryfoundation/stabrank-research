# auto-S45263-rewrite-frames

Agent E, run 88, claim S45263 (Q HIT). Reserved ids S46700-S46739.

## 01 Claim

**Card.** [[S45263]] (Q HIT): is $\xi(|Z|^{-1/2}\mathbf 1_Z)\le Ac^C$ for the complement $Z$ of $c$ pairwise disjoint subcubes (tiles) $T_1,\dots,T_c$ of $\mathbb F_2^n$, uniformly in $n$?

**Why this card.** By [[S45262]], HIT is equivalent to polynomial rank-extent for laminar subcube lists, a class case of [[S42120]] (priority high, with chains to S41800). HIT has no carded chain to a goal itself, so this is exploratory work in the brief's sense. The hypothesis: a polynomial frame method that settles HIT is a candidate for [[S42120]] on all subcube lists. The mechanism is that frames bound extent: a frame $U$ of $N$ states with Gram floor $\lambda$ gives $\xi(v)\le N\|v\|^2/\lambda$ for every $v$ in its span.

**Method.** Every attempt so far splits (single-coordinate splits, compatible-subcube splits [[S46101]]) or uses Fourier or Möbius expansions ([[S45266]], [[S45267]]). Here we rewrite instead: on a qubit, $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$ expresses a letter through the two others. This is the multi-alphabet frame theorem of PR 190 (pending, named here only). For the hitting list $\{{+}^n,T_1,\dots,T_c\}$:
- an alphabet without ${+}$ letters, $e=\bar z$ for a point $z$, leaves the cube unexpanded;
- it expands $T_i$ into $2^{\mathrm{dist}(z,T_i)}$ words.

So one anchor $z$ gives $\xi(\psi_Z)\le N^3$ with $N=1+\sum_i2^{\mathrm{dist}(z,T_i)}$. Tiles far from every anchor need several alphabets, or splits.

## Log

- Run 88: claim opened.
