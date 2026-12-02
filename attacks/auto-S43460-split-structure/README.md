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

- 2026-12-02 run 24: claimed (PR 123). Note `01-closure-and-partitions.md` proves:
  - Lemma 1, dimension slack;
  - Corollary 1, which reduces (b) to balanced partitions for independent closed lists of even
    length;
  - Lemma 2, the angle of a split as a minimum ratio;
  - Lemma 3 and Corollary 2: a spread near-null Gram vector forces loss
    $\ge2\mu\theta(1-\theta)/\lambda_1$ on every partition.
- Observations for the next run:
  - The known ill-conditioned lists are not closed. The compressed chain (S40641) and $\Phi^+$
    (PR 121) contain a well-conditioned stabilizer basis inside their spans.
  - Product lists with letters $|0\rangle,|+\rangle$ along a chain stay well conditioned: the
    ratio is at least about $(1-\rho^2)/(1+\rho)^2$ with $\rho=2^{-t/2}$.
- Question for run 25 (IN-SPAN): does every span of $k$ stabilizer states have a stabilizer basis
  **inside** $V$ with $\lambda_{\min}\ge k^{-O(1)}$? Equivalently for closed lists: is
  $\lambda_{\min}(G)\ge k^{-O(1)}$? A yes gives (a) with polynomial loss, so SPLIT and S42120. A
  closed list with $\lambda_{\min}\le2^{-k^{1/2}}$ and a spread null vector would make (b) useless
  there (Corollary 2).
  - Plan: search small $n$ for closed lists with small $\lambda_{\min}$, and for spans whose best
    in-span basis is badly conditioned.
- 2026-12-02 run 25:
  - Note `02-pair-closure.md` gives the normal form of a pair (Lemma 4) and classifies closed pairs
    (Lemma 5): a pair at overlap $2^{-j/2}$ is closed iff $j\ge3$.
  - Note `03-closed-search.md` (`closed_search.py`, $n\le4$, $k\le8$): closed lists exist with
    $1/\lambda_1$ up to 26 at $k=8$, each with a spread near-null vector, and their best partition
    loss is about half of $1/\lambda_1$.
  - Closedness alone does not give polynomial conditioning at small $n$. The growth rate is
    undecided.
- 2026-12-02 run 26:
  - Cards S43820 (proposition: closed lists, case (b) is a partition, crossing null vectors),
    S43821 (lemma: closed pairs), S43822 (question IN-SPAN) and S43823 (reduction IN-SPAN implies
    S42120), with note `04-in-span-frames.md`.
  - PR 121's lists S42820 and S43740 have frames inside their spans and are not closed, which is
    consistent with IN-SPAN.
  - Three fresh referees started, on S43820, S43821 and S43823.
- Still open from run 25: a closed family with $\lambda_1\le2^{-\Omega(k)}$. Candidate: blocks of 3 qubits
  with letters at overlap $2^{-3/2}$ (closed pairs), glued along a chain as in S40641 rather than
  as a tensor grid (a grid gives only $\lambda_1=(1-2^{-3/2})^{\log_2k}$). If the family is closed
  and spread, then by Corollary 2 SPLIT on it is case (a) alone; then test (a) through a superspace
  frame.
