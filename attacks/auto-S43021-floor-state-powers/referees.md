# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s43540

## Referee report: S43540

All four parts of the Statement are proved correctly. One sentence of the Description is false as written, and one is overstated. The Statement does not change.

Verdict: Correct with minor fixes

Sources checked: the card, README section "01 aligned fidelity is multiplicative" (Theorem 1.1 and proof), S0001, S0040, and arXiv:1808.00128 pp. 39–42 (Def. 9, Thm 5, Lemma 9, Cor. 2, eqs. 141–150, Lemma 11). I did not use the numerical table.

### Part 1

- ($\ge$). If $\Pi_1\in S_{n_A,m_1}$ and $\Pi_2\in S_{n_B,m_2}$, then $\Pi_1\otimes\Pi_2$ is a stabilizer projector with trace $2^{m_1+m_2}$. This gives $F_{m_1+m_2}(\phi\otimes\psi)\ge F_{m_1}(\phi)F_{m_2}(\psi)$, so $a(\phi\otimes\psi)\ge a(\phi)a(\psi)$. Correct.
- Corollary 2 holds for every stabilizer projector $\Pi$ on $AB$. I checked the paper's proof independently.
  - $(\Pi\otimes I)|\Phi_n\rangle$ is a nonzero projection of a stabilizer state by commuting Paulis, so it is a tripartite stabilizer state on $A,B,C$.
  - Lemma 9 (BFG) gives local Cliffords that bring it to a product of $|0\rangle$, EPR pairs and GHZ states. Reshaping $C$ back into an input register gives $M=(W_A\otimes W_B)\,\Pi\,V$ with $V$ invertible.
  - The range of $M$ is a tensor product of: $|0\rangle$ on single qubits, free qubits (from AC or BC pairs), $|\Psi^+\rangle_{AB}$, and $\mathrm{span}\{|00\rangle,|11\rangle\}_{AB}$ (from GHZ). Factors with an input only (from $|0\rangle_C$ or CC pairs) do not change the range.
  - $\Pi$ is the orthogonal projector onto its own range, so $\Pi=W^\dagger P_{\rm prod}W$. This is eq. (139)–(140) with rank $2^{a+b+c}$. No hypothesis is needed.
- Cauchy–Schwarz (eq. 142) is right as written: $|\langle\phi\psi|\omega_{\alpha\beta\gamma}\rangle|^2\le2^{-d}\langle\phi|\Pi^A_{\alpha\gamma}|\phi\rangle\langle\psi|\Pi^B_{\beta\gamma}|\psi\rangle$.
- In the rotated frame, $\sum_\beta\Pi^B_{\beta\gamma}=I_{b+d}\otimes|\gamma\rangle\langle\gamma|\otimes|0\cdots0\rangle\langle0\cdots0|$. This is a diagonal computational-basis stabilizer projector of rank $2^{b+d}\le2^{n_B}$, so it is bounded by $2^{(b+d)/2}F_{b+d}(\psi)\le2^{(b+d)/2}a(\psi)$ for every $\gamma$.
- Likewise $\sum_{\alpha,\gamma}\Pi^A_{\alpha\gamma}$ has rank $2^{a+c+d}$ and is bounded by $2^{(a+c+d)/2}a(\phi)$.
- $F_j$ and $a$ are invariant under Clifford unitaries ($U\Pi U^\dagger\in S_{n,j}$), so absorbing $U_A,U_B$ is legitimate.
- The exponents add up: $2^{-d}2^{(b+d)/2}2^{(a+c+d)/2}=2^{(a+b+c)/2}=2^{m/2}$. So $F_m(\phi\otimes\psi)\le a(\phi)a(\psi)$ for every $m$. Hence $a$ is multiplicative, and by induction $F(\otimes_j\psi_j)\le a(\otimes_j\psi_j)=\prod_ja(\psi_j)$.
- Part 1 is correct.

### Part 2

- $F_0\le a$ holds by definition.
- $S_{n,n}=\{I\}$, so $F_n=2^{-n/2}$.
- $F_m\le2^{-m/2}\le1$, so $a\le1$.
- Part 2 is correct. The README's extra clause "$a=F$ iff aligned" is a restatement of the definition of alignment.

### Part 3

