# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44420

## Referee report on S44420 (padding a list of stabilizer states removes every heavy Pauli)

- Card: `ledger/cards/S44420-padding-a-list-of-stabilizer-states-removes-every-heavy-pauli.md`, Statement parts 1 and 2.
- Proof refereed: `attacks/auto-S42216-heavy-pauli-padding/README.md#01-padding`, Lemma 1, Lemma 2, Theorem 3.
- Date: 2026-12-03.
- Referee: fresh-context referee. I did not write the proof and had no part in the round. I read the Statement, the proof file, and the Statement of S0001. No computer was used; every count below was redone by hand.

### Checks

#### Lemma 1 (the fraction $1/(2^n+1)$)

1. **Reduction to symplectic vectors.** If $P$ is a Hermitian Pauli and $Ps=\lambda s$ with $\lambda=\pm1$, then $\lambda P$ lies in the stabilizer group of $s$, so the symplectic vector $p$ of $P$ lies in the Lagrangian $\Lambda(s)$; the converse is the definition. $P\ne\pm I$ gives $p\ne0$. The condition does not depend on the global phase of $s$ or on the sign of $P$. Correct.
2. **Counts.** Lagrangians of a symplectic space of dimension $2m$ over $\mathbb F_2$: $\prod_{i=1}^m(2^i+1)$, which is $3$, $15$, $135$ for $m=1,2,3$. Each carries $2^n$ states, so the fraction of states equals the fraction of Lagrangians. Lagrangians through $p$ correspond to Lagrangians of $p^\perp/\langle p\rangle$, of dimension $2n-2$. Ratio $1/(2^n+1)$. Correct.
3. **Independent recount by double counting.** Let $L(n)$ be the number of Lagrangians and $x$ the number through a fixed nonzero $p$ (the same for every $p$ by item 2). Counting pairs $(p,\Lambda)$ with $0\ne p\in\Lambda$ gives $L(n)(2^n-1)=(4^n-1)x$, so $x/L(n)=(2^n-1)/(4^n-1)=1/(2^n+1)$. Agrees.
4. **Hand cases.** $n=1$, $P=Z$: fixes $|0\rangle,|1\rangle$ of the $6$ states, $2/6=1/3$. $n=2$, $P=Z\otimes I$: the fixed states are $|b\rangle\otimes\phi$ with $\phi$ one of $6$ states, $12/60=1/5$. $n=2$, $P=Z\otimes Z$: the Lagrangians through it are $\{ZI,IZ,ZZ\}$, $\{XX,YY,ZZ\}$, $\{XY,YX,ZZ\}$, so $3\cdot4=12$ of $60$. All agree with $1/(2^n+1)$.

#### Lemma 2 (Statement part 1)

