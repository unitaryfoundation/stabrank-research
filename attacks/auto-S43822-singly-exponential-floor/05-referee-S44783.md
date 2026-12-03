# Referee report: S44783 (CODE implies EXPFLOOR)

Referee: fresh-context agent, 2026-12-03. Read: S44783, S44781, S44780, S44782 (Statement taken as given), `03-code-projection.md`.

## What I checked

1. **Hypothesis match.** The hypothesis of part 2 of S44782 and the definition of *separating* in S44781 are the same text: $Q\subseteq\mathbb F_2^{2n}$ isotropic of dimension $n-s$, Hermitian Paulis $P_1,\dots,P_{n-s}$ over a basis of $Q$, $\Pi_\sigma=\prod_j\frac{1+\sigma_jP_j}2$, and for every $\sigma$ the nonzero vectors among $\Pi_\sigma\phi_1,\dots,\Pi_\sigma\phi_k$ are linearly independent. Part 2 of S44782 holds for any choice of basis and signs. So the choice that witnesses CODE can be fed straight into S44782 (the family $\{\Pi_\sigma\}$ is in fact the set of joint eigenspaces of $\langle P_j\rangle$, so it does not depend on the choice, but the reduction does not need this).
2. **Quantifiers.** S44781: there are $A\ge1$, $C\ge0$ such that for every $n$ and every independent list of $k$ unit stabilizer states there is a separating $Q$ with $s\le Ak^C$. S44780: there are $A'\ge1$, $C'\ge1$ such that for every $n$ and every such list, $\lambda_{\min}(G)\ge2^{-A'k^{C'}}$. With $A'=A+2$ and $C'=C+1$, both quantifier orders are "exists constants, then for all $n$ and all lists". The constants do not depend on $n$ or on the list.
3. **Constraints on constants.** $A'=A+2\ge3\ge1$ and $C'=C+1\ge1$, using $A\ge1$ and $C\ge0$. Both requirements of S44780 hold.
4. **Main chain.** Given the list, take $Q$ from S44781 with $s\le Ak^C$. Part 2 of S44782 gives $\lambda_{\min}(G)\ge e^{-1}2^{-ks}$. Since $k\ge1$ and $s\le Ak^C$, we get $ks\le Ak^{C+1}$ and so $2^{-ks}\ge2^{-Ak^{C+1}}$.
5. **Final inequality.** We need $e^{-1}2^{-Ak^{C+1}}\ge2^{-(A+2)k^{C+1}}$, which is $e^{-1}\ge2^{-2k^{C+1}}$. For $k\ge1$ and $C+1\ge1$ we have $k^{C+1}\ge1$, so $2^{-2k^{C+1}}\le1/4<1/e\approx0.368$. This holds for all $k\ge1$, $C\ge0$, and it is the line $e^{-1}>2^{-2}\ge2^{-2k^{C+1}}$ in the card.
6. **Edge case $k=1$.** $G=(1)$ and $\lambda_{\min}=1$. The chain gives $e^{-1}2^{-s}$ with $s\le A$, a weaker true bound, and the final inequality is $e^{-1}\ge2^{-2}$. No issue. Every $Q$ separates a single state, so CODE is trivially true at $k=1$ for $n\le A$. For $n>A$ CODE still requires some $Q$ with $s\le A$, which exists because any $Q$ works.
7. **Edge case $s=0$.** $Q$ is Lagrangian and each $\Pi_\sigma$ has rank 1. Separating then means each $\sigma$ has at most one $i$ with $\Pi_\sigma\phi_i\ne0$. The states then have disjoint supports in the $Q$-basis, so $G=I$. The bound $e^{-1}2^{0}$ is consistent, and the chain is unaffected.
8. **Independence of $n$.** The only $n$-dependent quantity is $s\le n$. CODE bounds it by $Ak^C$ with no $n$, and the bound in part 2 of S44782 is $e^{-1}2^{-ks}$, also with no $n$. When $Ak^C\ge n$, $Q=0$ is admissible, so the regime $n$ small relative to $k$ is covered too.
9. **Side remarks in the Description.** Strong form $s\le k-1$ gives $e^{-1}2^{-k(k-1)}$: correct. The upper bound of S41668, $\frac2{3(9^{\lfloor k/4\rfloor}-1)}\approx9^{-k/4}=e^{-(\ln 9/4)k}=e^{-0.549k}$: correct.

## Findings

- The reduction is a direct composition of S44781 and part 2 of S44782 with elementary arithmetic. Every step checks.
- The hypothesis of part 2 of S44782 is verbatim the separating notion of S44781, so no translation step is hidden.
- The constants $(A+2,C+1)$ satisfy $A'\ge1$ and $C'\ge1$. The inequality $e^{-1}2^{-Ak^{C+1}}\ge2^{-(A+2)k^{C+1}}$ holds for every $k\ge1$.
- Nothing in the argument depends on $n$.
- One point concerns S44782's proof rather than this card. In `03-code-projection.md`, Lemma B, the minimum $\min_\sigma\hat\lambda_\sigma$ should run over $\sigma$ with $S_\sigma\ne\emptyset$, since $\hat\lambda_\sigma$ is undefined otherwise. Syndromes with empty support contribute $0$ on both sides, so the bound is unaffected. This is outside the scope of S44783, which takes S44782's Statement as given.

## Required fixes

None.

## Optional fixes

- In the Description, "$A+2\ge1$" could read "$A+2\ge3\ge1$ (since $A\ge1$) and $C+1\ge1$ (since $C\ge0$)", to show where the hypotheses on $A$ and $C$ enter.
- Add one line making $ks\le Ak^{C+1}$ explicit: it uses $k\ge1$ and $s\le Ak^C$. The Description currently folds it into the second bullet.
- The Statement says "list of $k$ unit stabilizer states" with $k\ge1$ implicit. Saying $k\ge1$ explicitly would rule out the empty list, where $\lambda_{\min}$ is undefined.
- For the prover of S44782: restrict $\min_\sigma$ in Lemma B to $\sigma$ with $S_\sigma\ne\emptyset$ (see Findings).

Verdict: Correct
