# Referee report: S41651

## Card and statement

S41651 (proposition, binomial truncation near a stabilizer state). $\Psi$ unit on $q$ qubits, $s$ a stabilizer state with $f=|\langle s,\Psi\rangle|^2\in(0,1)$, $r_1=\chi(\Psi-\langle s,\Psi\rangle s)$. For $N\ge1$, $0\le K\le N$: $\chi_{\epsilon_K}(\Psi^{\otimes N})\le\sum_{k\le K}\binom Nkr_1^k$ with $\epsilon_K^2=\Pr[\mathrm{Bin}(N,1-f)>K]$. Consequently, if $\mathrm{TR}_\chi(\Psi)$ holds with $(B,\rho)$, then $\log_2\rho\le h(\kappa)+\kappa\log_2r_1$ for every $\kappa\in(1-f,\frac12]$ with $D(\kappa\|1-f)>2B$.

## What I read

- The card (Statement, Description proof and remarks).
- `uses`: S0001 ($\chi$), S0040 ($\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$), S41640 (definition of $\mathrm{TR}_\chi$: there are $B$ and $\rho>1$ such that for all $N\ge1$ every $U$ on $qN$ qubits with $\chi(U)<\rho^N$ has $\|U-\Psi^{\otimes N}\|>2^{-BN}$).
- `attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Sections 0, 1, 2.1 and 3.5 (Proposition 3.8, written there with $F$ for $f$).

## Step-by-step check

1. **Decomposition.** $\alpha=\langle s,\Psi\rangle$, $\Psi_1=\Psi-\alpha s$; then $\langle s,\Psi_1\rangle=\alpha-\alpha\|s\|^2=0$, $|\alpha|^2=f$, $\|\Psi_1\|^2=1-f>0$. So $\Psi_1\ne0$ and $1\le r_1\le2^q$. Correct.
2. **Expansion.** Multiplying out $\bigotimes_{i=1}^N(\alpha s+\Psi_1)$ gives $\Psi^{\otimes N}=\sum_{S\subseteq[N]}\alpha^{N-|S|}v_S$, $v_S$ the product with $\Psi_1$ at positions in $S$ and $s$ elsewhere (in position order, no reordering of qubits). Correct.
3. **Orthogonality and norms.** For $S\ne S'$ there is a position with $s$ in one and $\Psi_1$ in the other; the inner product of product vectors factorises and that factor is $\langle s,\Psi_1\rangle=0$. The term $S$ has squared norm $f^{N-|S|}(1-f)^{|S|}$. Correct.
4. **Rank count.** Writing $\Psi_1$ as a combination of $r_1$ stabilizer states and expanding, $v_S$ is a combination of $r_1^{|S|}$ products of stabilizer states, each a stabilizer state on $qN$ qubits. Subadditivity gives $\chi(U_K)\le\sum_{|S|\le K}r_1^{|S|}=\sum_{k\le K}\binom Nkr_1^k=:M$ for $U_K=\sum_{|S|\le K}\alpha^{N-|S|}v_S$. Correct.
5. **Exact error.** By orthogonality, $\|\Psi^{\otimes N}-U_K\|^2=\sum_{|S|>K}f^{N-|S|}(1-f)^{|S|}=\sum_{k>K}\binom Nk(1-f)^kf^{N-k}=\Pr[\mathrm{Bin}(N,1-f)>K]=\epsilon_K^2$. Normalisation: $\Psi^{\otimes N}$ is a unit vector, as S0040 requires. Correct (and it is an equality, not only a bound, for this $U_K$).
6. **Conversion to $\chi_{\epsilon_K}$.** $U_K$ lies in the span of at most $M$ stabilizer states, so the projection onto that span has $\|P\Psi^{\otimes N}\|^2=1-\mathrm{dist}^2\ge1-\epsilon_K^2$; padding the set to exactly $M$ states (or noting $\mathrm{cap}$ is nondecreasing in $M$) gives $\mathrm{cap}_M\ge1-\epsilon_K^2$, hence $\chi_{\epsilon_K}(\Psi^{\otimes N})\le M$. If $M$ exceeds $2^{qN}$ the bound is trivial anyway. The case $K=N$ ($\epsilon_K=0$) is the exact bound $\chi\le(1+r_1)^N$. Correct.
7. **Chernoff.** Put $p=1-f<\kappa$, $K=\lfloor\kappa N\rfloor$. The event $\mathrm{Bin}(N,p)>K$ is $\mathrm{Bin}\ge K+1$, and $K+1>\kappa N$, so it is contained in $\{\mathrm{Bin}\ge\kappa N\}$, whose probability is at most $2^{-ND(\kappa\|p)}$ (Chernoff–Hoeffding, $\kappa>p$). Hence $\epsilon_K\le2^{-ND(\kappa\|p)/2}<2^{-BN}$ since $D(\kappa\|p)>2B$. Correct.
8. **Entropy bound.** For $\kappa\le\frac12$, $\sum_{k\le\kappa N}\binom Nk\le2^{Nh(\kappa)}$, and $r_1\ge1$ gives $r_1^k\le r_1^{\kappa N}$ for $k\le\kappa N$. So $\chi(U_K)\le2^{N(h(\kappa)+\kappa\log_2r_1)}$. Correct.
9. **Use of $\mathrm{TR}_\chi$ (S41640).** $U_K$ is on $qN$ qubits with $\|U_K-\Psi^{\otimes N}\|<2^{-BN}$, so $\mathrm{TR}_\chi$ forbids $\chi(U_K)<\rho^N$: $\rho^N\le\chi(U_K)\le2^{N(h(\kappa)+\kappa\log_2r_1)}$, and taking $N$-th roots (any single $N\ge1$ suffices) gives $\log_2\rho\le h(\kappa)+\kappa\log_2r_1$. The strict/non-strict conventions match: $\mathrm{TR}_\chi$ excludes approximants at distance $\le2^{-BN}$ and ours is at distance $<2^{-BN}$. Correct.

## Issues

- Minor: the card proof writes "error at most $2^{-ND/2}\le2^{-BN}$"; the inequality is in fact strict, and either form suffices for step 9.
- Minor: the Chernoff step uses $\Pr[\mathrm{Bin}>\lfloor\kappa N\rfloor]\le\Pr[\mathrm{Bin}\ge\kappa N]$, not stated; one line (step 7).
- Minor: if $f\le\frac12$ the range of $\kappa$ is empty and the consequence is vacuous; consistent with the Statement.
- The remark for $T$ with $s=|+\rangle$ checks: $f=(2+\sqrt2)/4=\cos^2(\pi/8)$, and $\Psi_1\propto|-\rangle$ so $r_1=1$. Not part of the Statement.

No essential issue.

Verdict: Correct
