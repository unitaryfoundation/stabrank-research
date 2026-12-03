# Referee report: S45741

Fresh-context referee, 2026-12-03. Not the prover.

- Card: `ledger/cards/S45741-BWX-holds-with-A-1-and-C-log4-over-log1.5-on-tensor-products-of-two-term-Barnes-Wall-vectors.md`.
- Proof: `attacks/auto-S45660-second-shell/README.md`, section 02, Theorem 2.2 and the paragraph "Consequence for S45660".

## Taken as given

- The Statement of [[S45740]] (two-term vectors): parts 1, 2 and 4 are used, i.e. $N=\|b\|^2\in\{0,1\}\cup[3/2,\infty)$, $N=1$ forces a stabilizer vector, and $\xi(b)\le4$.
- The definition of extent in [[S2301]]: $\xi(v)=\Lambda_S(v)^2$, the squared least $\ell_1$ norm of coefficients over decompositions of $v$ into unit stabilizer states, applied to unnormalised $v$.
- For [[S45660]] (Q BWX_exp: $C^*$ the infimum of exponents $C$ for which BWX [[S45100]] holds with some $A$; is $C^*\le4$) and [[S45661]] ($b_*\in L_3$, $\|b_*^{\otimes m}\|^2=(3/2)^m$, $\xi(b_*^{\otimes m})=(18/5)^m$, so $C^*\ge3.1591$), I read the statements as written in `attacks/auto-S45660-bwx-exponent-floor/README.md` (Claim and Theorem 4) and in the Claim paragraph of the second-shell README. I could not locate the card files themselves without a directory listing (the generated `INDEX.md` in this worktree predates them, and no shell was used). The link to the goals I take from those READMEs: by [[S45103]], BWX with $C\le4$ gives EXT_3 [[S43110]] and $C\le4.2635$ gives S43105.

## Checks

**(a) Submultiplicativity for unnormalised vectors.** If $v=\sum_jc_js_j$ and $w=\sum_kd_kt_k$ with unit stabilizer states $s_j,t_k$, then $v\otimes w=\sum_{j,k}c_jd_k\,s_j\otimes t_k$, each $s_j\otimes t_k$ is a unit stabilizer state, and $\sum_{j,k}|c_jd_k|=(\sum_j|c_j|)(\sum_k|d_k|)$. Squaring and taking the infimum over both decompositions gives $\xi(v\otimes w)\le\xi(v)\xi(w)$; nothing needs normalisation, and it does not matter whether the minimum is attained. Induction gives $\xi(b)\le\prod_j\xi(b_j)$. Correct.

**(b) Each factor.** $b\ne0$ forces every $b_j\ne0$. Write $N_j=\|b_j\|^2$, so $\|b_j\|^{2C_2}=N_j^{C_2}$.
- Stabilizer vector $\theta s$: $N_j=1$ and $\xi(b_j)\le|\theta|^2=1=N_j^{C_2}$ (in fact $=1$ by the dual bound, but only $\le$ is needed).
- Two-term vector: by S45740(1), $N_j\in\{0,1\}\cup[3/2,\infty)$; $N_j=0$ is excluded. If $N_j=1$, S45740(2) makes $b_j$ a stabilizer vector, the previous case. If $N_j\ge3/2$, S45740(4) gives $\xi(b_j)\le4$, and $(3/2)^{C_2}=\exp(C_2\log(3/2))=\exp(\log4)=4$ exactly. Since $C_2>0$, $t\mapsto t^{C_2}$ is increasing, so $4=(3/2)^{C_2}\le N_j^{C_2}$; norms above $3/2$ only help.
Correct. (S45740(4) is itself immediate: $\xi(p+q)\le(|\theta_p|+|\theta_q|)^2=4$.)

**(c) Multiplying.** $\|b_1\otimes\dots\otimes b_m\|=\prod_j\|b_j\|$, so $\prod_jN_j^{C_2}=\|b\|^{2C_2}$, and with (a), (b): $\xi(b)\le\prod_j\xi(b_j)\le\prod_jN_j^{C_2}=\|b\|^{2C_2}$. All quantities are nonnegative, so multiplying the factor inequalities is valid. The argument never uses $b\in L_{\sum n_j}$, the order of the qubits, or anything about the lattice beyond S45740(1); it is also invariant under Clifford unitaries, which preserve $\xi$ and norms. Correct.

