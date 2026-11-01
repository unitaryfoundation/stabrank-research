# Referee U08 (line M04: S4570-S4573)

Independent referee of `attacks/round40-conditioning/M04-note.md`, Sections 1-4, against the sealed Statements. I did not write these proofs. Everything below was recomputed by hand.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4570 | Correct | yes | Dickson weights, oddness of $2^h-1$, the bound $\mathrm{wt}(f)\le\frac342^h$ and $(2^h-1)N=2\sum_jn_j\mathrm{wt}(f_j)$ give every clause. Instances at $h=1,\dots,6$ recomputed. |
| S4571 | Correct | yes | All six $f_j$ expanded in $a,b,c$ by hand; Gram determinants, fibres, monomial count 54 (independently $\mu_9\rtimes C_6$) and the field identity rechecked at points of each pattern. |
| S4572 | Correct | yes | Steps 0-6 recounted: $a\in\{2,3\}$; triangle plus $\mathbb Z_3$ count force A; Walsh mod 32 plus Poisson force B; all 63 points of class B checked; automorphism group $\mathbb Z_6$. |
| S4573 | Correct | yes | $A=B$ is the common value table $-2,0,2,4$ at $z=0,1,2,3$. Items 1-3 are expansions, with the norm group from S4571(5); $I$ is $\gamma=1$ because the three roots sum to 1. |

No card fails, so there is no "clauses that stand" section.

## `uses` corrections

- S4570: S0001 and S0039 are not invoked by the sealed Statement or by the proof of 1.1. S0039 serves only the unsealed Corollary 1.2. Both can move to `related`.
- S4571: S4492 is named, but no clause of it is invoked: the eight forms are found directly. It can move to `related`. S0001 is not invoked.
- S4572: S0001 is not invoked. Nothing is missing.
- S4573: S0001 is not invoked. S4492 clause 2, S4532 and S4571 clauses 2, 5 are really invoked. Nothing is missing.

## Notes

**S4570.**
- Degree at most 2 on $\mathbb F_2^h$ gives weights $0$, $2^h$, $2^{h-1}$, $2^{h-1}\pm2^{h-1-\rho}$, $1\le\rho\le\lfloor h/2\rfloor$. All are divisible by $2^{\lceil h/2\rceil-1}$. Sound.
- $h=1$: $2^{h-2}$ is below the true minimum weight, but the bound used is still true. $h=0$ is vacuous and must be read as excluded. Zero coordinates only help.
- The gcd hypothesis is not used. $N=\sum_jn_j$ at $x=0$; summing over $x$ gives the identity, and $2^h-1$ is odd.
- Recomputed: $(1,1,1)$; $(2,1,1)$ bound 1; $(2,3,2)$ bound 2; $(4,3,2)$ bound 2.5; $(5,6,4)$ bound 5.17; $(6,6,4)$ bound 5.25. Also $N=2,2,8,8$ at $h=1,2,5,6$.

