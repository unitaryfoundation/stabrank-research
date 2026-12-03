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

- 2026-12-02 run 24: claimed (PR 123). Note `README.md#01-closure-and-partitions` proves:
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
  - Note `README.md#02-pair-closure` gives the normal form of a pair (Lemma 4) and classifies closed pairs
    (Lemma 5): a pair at overlap $2^{-j/2}$ is closed iff $j\ge3$.
  - Note `README.md#03-closed-search` (`closed_search.py`, $n\le4$, $k\le8$): closed lists exist with
    $1/\lambda_1$ up to 26 at $k=8$, each with a spread near-null vector, and their best partition
    loss is about half of $1/\lambda_1$.
  - Closedness alone does not give polynomial conditioning at small $n$. The growth rate is
    undecided.
- 2026-12-02 run 26:
  - Cards S43820 (proposition: closed lists, case (b) is a partition, crossing null vectors),
    S43821 (lemma: closed pairs), S43822 (question IN-SPAN) and S43823 (reduction IN-SPAN implies
    S42120), with note `README.md#04-in-span-frames`.
  - PR 121's lists S42820 and S43740 have frames inside their spans and are not closed, which is
    consistent with IN-SPAN.
  - Three fresh referees started, on S43820, S43821 and S43823. All three returned Correct
    (`referees.md`), and the three cards are set to refereed. Optional fixes were applied in the
    notes and Descriptions.
  - Round folded; PR marked ready.
- Still open from run 25: a closed family with $\lambda_1\le2^{-\Omega(k)}$. Candidate: blocks of 3 qubits
  with letters at overlap $2^{-3/2}$ (closed pairs), glued along a chain as in S40641 rather than
  as a tensor grid (a grid gives only $\lambda_1=(1-2^{-3/2})^{\log_2k}$). If the family is closed
  and spread, then by Corollary 2 SPLIT on it is case (a) alone; then test (a) through a superspace
  frame.

# 01-closure-and-partitions

## 01 Closure lemma and partition angles

Agent C, run 24, 2026-12-02.

Notation. $\phi_1,\dots,\phi_k$ are unit stabilizer states on $n$ qubits, $\Phi=[\phi_1\cdots\phi_k]$,
$G=\Phi^*\Phi$ their Gram matrix, $V=\mathrm{span}\{\phi_i\}$. For $I\subseteq[k]$, $V_I$ is the span of
$\phi_i$, $i\in I$, and $z_I$ is the restriction of $z\in\mathbb C^k$ to $I$. $c(A,B)$ is the
Friedrichs cosine of the card. Call the list *closed* if every stabilizer state lying in $V$ is a
scalar multiple of some $\phi_i$.

### Lemma 1 (dimension slack)

Let $s=2\lceil k/2\rceil-\dim V\ge0$. If $V\subseteq A+B$ with $A,B$ each spanned by at most
$\lceil k/2\rceil$ vectors, then $\dim(A\cap B)+(\dim(A+B)-\dim V)\le s$.

*Proof.* $\dim A+\dim B=\dim(A+B)+\dim(A\cap B)$ and $\dim A+\dim B\le2\lceil k/2\rceil=\dim V+s$. $\square$

**Corollary 1 (closed lists).** Let $k$ be even, the list independent and closed. Then case (b) of
S43460 holds for $V$ with loss $L$ if and only if there is $I\subseteq[k]$ with $|I|=k/2$ and
$1/(1-c(V_I,V_{I^c}))\le L$.

*Proof.* Here $s=0$, so $A\cap B=0$ and $A+B=V$; in particular $A,B\subseteq V$ and
$\dim A=\dim B=k/2$. So $A$ is spanned by exactly $k/2$ independent stabilizer states, each lying in
$V$, hence each a multiple of a list element; the same holds for $B$. Two of these $k$ list elements
coincide only if $A\cap B\ne0$ or a spanning set is dependent, so they are $k$ distinct elements,
that is, all of them, split as $I\sqcup I^c$ with $A=V_I$, $B=V_{I^c}$. The converse is immediate. $\square$

So on closed lists the freedom in choosing $A$ and $B$ is only the choice of a balanced partition.

### Lemma 2 (angle of a partition)

For subspaces with $A\cap B=0$, not both zero,
$$1-c(A,B)=\min_{a\in A,\,b\in B,\,(a,b)\ne0}\frac{\|a+b\|^2}{\|a\|^2+\|b\|^2}.$$

*Proof.* Here $P_{A\cap B}=0$ and $c=\max|\langle a,b\rangle|$ over unit $a\in A$, $b\in B$.
Then $\|a+b\|^2\ge\|a\|^2+\|b\|^2-2c\|a\|\|b\|\ge(1-c)(\|a\|^2+\|b\|^2)$. Equality: take unit
maximisers and rotate the phase of $b$ so that $\langle a,b\rangle=-c$; the ratio is $(2-2c)/2$. $\square$

