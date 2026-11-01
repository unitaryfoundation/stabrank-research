# Referee U02: line M01, cards S4544-S4547

Round 40, 2026-10-31. Independent referee of `attacks/round40-conditioning/M01-note.md`, Sections 5 and 7.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4544 | Correct | yes | Step 1, the recursion for $h$, the $P$ and $Q_g$ branches, Jensen and both bases rechecked. The size bound on $J$, $h(a,k)\le(1+2k)^a$, $a(\lfloor\rho t\rfloor)\le a-1$, $m\le A\ln s$ all hold, with $R=\emptyset$ and $s_R=1$ included. |
| S4545 | Correct | yes | Orthogonal splitting on $e_0,e_1$ and Gershgorin at leaves give $\lambda\ge\frac12$. $D(t,k)\le s\,g(\lfloor\log_{4/3}t\rfloor,k)\le s(1+k)^{\cdots}$ rechecked. $s=2$ gives $32$. Hand run on $V_1$ gives basis $1,Z_x,Z_y$. Add S4544, S4461 to `uses`. |
| S4546 | Correct | yes | Applying the functional $\eta$ removes the heavy letter and keeps $\bigotimes_{j<N}\psi_j$. Induction goes the right way, as $A/(A-1)$ falls in $A$ and $A_j'\le A_j$. Six rays give $(6/5)^n$, four give $(4/3)^n$. |
| S4547 | Correct | yes | (1) by Cauchy-Schwarz on coefficients and S4460(a). (2) by Kronecker Gram. (3): inequality chain rechecked, using $\lambda\le1$ from the unit diagonal. Test $q=2$, means of modulus $2^{-1/2}$: true $0.219$, bound $0.073$. |

## Clauses that stand

All clauses of all four cards.

## `uses` corrections

- S4544: none. S2301(1) is cited for a step that the proof re-derives in full, so it is an attribution and also fixes $\Lambda_S$. S4391 is invoked in (b), last clause "Consequently".
- S4545: add S4544, since the proof takes Step 1 and the leaf test of Step 3 from it. Add S4461, since the sealed text names the chain of S4461(1). No cycle: S4544 has S4545 only in `related`.
- S4546: none.
- S4547: none. S4460(a) is used for $K_V$, S4540 only for the definition of $\lambda^*$, S2301 only for the normalisation of $\xi$.

## Notes

**S4544.** Checked in order.
- Step 1: each pair adds at most $r_0-1$ blocks and is treated once, so $|J|\le N_0$. At the end $(\star)$ holds.
- $h$: $h(1,1)=3$, $h(2,1)=7$, $h(1,2)=5$, $h(2,2)=17$, each at most $(1+2k)^a$. The general step is $(2k+1)^a-(2k-1)^a\ge2(2k+1)^{a-1}$. Monotonicity of $h$ in $a$ is used silently and follows from $h(a,k)\ge2h(a-1,k)$.
- Induction: for $t\ge2$, $\rho\ge\frac12$ gives $\lfloor\rho t\rfloor\ge1$, so the claim applies. The $Q_g$ image may create new letters at $j$, at most $A-1$ of them, which is all the claim counts. The heavy letter needs only at most $A$ letters, and $A$ may be real.
- $E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$: $Q_g$ is a projector and $E_gQ_g=\frac12(I-P)$. Jensen and Cauchy-Schwarz give $\Lambda(v)^2\le B(h(a,k-1)+2h(a-1,k))\|v\|^2$.
- Bases: overlaps at most $2^{-r_0/2}\le1/(2s)$, row sum below $\frac12$. For (b), $k=s_R\ge1$ in S4391, and $s_R=1$ when $R=\emptyset$, $\mathcal S_2(1)=2^{2\sqrt2}$.
- Numbers: $s=2$, $A=2$ gives $r_0=4$, $N_0=3$, $m=1$, bound $28$. $m\ge1$ always, as $A/(A-1)\le2\le s$.
- Description: route 36, Section 5 does hold the Kronecker conjecture. The Limit paragraph is a flag below.

**S4545.** $w=w_j\otimes w'=\tau_0e_0\otimes w'+\tau_1e_1\otimes w'$ gives $\mathrm{span}(L)\subseteq W(L)$. $R$-parts are never touched, so leaves with $J'=\emptyset$ keep $(\star)$ and have at most $s$ strings. An empty $L_1$ gives $W=0$. Pascal for $g$ and $g(a,k)\le(1+k)^a$ rechecked, with $g(a,0)=1$ and $D(1,k)=1\le s$. $s=2$: $r_0=4$, $N_0=3$, $\lfloor\log_{4/3}2\rfloor=2$, bound $32$. Hand run on $L=\{(-i)^x,(-i)^y\}$, $\ell=1$: $W=\mathrm{span}(1,Z_y)\oplus Z_x\cdot\mathbb C$, dimension $3$, as the note says. "Consequently": $\xi/\|v\|^2\le2\dim W$. The chain and $F_L$ are product phases, with $s=2L$ in the second case.

**S4546.** $s'\le s-\lceil s/A_N\rceil$, so $s\ge s'A_N/(A_N-1)$. Letters at $j<N$ can only drop, which raises the factor. $\psi_j\ne0$ is part of "not proportional to a stabilizer state". $\eta$ need not be a stabilizer state, and the $\psi_N$ component orthogonal to $\ell$ serves. Check at $T\otimes T$ with $A_1=A_2=2$: $s\ge4$, and a two-string form would have matrix rank $2$ or a repeated letter, against $\mathrm{rank}\,1$ and $A_j\ge2$.

**S4547.** (3): $c_0=\mu-\sum m_i$, so $|c_0|^2\le2|\mu|^2+2q\sum|m_i|^2$. Then $|c_0|^2+\sum\|c_i\|^2\le2|\mu|^2+2q\sum(|m_i|^2+\|c_i\|^2)\le(2q/\lambda)\|f\|^2$. Test: $\lambda=1-2^{-1/2}=0.293$, Gram of $(1,p,p')$ has least eigenvalue $(2.5-\sqrt{4.25})/2=0.219$, bound $0.073$. Conventions: $V\ne0$ is tacit, as $\tau(0)$ has no meaning. In (1), $\xi$ and $\|v\|^2$ are read in one normalisation, and the ratio does not depend on which. Values in the Description rechecked: $\tau=s$ on the chain, $\tau\le s+1$ on $V_L$, $\log_764=2.137$, $s\cdot s^2$, $2\dim W$. Invariants $26,156,108$ of the displayed $8G$ rechecked.

## Flags outside the batch

- Cited new cards taken as given: S4541(2) in S4545 (last sentence only), S4540 in S4547 (definition of $\lambda^*$ only).
- S4544 Description, paragraph "Limit", and note Section 6: the chain hypothesis $\mathrm{rk}(R_{i+1}+\dots+R_{i'})\ge\min(2(i'-i),n)$ for all $i<i'$ is not M03's $\mathrm{GP}(S,D)$ of S4567, which has depth $D\approx\log_2(s\Delta)$ and rank only $2D$ on long differences. Existence at $L\approx n^2$ is not shown, and $h\le n/(2L)$ does not follow from GP. Not sealed. Append a caveat to the card.
- S4547 Description and note Section 7: $\tau\le70.5$ is rounded down. $7/0.0992787=70.508$, so write $70.51$.
- Note Section 5, Tests: "exceeds the peak $64^t$, as it must" has no basis. Theorem 5.1 bounds $\xi$, the peak is not bounded by $\xi_V$, and $\delta_0$ itself has $\xi=\|\delta_0\|^2$. No card carries this.
