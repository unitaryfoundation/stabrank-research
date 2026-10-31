# Referee N53

Cards S1640, S1641, S1642. Proof pointer for all three: `attacks/round30-structure/02-flat-layer-stability.md` (Sections 0, 1, 2). Verdicts written before any History or earlier referee file was read.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1640 | Correct | yes | Collision and Johnson terms of (a), the sharper (ii) at $W_\delta=\emptyset$, both forms of (b) and the $\sigma=1$ clause all rechecked; one free coordinate at $\sigma=1$ is harmless. |
| S1641 | Correct | yes | Every clause follows from the split plus S1640(a); $\delta\le1$ and $\sigma(A)\ge\epsilon d/(k^2+4)$, unwritten in the route, each check in two lines. |
| S1642 | Wrong | no | Last inequality of (2) is reversed: $\epsilon\le(k-1)!!q^{-k/2}$ gives $q\le((k-1)!!/\epsilon)^{2/k}$. At $k=12$, $q=1$, $W=[s]$: codimension $1$, sealed bound $\to1.16\ldots$. |

## 2. Clauses that stand

**S1642.** All of (1). All of (3). In (2): the limit of $\epsilon$; the bound $\le(k-1)!!\,q^{-k/2}$; "every $W$ holding a quarter meets at least $(\frac14-o(1))q$ blocks" (for $k\ge2$); "codimension $\ge(\frac14-o(1))q$". The final inequality stands only at $k=2$ (there $\epsilon\to1/q$, equality in the limit).

Replacement for the false inequality, for even $k\ge2$ and $q\ge k$: $p(q)\ge\binom q{k/2}2^{-k/2}\ge(q/4)^{k/2}/(k/2)!$, so $\epsilon_\infty\ge(k-1)!!\,(2q)^{-k/2}$ and the codimension is $\ge(\frac18-o(1))((k-1)!!/\epsilon)^{2/k}$. The sealed constant $\frac14$ returns only if $o(1)\to0$ also as $q\to\infty$, since $\epsilon_\infty\sim(k-1)!!\,q^{-k/2}$ at fixed $k$; the sealed text has $q$ fixed.

## 3. `uses` corrections

- S1640: none. S4171 enters only through the weight-nonincreasing injection of its clause 1, which the route also proves in a line.
- S1641: none.
- S1642: S1641 is listed but no clause's proof invokes it; it belongs in `related`. Nothing missing.

## 4. Notes

**S1640.** Preamble: both-free pairs already satisfy $\sim$, and $(a\,b)$ acts as $x\mapsto x+(x_a+x_b)(e_a+e_b)$, so invariance holds. (a): (i) needs $|P_j|-1\le\delta d-1$ and $\delta\le1$; if $\delta d<1$ there are no small classes. (ii): $K$ may contain a weight-1 vector when the free class is small, but two equal-weight vectors differ evenly and $K$ has no weight-2 vector, so the extension is unique, including at $m=1$. $|S|-m+1\ge|S|/m$ is right for $m\le|S|$.
Last clause of (a): $\ker$ of the block-parity map on $\mathbb F_2^{W_\delta}$ lies in $F_0$. The set can be empty ($F=\{y_1=1\}$, $W_\delta$ the free class), so "affine subspace" must allow empty; this is a convention, not a slip.
(b): the route uses $\delta d=\sigma_B=\max|P_j\cap B|\le d$, not $\sigma$ as the Description says, which matters because $\sigma=d+1$ occurs and (a) needs $\delta\le1$. The term $\sigma/(d-k+1)$ comes from step (ii) of the proof, not from the statement of (a). Second form: the sum is $\le\sigma\binom d{k-1}(\frac{k-1}2+\frac1k)$. $\sigma(A)=1$ allows one free coordinate, wider than the route's parenthesis; it lies in every information set and only the absence of $e_b+e_c$ is used, so Johnson stands.

**S1641.** Lemma 1.0 ratio check is right for $d\ge2k$. $\delta\le1$, which S1640(a) needs: S4171 clause 1 gives $\epsilon\le D_k(d)/\binom dk\le1+k$, so $\delta\le\frac13$. Loss: $(\binom k2+k^2)\delta\le\epsilon/4$. Nonempty since $\epsilon>0$ forces at least one point; block parity on $W$ is onto $\mathbb F_2^q$, so codimension $\le q$.
Final clause (route states it without derivation in Prop 2.2(1)): S1640(b) with Lemma 1.0 gives $\frac\epsilon2\le\sigma(\binom k2/d+\frac1{d-k+1})<\sigma(\binom k2+2)/d$, as $d-k+1>d/2$. So $\sigma>\epsilon d/(k^2-k+4)$, which is stronger than sealed.

**S1642.** (1): $\binom n2/3=n(n-1)/6$ is the STS count; bound $1+d+\frac23d(d-1)$; ratio $\to4$ as $n/d\to1$. The card's wording fixes the route's loose "Johnson term attained" (route compares $n$ with $d$). (3): sampling with and without replacement differ by at most $\binom k2/d$ in total variation; if $\binom k2/d>\frac12$ the O absorbs everything.
(2), the block count: the route's "p has nonnegative coefficients" is false ($p(r)=\frac{r^2}8-\frac r{12}$ at $k=4$); the Description's repair via $\sum_mc_m\binom rm$ with $\binom rm/r$ nondecreasing is right.
(2), counterexample. $k=12$, $q=1$, $s$ large, $W=[s]$, $F$ = even words of $\mathbb F_2^s$. Every weight-12 word is even, so $\epsilon=1$ exactly, for every $s$. $W$ holds all weight-12 words of $F$ and $F$ has codimension $1$. Sealed lower bound: $(\frac14-o(1))\cdot11!!^{1/6}$ with $11!!=10395>4.6^6=9474.3\ldots$, so it exceeds $1.15-o(1)>1$. Fails once $o(1)<0.03$.
Weaker failure of the middle inequality alone: $k=4$, $q=2$. Here $p(2)=\frac13$, $\epsilon\to\frac12$, $((k-1)!!/\epsilon)^{1/2}=\sqrt6>2=q$, so $0.5\ge0.61$ fails, though the integer codimension $2$ still clears it. Generally $\cosh t<e^{t^2/2}$ strictly at $t^4$, so every even $k\ge4$ and every $q$ fail, and two inequalities of the same sealed clause force equality.
Attack on this: the only escape is $o(1)\to0$ as $q\to\infty$, excluded by "q fixed"; I found no other reading. The sharpness message ($\Omega_k(\epsilon^{-2/k})$ constraints) survives by Section 2.

## 5. Flags outside the batch

- Route 02 Section 0, parenthesis "the largest coordinate-permutation subgroup generated by transpositions fixing $A$" is false: $A=\{000,111\}$ is fixed by $(1\,2)$ and $e_1+e_2\notin A_0$. Not on a sealed card I read; users of a converse should be checked.
- Route 02 Prop 2.2(2) carries the same reversed inequality, and its "nonnegative coefficients" step is false; the repair lives only in S1642's Description.
- S1641's title says "a quarter of its layer mass"; the sealed text gives $\frac\epsilon4\binom dk$, a quarter of the actual mass only when $\epsilon$ is the exact density. Title only.
- S1640's Description says apply (a) "with $\delta d=\sigma$"; this should read $\sigma_B$, and the bound needs step (ii) rather than (a) as stated. Description only.