### Lemma 3 (a near-null vector crossing every cut)

Let $\lambda_1\le\lambda_2\le\dots$ be the eigenvalues of $G$, $z$ a unit eigenvector for $\lambda_1$,
and $\mu=\lambda_2$. For every $I$ with $V_I\cap V_{I^c}=0$,
$$1-c(V_I,V_{I^c})\ \le\ \frac{\lambda_1}{2\mu\,\|z_I\|^2\,\|z_{I^c}\|^2}.$$

*Proof.* Put $a=\Phi_Iz_I$, $b=\Phi_{I^c}z_{I^c}$, so $a+b=\Phi z$ and $\|a+b\|^2=\lambda_1$. For $x$
supported on $I$, expanding in eigenvectors, $\|\Phi x\|^2\ge\mu(\|x\|^2-|\langle z,x\rangle|^2)$, and
$|\langle z,x\rangle|^2=|\langle z_I,x\rangle|^2\le\|z_I\|^2\|x\|^2$. With $x=z_I$ this gives
$\|a\|^2\ge\mu\|z_I\|^2(1-\|z_I\|^2)=\mu\|z_I\|^2\|z_{I^c}\|^2$, and likewise for $b$. Lemma 2. $\square$

**Corollary 2.** Let $k$ be even and the list independent and closed. Suppose every $I$ with
$|I|=k/2$ has $\theta\le\|z_I\|^2\le1-\theta$. Then every instance of case (b) for $V$ has loss
$1/(1-c)\ge2\mu\theta(1-\theta)/\lambda_1$. In particular, if $\lambda_1\le2^{-k^{1/2}}$ while
$\mu\theta(1-\theta)\ge k^{-O(1)}$, case (b) fails at every $\gamma<\frac12$ for all large $k$,
and SPLIT for such $V$ is case (a), $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$, alone. (In Lemma 3,
$\mu=0$ forces $\lambda_1=0$, which happens only for dependent lists; the bound is then read as
$+\infty$.)

### What this says

- The card's remark that $A$, $B$ "must be chosen freely" is right only for lists that are
  dependent, of odd length, or not closed. For independent closed lists of even length, (b) is a
  partition split, and a spread near-null vector of the Gram matrix rules it out.
- By S40887, $\tau_{\rm stab}(V)\ge\xi(v)/\|v\|^2$ for $v\in V$, so (a) fails on $V$ only if
  $\tau_{\rm stab}$ exceeds the extent of every vector of $V$ by $2^{k^{1/2}}$, or EXT fails.

Next: is there a closed independent list with a spread near-null vector at
$\lambda_1\le2^{-k^{1/2}}$ and $\mu\ge k^{-O(1)}$? If none exists, (b) via partitions suffices on
closed lists; if one exists, decide (a) on it.

# 02-pair-closure

## 02 Which pairs are closed

Agent C, run 25, 2026-12-02.

### Lemma 4 (normal form of a pair)

Let $\phi_1,\phi_2$ be stabilizer states on $n$ qubits with $|\langle\phi_1|\phi_2\rangle|=2^{-j/2}$,
$0\le j\le n$. There is a Clifford $U$ and a phase $\omega$ with $U\phi_1=|0^n\rangle$ and
$U\phi_2=\omega\,|{+}^j\rangle|0^{n-j}\rangle$.

*Proof.*
1. Take a Clifford $U_0$ with $U_0\phi_1=|0^n\rangle$. Then $\psi=U_0\phi_2$ is a stabilizer state.
   Its amplitudes have modulus $|S|^{-1/2}$ on its support $S$, which is an affine subspace.
2. $|\langle0^n|\psi\rangle|=2^{-j/2}\ne0$, so $0\in S$. Hence $S$ is a linear subspace of size $2^j$.
3. A CNOT circuit $U_1$ fixes $|0^n\rangle$ and maps $S$ to $\mathbb F_2^j\times\{0\}$.
4. Now $U_1\psi=\omega2^{-j/2}\sum_{x\in\mathbb F_2^j}i^{L(x)}|x\rangle|0^{n-j}\rangle$ with $L(0)=0$ and
   $L(x)=\sum_ia_ix_i+2\sum_{i<l}b_{il}x_ix_l\bmod4$, with $a_i\in\mathbb Z_4$ and
   $b_{il}\in\{0,1\}$. This is the standard form of the phases of a
   stabilizer state on its support (Dehaene and De Moor).
5. The diagonal Clifford $D=\prod_iS_i^{-a_i}\prod_{i<l}CZ_{il}^{b_{il}}$ fixes $|0^n\rangle$ and
   removes the phases. So $U=DU_1U_0$ works. $\square$

