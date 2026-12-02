# Referee report on S42004 (reduction: RG with a general witness gives $\chi_{\delta/2}(T^{\otimes m})\ge\rho^{\lfloor m/(A\log_2^4m)\rfloor}$, hence S41800)

Referee: independent agent, 2026-12-02. Not the author of the card or of the proof file. The companion report on S42003 is `05-referee-S42003.md` (verdict there: Correct).

## What I read

- `ledger/cards/S42004-...md`: Statement, Description, Evidence, History.
- `attacks/auto-S41576-referee/04-synthesis-and-rate.md`, Proposition B and its proof.
- Statements of `S0001`, `S0040`, `S41577`, `S41576`, `S41575`, `S41800`, `S42003`. Also the Description and History of S41576 and S41577.

**Verdict: Correct.**

The Statement is true, including the range "every $m\ge2$" and the conclusion S41800. One inequality of the proof ($N\le m$) is asserted without justification; it holds for every valid constant $A_{3j}$ and the two-line justification is in Step 2 below.

## The proof, step by step

Data. RG (S41575) is an existence statement; "holds with $j,\Psi,\rho,\delta$" means these are witnesses, together with some party set and spectral point $\phi$. $\Psi$ is a unit vector in $V_j$, on $3j$ qubits (S41576 writes $|0^{3j}\rangle$ for its register), $\rho>1$, $0<\delta<1$. This is how S41576 quantifies them too.

### Step 0. The constants are well defined

$\delta<1$ gives $\log_2(2/\delta)>1$, so $A=A_{3j}(1+\log_2(2/\delta))^4>16A_{3j}$. For $m\ge2$, $\log_2m\ge1$, so $A\log_2^4m>0$ provided $A_{3j}>0$, and $N=\lfloor m/(A\log_2^4m)\rfloor$ is a well-defined integer $\ge0$. ($A_{3j}>0$ for every valid constant; see Step 2.)

### Step 1. The case $N=0$

The claim is $\chi_{\delta/2}(T^{\otimes m})\ge1$. True: S0040 defines $\chi_\delta$ as a minimum over $M\ge1$. Correct.

### Step 2. $N\le m$ (asserted without proof; true)

The proof file writes "Otherwise $N\le m$". This needs $A\log_2^4m\ge1$, that is, a lower bound on $A_{3j}$. S42003 only says "there is a constant $A_q$", and the Statement of S42004 says "the constant of S42003", so the reader may take any valid constant. One cannot simply enlarge it: the bound of S42004 gets weaker as $A$ grows, so the Statement must be proved for the constant given. The step is still true, for either reading:

- The constant built in the proof of Proposition A is $A_q=G_qK(1+\log_2G_q)^4$ with $G_q\ge1$ and $K\ge1$ ($K\ge1$ because approximating $-\mathbb 1$ within $\frac12$ needs a nonempty word). So $A_q\ge1$.
- Any valid constant satisfies $A_q\ge0.71$. Take $\Psi_0=|F\rangle\otimes|0^{q-1}\rangle$ with $|F\rangle$ the one-qubit state of Bloch vector $(1,1,1)/\sqrt3$. Its overlap with any stabilizer state $s$ is $\langle F|\big(\langle0^{q-1}|s\rangle\big)$, and $\langle0^{q-1}|s\rangle$ is zero or a one-qubit stabilizer state times a scalar of modulus at most $1$; so $|\langle\Psi_0|s\rangle|^2\le\frac12(1+\frac1{\sqrt3})<0.7887$. A circuit of $H$, $S$, CNOT with no $T$ gate prepares a stabilizer state, so its distance to $e^{i\theta}\Psi_0$ is at least $\sqrt{2-2\sqrt{0.7887}}>0.473$ for every $\theta$. With $\epsilon=0.47\le\frac12$, S42003 forces $1\le A_q\log_2^4(1/0.47)<1.41A_q$.

Either way $A>16\cdot0.71>11$, so $A\log_2^4m>11$ and $N<m/11<m$ for $m\ge2$. In particular $N=0$ for $m\le11$.

