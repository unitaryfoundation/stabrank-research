# Referee T11: round 39, line L06 (cards S4500-S4504)

Date 2026-10-31. Proof note: `attacks/round39-fullsupport/L06-note.md`, Sections 0-4. The referee is independent of the prover. Scale: `attacks/round36-referee/00-brief.md`.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4500 | Correct | yes | Conjugation law rederived; count over $S(s)$ uses only $\Pr[Ba=b]=2^{-n}$; trace form injective; integrality gives $2M-1$. Rechecked at $n=1,2$. |
| S4501 | Correct | yes | Alternating diagonal, radical computation, truncation and all of S4284 clauses 1-3 rechecked with the law of $\mathcal K$; $n=1,2,3$ checked. `uses` needs S4260. |
| S4502 | Minor | yes | Markov and median hold under every median convention. Description's check $\chi_{\mathrm{fs}}=2^{\dim\ker B}$ for $|+^n\rangle$ is false ($n=2$, $B=0$ gives $2$); repaired below. Statement unaffected. |
| S4503 | Correct | yes | $T_n$ count, orbit uniformity, $D_{B_\pi}=P_\pi D_{B_0}P_\pi^{-1}$, invariance and both Markov constants rechecked; $n=1,2$ checked. |
| S4504 | Minor | yes, for $s\ge1$ | McDiarmid constants, union bound, density $\frac14$ and $P_k$ all exact. $\Phi(s)>s^2/4$ needs $s\ge1$: $\mathcal B_{\mathrm{DP}}(0)=0$. Read $\mathbb N\ge1$. `uses` needs S4260. |

## Notes

**S4500.** $D_BX^aZ^bD_B^\dagger\propto X^aZ^{b+Ba}$: $S$ sends $X_j$ to $Y_j$, and $CZ_{jl}$ sends $X_j$ to $X_jZ_l$. So $2^{t}=\#\{[a,b]\in S(s):Ba=b\}$. S2322 has this only in its Description; I rederived it. Elements with $a=0$ contribute $1$ for $[0,0]$ and $0$ otherwise; the $2^n-2^{t_0}$ others contribute $2^{-n}$ each. Field family: $(B_\lambda a)_j=\mathrm{Tr}(\lambda\alpha\theta_j)$, so $\lambda\mapsto B_\lambda a$ is linear and injective. Left bound: $M\ge1$ since $\psi\ne0$, and $\sum_l(2-2^{t_{0,l}-n})<2M$ gives an integer value at most $2M-1$. The expansion of a flat state into $2^t$ phases holds at every $B$. Right bound: already $\chi\le\mathrm{fs}$ at each $B$. Rechecked: $n=1$ with $|+\rangle$ gives $\frac32$, with $|0\rangle$ gives $1$. The $n=2$ family $0$, $(0,1;1,1)$, $(1,1;1,0)$, $I$ from $\mathrm{Tr}(1)=0$, $\mathrm{Tr}(\zeta)=\mathrm{Tr}(\zeta^2)=1$. Description claims also check: translates, "universal iff differences invertible" (the converse uses that $Ba$ is hit exactly once), size $2^n/C$. $n\ge1$ is implicit, as in S4260.

