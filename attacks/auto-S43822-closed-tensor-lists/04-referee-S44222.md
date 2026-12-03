# Referee report: S44222 (IN-SPAN implies WORD_poly)

Fresh-context referee, 2026-12-03.

## Files read

Cards S44222, S43822, S44221, S44220, S43820, S43821; proof file `01-tensor-closure.md`. No other file of this round.

## The claim

If S43822 holds with $(A,C)$, then for every $m\ge1$ and nonempty $W\subseteq\{0,1\}^m$, $\lambda_{\min}(K_W)\ge|W|^{-C}$, where $K_W=(\mu^{d(u,v)})_{u,v\in W}$, $\mu=2^{-3/2}$. This is S44221 with constants $(1,C)$; $A=1\ge1$ and $C\ge0$ are admissible.

## Check 1: constants (A, C) to (1, C)

Fix $W$, $k=|W|$, $V=\mathrm{span}\{w_u:u\in W\}$ on $n=3m\ge3$ qubits. $V$ is spanned by $k$ stabilizer states, so S43822 applies with this $k$. (Since $\dim V=k$, no smaller spanning set exists, and $A^{-1}k^{-C}$ is the bound for exactly this $k$.) It gives a basis of unit stabilizer states in $V$ with $\lambda_{\min}\ge A^{-1}k^{-C}$; Check 3 identifies its Gram matrix with $K_W$ up to unitary conjugation, so $\lambda_{\min}(K_W)\ge A^{-1}k^{-C}$. Check 4 removes $A$. Correct.

## Check 2: word lists are independent closed lists with the stated Gram matrix

- $\langle0^3|{+}^3\rangle=(2^{-1/2})^3=2^{-3/2}=\mu$, real and positive, so $j=3$ in S43821 and the pair $(a,b)$ is closed; it is independent since $\mu<1$.
- Gram: $\langle w_u|w_v\rangle=\prod_i\langle x_{u_i}|x_{v_i}\rangle$, a factor $1$ where $u_i=v_i$ and $\mu$ where they differ, so $\mu^{d(u,v)}$. Independence: $K_W$ is a principal submatrix of $\begin{pmatrix}1&\mu\\\mu&1\end{pmatrix}^{\otimes m}$, which is positive definite with $\lambda_{\min}=(1-\mu)^m$.
- Closedness: S44220(2) by induction on $m$ (the factor $(a,b)^{\otimes(m-1)}$ is independent closed by the induction hypothesis), then S44220(1) for the sublist. I re-read the closedness proof of (2) as a sanity check, though its Statement is given: Steps 1-4 are sound (the reduced range is a stabilizer code inside $V_1$; a code of dimension $\ge2$ holds at least three, in fact six, distinct stabilizer rays in a plane, which closedness and independence forbid; so $\psi$ is a product of in-span stabilizer states). Applied correctly here.

## Check 3: the only in-span stabilizer basis is the list up to phases

Let $(\psi_1,\dots,\psi_k)$ be a basis of $V$ of unit stabilizer states in $V$. Closedness gives $\psi_r=\omega_r w_{\sigma(r)}$ with $|\omega_r|=1$ (both unit). $\sigma$ is injective: two basis vectors that are multiples of the same $w_u$ would be dependent. So $\sigma$ is a bijection onto $W$, and the Gram matrix is $P^{T}D^*K_WDP$ with $D=\mathrm{diag}(\omega)$ unitary and $P$ a permutation: a unitary conjugate of $K_W$, same spectrum. Correct.

The card cites this fact as "S44220(5)". In the card S44220 the fact sits in the proof of (5), not in its Statement; the Statement of S44220(5) gives the needed consequence directly ("the bound holds with $A=1$ on closed lists"), so nothing is missing, but the citation is to a proof step. The argument above is two lines and could be stated in S44222 itself.

## Check 4: tensor-power trick

S44220(3) needs the bound $A^{-1}k^{-C}$ on every independent closed list, not only word lists. IN-SPAN supplies exactly this (Check 3 applies to any independent closed list), so the application is legitimate. It is also internal to the family: for $W\subseteq\{0,1\}^m$, the $r$-th tensor power of the word list of $W$ is (after the natural reordering of qubits, which preserves Gram matrices) the word list of $W^{r}\subseteq\{0,1\}^{mr}$, since Hamming distance adds over blocks: $K_{W^r}=K_W^{\otimes r}$, $|W^r|=k^r$, $\lambda_{\min}(K_{W^r})=\lambda_{\min}(K_W)^r$. So $\lambda^r\ge A^{-1}k^{-Cr}$ for all $r$, hence $\lambda\ge k^{-C}$. Even WORD_poly alone self-improves to $A=1$.

## Hidden assumptions

- $m\ge1$, $n=3m$: S43822 holds for every $n\ge1$, so no restriction.
- $k=1$: $K_W=(1)$, $\lambda_{\min}=1=1^{-C}$. Fine (S44220(3) treats $k=1$ separately).
- $C\ge0$, $A\ge1$ carried over unchanged. No use of $C\ge1$ (S44220(5)) is needed.
- Numbering: S44222 cites S44220 by the card's item numbers ((4) word lists, (5) consequence), but its `proofs` pointer is `01-tensor-closure.md`, where word lists are item (5) and the closed-list-basis argument is in the proof of item (4). Harmless, but a reader following the pointer meets shifted numbers.

## Verdict

Correct with minor fixes:
1. Replace "([[S44220]](5))" for the in-span basis fact by the two-line argument of Check 3 (or cite the Statement of S44220(5), which already gives the bound with $A=1$ on closed lists).
2. Note in the Description that the proof file `01-tensor-closure.md` numbers the items differently (its (4)-(5) are the card's exponent floor and word lists), or point to the card S44220 instead.
3. Optional: remark that tensor powers of word lists are word lists ($K_{W^r}=K_W^{\otimes r}$), so the removal of $A$ stays inside the word family.
