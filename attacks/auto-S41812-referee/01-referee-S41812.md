# Referee report on S41812

Card: [[S41812]], "Sharp span capture would give an exact exponent of at least 0.2284" (reduction, assumes [[S41673]], concludes [[S41810]]).

Referee: autonomous agent, run of 2026-12-01. The proof was written in round 65 by a collaborator; the referee had no part in it.

What was read: the Statement and Description of S41812; the full card [[S41673]]; the Statements of [[S0001]], [[S0300]] and [[S41810]]; Sections 0 and 1 of the source file `attacks/round64-spectral-point/13-adversary.md`.

**Verdict: Correct.**

## The proof, step by step

Write $F=\cos^2(\pi/8)$ and $r=\chi(T^{\otimes n})$.

1. *The hypothesis as quoted.* A positive answer to [[S41673]] is $\|P_WT^{\otimes n}\|^2\le F^n\dim W$ for every $n\ge1$ and every subspace $W$ of the $n$-qubit space spanned by stabilizer states. The Statement of S41812 quotes exactly this. Correct.

2. *The span of an exact decomposition.* By [[S0001]] there are stabilizer states $\phi_1,\dots,\phi_r$ and coefficients with $T^{\otimes n}=\sum_ic_i\phi_i$. Let $W=\mathrm{span}(\phi_1,\dots,\phi_r)$. It is spanned by stabilizer states, so the hypothesis applies to it, and $\dim W\le r$. Correct.

3. *Capture one.* $T^{\otimes n}\in W$ and $\|T^{\otimes n}\|=1$, so $\|P_WT^{\otimes n}\|^2=1$. Correct.

4. *The bound.* $1\le F^n\dim W\le F^nr$, so $\chi(T^{\otimes n})\ge F^{-n}$ for every $n\ge1$. Correct.

5. *The exponent.* By [[S0300]], $c_T=\lim_nn^{-1}\log_2\chi(T^{\otimes n})$, and the limit exists. Step 4 gives $n^{-1}\log_2\chi(T^{\otimes n})\ge\log_2(1/F)$ for every $n$, hence $c_T\ge\log_2(1/F)$. Only the existence of the limit is used; that it equals the infimum is not needed. Correct.

6. *The constant.* $1/F=2/(1+\cos(\pi/4))=4/(2+\sqrt2)=4-2\sqrt2=1.17157\ldots$, and $\ln(1.17157)=0.15835$, so $\log_2(4-2\sqrt2)=0.15835/0.69315=0.22845$, which is above $0.2284$. Correct.

7. *The conclusion card.* [[S41810]] asks whether one can prove $c_T\ge7/500$, equivalently $\chi(T^{\otimes n})\ge2^{7n/500}$ for every $n\ge1$. Step 4 gives $\chi(T^{\otimes n})\ge2^{0.2284n}\ge2^{0.014n}$ for every $n\ge1$, so a positive answer to S41673 is a positive answer to S41810 in both of its forms. Correct.

## Consistency of the hypothesis with known values

A reduction from a false hypothesis is correct and useless, so the referee compared the consequence $\chi(T^{\otimes n})\ge F^{-n}$ with what is known. It does not contradict anything on record: $F^{-n}$ is $1.17,1.37,1.61,1.88,2.21,2.59,3.03$ for $n=1,\dots,7$, far below the exact ranks $2,2,3,4,6,6$ and the bound $\chi(T^{\otimes7})\le9$, and asymptotically $\log_2(1/F)\approx0.228$ is below the upper exponent $0.3963$. For approximate rank the hypothesis would make the sparsification bound $O(\delta^{-2}F^{-n})$ tight, which no known construction beats. So nothing here decides S41673; this paragraph is a sanity check, not evidence for it.

## Frontmatter

- `uses: [S0001, S0300]`: the proof invokes the definition of $\chi$ and of $c_T$ and nothing else. Both are refereed definitions. The capture $\|P_W\psi\|^2$ is written out in the Statement, so [[S0040]] is not needed.
- `assumes: [S41673]`, `concludes: [S41810]`: correct, and neither id is repeated in `uses`.
- `proofs`: one file, the round 64 source of the question SA$_T$. The proof is the Description. The referee read Sections 0 and 1 of the source (which state the question and the constants $F$, $\xi=1/F=4-2\sqrt2$) and did not locate the sentence in Section 6 that the Evidence refers to. The verdict does not depend on it, since the argument is complete in the Description.

## Remarks (no change required)

1. The hypothesis is used only for spans that contain $T^{\otimes n}$. So the card proves slightly more than it states: $\chi(T^{\otimes n})\ge F^{-n}$ already follows from SA$_T$ restricted to spans of exact decompositions, and conversely $\chi(T^{\otimes n})\ge F^{-n}$ is exactly SA$_T$ on those spans. This restricted form is weaker than S41673 and is not carded.
2. The approximate-rank counterpart is [[S41671]], which is refereed and gives $\chi_\delta(T^{\otimes n})\ge(1-\delta^2)F^{-n}$ under the same hypothesis; at $\delta=0$ it reproduces step 4.

## Not done

`ledger/build.py` was not run in this session.
