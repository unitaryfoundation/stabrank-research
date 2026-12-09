# S46463 (FF): conditioned lists and frames, dense support profiles

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor between the container $U_r$ and spans of stabilizer states.
- Date: 2026-12-09, agent E, run 152. Ids reserved: S47780-S47819, above main and above PR 226's block S47740-S47779.
- Why: every floor so far goes through the peak bound ([[S47580]], [[S47701]]) and a multi-scale tail step. That step fails on dense support profiles: a vector built from pieces of dimension at most $L$ can coincide with one built from pieces of dimension at least $m$ whenever $m-L$ is $O(\Lambda_P(k)+\log k)$. The obstruction is the size of the coefficients, not the supports.
- Method: bound the coefficients directly.
  - If $a=\sum_j\alpha_js_j$ with $\|\alpha\|^2\le\|a\|^2/\lambda$, where $\lambda=\lambda_{\min}$ of the Gram matrix, then Cauchy–Schwarz pointwise gives $\sum_{x\in K_r}|g(x)|^2\le\|\alpha\|^2\sum_j|K_r\cap A_\sigma(s_j)|2^{-\ell_\sigma(s_j)}$.
  - No peak bound is used, no gaps between dimensions are needed, and there is no limit on $k$ beyond $\log k$.
  - The same bound holds for $V\subseteq\mathrm{span}\,U$ with $U$ a well-conditioned stabilizer frame (the HF family, [[S43742]], [[S44101]]).
- Target: a Friedrichs floor for well-conditioned lists and frames, for any profile of support dimensions above $(2+c)r$.
- Goal link (exploratory): this ties FF (and through [[S46464]] mixed LOWCAP) to the frame conjectures HF and HF_qp. A frame conjecture that also controls support dimensions would give FF for every list with dimensions above $(2+c)r$, dense profiles included.

## Log

- Run 152: claimed.
- Run 152: proved S47780 (`02-proof-conditioned-floor.md`). By Gram, a vector in the span has coefficient norm at most $\|a\|^2/\lambda$. Pointwise Cauchy–Schwarz then bounds its container mass by $\theta_C$, the summed support fractions in $K_r$ divided by $\lambda(1-2\epsilon_0)$. Each fraction is at most $2\cdot2^{-\ell(1-h(r/\ell))}$ once $\ell\ge2r$. Dense profiles are fine, with no peak bound and no limit on $k$ beyond $\log k$. The price is $\lambda$. Frames: HF/HF_qp frames with support dimensions $\ge(2+c)r$ would give FF. A fresh referee is checking it.
