# Round 40: conditioned phase bases

Branch `oganesson`, 2026-10-31. Target: a conditioned phase basis for a span of $s$ full-support phases, so that $\log_2\xi(v)\le O(\chi(v)^c)$ with $c<\frac12$. By the reduction of S2322 this gives $\chi_\delta(T^{\otimes n})\ge n^{1/c-o(1)}$, the goal S0023. This is the capture exponent of round 23 (S0044, S0046, S0067) in another form.

## Outcome

No superquadratic bound and no exponent below $\frac12$. The literal target is false, and $\tau(V)$ replaces it.

## Cards

33 proved cards in four lines, 34 with S4532, all refereed. Referees U01-U09: 28 Correct, 4 Minor, 1 Overclaimed (S4574, repaired before sealing), no Wrong. Four questions, S4580-S4583.

- **M01, S4540-S4547.** S4541: the two-arm chain has $\lambda^*=2^{-s/2}$ exactly, so $\lambda^*\ge2^{-s^c}$ fails for every $c<1$, yet $\xi_V\le s+1$. S4547: $\tau(V)=\min_{W\supseteq V}\dim W/\lambda^*(W)$ bounds $\xi$ and $K$. S4544: heavy-letter recursion. S4545: superspace basis for product phases. S4542: the gadget span has exactly 7 phases and only $V^{(6)}$ is rigid.
- **M02, S4550-S4556.** S4552: $t\log_2(2t)\ge(\frac\beta8-o(1))n^2$ for $\chi_\delta(T^{\otimes n})$, $\beta=0.2284$, a factor 4.38 over S4391. S4554: the chain method is capped at $n+\frac{n(n+1)}{4L}$.
- **M03, S4560-S4569.** The test family, chain plus sunflowers, has $s\le\mathcal B\le6s-4$ and $\lambda_{\min}\ge\frac1{2(q+3)}$ (S4567, S4568), so it is no obstruction. S4564: free lists are quasipolynomial.
- **M04, S4570-S4577.** Exactly two $(6,6,4)$ maps (S4572). The real rank of $\delta_0$ is exactly 7 at $h=5,6$ (S4575). Constant-weight tensors have exponent in $[2.137,2.22)$ (S4577). $E(h)\le2^{0.4h}$ is undecided.

## Corrections to what was said during rounds 39 and 40

- The target of round 40 is not new. It is the capture exponent of round 23.
- S4530 ($K_V\le s^2$) was false by $E(6)\le7$. It is refuted and superseded by S0067.
- Layers of $D^n_k$ do have a $\binom nk$ loss in comparison with $|0^n\rangle$. For fixed $k$ the trivial bound $\binom nkE(n)$ with S4532 is smaller.
- Statements cannot be edited once sealed. S4567 leaves "$D$ is an integer" implicit, recorded in its History.

## Next

- S4580: is $\tau(V)\le2^{O(s^c)}$ for some $c<\frac12$? A yes gives S0023. M01's concrete step is a KMS-type leaf test in the recursion of S4544.
- S4581: a generator fixing $n^{1+\epsilon}$ terms at constant mass cost.
- S4582: the compression inequality, which would make free lists polynomial.
- M03's obstruction test: a chain carrying the relation of S4461 with a shared factor.
- S4583: $(10,m,16)$ maps with $m\le24$.