**S4571.**
- Clause 1. By hand: $f_2=x_2+x_4+x_5+x_2x_5+x_4x_5=N(b)$, $f_5=x_0+x_2+x_0x_2=N(c)$, $q_6=N(a)$. Substituting $x_0=c_1$, $x_1=a_1+c_1$, $x_2=c_2$, $x_3=a_2+b_2+c_1+c_2$, $x_4=b_2+c_2$, $x_5=b_1$ into $f_3,f_4,f_7$ gives exactly the note's three lists. Each trace formula was recomputed, and the cross terms match for $\lambda=\omega,\omega^2,1$. Sample: $x=e_0$ gives $(a,b,c)=(1,0,\omega^2)$, $G=\omega^2$, and direct evaluation agrees.
- Clauses 2, 3. The formula $\det=d_1d_2d_3+\sum_id_i+\mathrm{Tr}(t_{12}t_{23}t_{31})$ is right in characteristic 2. $\det H_\lambda=\det T_\lambda=\mathrm{Tr}(\omega^2)=1$. Fibres: $n_y+n_{y'}=36$ gives $18,18,18,10$; directly, $z=1$ gives 9 per value, $z=0$ gives 9 per value by $g$, and $|Y|=10$.
- S4471: $q_3,q_5,q_4=N(\lambda a+b)$ for $\lambda=1,\omega,\omega^2$, with $a=x_1\omega+x_2\omega^2$, $b=x_3\omega+x_4\omega^2$. And $H_\lambda|_{c=0}=N(\lambda a+b)$. The sixth function, $N(c)$, restricts to 0.
- Clause 4. The first and second matrix families are disjoint (all six of $GL_2(2)$). The product invariant and the shape argument hold in all four parity-conjugation cases, tested on explicit monomials. Count $(3\cdot3\cdot3)\cdot2=54$. Lower bound by another route: in field form, $\mu_9\rtimes\mathrm{Gal}(\mathbb F_{64}/\mathbb F_2)$ has order 54 and preserves the family; $x\mapsto x^2$ is an odd permutation and conjugate-linear, as the note says. $g_9^3=\omega^2$, $G\circ g_9=G$.
- Clause 5. Cosets: sizes $6,6,6,3$, sum 21. Rescaling and the Sylow-normaliser step are sound. Values: $\sum_\gamma(-1)^{\mathrm{Tr}(\gamma\nu)}=-3,-1,+1$ for $\nu=1$, $\mathrm{Tr}\,\nu=0$, $\mathrm{Tr}\,\nu=1$ ($\nu\ne1$), matching $z=2,1,0$. Points: $\mathcal N(1+\zeta)=\zeta+\zeta^{-1}$ is a root of $y^3+y+1$, trace 0, $z=1$. $\mathcal N(1+\zeta+\zeta^2)=1+\theta^2$, trace 1, $z=0$. At $x=1$ and $x=0$ the identity gives $0$ and $8$.

**S4572.** Recount by step.
- Step 0: $\sum\eta_j2^{-\rho_j}=\frac{15}8$; $a\ge2$; at $a=2$ the only pattern in eighths is $2,2,2,1$. Step 2: counts $18,24,21$; $|Z_5|=34$, weight 30.
- Step 2 cites 1.1 for divisibility of a single weight. That is the first line of the proof of S4570, not its Statement. Harmless.
- Step 3: all parity claims hold; $\beta=-\alpha\gamma$; the three other sign cases each hit $l+\dots=0$; $\alpha=\beta=\gamma=-1$, $\ell\ne1$. Conjugation carries $\ell$ to $\bar\ell$.
- Step 4: $|\mathcal M|=28$; mod 32; rank 6 forces independent radicals; Poisson gives value $-32$ on $W_1^\perp$; oddness of each $n_j$ with sum 3 gives one point in each $S_j$. $|D|=6$; the only two axis triples are as listed; the exchange of $q,s$ is a real equivalence. Rebuilding $b_4$ from $D$ gives $t(q,s)$ on all 16 points. $f_3=N(p)+N(q)+N(s)$ follows.
- Step 5: all 14 rows recomputed and correct; orbit sizes sum to $9+27+27=63$. Step 6 holds, using the cyclic shift to reach every transposition.
- Description slip, unsealed: "15 orbits" should be 13 (the table has 14 rows, and two rows lie in one orbit).
- Description numbers: the class A cubic and the class B quartic $\nu^4-32\nu^3+330\nu^2-1194\nu+756$ were recomputed from the Gram quotient matrices, with $g_{34}=g_{45}=-\frac18$. Least eigenvalues $0.0993$ both ($\nu\approx0.7942$, $0.7945$).

**S4573.**
- $z=0,1,2,3$: $A=-2,0,2,4$; $\psi=-1,1,-1,1$; $\sum_\lambda\chi_\lambda=-1,-1,3,3$; $B=-2,0,2,4$. Majority formula: $-1,-1,1,1$. Boundary $x=0$ is $z=3$, included in $Y$.
- Item 2: $(1+\psi)B$ expands to the eight phases of $\{0,I,T_\lambda,H_\lambda\}$, which is S4492 clause 2 at $c=3$. S4571(5) as sealed names only the $H_\lambda$. $I=\mathrm{Tr}_{8/2}(x^9)$ follows, since the roots of $y^3+y^2+1$ sum to 1 and $\sum_\lambda H_\lambda=I$.
- Item 3: "is S4532" means S4532 multiplied by $8\omega_6$, using $\omega_6\delta_0=\delta_0$, as in the note's Section 2.
- Unsealed claim that tensor powers give nothing new: the note gives no proof. Pairwise overlaps of the four coset assignments ($\le4$ on edges, $\le1$ on diagonals) make 49 the optimum at two factors. Not checked for more factors.

## Flags

- New cards taken as given: S4570 by S4572, S4571 by S4572 and S4573. Both are refereed in this batch, Correct.
- S4532 (status `proved`, pointer to route 53 whose logs were pruned): its identity is now verified by hand here, via the expansion in $a,b,c$ and the $z$ count. The coordinator may add `attacks/round40-conditioning/M04-note.md` as a pointer.
