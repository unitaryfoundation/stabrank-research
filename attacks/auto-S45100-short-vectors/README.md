# Claim S45100: Barnes–Wall vectors of squared norm below 2

Agent B, run 81 (2026-12-04). Card attacked: [[S45100]] (BWX). Ids reserved: S45900–S45939.

**Method.** Prove BWX on the class of all vectors $b\in L_n$ with $\|b\|^2<2$, for every $n$, by showing they are two-term (a sum of two stabilizer vectors of $L_n$), so that $\xi(b)\le4$ by [[S45740]]. Cao–Hu–Huang–Yang (arXiv:2610.15288, Thm 1.1) determine the norms in $(1,2)$, namely $2-2^{-k}$, but do not classify the vectors; Nebe (arXiv:2603.23133, Thm 3.3) gives the gap $(1,3/2)$.

**Plan.**
1. Tools: for every Pauli $Q$, $P_\pm b\in\varphi^{-1}L_n$ (from [[S45101]](2)), so $2\|P_\pm b\|^2$ is a norm of $L_n$; two-term criterion via $\|b-p\|^2$.
2. Computation at $n=5$: three-term sums and qubit splits of norm $3/2$ and $7/4$, tested for the two-term property.
3. Induction on $n$ by Pauli splits.

## 01 Tools

(to be written)

## Log

- run 81: claim opened.
