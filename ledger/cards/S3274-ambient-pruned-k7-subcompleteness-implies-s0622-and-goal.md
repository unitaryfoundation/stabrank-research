---
id: S3274
title: Ambient-Pruned k=7 Subcompleteness Implies S3103, S0622, and Goal S0023
kind: theorem
status: deprecated
referees: []
priority: normal
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, k7, goal-reduction, super-quadratic, ambient-subflat]
uses: [S0052, S0620, S3101, S3102, S3104, S3260, S3261, S3262, S3264, S3266, S3267, S3271]
assumes: []
concludes: []
related: [S0023, S0622, S3103, S3273]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3628
statement_sha: f548432fa5c71367
---

## Statement

Assume Conjecture `S3273` (Fixed $k=7$ Ambient-Pruned Jump-$\mathrm{Ov}_4$ and $\mathrm{Ov}_5$ Subcompleteness). Then:
1. Conjecture `S3103` holds;
2. The fixed $k = 7$ super-quadratic Dicke stabilizer rank conjecture `S0622` holds with
   $$\chi_{\mathrm{odd}}(\mathcal{D}_n^7) \ge \tilde{\Omega}\bigl(n^{7/3}\bigr) = \omega(n^2);$$
3. Consequently, the project goal `S0023` ($\chi(\mathcal{D}_n^k) = \omega(n^2)$ for fixed odd $k$) holds unconditionally at $k = 7$.

## Proof Summary

Suppose $\chi_{\mathrm{odd}}(\mathcal{D}_n^7) = R \le n^{7/3} / (\log n)^{10}$. Then $a_N \le \log_2 R \le \frac{7}{3}\log_2 n$ and the total number of deep hubs is $M \le O(R) \le n^{7/3} / (\log n)^{10}$. Choosing $d_3^* := T_*^{(4)} + 10 = \Theta(\log n)$, Theorem `S3271(1)` bounds the weight-7 Dicke capacity of $U_{\le d_3^*}^{(3)}$ by $|U_{\le a_N+17} \cap \Lambda_7| + \binom{M}{3}\binom{d_3^*}{7} \le O(R (\log n)^7) + O(n^7 (\log n)^{-23}) = o(\binom{n}{7})$. By Conjecture `S3273`, there exists a point $x_* \in (\Lambda_7 \setminus \{0^n\}) \setminus (U_{\le d_3^*}^{(3)} \cup \Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}} \cup \mathrm{Ov}_5(H_{\ge 3}))$ on a balanced witness component $S_t$. At $x_*$, Theorem `S3271` gives $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x_*) \equiv 1 \pmod{\varpi}$ while every high flat in $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ has dimension $> T_*(e_\alpha)$, contradicting Lemma `S3261`. Hence $R = \tilde{\Omega}(n^{7/3}) = \omega(n^2)$. See Theorem 7.3 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Overclaimed: reduction fields correct, but "S3103 holds" has no argument (the route calls S3273 strictly weaker) and S0023 is concluded without the transfer S0623/S0302
- 2026-10-30 attacks/round35-repair/succ-01-report.md: rests on the false Consequently, since S3273 gives no contradiction; concludes S0622 only, through S3627.