### Lemma 5 (closed pairs)

With $\phi_1,\phi_2$ as in Lemma 4 and $j\ge1$, the plane $\mathrm{span}\{\phi_1,\phi_2\}$ contains a
stabilizer state that is not a multiple of $\phi_1$ or $\phi_2$ if and only if $j\in\{1,2\}$. There
are 4 such rays for $j=1$ and 1 for $j=2$.

*Proof.* By Lemma 4 we may take $\phi_1=|0^j\rangle$ and $\phi_2=|{+}^j\rangle$, the last $n-j$ qubits
being $|0\rangle$ throughout. A vector $v\otimes|0^{n-j}\rangle$ is a stabilizer state iff $v$ is,
so it suffices to work on $j$ qubits. Let $v=a|0^j\rangle+b|{+}^j\rangle$ with $a,b\ne0$ and put
$\beta=b2^{-j/2}$. Then $v$ has amplitude $a+\beta$ at $0$ and $\beta$ at the other $2^j-1$ strings.
- If $a+\beta=0$, the support has size $2^j-1$. That is a power of 2 only for $j=1$, giving $|1\rangle$.
- Otherwise the support is all of $\mathbb F_2^j$. The moduli must be equal, so $a+\beta=\eta\beta$
  with $|\eta|=1$ and $\eta\ne1$. The phase pattern is $\eta$ at $0$ and $1$ elsewhere.
  - $j=1$: $\eta\in\{-1,i,-i\}$, three rays.
  - $j\ge2$: the phases of a full-support stabilizer state are $i^{L(x)}$ up to a constant, with
    $L$ as in Lemma 4 step 4. So $\eta=i^e$ with $e\in\{1,2,3\}$, and after fixing the constant,
    $L(0)=0$ and $L(x)\equiv-e$ for every $x\ne0$.
    - At $e_i$: $a_i\equiv-e$.
    - At $e_i+e_l$: $a_i+a_l+2b_{il}\equiv-e$, so $2b_{il}\equiv e\pmod4$. Hence $e=2$, $b_{il}=1$
      and $a_i=2$.
    - For $j\ge3$, at $e_1+e_2+e_3$: $L=3\cdot2+3\cdot2\equiv0\not\equiv-2$. No ray.
    - At $j=2$ the constraints are consistent: $L=2x_1+2x_2+2x_1x_2$ takes the values $0,2,2,2$. It
      gives the state $(|00\rangle-|01\rangle-|10\rangle-|11\rangle)/2$.

Hence there is one ray at $j=2$, none at $j\ge3$, and four at $j=1$. $\square$

**Corollary 3.** In a closed list, every two states are orthogonal or have overlap modulus at most
$2^{-3/2}$. Gershgorin then gives $\lambda_{\min}(G)\ge1-(k-1)2^{-3/2}$, which is useful only for
$k\le3$. The $n=3$ search below agrees: the best closed pair has $\lambda_1=1-2^{-3/2}$.

# 03-closed-search

## 03 Small-n search for ill-conditioned closed lists

Agent C, run 25, 2026-12-02. Script `closed_search.py` (args `n k_min k_max starts steps seed`).

### What it does

1. Enumerates every stabilizer state on $n$ qubits: 1080 for $n=3$, 36720 for $n=4$.
2. For each $k$, a local search swaps one list element at a time and minimises $\lambda_1(G)$. It runs
   once over closed lists (no extra stabilizer ray in $V$, tested by $\|P_Vs\|^2>1-10^{-8}$) and once
   over all independent lists.
3. For the best list it reports:
   - $\lambda_2$;
   - the spread $\theta$, the least $z$-mass on $k/2$ coordinates;
   - the number of extra rays;
   - for even $k$, the least partition loss $\min_I1/(1-c(V_I,V_{I^c}))$ over balanced partitions.

Runs: `3 2 6 10 200 1` and `4 2 8 8 400 2` through `scripts/run_capped.py`. Peak RSS was 0.04 and
0.10 GiB.

### Results at $n=4$ (heuristic: best found, not certified optima)

| $k$ | closed $1/\lambda_1$ | closed best partition loss | non-closed $1/\lambda_1$ | extra rays |
|---|---|---|---|---|
| 2 | 1.547 | 1.547 | 3.414 | 4 |
| 3 | 3.155 | - | 7.464 | 12 |
| 4 | 4.920 | 3.234 | 12.07 | 20 |
| 5 | 8.133 | - | 14.14 | 18 |
| 6 | 11.55 | 6.692 | 19.34 | 12 |
| 7 | 18.23 | - | 36.93 | 41 |
| 8 | 26.24 | 11.97 | 60.27 | 28 |

