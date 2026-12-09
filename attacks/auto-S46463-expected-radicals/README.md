# S46463 (FF): Theorem R without the $2^{\sqrt{2\log N}}$ loss

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor for spans of $k=o(n^2/\log n)$ stabilizer states.
- Date: 2026-12-09, agent E, run 148. Ids reserved: S47700-S47739, above main (S47581) and above the blocks of the open PRs 223 (S47620-S47659) and 224 (S47660-S47699).
- Why: every FF card so far (S47340 aside) is limited to $k\le n^{2-\epsilon}$. The cause is $\Lambda(N)=N^{1/2+o(1)}$ in Theorem R (S36660), where $s_N=N2^{1+\sqrt{2\log_2(16N)}}$. That loss comes from a union bound: every piece must become spread on the random subflat, so $r\approx\sqrt{2\log_2N}$ and $x\approx G-\log_2N$.
- Method: bound the *expected* number of full-support phases instead.
  - On a random subflat $X$ of dimension $G-8$, piece $j$ becomes $2^{\rho_j}$ full-support phases, where $\rho_j$ is its radical dimension on $X$.
  - $\rho_j\le t_j+\rho'_j$. Here $t_j=\dim(V_X\cap R_j)$ has a geometric tail by a Gaussian-binomial count. $\rho'_j$ is the largest subspace of the restricted radical meeting $R_j$ trivially; it has tail $3.5\cdot2^{-\binom r2}$ by the counting in Lemma R1(ii).
  - So $\mathbb E[2^{\rho_j}]\le36$, and some $X$ has $s\le36N$.
- Target: Theorem R with $\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$, so $\nu(G)=\Omega(G^2/\log G)$.
- Next step (a later run): the peak form S47580 with $\Lambda^*$, which would extend S47581 and the cards after it from $k\le n^{2-\epsilon}$ to $k\le cn^2/\log n$, the range of FF.

## Log

- Run 148: claimed.
- Run 148: proved S47700 (`02-proof-theorem-R-star.md`): $G\le\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$, so $\nu(G)=\Omega(G^2/\log G)$. Lemmas A-C give $\mathbb E[2^{\rho_j}]\le36$ on a random subflat of dimension $G-8$. The new bound is the smaller one from about $N=32$ on. A fresh referee is checking it.
- Referee (`03-referee-S47700.md`): Correct with minor fixes, but part (a) is implied by the refereed S36750 (bound $8+\log_2N+12\sqrt{28N\log_2(56N)}$, the same expected-phase idea), which I had missed. S47700 is deprecated, superseded by S36750; the miscitation S35820(d) is fixed in 02.
- Run 148: pivot to what S36750 does not give, the peak form. S47701 (`04-proof-peak-star.md`): [[S47580]] with $\Lambda_P(N)=8+144\sqrt{N\log_2(288N)}$, and the floor [[S47581]] with $\Lambda_P$. So FF holds for intermediate lists ($\ell_\sigma\ge\beta n$, $\beta>h(1/30)$) up to $k=o(n^2/\log n)$, the full range of S46463. A second fresh referee is checking it.
