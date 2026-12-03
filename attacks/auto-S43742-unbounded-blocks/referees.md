# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44820

## Referee report: S44820

**Verdict:** Correct with minor fixes

The Statement (parts 1 and 2) and its proof in `README.md#01-unbounded-blocks` are correct. One sentence of the Description (and the matching README remark) misstates the growth of $C_L$; it does not touch the Statement.

### Checks (what you verified, step by step)

**Inputs.** I read the Statements of [[S44460]], [[S44621]], [[S44580]], the definition of $\tau_{\rm stab}$ in [[S40887]] and of $\xi=\Lambda_S^2$ in [[S2301]].

**1. S44460, first paragraph, for arbitrary blocks.**
- It is stated for arbitrary finite-dimensional $H_j$ and arbitrary $L_j\ge1$ linearly independent unit vectors; nothing refers to qubits or block sizes. So $H_j=(\mathbb C^2)^{\otimes B_j}$ of any dimension is allowed.
- Single letters: if $L_j=1$ then $g_j=(1)$, $\mu_j=1$, $\nu_j=0$, and the condition reads $C\ge\log_2 1=0$ together with $C\ge1$. Independently of how S44460's proof treats this case, a block with one letter contributes the same unit factor to every $\psi_x$, so it can be dropped without changing the Gram matrix (and if all blocks have one letter, $|S|=1$ and the Gram matrix is $(1)$).
- The claimed value is admissible: $\nu_j=\lambda_{\max}-1\le L_j-1$ (trace $L_j$, PSD) and $\mu_j\le1$, so $\mu_j+2\nu_j\le2L_j-1<2L_j$ and $\log_2((\mu_j+2\nu_j)/\mu_j^2)\le1+\log_2L_j+2\log_2(1/\mu_j)$; also this value is $\ge1$.
- Larger $C$: admissibility is "$C\ge1$ and $C\ge$ (quantity)", a lower bound, so any larger $C$ is admissible. Independently, the conclusion $\lambda_{\min}\ge|S|^{-C}$ weakens as $C$ grows since $|S|\ge1$. Either way $C_L$ may be used.

**2. The floor $c$.**
- The distinct rays on $B_j$ are, by hypothesis, linearly independent; their unit representatives are $L_j$ unit stabilizer states on $|B_j|$ qubits, so S44621(1) gives $\lambda_{\min}(g_j)\ge c(L_j)$ with no dependence on $|B_j|$. The choice of representative phases conjugates $g_j$ by a diagonal unitary and does not change $\mu_j$.
- Monotonicity: for real $q\ge2$, $q^{-5q/2}=2^{-(5q/2)\log_2q}$ decreases, and $6q\log_2(2q)(2q)^{q(q-1)}$ is a product of positive increasing factors, so $c$ decreases on $q\ge2$. At $q=2$: $c(2)=2^{-1}\cdot2^{-5}\cdot2^{-6\cdot2\cdot2\cdot4^2}=2^{-390}<1=c(1)$. Hence $c(L_j)\ge c(L)$ whenever $L_j\le L$.
- Then $1+\log_2L_j+2\log_2(1/\mu_j)\le1+\log_2L+2\log_2(1/c(L))=C_L$.

**3. Reduction to a principal submatrix.**
- A nonzero product vector across a fixed partition determines each block factor up to a scalar, so "the rays occurring as factors" is well defined, and $s_i=\theta_i\bigotimes_je_{j,x_i(j)}$ with $|\theta_i|=1$ (product of the factor phases).
- If $x_i=x_l$ then $s_i$ and $s_l$ are unit multiples of the same vector, hence proportional; so non-proportional states have distinct words and $|S|=k$.
- $\langle s_i|s_l\rangle=\bar\theta_i\theta_l\prod_j(g_j)_{x_i(j),x_l(j)}$, i.e. the Gram matrix is $D^*KD$ with $D=\mathrm{diag}(\theta_i)$ and $K$ the principal submatrix of $\bigotimes_jg_j$ on $S$. Unitary similarity preserves the spectrum. $F$ is unitary, so $F$ does not change the Gram matrix; it is needed only so that the $Fs_i$ are stabilizer states.
- S44460 then gives $\lambda_{\min}\ge k^{-C_L}$. In particular the $Fs_i$ are linearly independent.

**4. Extent and $\tau_{\rm stab}$.** For $v=\sum_ic_iFs_i$: $\xi(v)=\Lambda_S(v)^2\le\|c\|_1^2\le k\|c\|^2$, and $\|v\|^2=c^*Gc\ge\lambda_{\min}\|c\|^2$, so $\xi(v)\le k^{1+C_L}\|v\|^2$. In the definition of $\tau_{\rm stab}$ (S40887) take $W=V$ and $P=(Fs_i)$, a basis of normalized stabilizer states of $V$ with $\dim V=k$: $\tau_{\rm stab}(V)\le k/\lambda_{\min}\le k^{1+C_L}$. Correct.

