# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45621

## Referee report on S45621

Referee: independent agent, 2026-12-03. Read: the Statement of S45621, the proof in `README.md#01-greedy`, and the Statements of S45101 and S2301, taken as given.

### Summary

Every step of parts (1)-(3) was checked independently. The proof establishes the Statement as written, including the strict inequalities in part (3).

### Checks

**Z[i]-module property.** S45101 defines $L_0=\mathbb Z[i]$ and $L_n=\{(a,a+\varphi c)/\sqrt2:a,c\in L_{n-1}\}$. By induction on $n$, $L_n$ is closed under addition and negation, since $(a,a+\varphi c)\pm(a',a'+\varphi c')=(a\pm a',(a\pm a')+\varphi(c\pm c'))$. It is closed under multiplication by $i$, since $i(a,a+\varphi c)=(ia,ia+\varphi(ic))$. So $L_n$ is a $\mathbb Z[i]$-module, as the README says. (Independent cross-check for $n\ge1$: with $Y=iXZ$, S45101(2) gives $XZL_n=L_n$ and $YL_n\subseteq L_n$, hence $iL_n\subseteq L_n$.) Hence $t=\omega s\in L_n$ (S45101(3)) gives $\lambda t\in L_n$ and $r_j-\lambda t\in L_n$.

**Inner product and the norm identity.** With $\langle u,v\rangle=u^\dagger v$, $\langle\lambda t,r\rangle=\bar\lambda\langle t,r\rangle=\bar\lambda z$. So $\|r-\lambda t\|^2=\|r\|^2-2\,\mathrm{Re}(\bar\lambda z)+|\lambda|^2\|t\|^2$, and $\|t\|=1$ because $|\omega|=1$ and $s$ is a unit vector. Also $|z|=|\langle s,r_j\rangle|\ge\sqrt2$ because $|\omega|=1$.

**Choice of $\lambda$.** $\arg(\bar\lambda z)=\arg z-\arg\lambda$, and $\arg\lambda$ runs over $\{0,\pi/2,\pi,3\pi/2\}$. So some $\lambda$ gives $|\arg(\bar\lambda z)|\le\pi/4$ modulo $2\pi$. Then $\mathrm{Re}(\bar\lambda z)=|z|\cos\theta\ge|z|/\sqrt2\ge1$, and $\|r_{j+1}\|^2\le\|r_j\|^2-2+1=\|r_j\|^2-1$.

**Termination and the bound on $m$.** The step applies exactly when $r_j\ne0$ is not flat. By the definition of flat, that means some unit stabilizer $s$ has $|\langle s,r_j\rangle|\ge\sqrt2$. The squared norms are nonnegative and drop by at least $1$ per step, so after $m$ steps $0\le\|r_m\|^2\le\|b\|^2-m$. Hence the process stops, $m\le\|b\|^2-\|r\|^2$, and the final $r$ is $0$ or flat. Each subtracted vector is $(\lambda\omega)s$ with $|\lambda\omega|=1$ and lies in $L_n$. If $b=0$ or $b$ is flat, then $m=0$ and $r=b$.

**Part (2).** $\Lambda_S$ is subadditive: concatenating decompositions of $u$ and $v$ gives one of $u+v$, and the infimum of the $\ell_1$ costs is at most the sum. Also $\Lambda_S(\omega s)\le1$ and $\Lambda_S(0)=0$. So $\Lambda_S(b)\le m+\Lambda_S(r)\le\|b\|^2+\Lambda_S(r)$, using $m\le\|b\|^2-\|r\|^2\le\|b\|^2$. With $\xi=\Lambda_S^2$ (S2301) and $\Lambda_S\ge0$, this is $\sqrt{\xi(b)}\le\|b\|^2+\sqrt{\xi(r)}$.

**Part (3), $\|r\|^2<2^{n+1}$.** Every computational basis state $|x\rangle$ is a unit stabilizer state, so $|r_x|<\sqrt2$ for each of the $2^n\ge1$ coordinates. Summing $|r_x|^2<2$ gives $\|r\|^2<2\cdot2^n$. The inequality is strict.

**Part (3), upper bound.** $r=\sum_xr_x|x\rangle$ gives $\Lambda_S(r)\le\sum_x|r_x|\le2^{n/2}\|r\|$ by Cauchy–Schwarz. So $\xi(r)\le2^n\|r\|^2$. This inequality is non-strict, as stated.

**Part (3), lower bound and strictness.** There are finitely many unit stabilizer states up to a global phase, and $|\langle s,r\rangle|$ does not depend on that phase. So $M=\max_s|\langle s,r\rangle|$ is attained, and flatness gives $M<\sqrt2$ strictly. Also $M>0$, because $r\ne0$ has a nonzero coordinate. For any finite decomposition $r=\sum_jc_js_j$, $\|r\|^2=\langle r,r\rangle=\sum_jc_j\langle r,s_j\rangle$, which is linear in the second slot, and so $\|r\|^2\le M\sum_j|c_j|$. Taking the infimum gives $\Lambda_S(r)\ge\|r\|^2/M$, so $\xi(r)\ge\|r\|^4/M^2>\|r\|^4/2$. Strictness holds because $M^2<2$ and $\|r\|^4>0$. The two bounds are compatible exactly when $\|r\|^2<2^{n+1}$, which is consistent with the first claim.

