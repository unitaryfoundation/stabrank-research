# Referee report: S41570

Card: [[S41570]], "Exponential exact stabilizer rank of T powers (Liu–Zhou), $c_T>0$". Referee: fresh-context subagent, 2026-12-02.

## Statement summary

$c_T>0$ ([[S0300]]). Equivalently, there is $c>0$ with $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$.

## What I read

- Cards: [[S41570]], [[S41565]], [[S41569]], [[S0300]], [[S0001]], and for context [[S41568]], [[S41561]], [[S0307]].
- `attacks/round65-exponent/liu-zhou-source-check.md` (the card's proof pointer; the deduction is its line 19).
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 0 to 3 and 8.
- Scope of this referee: the deduction of the Statement from [[S41565]] and [[S41569]]. I did not check [[S41565]] or its three OpenAI inputs ([[S41562]], [[S41563]], [[S41564]]) or the reduction [[S41566]]; those carry their own status. The Lean pointer in the Evidence section was not examined.

## Step-by-step check

1. **Hypothesis of [[S41569]].** [[S41569]] needs exactly the conclusion of [[S41565]]: a finite $S\supseteq\{A,B,C\}$, a spectral point $\phi$ on $S$ with the three EPR values at most $2^{2/3}$, $j\ge1$ and $\Psi\in V_j$ with $\phi(\Psi)>2^j$. The Statement of [[S41565]] supplies all of these, with the same definitions ([[S41561]]). Match is exact.

2. **First form, $c_T>0$.** [[S41569]] then gives $c_T\ge\log_2(2^{-j}\phi(\Psi))/(4(2^{3j}-1))>0$. (I checked that card separately in `03-referee-S41569.md`: Correct.) So $c_T>0$.

3. **Finite-$n$ form.** By [[S0300]], $c_T=\inf_{n\ge1}n^{-1}\log_2\chi(T^{\otimes n})$. Take $c=c_T>0$: then $n^{-1}\log_2\chi(T^{\otimes n})\ge c$, i.e. $\chi(T^{\otimes n})\ge2^{cn}$, for every $n\ge1$, not only for large $n$. This is the second sentence of the Statement.

4. **Equivalence of the two forms.** Conversely, if $\chi(T^{\otimes n})\ge2^{cn}$ for all $n\ge1$ with $c>0$, then the infimum in [[S0300]] is at least $c$, so $c_T\ge c>0$. The word "Equivalently" is justified. (Also $c_T\le\log_2(3)/4<\infty$ by [[S0006]], so $c_T$ is a genuine real number; not needed for the argument.)

5. **Definitions.** $\chi$ and $T^{\otimes n}$ are those of [[S0001]]; $c_T$ is that of [[S0300]] with $\psi=|T\rangle$. The source-check file states the same chain: witness, rank bound [[S41568]], transfer [[S0307]] with $d=3j$ and constant $4(2^{3j}-1)$, then [[S0300]]. Consistent with the cards.

## Issues

- None in the deduction.
- Remark (scope of the verdict). The whole mathematical weight of the card sits in [[S41565]], i.e. in the three statements quoted from the OpenAI manuscript. The round-64 analysis (Section 0 and Section 5) notes that these inputs imply a tensor in $(\mathbb C^{2^j})^{\otimes3}$ of asymptotic rank above $2^j$, refuting the extended asymptotic rank conjecture, and the card's own Evidence records a reading of a Lean route whose hypothesis implies a lower bound on $\omega$. This referee does not touch that; the verdict below is conditional on [[S41565]] exactly as the brief asks.
- Minor. The `uses` list contains [[S41565]] and [[S41569]] but the deduction also needs nothing else beyond [[S0300]] and [[S0001]], which are listed. Complete.

Correct given [[S41565]] and [[S41569]]: the Statement follows from them and [[S0300]] with no further input.

Verdict: Correct
