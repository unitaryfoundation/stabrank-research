# Referee report: S41565

Referee: independent agent (auto-S41569 referee round), 2026-12-02. Not the prover.

## Card and statement

[[S41565]] (Liu-Zhou Claim 1, status proved). There are a finite party set $S\supseteq\{A,B,C\}$, a spectral point $\phi$ on $S$ ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, an integer $j\ge1$ and $\Psi\in V_j$ with $\phi(\Psi)>2^j$.

Scope of this verdict: **Correct means correct conditional on [[S41562]], [[S41563]], [[S41564]] exactly as stated in their cards.** Those three statements are quoted from the OpenAI preprint [OAI26] and are refereed separately; I did not check them.

## What I read

- Statements of [[S41561]], [[S41562]], [[S41563]], [[S41564]], [[S41565]], [[S41566]].
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 1 and 4 (lines 1-60).
- `attacks/round65-exponent/liu-zhou-source-check.md` (the card's `proofs` pointer; whole file).
- Liu-Zhou, `hexagon:2611.01073v1`, fetched from https://hexagonmath.org/pdf/2611.01073v1 on 2026-12-02: Claim 1 (p. 3) and its proof (p. 4).

## Step-by-step check

1. **Derivation.** [[S41565]] is obtained by applying [[S41566]], whose hypotheses are exactly [[S41562]], [[S41563]], [[S41564]]. I checked [[S41566]] line by line in `01-referee-S41566.md` (Verdict: Correct): points, distances ($\frac23$, $\frac13$, $\frac1{\sqrt3}$), weights $(1,1,1,0)$, extension point $p$ at distance $\frac13$ from each corner, midpoint identification $d(p,M)=0$, contradiction $\frac13\ne\frac1{\sqrt3}$.
2. **Choice of $S$ and $\phi$.** $S=\{A,B,C,M\}$, finite, contains $A,B,C$. $\phi$ from [[S41562]] on $S$; it is a spectral point on $S$ in the sense of [[S41561]] ($|S|=4\ge2$).
3. **EPR bound.** $d_\phi(A,B)=d_\phi(B,C)=d_\phi(C,A)=\frac23\cdot1$, so $\phi(E_{ab})=2^{2/3}$ on each side, meeting the bound $\le2^{2/3}$ with equality. $E_{ab}$ here is the [[S41561]] tensor with one-dimensional factors at the other two parties, as in the statement.
4. **Format of the witness.** The contradiction hypothesis in [[S41566]] ranges over $V_j$ of [[S41561]] for this $S$: $j$ qubits at each of $A,B,C$, one-dimensional at $M$. Its negation yields $j\ge1$ and $\Psi\in V_j$ with $\phi(\Psi)>2^j$ for the original $\phi$ on $S$ (not the extension $\phi'$, which only appears inside the contradiction). This is exactly the format in the statement, and agrees with Liu-Zhou's $V_j=(\mathbb C^{2^j})^{\otimes3}\otimes\mathbb C^1$ via $(\mathbb C^2)^{\otimes j}\cong\mathbb C^{2^j}$.
5. **Strength of the statement.** The card's statement is weaker than what [[S41566]] gives (it allows any finite $S\supseteq\{A,B,C\}$ instead of fixing $S=\{A,B,C,M\}$), so the specialisation is immediate. The Description notes the four-site version.
6. **Comparison with the source.** Liu-Zhou's Claim 1 reads: there exist a spectral point $\phi$ on $S=\{A,B,C,M\}$ satisfying (1) (the three EPR values $\le2^{2/3}$), an integer $j\ge1$, and a state in $V_j$ with $2^{-j}\phi>1$. Same content as the card, with $S$ fixed. Their proof on p. 4 is the argument of [[S41566]].
7. **Non-triviality sanity.** The witness is necessarily nonzero and not a stabilizer state (by [[S41568]] stabilizer states have $\phi\le2^j$); consistent with the claim. The statement is existential; no $j$, $\Psi$ or gap size is produced, as the cards say.

## Issues

- Minor. The `proofs` pointer `liu-zhou-source-check.md` gives only a compressed version of the argument (its paragraph "From the three inputs to the exponent"); the line-by-line proof is in the Description of [[S41566]] and in Section 4 of the round-64 analysis file. Both are in the repository and correct, so this is a pointer-quality remark only.
- Minor, outside the Statement. The Description says that with $S=\{A,B,C\}$ the uniform quantum functional has maximum exactly $2^j$ on $V_j$. Plausible ($F^\theta\le\prod_ad_a^{\theta_a}=2^j$, attained by the level-$2^j$ unit tensor) and immaterial to the verdict.
- Context, not a defect of the deduction: as the analysis file (Section 5) and [[S41572]] note, the conclusion implies a tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, of asymptotic rank above $d$. The whole weight of this card therefore rests on [[S41562]]-[[S41564]]; the effective status should follow their referee verdicts.

No essential issue in the deduction.

Correct conditional on [[S41562]], [[S41563]], [[S41564]] as stated.

Verdict: Correct