**S4501.** Diagonal: $\mathrm{Tr}(\lambda^2x^2)+\mathrm{Tr}(\lambda x)^2+2\epsilon\mathrm{Tr}(\lambda x)=0$. Radical of $\beta_\lambda+\beta_\mu$: testing on $(0,1)$ gives $\mathrm{Tr}(\nu y)=0$; testing on $(x,0)$ gives $\nu^2y+(A+\delta)\nu=0$ after $A=C$. So $y=(A+\delta)\nu^{-1}$, and $A+\delta=1$ gives $\mathrm{Tr}(1)=0$, false for odd $m$. Invertible differences make the $2^{n-1}$ members distinct and $B\mapsto Ba$ a bijection onto $a^\perp$. Truncation: $B\mapsto B(a,0)$ is a bijection onto $a^\perp\times\mathbb F_2$, so each $b\in a^\perp$ is hit twice among $2^n$. $n=1$: $\mathcal K$ is a multiset of zeros, and $a^\perp=\{0\}$ gives probability $1=2^0$. $n=3$: the truncation is $\mathrm{Alt}_3$ itself, since a repeat would give a difference of rank at most $2$ in dimension $4$. S4284: clause 1 needs only the law and $a\cdot Ba=0$; clause 2 is independent of the law; clause 3 is $\sum_l\mathbb E2^{t_l}<2M+M_{\mathrm{real}}$ plus integrality, for $M\ge1$; integer values follow from $\mathcal K\subseteq\mathrm{Alt}_n$. Checked at $n=1$ on $|+\rangle$, $|{+i}\rangle$, $|0\rangle$. Description, $n=4$, $k=1$: $F=\sum_ju_j$ for every alternating $B$; $|F|$ takes $2,4$ with a zero, excluding two phases, and three suffice. So $\mathrm{fs}=3$ holds.

**S4502.** $T\ge1$ as $H_uD_B\psi\ne0$. For $B\in\mathcal B_0$, $X(B)\ge\mathrm{fs}\ge T$, so $\delta\le\Pr[X\ge T]\le\mathbb EX/T<2M/T$. Median: $\Pr[X\ge4M]<\frac12$, so more than half of $\mathcal F$ has $\mathrm{fs}\le4M-1$. With $N$ members sorted, both middle values lie below this, so the lower, the upper and the mean median all do. The alternating variant in the Description also holds, with $3$ and $6M-1$.

Repair of the Description and of Note Section 2, "Check": it says $\mathrm{fs}(H_uD_B|+^n\rangle)=2^{\dim\ker B}$. That is the value of $2^t$, and only an upper bound on $\mathrm{fs}$. Counterexample: $n=2$, $B=0$. Then $H_uD_0\mathbf 1=4\delta_0$ and $\delta_0=\frac12(1-(-1)^{(1+y_1)(1+y_2)})$, so $\mathrm{fs}=2\ne4$; this is the identity of Lemma 4.2. Repaired text: "$\mathrm{fs}\le2^{\dim\ker B}$, with equality to $1$ for invertible $B$. In $\mathcal F_\theta$ only $B=0$ has a kernel, with value $Q(n)\le2^{\lceil n/2\rceil}$, density $2^{-n}$, and the theorem reads $1>2^{-n-1}Q(n)$. The median is $1$." No proof uses the check.

**S4503.** Triples $(p,q,r)$ with $p+q+r\le n$ number $\binom{n+3}3$; those with $p=q=0$ number $n+1$. $n=2$: seven types listed by hand, $T_2=7$. Pairs of type $\theta$ with $B_0a'=b'$ number $X_\theta(B_0)$, and uniform $\pi$ is uniform on the orbit, so $\Pr_\pi[B_\pi a=b]=X_\theta(B_0)/N_\theta$. $\mathbb E\sum_\theta X_\theta/N_\theta=T_n2^{-n}$ by S2321, and $\Delta\le\sum$. Markov at $\delta=\frac12$ gives $\kappa=2T_n$ with probability at least $\frac12$. $D_{B_\pi}=P_\pi D_{B_0}P_\pi^{-1}$ since $x^TB_\pi x=(P_\pi^{-1}x)^TB_0(P_\pi^{-1}x)$ over the integers, the entries being permuted. $n=1$, $B_0=0$: $\Delta=1$, $\mathrm{fs}(\delta_0)=2\le3$. The event $\Delta(B_0)\le\kappa2^{-n}$ does not depend on $\psi$, so one $B_0$ serves all $\psi$. The Description's "$k\ge6$" holds: $\mathrm{fs}\le\binom nk$. Its "one fixed sequence $B_0$" must be read as a sequence with the $\Delta$ bound.

