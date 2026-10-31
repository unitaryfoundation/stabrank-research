# Y11 note: checks and proofs not already in a repository file

Round 36, second step, group Y11. Ids S4270-S4276. Notation: $\varpi=1+i$, $v=v_\varpi$, $R=\mathbb Z[i]_{(\varpi)}$, $s_l=\tau_l\mathbf 1_{A_l}$ with values in $\mu_4\cup\{0\}$ (`S0100`).

## N1. S2202: the flag of referee N69 holds {#n1}

Counterexample B of `referee-N69.md`, rechecked against the sealed S2200 and S2202. Coordinates $(x,w)$, $x\in\mathbb F_2^5$, $n=6$. $O$ is the set of 16 odd-weight $x$. $u=11100$, $v=11111$.

- Forest: root $p$, $B_p=\{w=0\}$, and $15$ children. Child $b_0$: $F=\{u,v\}\times0$, $B=\{u,v\}\times1$. For each of the other $14$ points $x\in O$ a child $b_x$: $F=(x,0)$, $B=(x,1)$. Each $B$ is a translate of $F$ by $e_w$; blocks are disjoint; footprints are disjoint inside $B_p$. $Z_p=O\times0$, $N_p=(\mathbb F_2^5\setminus O)\times0$.
- Basis: $s^{\mathrm{br}}_p=\mathbf 1_{B_p}$, $s_p=(-1)^{|x|}\mathbf 1_{B_p}$. For each child $s^{\mathrm{br}}_b=\mathbf 1_{F}+\mathbf 1_{B}$. Native: $s_{b_0}=\delta_{(u,1)}-\delta_{(v,1)}$, $s_{b_x}=\delta_{(x,1)}$. All are stabilizer states of the forms in S2200, with $\alpha=\gamma=1$. $M=32=2\cdot16$.
- Independence. At $(u,1),(v,1)$ the coefficients $\mu_0,\nu_0$ of $b_0$ satisfy $\mu_0\pm\nu_0=0$, so both vanish. At an even point and at $(u,0)$: $\lambda_1\pm\lambda_2=0$, so both vanish. Then $(x,0)$ kills $\mu_x$ and $(x,1)$ kills $\nu_x$.
- Target: $t=\frac12s^{\mathrm{br}}_p-\frac12s_p=\mathbf 1_{O\times0}$, all child coefficients $0$.
- Ideal: $\mathcal I=V(\mathcal F)\setminus\{b_{e_1},\dots,b_{e_5}\}$, the five unit vectors being odd and different from $u,v$. $\partial\mathcal I=\{p\}$, $\mathcal I^\circ$ the $10$ children in $\mathcal I$. Hypotheses: $n_p=0$; $g_b=1$ on each $F_b$, $b\in\mathcal I$, also on the two-point $F_{b_0}$; each child has $N_b=B_b$, $t=0$ there, no children.
- Failure: $t_{\mathcal I}=t$, $Z^{\mathrm{cut}}_p=\{e_1,\dots,e_5\}\times0$, so $R^{\mathrm{cut}}_p(t)=W_5\otimes|0\rangle$. Projecting $w$ onto $|0\rangle$ takes a decomposition to one of $W_5$, so $c^{\mathrm{cut}}_p=\chi(W_5)=3$ (S0030). Sealed "$c^{\mathrm{cut}}_p(t)\le2$" is false. Also $\beta^{\mathrm{nf}}=0$ while the middle term is $10+(1-3)=8$: the last "$\ge$" reads $8\ge10$.
- Attack on it: $\tau_p=(-1)^{|x|}$ is a Clifford phase; S2202 assumes no rank attainment; the sealed bound has no extra condition. Here $\chi(t)=1$, so $M-\chi(t)=31$ and the outer inequality $31\ge10$ is safe. What fails is the sealed bound on the cost and the second "$\ge$" of the chain, and those are clauses of the sealed text.

## N2. Proof of S4275, clause 2 {#n2}

After note 7 of `referee-N74.md` on S3525, in the terms of S4274.

Suppose a component $\mathcal C$ of $\Gamma$ has no effective step. Put $E=\max_le_l$, $\Delta=\sum_{l\in\mathcal C}d_ls_l$. We show $\Delta=0$ on every realised cell $\Omega_T$; then $\Delta\equiv0$ on $\mathbb F_2^n$, against independence, as $\mathcal C\ne\emptyset$ and $d_l\ne0$. Let $T$ meet $\mathcal C$; its top shell is $E$. S2500 gives an even number of pieces of depth $E$ in $T$.

