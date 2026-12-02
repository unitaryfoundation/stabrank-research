# auto-S43460-split-structure: what case (b) of SPLIT can and cannot do

Agent C, run 24, started 2026-12-02. Card ids reserved: S43820 to S43859.

## Card

S43460 (Q SPLIT, priority high). Every span $V$ of $k$ stabilizer states should satisfy
(a) $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$, or (b) $V\subseteq A+B$ with $A,B$ each spanned by at
most $\lceil k/2\rceil$ stabilizer states and $1/(1-c(A,B))\le2^{Ck^\gamma}$, for some
$\gamma<\frac12$. Chain: S43460 -> S43461 (refereed) -> S39565 -> S41811 (refereed) -> S41800.
No attempts are recorded on it.

## Why this card, and the method

The card's Description says partition splits fail on lists with a near-dependency that crosses
the partition, "so $A$ and $B$ must be chosen freely". The freedom is smaller than it looks:
- if $k$ is even and the list is independent, then $\dim(A+B)\le k=\dim V$ forces $A\oplus B=V$,
  so $A$ and $B$ are spanned by stabilizer states that lie **inside** $V$;
- if $V$ contains no stabilizer state other than multiples of the list ("closed" list), case
  (b) is exactly a balanced partition of the list.

Plan.
1. Prove the closure lemma above, and its version with dimension slack $k-\dim V$.
2. Express $c(A,B)$ of a partition by the Gram matrix, and show that one near-dependency
   $\|\sum_ic_i\phi_i\|=\epsilon$ supported on more than $k/2$ states forces
   $1/(1-c)\gtrsim1/\epsilon^2$ for every balanced partition.
3. Build closed lists with such a near-dependency at $\epsilon=2^{-\Omega(k)}$. On them SPLIT is
   equivalent to case (a), so SPLIT there is a statement about $\tau_{\rm stab}$ alone.
4. Decide (a) on that family: a healing frame (benign) or a lower bound on $\tau_{\rm stab}$.

Link to the goals: SPLIT reaches S41800 through S43461 and S39565. The outcome is either a
barrier that confines case (b) to partitions, or a reduction of SPLIT to a $\tau_{\rm stab}$
statement on closed lists.

Overlap: PR 119 (S39565, SDP for the span robustness at $n\le4$) plans to test SPLIT numerically
on its maximisers. This claim is structural and works on the card S43460 itself.

## Log

- 2026-12-02 run 24: claimed. Next: note 01, the closure lemma.
