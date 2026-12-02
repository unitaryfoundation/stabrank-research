# Referee report: S41569

Card: [[S41569]], reduction "strict-gap spectral point implies $c_T>0$" (Liu–Zhou Theorem 1, transfer through [[S0307]]). Referee: fresh-context subagent, 2026-12-02. I did not write any of the cards or proof files involved.

## Statement summary

If [[S41565]] holds with $\phi$, $j$ and $\Psi\in V_j$, then $c_T\ge\log_2(2^{-j}\phi(\Psi))/(4(2^{3j}-1))>0$, and consequently $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n\ge1$.

## What I read

- Cards: [[S41569]] (Statement and Description), [[S41565]], [[S41568]], [[S41561]], [[S0307]], [[S0300]], [[S0001]].
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 0 to 3 (lines 1 to 45) and Section 8.
- `attacks/round65-exponent/liu-zhou-source-check.md` (whole file; the transfer paragraph is line 19).
- Not read: the Liu–Zhou PDF, the OpenAI manuscript, the cited corollary of arXiv:2411.15789 (only the paper's alternative route needs it; the card's proof does not).

## Step-by-step check

1. **Setting up $\rho$ and $q$.** From [[S41565]]: $\phi$ is a spectral point on $S\supseteq\{A,B,C\}$ with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, $j\ge1$, $\Psi\in V_j$, $\phi(\Psi)>2^j$. So $\rho:=2^{-j}\phi(\Psi)>1$ and $\Psi\ne0$ (since $\phi(0)=0$). By [[S41561]], $\Psi\in V_j$ is a vector on $3j$ qubits (registers of $j$ qubits each, one-dimensional factors at the other parties). Put $q=2^{3j}$. Correct.

2. **$\Psi$ is not a stabilizer state.** [[S41568]] with $n=3j$ (its hypotheses are exactly the EPR condition of [[S41565]] and a register split, here $j,j,j$) gives $\phi(s)\le2^{n/3}=2^j$ for every $3j$-qubit stabilizer state $s$. $\phi$ is invariant under nonzero scalars ([[S41561]], fact (P1)), so $\phi(cs)\le2^j$ for every nonzero multiple too. Since $\phi(\Psi)>2^j$, $\Psi$ is not a multiple of a stabilizer state. Correct, and this is exactly the hypothesis "non-stabilizer vector on $d$ qubits" of [[S0307]].

3. **$\chi(\Psi^{\otimes m})\ge\rho^m$.** The last clause of [[S41568]] with $n=3j$, $N=m$: $\chi(\Psi^{\otimes m})\ge(2^{-j}\phi(\Psi))^m=\rho^m$. The regrouping it uses (register $A$ of $\Psi^{\otimes m}$ = the $m$ copies of register $A$) is the party-wise tensor product of [[S41561]], so multiplicativity applies; $\chi$ does not depend on the register split. Correct.

4. **Transfer.** [[S0307]] is stated for a non-stabilizer vector $\psi$ on $d$ qubits with $q=2^d$; here $d=3j$ is the number of qubits of $\Psi$ (not the local dimension $2^j$ of a register, which is the $d$ of [[S41572]]). It gives, for every $m\ge1$, $\chi(\Psi^{\otimes m})\le(m+1)^{q-1}\chi(T^{\otimes4(q-1)m})$, with $q-1=2^{3j}-1$. I rechecked the second inequality of [[S0307]] independently: $\binom{m+q-1}{q-1}=\prod_{i=1}^{q-1}\frac{m+i}{i}\le(m+1)^{q-1}$, and $\chi(T^{\otimes k})$ is nondecreasing in $k$ (project one qubit on $\langle0|$). So the constant $4(2^{3j}-1)$ is the one the card states.

5. **Limit.** Combining 3 and 4 with $N_m=4(q-1)m$: $\frac{1}{N_m}\log_2\chi(T^{\otimes N_m})\ge\frac{\log_2\rho}{4(q-1)}-\frac{\log_2(m+1)}{4m}$. By [[S0300]] the sequence $n^{-1}\log_2\chi(T^{\otimes n})$ converges to $c_T$, so its subsequence along $N_m$ does too, and $m\to\infty$ gives $c_T\ge\log_2\rho/(4(2^{3j}-1))$. Equivalently: step 3 and [[S0300]] give $c_\Psi\ge\log_2\rho$, and the exponent clause of [[S0307]] gives $c_\Psi\le4(2^{3j}-1)c_T$; same bound. The right side is $>0$ because $\rho>1$ and $j\ge1$. This is the formula of the Statement exactly.

6. **Last clause.** [[S0300]] states $c_T=\inf_{n\ge1}n^{-1}\log_2\chi(T^{\otimes n})$, so $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n\ge1$. Correct (this clause holds for any value of $c_T$; the positivity comes from step 5).

## Issues

- None essential.
- Minor (wording). The Description calls the upper half of [[S0307]] "machine-checked, for every vector"; the ledger Statement of [[S0307]] carries the non-stabilizer hypothesis. The proof verifies that hypothesis (step 2), so nothing depends on the Lean scope.
- Minor (presentation). The Statement cites [[S41570]] for the last clause while [[S41570]] uses this card. It is a cross-reference to the form of the conclusion, not a dependency ([[S41570]] is under `related`, not `uses`), so there is no circularity.
- Remark. The constant is not effective ($\phi$, $j$, $\Psi$ come from an existence argument); the card says so. The scope note (exact rank only, nothing for $\chi_\delta$) is accurate: both [[S41568]] and [[S0307]] are exact.

Verdict: Correct