**Part (3), last sentence.** For $K>0$, $\|r\|^2\ge2^{n/K}>0$ gives $2^n=(2^{n/K})^K\le\|r\|^{2K}$, so $\xi(r)\le2^n\|r\|^2\le\|r\|^{2K+2}$.

**Edge cases.** $n=0$: $L_0=\mathbb Z[i]$, and the unit stabilizer states are the unimodular scalars, so the flat vectors are the four units. Every claim holds there, with $\xi(z)=|z|^2$. $r=0$ is handled separately in (1) and (2), and (3) concerns flat, hence nonzero, $r$. The norm bound $\|b\|\ge1$ is not needed in this card.

### Required fixes

None.

### Optional fixes

1. The Statement of S2301 uses $\Lambda_S$ and $\xi=\Lambda_S^2$ but does not define $\Lambda_S$; the definition comes from S2300. The README states it ($\ell_1$ infimum over finite decompositions into unit stabilizer states). Citing S2300 in Description would make that explicit.
2. The $\mathbb Z[i]$-module property is not part of the Statement of S45101. It follows at once from the recursive definition, and Description could say "from the definition in [[S45101]] by induction" rather than cite only S45101(3).
3. For $n=0$, S2301(2) is stated for $n\ge1$. The extent on $\mathbb C^1$ is the natural $|z|^2$; one line saying so would settle the case $n=0$.

Correct

# 04-referee-s45622

## Referee report on S45622

Referee: independent agent, 2026-12-03. Read: the Statement of S45622, Proposition 2 in `README.md#02-reduction`, the Statements of S45620, S45100, S45101 and S45621, taken as given.

### Summary

The reduction BWX_flat$(A,C)\Rightarrow$ BWX$((1+\sqrt A)^2,\max(C,2))$ was checked line by line. The constants are right, and the output constants satisfy the requirement $A\ge1$, $C\ge1$ in S45100.

### Checks

**Hypothesis.** BWX_flat$(A,C)$ (S45620) means $A\ge1$, $C\ge1$, and $\xi(r)\le A\|r\|^{2C}$ for every $n\ge0$ and every flat $r\in L_n$.

**Setup.** Take $n\ge0$ and $b\in L_n$ nonzero. Put $N=\|b\|^2$. Then $N\ge1$ by S45101(1).

**Greedy step.** S45621(1) gives $r\in L_n$ that is $0$ or flat, with $m\le\|b\|^2-\|r\|^2$ and $m\ge0$, so $\|r\|^2\le N$. S45621(2) gives $\sqrt{\xi(b)}\le N+\sqrt{\xi(r)}$.

**Case $r=0$.** Then $\sqrt{\xi(b)}\le N$. Since $N\ge1$ and $C'/2\ge1$ with $C'=\max(C,2)$, $N\le N^{C'/2}\le(1+\sqrt A)N^{C'/2}$.

**Case $r$ flat.** Then $\sqrt{\xi(r)}\le\sqrt A\,\|r\|^C=\sqrt A\,(\|r\|^2)^{C/2}\le\sqrt A\,N^{C/2}$, by monotonicity of $x\mapsto x^{C/2}$ on $[0,\infty)$ and $\|r\|^2\le N$.