**(d) The number.** $\log4=1.3862944$, $\log1.5=0.4054651$, ratio $3.41902\ldots$. The value $3.4190\ldots$ is right.

**(e) The consequence paragraph (card Description; README "Consequence for S45660").**
- "On two-term vectors [the floor method of S45661] cannot give more than $C^*\ge3.419$": correct. Any family in the class satisfies BWX with $(A,C)=(1,C_2)$, so it cannot witness $C^*>C_2$. The same holds for the card title's "tensor powers of such vectors cannot show $C^*>3.419$".
- "needs lattice vectors that are not products of two-term vectors": correct as a necessary condition (a witness of $C^*>C_2$ needs $\xi(b)>\|b\|^{2C_2}$, which no vector of the class has). The class also contains stabilizer factors and Clifford images; "products of stabilizer and two-term vectors" would match the Statement exactly.
- "Showing $C^*>4$, which would close the Barnes–Wall route to EXT_3 and to the goal S43105": overstated for S43105. By the READMEs (and S45103 as cited there), $C\le4.2635$ already gives S43105, so $C^*>4$ closes only the S45103 route to EXT_3; closing the S45103 route to S43105 needs $C^*>4.2635$. The README sentence ("To approach $C^*>4$ (which would close the Barnes–Wall route to EXT_3 and S43105)") has the same slip. Also, any finite $C$ still gives S41800 via [[S45102]], so "the Barnes–Wall route" should be read as the S45103 reduction only.
- "The value $3.419$ itself is attained only if [[S45742]] holds": overstated as a logical claim. By the README (section 04), S45742 asks for exact multiplicativity of the stabilizer fidelity, $F(\hat b_0^{\otimes m})=(3/8)^m$. That is sufficient for $\xi(b_0^{\otimes m})=4^m$ and hence $C^*\ge C_2$, but not necessary: (i) the floor needs only $\xi(b_0^{\otimes m})\ge4^{m-o(m)}$, and extent is the full dual maximum, not $1/F$, so extent can be (near-)multiplicative without fidelity being multiplicative; (ii) $C^*\ge3.419$ could also come from vectors outside the class. What the theorem does show is the converse direction of sharpness: within products of two-term vectors, reaching $C_2$ requires the $b_0$-type factors (norm $3/2$, extent $4$; $v_*$ factors have $18/5<4$ and norms above $3/2$ lose strictly) to have asymptotically multiplicative extent.

## Required fixes

These concern the Description of the card and the README paragraph only; the Statement and its proof need no change.

1. Card Description and README "Consequence for S45660": replace "Showing $C^*>4$, which would close the Barnes–Wall route to EXT_3 and to the goal S43105" by a version that separates the two thresholds, e.g. "Showing $C^*>4$ would close the S45103 route to EXT_3 (and $C^*>4.2635$ the S45103 route to S43105)". As written it claims $C^*>4$ closes the route to S43105, which contradicts the $4.2635$ threshold stated in the same README.
2. Card Description: replace "The value $3.419$ itself is attained only if [[S45742]] holds" by "[[S45742]] would give $C^*\ge3.419$, so the cap is then sharp for two-term products" (or state the actual necessary condition: within this class, attaining $C_2$ needs $\xi(b_0^{\otimes m})=4^{m-o(m)}$, a weaker, extent-level form of S45742). The "only if" is not proved and is false as a logical implication from S45742's fidelity form.

## Optional fixes

1. In the proof of Theorem 2.2, say explicitly that $b\ne0$ excludes $N_j=0$, and that the $N_j=1$ two-term case is the stabilizer case by S45740(2).
2. In the consequence sentence, write "products of stabilizer and two-term vectors (up to Clifford unitaries)" to match the Statement; Clifford images are covered since $\xi$ and norms are invariant.
3. Note that the lattice hypothesis enters only through the norm gap S45740(1); the theorem does not need $b$ itself to lie in a lattice.
4. "Close the Barnes–Wall route" could say "the S45103 route", since [[S45102]] still turns any finite $C$ into S41800.

## Verdict

The Statement of S45741 is correctly proved: (a) submultiplicativity of unnormalised extent, (b) the per-factor bound with $(3/2)^{C_2}=4$ exactly and monotonicity in the norm, (c) multiplicativity of the norm, and (d) $C_2=3.41902\ldots$ all check. The Description overstates two consequences (required fixes 1 and 2), which are text in mutable sections and do not affect the theorem.

Correct
