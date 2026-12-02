# Referee report: S41571

Card: [[S41571]], reduction "$c_T>0$ ([[S41570]]) implies the exact form of the goal [[S0023]]". Referee: fresh-context subagent, 2026-12-02.

## Statement summary

If $c_T>0$, then for every $\epsilon>0$ there is $n_0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0$. This is the exact form of [[S0023]]; nothing is claimed for $\chi_\delta$.

## What I read

- Cards: [[S41571]], [[S0023]] (Statement), [[S0300]], [[S0001]], [[S41570]].
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 0 (the card's Evidence pointer), Section 3 and Section 8 (the card table: "S41570 implies exact S0023"; nothing else there bears on this card), and Section 7, bullet "Approximate rank: nothing".
- `attacks/round65-exponent/liu-zhou-source-check.md`, line 19 and line 21.

## Step-by-step check

1. **Lower bound for every $n$.** By [[S0300]], $c_T=\inf_{n\ge1}n^{-1}\log_2\chi(T^{\otimes n})$, so $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n\ge1$. Correct.

2. **Exponential beats polynomial.** For $n\ge2$, $2^{c_Tn}\ge n^{2+\epsilon}$ iff $c_Tn\ge(2+\epsilon)\log_2n$ iff $n/\log_2n\ge(2+\epsilon)/c_T$. The function $n/\log_2n$ is increasing for $n\ge3$ (its derivative in $n$ has the sign of $\ln n-1$) and tends to $\infty$, so the set of $n\ge3$ where the inequality holds is a tail $\{n\ge n_0\}$. Hence the Statement holds with that $n_0$, for each $\epsilon>0$. The proof's "once $n/\log_2n\ge(2+\epsilon)/c_T$" is this argument; the monotonicity that turns "once" into "for all $n\ge n_0$" is not written but is elementary. ($n=1$, where $\log_2n=0$, is irrelevant since $n_0$ may be taken $\ge3$.)

3. **Match with [[S0023]].** The Statement of [[S0023]] is: "There is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank); the approximate version asks the same for $\chi_\delta(T^{\otimes n})$ at some fixed $\delta>0$." The first clause is an existential in $\epsilon$; [[S41571]] gives the universal form (every $\epsilon>0$), which implies it (take $\epsilon=1$). "For all large $n$" is the same as "there is $n_0$ with ... for all $n\ge n_0$". The rank is the exact $\chi$ of [[S0001]] in both. So the conclusion is exactly (indeed slightly more than) the exact clause of [[S0023]].

4. **The approximate clause.** [[S41571]] says explicitly that nothing is claimed for $\chi_\delta$, and its proof gives nothing there: $\chi_\delta\le\chi$, so a lower bound on $\chi$ does not bound $\chi_\delta$ from below. The round-64 analysis (Section 7, last bullets) agrees. The card's phrase "the exact form of [[S0023]]" is therefore accurate.

## Issues

- None essential for this card.
- Minor. The monotonicity of $n/\log_2n$ (step 2) is implicit in the one-line proof.
- Remark for the coordinator, outside this card. [[S0023]] has status `proved` while its sealed Statement also names the approximate version. Its Description reads that clause as a separate question (tracked on [[S41800]]), and [[S41571]] covers only the exact clause. If the approximate clause is read as part of the assertion, the `proved` status of [[S0023]] is wider than what [[S41570]] and [[S41571]] give. This does not affect the verdict on [[S41571]], whose Statement is precise about its scope.

Verdict: Correct