- $|T|=1$: excluded by parity.
- $|T|=2$: both pieces have depth $E$, they are a realised 2-cell, so both lie in $\mathcal C$, and they form a tight link (S4275(1)).
- $|T|=3$: exactly two pieces $a,b$ have depth $E$; they are a top pair, so both lie in $\mathcal C$. No step means the third piece has depth at most $E-3$ or coefficient $0$. So $\{a,b\}$ is a tight link.
- $|T|\ge4$: run the fixed terminal reduction. All terms of depth $E$ throughout are pieces of $T$, since a collapse at shell $e$ yields depth at most $e-3$. If a term of depth $E$ survives in $T^*$, then by S3726 and the bound $3$ there are exactly two, and the next shell is $E-1$ or $E-2$, so neither lies in $\mathcal C$ (no step). Hence $T\cap\mathcal C$ is a disjoint union of pairs deleted by (E) or collapsed by (G), each pair inside $\mathcal C$ since its two pieces are adjacent in $\Gamma$. A deleted pair has $c_as_a+c_bs_b=0$ on $\Omega_T$. A collapsed pair has $c_as_a+c_bs_b=(c_a\zeta+c_b)s_b\in\varpi^{-(E-3)}R$ (S3726). Both are tight links.

On a tight link $u_as_a+u_bs_b=0$ on $\Omega_T$, so $d_as_a+d_bs_b=0$, as $d_l=\varpi^{-E}u_l$ on $\mathcal C$. So $\Delta|_{\Omega_T}=0$ in every case, and for $T\cap\mathcal C=\emptyset$ trivially. $\square$

No minimality is used. The chosen reductions affect $\Gamma$ but not the argument.

## N3. S2203: the flag is a gap, not a counterexample

The flag of N69: route 27 Theorem 2.5 applies S2202 at $k=L$ without checking $t|_{N_p}$ constant on terminal blocks. Confirmed as a gap. A terminal block $u$ of $\mathcal T$ with $\tau_u|_{N_u}$ non-constant can be of family (2a) of S4190, and then $t|_{N_u}$ is not constant, so $\mathcal I_L$ fails the hypothesis of S2202 (S4272). The same holds for a terminal block at a level below $L$. Two more mismatches: the card speaks of level ideals of $\mathcal T$, the proof of level ideals of $\mathcal F$, and a level ideal of a subtree with a non-root top is not an order ideal of $\mathcal F$; and a block of $\mathcal T$ with a pinned child outside $\mathcal T$ is not interior.

No counterexample is given, and I found none: refuting the card needs a rank-attaining $t$, so an exact lower bound on $\chi$. Smallest candidate, undecided: $n=7$, $(a_1,a_2,y,w)$, $y\in\mathbb F_2^4$, root $B_p=\{w=0\}$, $\tau_p=(-1)^{a_1a_2}$, child $F=\{a=11,w=0\}$, $B=\{a=11,w=1\}$, $\tau_b=(-1)^{y_1y_2+y_3y_4}$, all $\alpha=\gamma=1$, $t=\frac14s^{\mathrm{br}}_p+\frac34s_p+\frac12s^{\mathrm{br}}_b+\frac12s_b$, the $0/1$ function equal to $1$ on $N_p$, $0$ on $F$, and $\mathbf 1_{y_1y_2=y_3y_4}$ on $B$. The edge is propagating, $M=4$, $\chi(t)\le4$. If $\chi(t)=4$, clause 1 of S2203 fails, since $\beta_1^{\mathrm{nf}}=0<\beta_0=1$. I could not decide $\chi(t)$.

So S2203 is left as it stands, re-pointed to S4272, with a `doubt` for the coordinator. It does not need the false clause: at level cuts $\mathrm{ch}(p)\cap\mathcal I_k=\emptyset$, and S4272 gives $c^{\mathrm{cut}}_p\le2$.

## N4. S2205: the flag is vacuity, not falsity

Around a directed cycle, $|B_{p_{j+1}}|=|F_{p_{j+1}}|\le|B_{p_j}|$ forces equality, so $F_{p_{j+1}}=B_{p_j}$ and $N_{p_j}=\emptyset$; a self-loop contradicts $F_b\sqcup B_b$. So the hypothesis of clause 1 ($N_{p_j}\ne\emptyset$) is never met, and clause 1 is vacuously true; its unit computation is correct in itself. Clause 2 is a tautology on $\bigsqcup B_p$ plus the fact that each edge term is one stabilizer state or zero: values $\{0,\pm1\}$ on $F_b$, $\{0,1\}$ on $B_b$. No counterexample exists, so the card stays.