**S4504.** Lemma: on $\mathbb F_2^{2r}$, $\delta_0$ is $2^r$ phases with $\mathrm{pk}=4^r$; $2^r\le s<2^{r+1}$ gives $\Phi(s)\ge4^r>s^2/4$. $s=1$: use $g=1$, $\mathrm{pk}=1>\frac14$. $s=2$: $\Phi(2)\ge4>1$. The Lemma's proof needs $s\ge1$, as does S3421. At $s=0$ validity is vacuous and $\mathcal B_{\mathrm{DP}}(0)=0$ is not above $0$. That is the one-line repair: $\mathbb N$ means positive integers. The final clause does not need it, since $s=0<\lceil2\sqrt{P_k}\rceil$ anyway.

Peak: given the diagonal and $y$, $F=\sum_Tw_T\prod_{e\subset T}\epsilon_e$ with $|w_T|=1$, and each product is nonempty for $k\ge2$, so the mean is $0$. This is exactly where $k=1$ fails. $c_e=2\binom{n-2}{k-2}$, $\sum_ec_e^2=4\binom n2\binom{n-2}{k-2}^2=4A$ using $\binom n2\binom{n-2}{k-2}=\binom nk\binom k2$. McDiarmid gives $2e^{-2\tau^2/(4A)}=2e^{-\tau^2/(2A)}$. The union over $2^n$ points and two parts is $2^{n+2}e^{-\tau^2/(2A)}=\delta$ at the chosen $\tau$. Then $|F|^2\le2\tau^2$, and Parseval gives $\mathbb E|F|^2=\binom nk$, so $\mathrm{pk}\le4\binom k2\binom{n-2}{k-2}(n\ln2+\ln(4/\delta))$. $\delta=\frac14$ gives $\ln16$, as sealed. Averaging over the diagonal is harmless. Boundary: $n=k=2$ gives $\mathrm{pk}=1\le P_2$; $k=n$ gives $\mathrm{pk}=1$.

Density: $\Pr[X\ge4M]\le\mathbb EX/(4M)<\frac12$ by S2322(2), for an arbitrary, possibly non-minimal, decomposition; $M\ge1$ since $D^n_k\ne0$. So $\frac12+\frac34-1=\frac14$. Last clause: $\mathrm{pk}>\Phi(s)$ and $s\ge1$ give $s^2/4<P_k$, so $s<2\sqrt{P_k}$. Numbers recomputed: $P_2\sim2.77n$, $P_3\sim8.32n^2$, $P_4\sim8.32n^3$, $P_5\sim4.62n^4$; half-roots $0.83\sqrt n$, $1.44n$, $1.44n^{3/2}$, $1.07n^2$. All agree. The title's "O(n^(k-1) log)" has a superfluous log: $P_k=O_k(n^{k-1})$. The Description's phrase "the $B$ the transfer supplies" means the set of sealed density, not the minimiser of S4260; the failure density can be taken exponentially small at the same order of $P_k$.

## `uses` corrections

- S4501: add S4260. $\chi_{\mathrm{fs}}$ and $H_u^{\otimes n}$ appear in the sealed text and are defined only there.
- S4504: add S4260, same reason, and S0001 for $\chi$-style decompositions. S2322 is invoked with the expansion of a flat state into phases, in its Description. S3502 only defines $F_{B,k}$.
- S4500, S4502, S4503: none. S2321 is rightly absent from `uses` of S4500 and S4502, where universality is a hypothesis.

## Flags

- S4502 cites the new card S4500, taken as given by rule; I also checked S4500 in full here.
- Descriptions cite new cards outside `uses`: S4501 cites S4507, S4502 cites S4501, S4504 relates to S4506. I rechecked only the $n=4$, $k=1$ claim of S4507.
- S0001 is a definition card with status `stated`; every other cited card is `refereed`.
- S4284 clause 3 and S4501 by inheritance: "$\le3M-1$" fails at $M=0$. S2322 says $k\ge1$; S4284 leaves $M\ge1$ implicit.
- Note Section 9 (no card): the level set $\{|F_{0,k}|=\binom nk\}=\{0,\mathbf 1\}$ needs $1\le k\le n-1$. At $k=n$ the level set is everything.
- No result in Sections 0-4 relies on brief Facts 5 or 6.