This is the only step of the proof that is not justified in the proof file or the Description. It should get one sentence there. It does not affect the Statement.

### Step 3. Applying S42003

For $N\ge1$: $\epsilon_1=\delta/(2N)$ satisfies $0<\epsilon_1\le\delta/2<\frac12$. So S42003 applies on $q=3j$ qubits: there are $\theta$ and a circuit $C_1$ of $H$, $S$, CNOT, $T$ gates on $3j$ qubits with at most $t_1=A_{3j}\log_2^4(2N/\delta)$ $T$ gates and $\|C_1|0^{3j}\rangle-e^{i\theta}\Psi\|\le\delta/(2N)$. Correct. ($\theta$ depends on $N$; this is harmless.)

### Step 4. Tensor power

For unit vectors, $\bigotimes_ia_i-\bigotimes_ib_i=\sum_k a_1\otimes\cdots\otimes a_{k-1}\otimes(a_k-b_k)\otimes b_{k+1}\otimes\cdots\otimes b_N$ and each summand has norm $\|a_k-b_k\|$. Here $a_i=C_1|0^{3j}\rangle$ is a unit vector because $C_1$ is unitary, and $b_i=e^{i\theta}\Psi$ is a unit vector. So
$$\|C_1^{\otimes N}|0^{3jN}\rangle-e^{iN\theta}\Psi^{\otimes N}\|\le N\cdot\frac\delta{2N}=\frac\delta2.$$
$C=C_1^{\otimes N}$ is $N$ copies of $C_1$ on disjoint registers: a circuit of the same four gate types on $3jN$ qubits whose $T$-count is $N$ times that of $C_1$, at most $Nt_1$. The phase is $e^{iN\theta}$. Correct.

### Step 5. The count

$\log_2(2N/\delta)=\log_2N+\log_2(2/\delta)\le\log_2m+\log_2(2/\delta)\le(1+\log_2(2/\delta))\log_2m$. The first inequality is $N\le m$ (Step 2); the second uses $\log_2m\ge1$ (that is $m\ge2$) and $\log_2(2/\delta)>0$. Raising to the fourth power (both sides positive):
$$t_1\le A_{3j}(1+\log_2(2/\delta))^4\log_2^4m=A\log_2^4m,\qquad Nt_1\le N\,A\log_2^4m\le m,$$
the last by the definition of $N$ as a floor. The true $T$-count of $C$ is an integer at most $Nt_1$, so it is at most $m$. Correct.

Hence, with $n=3jN$ and $\lambda=0$ in the definition of S41577, $\tau_{\delta/2}(e^{iN\theta}\Psi^{\otimes N})\le m$. This is established for the phase-rotated vector, which is the one used next. Correct.

### Step 6. Transfer (S41577)

S41577: for a unit vector $\psi$ and $\delta_1,\epsilon\ge0$ with $\delta_1+\epsilon\le1$ and every $m\ge\tau_\epsilon(\psi)$, $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\psi)$.

Applied with $\psi=e^{iN\theta}\Psi^{\otimes N}$ (a unit vector on $3jN$ qubits), $\delta_1=\epsilon=\delta/2$. Hypotheses: $\delta_1+\epsilon=\delta<1$, and $m\ge\tau_{\delta/2}(\psi)$ by Step 5, for this same $\psi$. Conclusion: $\chi_{\delta/2}(T^{\otimes m})\ge\chi_\delta(e^{iN\theta}\Psi^{\otimes N})$. Correct.

The proof does not use the second clause of S41576 (which would need $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$ without the phase, not established). It goes through S41577 directly. That is the right route.

### Step 7. Phase invariance

S0040: $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ and $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$. $\|P_S(e^{i\alpha}\psi)\|=\|P_S\psi\|$, so $\mathrm{cap}_M$ and $\chi_\delta$ do not change under a phase. So $\chi_\delta(e^{iN\theta}\Psi^{\otimes N})=\chi_\delta(\Psi^{\otimes N})$. Correct.

### Step 8. First clause of S41576