5. **Number of states.** $N=2^n\prod_{i=1}^n(2^i+1)$: $6$, $60$, $1080$ for $n=1,2,3$ (I recomputed $8\cdot3\cdot5\cdot9=1080$). $N\ge2^n\cdot2^{n(n+1)/2}=2^{n(n+3)/2}$. Correct.
6. **Case $M\le4$.** Any $M$ members give $h(R)\le M\le4$. One needs $N-|E|\ge M$, and $|E|\le M$, so $N\ge2M$ suffices. $n=1$: $M\le\sqrt2$ forces $M=1$, $6\ge2$. $n=2$: $M\le2$, $60\ge4$. $n\ge3$: $N\ge1080\ge8$. Correct.
7. **Case $M\ge5$.** $2^{n/2}\ge5$ forces $n\ge2\log_25\approx4.64$, so $n\ge5$. Correct.
8. **Union bound.** $h(R)\ge5$ if and only if some Pauli (up to sign, $4^n-1$ of them) fixes five members with distinct indices ($\binom M5$ index sets). By Lemma 1 and independence each event has probability $(2^n+1)^{-5}$. Then $(4^n-1)\binom M5(2^n+1)^{-5}<4^n\cdot\frac{M^5}{120}\cdot2^{-5n}\le2^{2n+5n/2-5n}/120=2^{-n/2}/120$, using $\binom M5\le M^5/120$ and $M^5\le2^{5n/2}$. Correct. Tightest case $n=5$, $M=5$: exact value $1023/33^5=1023/39135393\approx2.6\cdot10^{-5}$, bound $2^{-5/2}/120\approx1.5\cdot10^{-3}$.
9. **Coincidences.** $\Pr[r_j\in E]\le|E|/N$ and $\Pr[r_i=r_j]=1/N$, so the total is at most $(M|E|+\binom M2)/N\le\frac32M^2/N\le\frac32\,2^{n-n(n+3)/2}=\frac32\,2^{-n(n+1)/2}$. The exponent $n-(n^2+3n)/2=-(n^2+n)/2$ is right. At $n=5$: $N=32\cdot3\cdot5\cdot9\cdot17\cdot33=2423520$, exact value at most $35/N\approx1.4\cdot10^{-5}$, bound $\frac32\,2^{-15}\approx4.6\cdot10^{-5}$.
10. **Conclusion of Lemma 2.** Both bounds decrease in $n$, and at $n=5$ their sum is below $0.002<1$. So some outcome has $h(R)\le4$, distinct members, none in $E$. This is Statement part 1 word for word (same range $1\le M\le2^{n/2}$, same $E$, "distinct", "none in $E$", $h(R)\le4$).
11. **Reading of "state".** The proof file takes states as unit vectors, and $N$ counts rays. If $E$ is a set of at most $M$ vectors it meets at most $M$ rays, and members on distinct rays outside those rays are distinct vectors outside $E$. So part 1 holds under either reading. $h$ counts indices, and the union bound in item 8 is over index sets, so repetitions are handled.
12. **Search for a counterexample to part 1.** The only way to fail is $N<2M$ in the trivial range or a failed union bound in the random range. Items 6 to 9 exclude both for every $(n,M)$ with $M\le2^{n/2}$. The boundary pairs $(n,M)=(1,1),(2,2),(3,2),(4,4),(5,5)$ were looked at one by one.


#### Theorem 3 (Statement part 2)

13. **$M\ge t+4$.** With $x=(t+4)/\alpha$: $\alpha\le1$ gives $x\ge t+4\ge5>1$, and $c\le1$ gives $x^{1/c}\ge x$. So $M=\lceil x^{1/c}\rceil\ge t+4$. This is where $\alpha\le1$ and $c\le1$ are used. It gives $|E|\le t\le M$, the hypothesis of Lemma 2. It also shows $M\ge5$, so the hypothesis $M\le2^{n/2}$ forces $n\ge5$ and only the random case of Lemma 2 is used here. For $n\le4$ part 2 is vacuous.
14. **Initial segment.** $L$ is $L'$ followed by $R$, so $L'$ is an initial segment of $L$ and $|L|=t+M$. The proof file says "sublist" in the statement of Theorem 3; the construction gives the stronger "initial segment" that the card states.
15. **$h(L)\le t+4$.** For each $P$, the members of $L$ fixed by $P$ are those in $L'$ (at most $t$) plus those in $R$ (at most $h(R)\le4$). Correct.
16. **Strict inequality.** $M\ge x^{1/c}$ gives $M^c\ge x$, so $\alpha M^c\ge t+4$. Since $t\ge1$ and $c>0$, $|L|^c=(t+M)^c>M^c$, so $\alpha|L|^c>t+4\ge h(L)$. The strictness comes from $t\ge1$; this is where that hypothesis is used. Correct.
17. **Edge cases.** $t=1$, $\alpha=c=1$: $M=5$, $n\ge5$, $|L|=6$, $h(L)\le5<6$. $\alpha=1$, $c<1$, say $c=\frac12$, $t=1$: $M=25$, $n\ge10$, $|L|=26$, $h(L)\le5<\sqrt{26}$. Small $\alpha$: $M$ grows like $((t+4)/\alpha)^{1/c}$ and nothing else changes. $n=1$: vacuous by item 13.
18. **The set $E$ in Theorem 3.** The choice $E=$ members of $L'$ makes the added states new. Statement part 2 does not ask for that, so it is extra and harmless.
19. **Search for a counterexample to part 2.** The conclusion is an inequality between $h(L)\le t+4$ and $\alpha(t+M)^c$, and item 16 covers every admissible $(\alpha,c,t)$. I found none.

#### Description

