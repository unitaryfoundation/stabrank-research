# L03 report: the 2-adic chain

Round 39, line L03, ids used S4470-S4478 (S4479 free). All proofs are in `L03-note.md`; cards in `cards-L03/`. No superquadratic bound and no log-free $n^2$ for general families. The line's three targets each failed, for reasons I can state exactly. Four positive results came out on the way.

## What I tried

1. Set up the chain over a Rees ring, to see what structure it has.
2. Growth of $\dim C_t$ and gaps in the Smith form, by looking for the smallest families with gaps.
3. A group-algebra route to the log law: dual vector $Z=\sum_I[\tau_l]\in\mathbb F_2[W]$, order in the augmentation ideal, minimum weight $2^k$.
4. $a_{\max}(V)\le M^{1/2-\epsilon}$, or any bound on the exponent better than S0420, through small row sets and through halving as in S0424.
5. Multiplying a decomposition by a phase and summing, with exact valuations of Gauss sums.
6. Parity of fibres of the pattern map (Warning).

## What I proved

**S4470, chain and Rees ring.** $\dim C_t=\#\{a_i\le t\}$. With $\mathcal S=\bigoplus_TR\varpi^{|T|}x^T$ and $\mathcal S/\varpi\mathcal S=\Lambda$, every phase is in $\mathcal S$, reduction is a ring map, and a dual vector of depth $t$ has symbol vanishing below degree $t$, with $C_t\subseteq\mathrm{RM}(t,n)$ and leading form equal to the degree-$t$ symbol. S4374(1) and the full-support case of S1481 are one line from this.

**S4471, gaps exist.** The spread of $\mathbb F_2^4$ into five $\mathbb F_4$-lines gives $8\delta_0=3+\sum_{j\le5}\tau_j$, six independent real phases with Smith exponents $(0,2,2,2,2,6)$. The chain stands still at $t=3,4,5$. $\delta_0$ appears at $t=6$, not at its degree $4$.

**S4472, the basis log law is false.** Tensor powers give $M=6^k$ phases with exponent of $L_V/L_B$ equal to $6k$, and $18>2\lceil\log_2216\rceil=16$ at $k=3$. Constant at least $2.32$.

**S4473, correction to Fact 6 of the brief.** S2107 bounds $L_V/L_S(V)$. If $\delta_0\in V$ then $\delta_0\in L_S(V)$, so S2107 says nothing about the target: the $2^n$ characters have $a_{\max}=0$ and basis exponent $2n$. I found no derivation of $\mathrm{fs}(f)\ge2^{\deg f/2}$ from S2107. The hypothesis that does give it is a log law for the lattice $L_{\rm fs}(V)$ of full-support phases of $V$, and the conclusion is $\mathrm{fs}(f)>2^{\lceil\deg\bar f/2\rceil-1}$.

**S4474, twisted Gauss depth bound.** $G(\psi)$ is $0$ or has $v=n+\mathrm{cork}\,\bar B$. Hence for a decomposition of $\delta_0$ of depth $D$:
$$D\ge2n-\max_l\mathrm{rk}(\bar B_l+\bar B_a).$$
Tight on four examples, including the spread ($6=8-2$) and the tower. Families clustered in the rank metric are forced deep.

**S4475, Warning flat (a subclass bound).** For a real family of group rank $r=\lceil n/2\rceil+e$, the odd-fibre function $\pi$ on $\mathbb F_2^r$ has degree at most $e$. On a subspace inside $\{\pi=1\}$ the sparse extension is a point indicator with full spectrum. So $s\ge2^{\lceil n/2\rceil}$ for $e\le1$, and $s\ge2^{\lfloor(r/2e)^{1/(e-1)}\rfloor}$ for $e\ge2$. Superpolynomial for $e-1\le c\log_2n/\log_2\log_2n$, $c<1$. Holds for $\mu_4$ phases after restriction to the common kernel, and for $\Lambda_k$ after pinning. This is not an uncertainty argument. The subclass is thin.