Statement of S41576, first clause: "If S41575 holds with $\phi$, $j$, $\Psi$, $\rho$, $\delta$, then for every $N\ge1$: $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$". The clause is there, for every $N\ge1$, with the same $\Psi$, $\rho$, $\delta$ and the same $\chi_\delta$. Here $N\ge1$. So $\chi_{\delta/2}(T^{\otimes m})\ge\rho^N$. Correct.

### Step 9. The goal S41800

S41800: "There are constants $0<\delta<1$ and $\epsilon>0$ such that $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$."

$N>m/(A\log_2^4m)-1$, and $(m/(A\log_2^4m)-1)\log_2\rho\ge3\log_2m$ for all large $m$ because $\rho>1$ and $A$ are fixed and $m/\log_2^5m\to\infty$. So $\chi_{\delta/2}(T^{\otimes m})\ge\rho^N\ge m^3$ for large $m$. This is S41800 with its $\delta$ equal to $\delta/2\in(0,\frac12)$ and its $\epsilon$ equal to $1$. Correct. (The bound is in fact $2^{\Omega(m/\log^4m)}$.)

**Proposition B is proved, with the one-sentence addition of Step 2.**

## Frontmatter

- `kind: theorem`, `status: proved`, `proofs` pointing to `attacks/auto-S41576-referee/04-synthesis-and-rate.md`: the file exists; its Proposition B has the same statement as the card.
- `assumes: [S41575]`, `concludes: [S41800]`: this is the implication proved. Both fields given, as the README requires. Neither id is repeated in `uses`. Correct.
- `uses: [S0001, S0040, S41576, S41577, S42003]`: S0001 ($T^{\otimes m}$), S0040 ($\chi_\delta$, phase invariance), S41576 (first clause), S41577 (transfer and $\tau$), S42003 (synthesis). Complete and not padded. S41568 enters only through S41576; right not to list it.
- Effective status. S41576 is declared refereed, but its History says its effective status stays at proved until S41567 has a referee; S42004 inherits that. S42003 has this referee's report (`05-referee-S42003.md`, Correct).
- `related: [S41584, S41582]`: context only; not opened.

## Remarks

1. Step 2 ($N\le m$) is asserted, not proved, in the proof file and in the Description. It is true for every valid constant $A_{3j}$ (any such constant is at least $0.71$, and the one constructed in Proposition A is at least $1$). Suggested sentence for the Description: "$N\le m$ because $A\ge16A_{3j}\ge1$".
2. Duplicate edge. S41576 already carries `assumes: [S41575]`, `concludes: [S0023, S41800]`. With S42004 there are two reduction cards for the edge S41575 $\to$ S41800. S41576's Statement gives S41800 only for an exact Clifford+$T$ witness; S42004 gives it for every witness on carded statements. The coordinator may want to say so in S41576's History or drop S41800 from its `concludes`. This is bookkeeping, not mathematics.
3. The phase. By the remark in `05-referee-S42003.md`, the phase $\theta$ of S42003 can be removed for states. S42004 handles the phase correctly as it stands and needs no change.
4. The bound is vacuous for small $m$: $N=0$ unless $m\ge A\log_2^4m$, and $A>11$. Nothing wrong with that; "every $m\ge2$" is true as stated.
5. The exponent $4$ in $\log_2^4m$ is inherited from S42003 and is not optimal, as the card says.
6. The card proves nothing about RG itself, as its Description says.

## Not done

- No literature input is used directly by Proposition B; the literature enters only through S42003 (see `05-referee-S42003.md`: Dawson–Nielsen opened and checked, density verified by computation, Barenco et al. from memory).
- I relied on the Statements of S41576 and S41577 as refereed cards and did not re-prove them. I did not open S41561 (definition of $V_j$ and of spectral points) or S41568; that $V_j$ sits on $3j$ qubits is taken from the Statement of S41576.
- The numerical values in Step 2 ($0.7887$, $0.473$, $1.41$, $0.71$) were computed by hand, not by machine. Only $A_{3j}\ge\frac1{16}$ is needed, so there is a wide margin.
- I did not open any other file of `attacks/auto-S41576-referee/`, did not run `ledger/build.py`, and did not edit the ledger.
