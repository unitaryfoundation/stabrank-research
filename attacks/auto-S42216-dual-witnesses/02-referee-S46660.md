# Referee report on S46660

Referee: fresh-context agent, 2026-12-07. Proof file: `attacks/auto-S42216-dual-witnesses/01-agent-dual.md` (Lemma, Theorem 2, Corollary 2a, Proposition 4, proofs P2, P3, P4, P6). Compared with [[S45180]] (card and `attacks/auto-S44101-codimension-merges/README.md#01-codimension`), [[S44620]], [[S1710]], [[S2301]], [[S44180]], and also [[S45300]], [[S45860]].

## What I checked

- **Sector lemma (P2).** Correct. $A=K_1\cap K_2^\perp$, $B=K_2\cap K_1^\perp$ commute with every $P_i,Q_j$ and with each other; $\Pi_A\Pi_B$ is a projector whose range carries $a$ Pauli pairs, and the product is $\bigotimes_i\frac{I+\epsilon_iX}2\frac{I+\delta_iZ}2\otimes I$, of norm $2^{-a/2}$. Dimension: $A+B$ lies in the radical $R_0$ of the form on $K_1+K_2$, $\mathrm{span}\{p_i,q_j\}$ is hyperbolic and meets $R_0$ trivially, so $\dim(K_1+K_2)=\dim R_0+2a$; $R_0+\mathrm{span}\{p_i\}$ is isotropic, so $\dim R_0+a\le n$. Also $a(S,T)=d(S,T)$ for Lagrangians. Agrees with Lemmas A and C of [[S45180]].
- **Class frame.** Correct. $K_Q\subseteq L_s$ puts each list state in one $K_Q$-sector, $s_Q\le$ the number of list states of the class, and the $2^{c_Q}$ states of $M_Q\supseteq K_Q$ with the matching character are an orthonormal basis of the sector. $|U|=\sum_Qs_Q2^{c_Q}\le k2^{c_{\max}}$. No ray lies in two classes: two frames sharing a ray would give a cross block of norm 1, which the Gram bound excludes.
- **Cross blocks and Schur test.** Correct. $\|E_{QQ'}\|=\|P_{A_Q}P_{A_{Q'}}\|\le\sqrt{s_Qs_{Q'}}2^{-\tau/2}$ (block norm at most the Frobenius norm of the block-norm matrix). Row sum at most $2^{-\tau/2}\sqrt{s_Q}\sqrt{|\mathcal Q|k}\le2^{-\tau/2}k^{3/2}$, with $|\mathcal Q|\le k$. And $2^{-\tau/2}k^{3/2}\le\frac12$ is exactly $\tau\ge3\log_2k+2$. Window $[\frac12,\frac32]$ holds.
- **Frame to extent.** Correct: $\|c\|_2^2\le2\|v\|^2$, $\|c\|_1^2\le|U|\|c\|_2^2$, so $\xi(v)\le2k2^{c_{\max}}\|v\|^2$ ([[S1710]]).
- **Greedy recursion.** $c_{Q\cup Q'}\le c_Q+c_{Q'}+a$ is right, and the process terminates. The bound $c_Q\le(m_Q-1)(\tau-1)$ is **only right for integer $\tau$**; see Required fix 1.
- **Part 3.** Correct: $\tau=\lceil3\log_2k\rceil+2$ is an integer $\ge3\log_2k+2$; $m_Q\le1+(\theta'n-\log_2(2k))/(\tau-1)$ gives $c_{\max}\le\theta'n-\log_2(2k)$ and $2k2^{c_{\max}}\le2^{\theta'n}$. The core clause uses the one-class partition (vacuously admissible, Gram $=I$). If $\theta'n<\log_2(2k)$ the class-size hypothesis is never met, so nothing breaks.
- **Part 4 (P4), integer $\tau$.** Correct. A uniform stabilizer state has a uniform Lagrangian. $\Pr[J\subseteq L_t]=\prod_{i<j}(2^{n-i}+1)^{-1}$ by counting ordered isotropic bases ($\prod(2^n-2^i)$ over $\prod(2^{2n-i}-2^i)$). The Gaussian binomial count of $j$-subspaces of $S$ gives $\Pr[\dim(S\cap L_t)\ge j]\le\prod_{m=1}^j(2^m-1)^{-1}\le2^{-j(j-1)/2}$. The union bound over $\binom k2$ pairs even gives $\frac{k^2}22^{-j(j-1)/2}$.
- **Proposition 4 / Description bullets.** (1) From [[S2301]](3), $cn<12\sqrt{k\log_2(2k)}$. Correct. (2) Correct with $\tau=\tau_k$: $c_{\max}>cn-\log_2(2k)$ by part 1, then $m_Q>1+c_Q/(\tau_k-1)$ by part 2. (3) [[S44180]] with $W=W_0$, $C=I$ gives $cn<2W_0+4XY+1$. At fixed $\ell$, $k\le n^3$ and $W_0\le n$: $XY=O(4^\ell\log^2n)$. Correct. The quotient remark ($d(S/K,T/K)=d(S,T)$ in $K^\perp/K$) is right.
- **Small cases.** $k=1$: one class, $U=\{s\}$, $\xi\le2$. $n=1$, $|0\rangle,|+\rangle$, $k=2$: $\tau\ge5>d=1$, so they merge, $c=1\le\min(1,4)$, and $U$ is an orthonormal basis.

## Required fixes

1. **Part 2 of the Statement is false for non-integer $\tau$.** The Statement allows any real $\tau\ge3\log_2k+2$. Merging at $a<\tau$ only gives $a\le\lceil\tau\rceil-1$, not $a\le\tau-1$.
   - Counterexample: $k=2$, $\tau=5.5$ (allowed, since $3\log_22+2=5$), $n=5$, $s_1=|0^5\rangle$, $s_2=|+^5\rangle$. Then $a(L_1,L_2)=d=5<5.5$, so greedy merging must merge. The merged class has $m_Q=2$, $K_Q=0$, $c_Q=5$, while part 2 claims $c_Q\le\min(5,4.5)$.
   - The proof (P3) merges while $a\le\tau-1$ and then asserts that every remaining pair has $a\ge\tau$. That fails when a pair has $\tau-1<a<\tau$, so neither reading of the merge rule proves part 2.
   - Since the Statement is immutable, deprecate S46660 with `superseded_by` and card a successor. Either require $\tau$ to be an integer (then everything is proved as written), or keep $\tau$ real and write $c_Q\le\min(n,(m_Q-1)(\lceil\tau\rceil-1))$.
2. **Part 4 is not proved for non-integer $\tau$, and its $\tau$ is ambiguous.** With $j=n-\tau+1\notin\mathbb Z$, the event $d<\tau$ is $\dim(S\cap L_t)\ge\lfloor j\rfloor$, and P4 bounds $\Pr[\dim\ge j]$ only for integer $j$. The rest of P4 gives the bound with $\lfloor j\rfloor(\lfloor j\rfloor-1)/2$ in the exponent. (A first-moment estimate suggests the stated bound is still true, but nothing proves it.) In the successor, take $\tau$ an integer (or $j=n-\lceil\tau\rceil+1$), and say whether part 4 uses the $\tau$ of part 2 or $\tau=\lceil3\log_2k\rceil+2$ from part 3.
3. **Proof file.** Theorem 2 ("Admissible partitions exist ...") and P3 need the same correction: merge while $a<\tau$ and use $c_{Q\cup Q'}\le c_Q+c_{Q'}+\lceil\tau\rceil-1$. In P4, "$d(S,L_t)<\tau$ means $\dim(S\cap L_t)\ge j$" needs $j$ to be an integer. Corollary 2a and Proposition 4 use the integer $\tau_k$ and need no change.
4. **Description, relation to prior cards.** "the bound is per class" is not a change from [[S45180]]: its proof keeps the invariant $c(C)\le(m(C)-1)\tau$ for every class (I3, from Lemma C), and [[S45860]] already uses "$\mathrm{codim}\,K_Q\le(|Q|-1)T$ for every node". Gluing of far classes framed in their sector sums is Lemma 3 of [[S45300]], at threshold $\log_2(64k^5)$. The successor should say that what is new is the threshold $3\log_2k+2$ with window $[\frac12,\frac32]$, the saving $\tau-1$ per merge at integer $\tau$, and parts 3 and 4. It should also add [[S45300]] to `related`.
5. **Description, counterexample bullet 2.** Say "by parts 1 and 2" (the class size needs part 2), and define $\tau$ there as $\lceil3\log_2k\rceil+2$.

## Optional fixes

- P4: the union bound gives $\frac{k^2}2$, so the factor $k^2$ has a factor 2 to spare.
- P6(3): the inequality is strict, $cn<2W_0+4XY+1$. Say that $W_0\le n$ is used to bound $Y$.
- Proof file: the heading "## Obstruction" appears twice (the second one is empty). Under "Proposed cards", this theorem is suggested as S46661, while the ledger has it as S46660 (and S46661 is the barrier card). Align them when folding.

## Novelty

- Part 1 is the merge scheme of [[S45180]] together with the gluing lemma of [[S45300]]. Each class is framed by the $2^{c_Q}$-element sector bases (Lemma D of [[S45180]]). The threshold improves from $\log_2(16L^2k^2)$, resp. $\log_2(64k^5)$, to $3\log_2k+2$, with window $[\frac12,\frac32]$.
- The per-class codimension bound is in the proof of [[S45180]] and is used in [[S45860]]. No card states it.
- No existing card states parts 3 and 4: EXT_lin on short greedy merge chains, and on random lists with probability $1-k^22^{-j(j-1)/2}$.
- In short, a correct and useful refinement at integer $\tau$, not a new method. The card already says so.

Verdict: Wrong