At $n=3$ the same search found non-closed lists with $1/\lambda_1=29.4$ ($k=4$) and $127.9$
($k=6$). That is well above the $n=4$ figures, so the $n=4$ search is far from optimal for
non-closed lists.

### Reading

- $k=2$: the closed optimum is $1/\lambda_1=1/(1-2^{-3/2})=1.547$ and the non-closed one is
  $1/(1-2^{-1/2})$, as Lemma 5 predicts.
- Closed lists are less ill-conditioned than non-closed ones by a factor of about 2 to 4, but they
  are still ill-conditioned. $1/\lambda_1$ grows by a factor of about 1.4 to 1.6 per added state up
  to $k=8$. The data cannot separate exponential growth from growth like $k^{2}$.
- Every closed list found has a spread near-null vector ($\theta\ge0.2$). Its best partition loss is
  within a factor of about 2.2 of $1/\lambda_1$, as Lemma 3 predicts with
  $\mu\approx0.35$ to $0.95$.
- So closedness does not by itself force good conditioning at small $n$. Whether $\lambda_1$ of
  closed lists can decay exponentially in $k$ needs a construction, since $n\le4$ caps $k\le16$.

# 04-in-span-frames

## 04 In-span frames (S43822, S43823)

Agent C, run 26, 2026-12-02.

### Question IN-SPAN (S43822)

Are there constants $A\ge1$ and $C\ge0$ such that every subspace $V$ spanned by $k\ge1$
stabilizer states (any $n$) has a basis of unit stabilizer states, each lying in $V$, with Gram
matrix of least eigenvalue at least $A^{-1}k^{-C}$?

### Reduction (S43823): IN-SPAN implies $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$

*Proof.* Let $v\ne0$ with $\chi(v)\le k$, so $v=\sum_{i\le k'}c_i\phi_i$ with $k'\le k$ stabilizer
states, and put $V=\mathrm{span}\{\phi_i\}$.
- IN-SPAN gives a basis $P$ of $V$ made of unit stabilizer states in $V$, with
  $\lambda_{\min}(G(P))\ge A^{-1}k'^{-C}\ge A^{-1}k^{-C}$.
- Take $W=V$ in the definition of $\tau_{\rm stab}$ (S40887):
  $\tau_{\rm stab}(V)\le\dim V/\lambda_{\min}(G(P))\le k\cdot Ak^C$.
- S40887 gives $\xi(v)\le\tau_{\rm stab}(V)\|v\|^2\le Ak^{C+1}\|v\|^2$. $\square$

(NORM-BASED.) The bound is a positive answer to S42120. It is also case (a) of S43460 for every
$V$, with loss $Ak^{C+1}\le2^{C'k^\gamma}$ for every $\gamma>0$.

### How IN-SPAN sits among the other questions

- **Closed lists.** If the list $\phi_1,\dots,\phi_k$ is independent and closed (note 01), its
  members are the only stabilizer rays in $V$. So the only basis of $V$ made of stabilizer states in
  $V$ is the list itself, up to phases, and IN-SPAN on $V$ says $\lambda_{\min}(G)\ge A^{-1}k^{-C}$.
- **Closed lists and SPLIT.** On closed independent lists of even length:
  - case (b) of S43460 is a partition (S43820(2));
  - a spread near-null vector rules partitions out (S43820(3));
  - so an exponentially ill-conditioned closed list with a spread null vector refutes IN-SPAN and
    leaves SPLIT on that span to case (a) through a proper superspace $W\supsetneq V$.
- **HF.** The frame conjecture HF of PR 121 (S43742, not on main) asks for a frame $U$ of
  polynomial size, with $\mathrm{span}\,U\supseteq V$. IN-SPAN is the case $U\subseteq V$,
  $|U|=\dim V$, so it is stronger. The two known exponentially ill-conditioned lists that are one
  cluster have frames inside their spans:
  - the compressed chain (S40641; frame $u_0,\dots,u_L$ of S42820);
  - $\Phi^+$ of PR 121 (S43740(5): $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$).
  Both lists are not closed: they contain pairs at overlap $2^{-1/2}$, and by S43821 such pairs have
  extra stabilizer states in their span.
- **Evidence at small $n$ (note 03).** The heuristic search at $n\le4$, $k\le8$ finds closed lists
  with $1/\lambda_{\min}$ up to $26$ at $k=8$. That is below $k^{1.6}$, so it does not contradict
  IN-SPAN.

### What a counterexample must look like

By S43821, all pairwise overlaps of a closed list are $0$ or at most $2^{-3/2}$. So it must have
exponential ill-conditioning without any pair at overlap $2^{-1/2}$ or $\frac12$. The chain
mechanism of S40641 uses edges at overlap $2^{-1/2}$ (the steps $i^{\ell_k}$). A counterexample
needs a chain mechanism with steps of overlap at most $2^{-3/2}$.