**S4476, Gauss covers.** A family spanning $\delta_0$ must hit every $\rho$: some $G(\rho\phi_l)\ne0$. So $\mathrm{fs}(\delta_0)\ge\mathrm{cov}(n)$, with $\lceil n/2\rceil+1\le\mathrm{cov}(n)\le0.66n^2+O(n)$. The left inequality gives $\mathrm{fs}(\delta_0)\ge\lceil n/2\rceil+1$ for $\mu_4$ phases, weaker than S2303 for large $n$. The right one caps every annihilator test, above the uncertainty cap.

**S4477, the spread pattern does not scale.** Single-core quadric patterns have at most 8 petals, by the distance of $\mathrm{RM}(2,n)$, so depth at most 6.

**S4478, the symbol alone does not give $2^{n/2}$.** At $D=n$ the identity $\sum_I\Omega=\omega$ has a solution with $|I|=6$ on 6 qubits, so $2^{0.431n}$ by products. Whether it lifts is not settled.

## What failed and why

- **Growth of $\dim C_t$ step by step.** False: S4471. The chain can stand still for three steps. Reason: a dependency among the $q_l$ can have its carry $e_2(q_I)$ land back in $C_2$, here because $\sum_j q_j$ is divisible by 4 as an integer.
- **Gaps impossible.** False. **Gaps bounded.** Open. The only gaps I have are of length 4, and products do not lengthen them. S4477 closes the obvious pattern. The dual sets of S4370 would give a gap from $2$ to $8$, but I could not realise one by Clifford phases by hand, nor exclude it.
- **$a_{\max}(V)\le M^{1/2-\epsilon}$ as a route to $Q(n)$.** Wrong target: $a_{\max}$ does not see $\delta_0$ (S4473). The bound needed is on $L_V/L_{\rm fs}(V)$, and on $L_V/L_B$ itself the log law is false (S4472). I proved no improvement on $M\log_2M-(M-2)$ of S0420 for general families. Halving as in S0424 needs a subspace of dimension about $\log M$ on which all ratios become non-trivial characters; for that each killed phase imposes up to $n$ linear conditions on later vectors, so it stops near $M\sim n$. This is the same $M$ versus $n$ wall as in Section 5 of the note.
- **Group-algebra order.** Depth does not force $Z$ into high powers of the augmentation ideal. The spread has $Z\in\mathfrak m^2\setminus\mathfrak m^3$ at depth 6, weight 6. The map to $\Lambda$ has a large kernel (Plücker-type relations), and past degree $n$ it is zero.
- **Linear-depth barrier.** I tried to turn the sign chains S0663 into full-support families of size about $L^{3/2}$ with depth about $L$, which would give exponent at least $M^{2/3}$. Rewriting pieces by towers is easy, but I have no control of independence or of the depth in the enlarged span. Not proved, not claimed.
- **$\mathrm{cov}(n)$ beyond $n/2$.** Greedy needs independent kernel vectors, and $n$ dimensions run out at $n/2$. Chevalley-Warning needs a known solution and gives parity only. For more than $n$ phases the system $\bar Cu_l=\bar B_lu_l$ is overdetermined as linear algebra, though expected solutions are plentiful.

**Tight configurations.** S4470 clause 3 on the tower; S4474 on the spread; S4475 at $e=0$ on the tower; S4476 lower bound at $n\le2$.

## Most promising next step

Prove $\mathrm{cov}(n)\ge cn^2$, or find a Gauss cover of size $o(n^2)$. Concretely: for any $cn^2$ symmetric matrices $\bar B_l$ with diagonal data, find symmetric $\bar C$ such that each $\bar B_l+\bar C$ is singular with non-trivial real character on its kernel. The first gives the log-free quadratic bound the line asked for, without any uncertainty principle, and S4474 turns the depth into a rank-metric covering radius. The second kills the annihilator test and says the 2-adic line needs a target-specific argument.

Second choice: test the $L_{\rm fs}$ log law of S4473 on tensor powers of the spread, whose span has 16 phases per factor and depth $4$ per factor, against $2\log_26=5.17$ per factor, and look for a counterexample at $M=7,8$.