20. $\lceil(t+4)/\alpha\rceil\le(t+4)/\alpha+1\le(t+5)/\alpha\le6t/\alpha$ for $t\ge1$, and $t+6t/\alpha\le7t/\alpha$. The condition "$n\ge2\log_2M_{\alpha,c}(t)$" is $M\le2^{n/2}$. The two probabilities quoted are those of items 8 and 9. Correct.

### Errors and gaps

None. Both parts of the Statement are proved as written.

### Suggestions

These concern the proof file and the Description only.

- In `README.md#01-padding`, Theorem 3 and Corollary 4, write "initial segment" in place of "sublist", to match the two cards. The construction already gives it.
- Lemma 2 could say that the bounds are evaluated at the worst case $n=5$, where the sum is below $0.002$.
- Theorem 3 could note that $M\ge5$, so $n\ge5$ and the case $M\le4$ of Lemma 2 serves only part 1 of the card.

### Not checked

- The comparison paragraph of the Description (the content of S4555, S43740, S40641 and the consequence drawn from S43900). I did not read those cards. The Statement does not depend on them.

Verdict: Correct

# 03-referee-s44421

## Referee report on S44421 (heavy-Pauli dichotomies for span extent collapse under padding)

- Card: `ledger/cards/S44421-heavy-pauli-dichotomies-for-span-extent-collapse-under-padding.md`, Statement parts 1 to 4.
- Proof refereed: `attacks/auto-S42216-heavy-pauli-padding/README.md#01-padding`, Corollaries 4, 5, 6, 7 (which rest on Theorem 3 of the same file, card S44420).
- Date: 2026-12-03.
- Referee: fresh-context referee. I did not write the proof and had no part in the round. I read the Statement, the proof file, and the Statements of S0001, S2300, S2301, S42120 and S42216. No computer was used; every constant below was redone by hand.

### Checks

#### What is taken from S44420

1. Theorem 3 of the proof file (S44420, part 2): for $0<\alpha\le1$, $0<c\le1$, a list $L'$ of $t\ge1$ states on $n$ qubits with $M_{\alpha,c}(t)\le2^{n/2}$ is an initial segment of an $(\alpha,c)$-flat list $L$ of exactly $t+M_{\alpha,c}(t)$ states on the same $n$ qubits. I refereed it separately (`referees.md#02-referee-s44420`, verdict Correct), including the strictness of $h(L)<\alpha|L|^c$ and the fact that the construction gives an initial segment, not only a sublist.

#### Part 1 (Corollary 4)