**Combining.** Since $N\ge1$, $1\le C'/2$ and $C/2\le C'/2$, we have $N\le N^{C'/2}$ and $N^{C/2}\le N^{C'/2}$. So $\sqrt{\xi(b)}\le N+\sqrt A\,N^{C/2}\le(1+\sqrt A)N^{C'/2}$. Squaring both nonnegative sides gives $\xi(b)\le(1+\sqrt A)^2N^{C'}=(1+\sqrt A)^2\|b\|^{2C'}$.

**Constants.** $A'=(1+\sqrt A)^2\ge4\ge1$ and $C'=\max(C,2)\ge2\ge1$, so the conclusion is an instance of S45100 with admissible constants. The $\max(C,2)$ is needed: the greedy cost $N$ enters linearly in $\sqrt\xi$, which is degree $2$ in $\xi$. The constants in the card match Proposition 2 and the card title.

**Edge cases.** $n=0$ is covered, because S45101 and S45621 hold for $n\ge0$. $b=0$ is excluded in BWX. The bound $N\ge1$ is used exactly where it is needed, in the two power comparisons.

**Uses and assumes.** The card uses S45621 and S45101, assumes S45620 and concludes S45100. That matches the proof.

### Required fixes

None.

### Optional fixes

1. The Description could say explicitly that $\|r\|^2\le N$ comes from $m\ge0$ in S45621(1). It is stated, but its source is implicit.

Correct

# 05-referee-s45623

## Referee report on S45623

Referee: independent agent, 2026-12-03. Read: the Statement of S45623, Proposition 3 in `README.md#02-reduction`, the Statements of S45100 and S45620, taken as given.

### Summary

BWX$(A,C)$ (S45100) says that $A\ge1$, $C\ge1$, and $\xi(b)\le A\|b\|^{2C}$ for every $n\ge0$ and every nonzero $b\in L_n$. By the definition in S45620, a flat vector is a nonzero $r\in L_n$ with an extra overlap condition. So every flat $r$ is covered by BWX, and $\xi(r)\le A\|r\|^{2C}$. The admissible ranges of the constants ($A\ge1$, $C\ge1$) are the same in both conjectures, and so is the lattice $L_n$, which both define by citing S45101. So BWX_flat$(A,C)$ holds with the same constants.

### Checks

- Both conjectures quantify over every $n\ge0$. The flat vectors at each $n$ form a subset of the nonzero vectors of $L_n$.
- $\xi$ is the same extent, that of S2301, in both Statements.
- `uses: []` is acceptable: the proof uses only the two Statements in `assumes` and `concludes`.
- Edge case: if no flat vectors existed at some $n$, the conclusion would be vacuous there. That does not affect the implication.

### Required fixes

None.

### Optional fixes

None.

Correct

# 06-referee-s45624

## Referee report on S45624

Referee: independent agent, 2026-12-03. Read: the Statement of S45624, Theorem 4 in `README.md#02-reduction`, the Statements of S45620, S45622, S45103, S42214 and S45101, taken as given.

### Summary

The contradiction argument was checked step by step, including whether S45103 and S42214 use matching definitions of $\xi$ and $\mathcal S_{\rm opt}$. The Statement follows from the cited Statements, and so does its last sentence.

### Checks

**Negation.** The Statement asks, for given $A\ge1$ and $1\le C<1+\log_2(12/5)$, for some $n$ and flat $r$ with $\xi(r)>A\|r\|^{2C}$. That is exactly the negation of BWX_flat$(A,C)$ as defined in S45620, whose constant ranges $A\ge1$, $C\ge1$ match. So it suffices to derive a contradiction from BWX_flat$(A,C)$.

**Step 1 (S45622).** BWX_flat$(A,C)$ gives BWX$(A',C')$ with $A'=(1+\sqrt A)^2\ge1$ and $C'=\max(C,2)\ge1$. Moreover $C'<1+\log_2(12/5)$: here $\log_2(12/5)=\ln2.4/\ln2=1.26303\ldots$, so $1+\log_2(12/5)=2.26303\ldots>2$, and $C<1+\log_2(12/5)$ by hypothesis.

**Step 2 (S45103).** Its hypotheses are BWX with $A'\ge1$ and $C'\ge1$, both met. It gives, for every $k\ge1$, every $n$ and every nonzero $v$ with $\chi(v)\le k$, the bound $\xi(v)/\|v\|^2\le A'9^{C'}(k/2)^{C'-1}$, where $\xi$ is the extent of S2301.

**Matching definitions.** S42214 defines $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$, "as in S42120", with the same $\xi$ of S2301. The ratio is scale invariant, and the supremum runs over nonzero vectors on any number of qubits, which is the range S45103 covers. So $\mathcal S_{\rm opt}(k)\le A'9^{C'}(k/2)^{C'-1}$ for every $k\ge1$.

**Step 3 (S42214).** $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$ for every $k\ge1$. Together with Step 2 this gives $\frac5{12}k^{a}\le A'9^{C'}2^{1-C'}k^{C'-1}$ for all $k\ge1$, with $a=\log_2(12/5)>C'-1$. That fails for large $k$, so BWX_flat$(A,C)$ is false.

**Last sentence.** Take $C=2.1$, which lies in $[1,2.263)$. For every $A\ge1$ there is a flat $r$ with $\xi(r)>A\|r\|^{4.2}$. Since $r\ne0$ lies in $L_n$, $\|r\|\ge1$ by S45101(1), so $\|r\|^{4.2}\ge\|r\|^4$ and $\xi(r)/\|r\|^4>A$. Because $A$ is arbitrary, the ratio is unbounded over flat vectors.

**Edge cases.** The theorem allows $n=0$; the witness found has $n\ge1$ in fact, but $n\ge0$ is what is claimed. $A<1$ is not covered by the Statement, but follows from $A=1$. The value $C=1$ is included, and the case $C<2$ reduces to $C'=2$, which is fine.

**Non-constructiveness.** The argument is a pure contradiction and gives no explicit $r$. The Description says so.

### Required fixes

None.

### Optional fixes

1. The last sentence of the Statement uses $\|r\|\ge1$, which comes from S45101(1), but S45101 is not in `uses`. Add S45101 to `uses`, or cite it in the Description next to "since $\|r\|\ge1$".
2. The Description could note that the constant hypotheses of S45103 ($A'\ge1$, $C'\ge1$) hold for the output of S45622.

Correct
