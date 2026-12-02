# Referee report: S41578

## Card and statement

S41578 (proposition, declared `proved`). Let $\phi$ be a spectral point on $S\supseteq\{A,B,C\}$ (S41561) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$. Take $\alpha_A,\alpha_B,\alpha_C\ge0$ and $E(U)=\sum_X\alpha_XH(U_X)$, where the $H(U_X)$ are the von Neumann entropies in bits of the marginals of $U/\|U\|$. If $E\le\log_2\phi$ on $E_{AB},E_{BC},E_{CA}$, then every nonzero $n$-qubit $U$ split into registers $A,B,C$ satisfies $E(U)\le\frac13(H_A+H_B+H_C)\le n/3$.

## What I read

- The card S41578 (Statement, Description).
- `attacks/round64-spectral-point/02-approximate-rank.md`, Sections 0 to 4 (conventions, Lemma 1.1, RG, Section 3, Proposition 4.1).
- Cards in `uses`: S41561 (definitions of spectral point, $E_{ab}$, register reading of qubit vectors) and S41568 (spectral rank bound, refereed).
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 1, for (P1) to (P3).

## Step-by-step check

1. **Evaluating $E$ on the EPR tensors.** By S41561, $E_{AB}=|00\rangle+|11\rangle$ on parties $A,B$, with one-dimensional factors elsewhere. As a qubit vector it has $n_A=n_B=1$ and $n_C=0$. S41561 allows registers of size $0$: $V_C=(\mathbb C^2)^{\otimes0}=\mathbb C$. The normalized state has $H_A=H_B=1$ and $H_C=0$. Padding $C$ with a $|0\rangle$ qubit would not change these values. So $E(E_{AB})=\alpha_A+\alpha_B$. The hypothesis gives $\alpha_A+\alpha_B\le\log_2\phi(E_{AB})\le2/3$, and cyclically for the other two pairs. $\log_2\phi(E_{ab})$ is finite because $\phi(E_{ab})\ge\phi(|00\rangle)=1$ (restriction monotonicity, (P1)).
2. **Triangle inequalities.** For the pure state $U/\|U\|$ on $ABC$: $H_A=H_{BC}\le H_B+H_C$, by Schmidt decomposition and subadditivity, and cyclically. Hence $a=\frac12(H_A+H_B-H_C)$, $b=\frac12(H_B+H_C-H_A)$ and $c=\frac12(H_A+H_C-H_B)$ are all $\ge0$.
3. **Change of variables.** I recomputed $a+c=H_A$, $a+b=H_B$ and $b+c=H_C$. Then $E=\alpha_A(a+c)+\alpha_B(a+b)+\alpha_C(b+c)=a(\alpha_A+\alpha_B)+b(\alpha_B+\alpha_C)+c(\alpha_A+\alpha_C)$. This is exact.
4. **Bound.** With $a,b,c\ge0$ and each pair sum at most $2/3$: $E\le\frac23(a+b+c)=\frac23\cdot\frac12\sum_XH_X=\frac13\sum_XH_X$.
5. **Dimension bound.** $H_X\le n_X$ because register $X$ has dimension $2^{n_X}$. So $\sum_XH_X\le n_A+n_B+n_C=n$.

**Class of minorants.** The Statement covers exactly the homogeneous linear forms $\sum_X\alpha_XH(U_X)$ with $\alpha_X\ge0$. The proof uses only the three pair-sum bounds and $a,b,c\ge0$. It never uses $\alpha_X\ge0$, so the conclusion also holds for real coefficients of either sign. The Statement is therefore slightly weaker than what is proved, which is harmless.

**Every spectral point covered.** The only properties of $\phi$ the proof uses are the three EPR inequalities and $\phi(E_{ab})\ge1$. These hold for every point allowed by the hypothesis, on any $S\supseteq\{A,B,C\}$, so the argument is uniform in $\phi$. S41568 is not needed for the Statement. It is used only in the "Why it matters" paragraph, where it identifies $2^{n/3}$ as the stabilizer cap.

**Sharpness (sanity check).** $\alpha_A=\alpha_B=\alpha_C=\frac13$ satisfies the hypothesis with equality whenever $\phi(E_{ab})=2^{2/3}$. For example, the uniform quantum functional gives equality in step 4. So the bound $\frac13\sum H_X$ cannot be improved within the class.

## Issues

- Minor, scope. The Statement is about homogeneous minorants. An affine minorant $\sum\alpha_XH_X-K$ with $K>0$ is not covered as stated. The Description's barrier claim still applies to it if the minorant is required on $E_{ab}^{\otimes N}$ for all $N$, which is natural since $\log_2\phi$ is additive under $\otimes$. Then $N(\alpha_A+\alpha_B)-K\le\frac23N$ for all $N$ forces $\alpha_A+\alpha_B\le\frac23$, and the same conclusion holds up to the constant $K$. A sentence on this would make the barrier claim in the Description airtight. It does not affect the Statement.
- Minor. The hypothesis $\alpha_X\ge0$ is unnecessary (see above).
- Minor. The Description's remark on the ring $E_{AB}^{j/2}\otimes E_{BC}^{j/2}\otimes E_{CA}^{j/2}$ checks out: it has $j$ qubits per register, maximally mixed marginals, and value at most $(2^{2/3})^{3j/2}=2^j$. It is outside the Statement.

No essential issues. The Statement holds exactly as written.

Verdict: Correct