- $\theta$ is a stabilizer state. $|0\rangle|\Phi_m\rangle|0\rangle$ is one, and $C'^*$ is a Clifford: conjugation sends $X,Z\mapsto X,Z$ and $Y\mapsto-Y$, and $C'^*$ normalises the Pauli group.
- Inner product. $(C'^*)^\dagger\psi^*=(C'^\dagger\psi)^*=\psi'^*$, so $\langle\theta|\psi\otimes\psi^*\rangle=\Gamma\langle\Phi_m|\omega\otimes\omega^*\rangle=2^{-m/2}\Gamma=F_m(\psi)$, which is real and nonnegative. This holds for every $m$, including $m=0$ and $m=n$, and agrees with eqs. 147–149. Hence $F(\psi\otimes\psi^*)\ge F_m(\psi)^2$ for all $m$, so $F(\psi\otimes\psi^*)\ge a(\psi)^2$.
- Notation (minor): the README writes $\theta=(C'\otimes C'^*)|0^{n-m}\rangle|\Phi_m\rangle|0^{n-m}\rangle$. This is right only with the paper's register labels $A B A' B'$, where $\Phi$ joins $B$ to $B'$. With the literal left-to-right order, $C'^*$ would act on the second copy as $(B',A')$ instead of $(A',B')$. It is best to state the labels.
- Exact even powers. If $\psi^*=e^{i\gamma}C\psi$, then $\phi=\psi^{\otimes L}$ satisfies $\phi^*=e^{iL\gamma}C^{\otimes L}\phi$. So $\phi\otimes\phi$ equals $\phi\otimes\phi^*$ up to a phase and the Clifford $I\otimes C^{\dagger\otimes L}$. Both are invariances of $F$.
  - Lower bound: $F(\psi^{\otimes2L})\ge a(\phi)^2=a(\psi)^{2L}$ by part 1.
  - Upper bound: $F\le a(\psi^{\otimes2L})=a(\psi)^{2L}$ by part 1.
  - The bound is correct, and "real amplitudes" is the case $C=I$, $\gamma=0$.
- Odd powers. $F$ is supermultiplicative, since a product of stabilizer states is a stabilizer state. So $a^{2L}F(\psi)\le F(\psi^{\otimes2L+1})\le a^{2L+1}$. Also $F(\psi)\ge2^{-n}>0$, so the $(2L+1)$-th root tends to $a$.
  - The limit claim is correct.
  - The limit is asserted only under the Clifford-conjugate hypothesis, and that is how the card reads.
- Optional strengthening, not required: $a(\psi^*)=a(\psi)$, because conjugation preserves $S_{n,m}$. Part 1 then gives $F(\psi\otimes\psi^*)\le a(\psi)^2$, so in fact $F(\psi\otimes\psi^*)=a(\psi)^2$ for every $\psi$.

### Part 4

- Let $f=\psi^{\otimes L}$. Then $a^L\ge F(f)\ge A^{-1}\chi(f)^{-C}\ge A^{-1}\chi(\psi)^{-LC}$, using $\chi(\psi^{\otimes L})\le\chi(\psi)^L$.
- Take logs, divide by $L$ and let $L\to\infty$. This gives $\log_2a\ge-C\log_2\chi(\psi)$, and $\chi\ge2$ makes the division legitimate.
- Part 4 is correct.
- The hypotheses "$A>0$" and "$n\ge1$" are implicit and harmless.
- The README's liminf variant is also right: pass to a subsequence that realises the liminf.

### Hypotheses and Description

- The Statement needs no extra hypothesis.
- **Fix 1 (Description, the sentence is false).** "Since $a$ is multiplicative, products of states never beat their best factor."
  - This holds only if the rank of the product is bounded by $\chi(\phi)\chi(\psi)$ (by the mediant inequality).
  - If $\chi(\phi\otimes\psi)<\chi(\phi)\chi(\psi)$, the product's ratio $\log(1/(a(\phi)a(\psi)))/\log\chi(\phi\otimes\psi)$ can exceed both factors' ratios. The README's own plan relies on this: $\chi(w^{\otimes2})=3$ would give $1.785>1.415$.
  - The same sentence appears in README "What it changes" ("An improvement needs a single entangled low-rank state").
  - Replace it with: "a product beats its best factor only if its stabilizer rank is strictly submultiplicative".
- **Fix 2 (Description, overstated).** "A floor that rests on alignment can use only states with $F\ge1/4$, or states on at most 3 qubits."
  - Corollaries 3 and 4 are sufficient conditions for alignment, not necessary ones.
  - Write instead: "can use only states known to be aligned, such as those with $F\ge1/4$ or on at most 3 qubits".
- The remaining claims check out: "1.415" is $\log_2(8/3)=1.41504$, the arithmetic in "$a<0.2111$" is right, and the comparison with Theorem 5 is accurate. I did not check the novelty claim. The argument is a direct adaptation of eqs. 141–149.