2. **Argument.** Fix $n$ and $L'$ with $t\ge1$ and $M=M_{\alpha,c}(t)\le2^{n/2}$. Take $L$ from item 1. $L'$ is an initial segment of $L$, so $Q(L')\le Q(L)$. $L$ is $(\alpha,c)$-flat on $n$ qubits with $|L|=t+M$, so $Q(L)\le\Phi(t+M,n)$. Correct.
3. **Hypotheses.** The Statement asks monotonicity of $Q$ only along initial segments. Corollary 4 in the proof file assumes it for sublists, a stronger hypothesis. Because the padded list has $L'$ as an initial segment (item 1), the Statement's weaker hypothesis is enough, so the Statement is proved as written. Monotonicity of $\Phi$ in $t$ is not used in part 1 ($|L|$ is exactly $t+M$); it is harmless. The value $\infty$ for $Q$ or $\Phi$ causes no trouble: every step is a comparison in $[0,\infty]$.
4. **Quantifier on $n$.** The argument is for one $n$ at a time and uses the hypothesis only for that $n$. This matters in part 4, where the hypothesis holds only for large $n$.

#### Part 2 (Corollary 5)

5. **Set-up.** For $v\ne0$ with $\chi(v)\le k$ take $t=\chi(v)$, so $1\le t\le k$ and $v\in\mathrm{span}\,L'$ with $|L'|=t$ (S0001). $M_{\alpha,c}$ is nondecreasing, so $M:=M_{\alpha,c}(t)\le M_{\alpha,c}(k)$.
6. **Small $n$: $M>2^{n/2}$.** $\xi(v)\le(\sum_x|v_x|)^2\le2^n\|v\|^2$ by the computational basis and Cauchy-Schwarz; it is also S2300(1) with the whole space as the code. Then $2^n<M^2\le M_{\alpha,c}(k)^2$. Correct.
7. **Large $n$: $M\le2^{n/2}$.** $S$ depends only on the span and the span grows with the list, so $S$ is monotone. Part 1 with $Q=S$ and $\Phi(t,n)=\Phi(t)$ gives $\xi(v)/\|v\|^2\le S(L')\le\Phi(t+M)\le\Phi(k+M_{\alpha,c}(k))$; the last step uses that $\Phi$ is nondecreasing and $t+M\le k+M_{\alpha,c}(k)$. Correct.
8. **Conclusion.** Every admissible $v$, on every $n\ge1$, has ratio at most the stated maximum, so the supremum $\mathcal S_{\rm opt}(k)$ does too. The definition of $\mathcal S_{\rm opt}$ in the Statement is that of S42120. Correct.

#### Part 3 (Corollary 6)

9. **From S42120 to HP.** For a list $L$ of $t\ge1$ states, every $0\ne v\in\mathrm{span}\,L$ has $\chi(v)\le t$, so $S(L)\le\mathcal S_{\rm opt}(t)\le At^C$: the second branch of HP holds for every list and every $\alpha$. The hypothesis forces the parameters into the range of HP: $\mathcal S_{\rm opt}(1)=1$ gives $A\ge1$, and $\mathcal S_{\rm opt}(k)\ge1$ for all $k$ gives $C\ge0$ (both from $\xi(v)\ge\|v\|^2$, which is the triangle inequality). Correct.
10. **From HP to S42120, the reduction.** HP$(\alpha,A,B)$ gives $S(L)\le A|L|^B$ for every list with $h(L)<\alpha|L|$, that is, for every $(\alpha,1)$-flat list. $\Phi(t)=At^B$ is nondecreasing because $B\ge0$ (constant when $B=0$). Part 2 with $c=1$ applies.
11. **Constants.** For $k\ge1$, $\alpha\le1$: $M_{\alpha,1}(k)=\lceil(k+4)/\alpha\rceil\le(k+4)/\alpha+1\le(k+5)/\alpha\le6k/\alpha$, using $1\le1/\alpha$ and $k+5\le6k$. Then $k+M_{\alpha,1}(k)\le k+6k/\alpha\le7k/\alpha$. So $\mathcal S_{\rm opt}(k)\le\max\bigl(A(7k/\alpha)^B,36k^2/\alpha^2\bigr)$. Since $k\ge1$, $k^B\le k^{\max(B,2)}$ and $k^2\le k^{\max(B,2)}$, which gives the stated bound with constant $\max(A(7/\alpha)^B,36/\alpha^2)$. Spot check $k=1$, $\alpha=1$: $M=5\le6$ and $k+M=6\le7$. Spot check $k=1$, $\alpha=0.9$: $M=\lceil5.56\rceil=6\le6.67$. Correct.
12. **Where the exponent 2 comes from.** Only from the small-$n$ case of part 2 (item 6). For $B<2$ it cannot be dropped by this proof. The Statement claims $\max(B,2)$, which is what is proved.
13. **Edge cases.** $B=0$: bound $\max(A,36/\alpha^2)k^2$, proved. $\alpha=1$: flat means no Pauli fixes every member; nothing changes. $k=1$: the bound is at least $36$ and $\mathcal S_{\rm opt}(1)=1$.


#### Part 4 (Corollary 7)

14. **Set-up.** $\alpha$ is the fixed constant of the preamble and $c=1$. Let $n_0$ be such that the hypothesis holds for $n\ge n_0$. Fix $\epsilon'\in(0,\epsilon)$. For $v\ne0$ on $n$ qubits with $\chi(v)\le n^{2+\epsilon'}$ take $t=\chi(v)$, an integer with $1\le t\le n^{2+\epsilon'}$, and $L'$ of length $t$ with $v\in\mathrm{span}\,L'$.
15. **Length of the padded list.** By item 11, $t+M_{\alpha,1}(t)\le7t/\alpha\le7n^{2+\epsilon'}/\alpha$, and this is at most $n^{2+\epsilon}$ as soon as $n^{\epsilon-\epsilon'}\ge7/\alpha$, that is $n\ge(7/\alpha)^{1/(\epsilon-\epsilon')}$. This is where $\epsilon'<\epsilon$ is used.
16. **Range of the padding.** $M_{\alpha,1}(t)\le6n^{2+\epsilon'}/\alpha\le2^{n/2}$ for all large $n$ (a polynomial against an exponential).
17. **Conclusion.** For $n$ beyond $n_0$ and the thresholds of items 15 and 16, the padded list $L$ is $(\alpha,1)$-flat, on $n$ qubits, of length at most $n^{2+\epsilon}$, so $S(L)\le2^{\theta'n}$ by hypothesis, and $\xi(v)/\|v\|^2\le S(L')\le S(L)\le2^{\theta'n}$. The threshold depends on $\alpha,\epsilon,\epsilon',n_0$ only, which the Statement allows ("for every $\epsilon'$ and all sufficiently large $n$"). The proof file phrases this as part 1 with $\Phi(t,n)=2^{\theta'n}$ for $t\le n^{2+\epsilon}$ and $\infty$ otherwise; that $\Phi$ is nondecreasing in $t$ and the application is per $n$ (item 4). Correct.
18. **Remarks on hypotheses.** $\theta'>0$ is not used. The conclusion is the inequality of EXT_lin (S42216) with the pair $(\epsilon',\theta')$; it is EXT_lin itself when also $\theta'<\log_2(1/\cos^2\frac\pi8)$, as the proof file says.

#### Search for a counterexample

19. Each part is an implication whose proof is a chain of inequalities, so I looked for a failing link, not a failing instance: (a) a list for which padding is unavailable: only when $M>2^{n/2}$, which part 1 excludes by hypothesis, part 2 handles by the trivial bound, and part 4 excludes for large $n$; (b) a monotonicity used in the wrong direction: $S(L')\le S(L)$ needs $\mathrm{span}\,L'\subseteq\mathrm{span}\,L$, true; $\Phi$ is evaluated at a larger argument in item 7 only, where it is nondecreasing; (c) a non-strict flatness: settled in the S44420 report; (d) $t=0$: excluded since $v\ne0$ and lists in HP have $t\ge1$. I found no failing link.

#### Description

20. "HP is not weaker than a positive answer to S42120: the two are equivalent, with a polynomial change of constants" is part 3 read in both directions. I compared the card's HP with the proposal in `attacks/audit-2026-12-03-chain-cards/README.md`, Section 4.1: the same dichotomy, there with $\alpha>0$ and $n\ge0$. For $\alpha>1$ the heavy branch is empty, and at $n=0$ the span is one-dimensional, so the card's version loses nothing.
21. "The captured mass $\|P_{\mathrm{span}\,L}w\|^2$ is monotone": true, a projection onto a larger subspace captures at least as much.

### Errors and gaps

None. All four parts of the Statement are proved as written.

### Suggestions

These concern the proof file and the Description only.

- In `README.md#01-padding`, Corollary 4 assumes $Q$ monotone under sublists, while the card assumes it only along initial segments. State Theorem 3 and Corollary 4 with "initial segment"; the proofs do not change.
- Corollary 4 could say "$t\ge1$" and "for each $n$ separately", since Corollary 7 uses it only for $n\ge n_0$.
- Corollary 5: say $t=\chi(v)\ge1$, and that $\xi(v)\le2^n\|v\|^2$ is S2300(1) for the whole space.
- The remark after Corollary 6 (threshold $\alpha t^c$, degree $\max(B,2)/c$) is not part of the card. I checked only the orders: $M_{\alpha,c}(k)=O_{\alpha,c}(k^{1/c})$, so $\Phi$ contributes $k^{B/c}$ and the small-$n$ case $k^{2/c}$.

### Not checked

- The Description's references to S39565, S4581, S43380, S43900 and pull request 134. The Statement does not depend on them.
- The definition of $\Lambda_S$ behind $\xi$ is not written out in the Statement of S2301. I used the standard one (least $\ell_1$ norm of the coefficients over decompositions into normalized stabilizer states), which is consistent with S2300(1) and with the Description of S42216.

Verdict: Correct