**5. Part 2.**
- S44580 with $N=L$: $e_0,\dots,e_{L-1}$ are linearly independent $L$-qubit product stabilizer states with Gram $G$, $\lambda_{\min}(G)\le1/(2^L-1)$. Independence gives $L$ distinct rays per block, so "at most $L$ independent letters per block" holds; blocks have $L$ qubits.
- $\psi_x=\bigotimes_je_{x_j}$ is a unit product stabilizer state; the full grid has Gram $G^{\otimes m}$ (lexicographic order), whose eigenvalues are products of eigenvalues of $G$, all positive, so $\lambda_{\min}=\lambda_{\min}(G)^m>0$. Positivity gives linear independence of the grid, hence pairwise non-proportional words, so the grid is a list as in part 1 (with $F=I$).
- $(2^L-1)^{-m}=L^{-m\log_L(2^L-1)}=k^{-\log_L(2^L-1)}$ with $k=L^m$. Correct.
- Limit: $A^{-1}k^{-C}\le k^{-\gamma}$ gives $(\gamma-C)m\log_2L\le\log_2A$, i.e. $C\ge\gamma-\log_2A/(m\log_2L)$ (valid for any $A>0$, $L\ge2$); let $m\to\infty$.
- $2^L-1\ge2^{L-1}$ for $L\ge1$, so $\log_L(2^L-1)=\log_2(2^L-1)/\log_2L\ge(L-1)/\log_2L$.
- Sanity check at $L=2$: $e_0=|{-}i\rangle|{+}i\rangle$, $e_1=|{+}\rangle|{+}i\rangle$ have overlap modulus $2^{-1/2}$, $\lambda_{\min}(G)=1-2^{-1/2}\le1/3$, and the grid exponent is $\log_2(2+\sqrt2)\ge\log_23$, consistent with S44460's two-letter clause.

**6. Remark on grid spans.** By multilinearity, the span of the full grid $\{\bigotimes_je_{x_j}\}$ is $V_1^{\otimes m}$ with $V_1=\mathrm{span}\{e_a\}$; S44580 gives $V_1=\mathrm{span}\{f_a\}$, so $\{\bigotimes_jf_{x_j}\}$ spans the same space, is independent, consists of $k$ product stabilizer states, and has Gram $G_f^{\otimes m}$ with $\lambda_{\min}\ge(3-2\sqrt2)^m=(3+2\sqrt2)^{-m}=k^{-\log_L(3+2\sqrt2)}$. Correct, and the exponent tends to $0$ as $L\to\infty$.

### Required fixes (numbered; "none" if none)

1. Growth of $C_L$ (card Description, "What it does not say", second bullet; README Remarks, second bullet). "The upper end is doubly exponential in $L$ through $c(L)$" is wrong: $1/c(L)$ is doubly exponential, but $C_L=1+\log_2L+2\log_2(1/c(L))$ with $\log_2(1/c(L))=1+\tfrac52L\log_2L+6L\log_2(2L)(2L)^{L(L-1)}$, so $C_L=2^{\Theta(L^2\log L)}$, singly exponential in $L^2\log L$. Replace with e.g. "The upper end is $2^{\Theta(L^2\log L)}$, because $1/c(L)$ is doubly exponential." The sentence that follows (polynomial in $L$ under a $2^{-\mathrm{poly}(L)}$ floor) is correct. The Statement is unaffected.

### Optional fixes (numbered)

1. Part 1 of the Statement should say $L\ge2$ explicitly, since $C_L$ is only defined for $L\ge2$ (a list with at most one letter per block is covered by $L=2$; it has $k=1$).
2. The proof fixes $L=\max(2,\max_jL_j)$, while the Statement allows any $L\ge2$ bounding the $L_j$. The proof works verbatim for any such $L$ (it uses only $L_j\le L$); say so, or note that $C_L$ increases in $L$.
3. In the theorem's proof, the bullet labelled "Part 2" refers to item 2 of the theorem (extent, $\tau_{\rm stab}$), while the card calls the Proposition "Part 2". Relabel it "Item 2".
4. In the Proposition's proof, add the one-line check that the grid is a list as in part 1: $\lambda_{\min}(G^{\otimes m})>0$ makes the words linearly independent, hence pairwise non-proportional, and each $\psi_x$ is a unit product stabilizer state.
5. Note that single-letter blocks are harmless independently of S44460's internals: they contribute a common unit factor and can be dropped.
6. Optionally record the sanity check at $L=2$ (grid exponent $\log_2(2+\sqrt2)$, matching S44460's two-letter clause, above the lower bound $\log_23$).
