# Referee R25 (round 37)

Cards: S0360, S0365, S0366, S0480, S0481, S0501. Private directories not opened. No History of a batch card and no other referee file was read before these verdicts; Histories of cited cards outside the batch were seen. The proof pointers of S0480, S0481, S0501 are round 28 referee files; they were read as proofs.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0360 | Correct | yes | Hypothesis gives $a_{\max}(V)\le C'M^{1/4}$ on a rank-attaining span; S4235(4)(b) concludes. Minimality unused. Vacuous, since S0132 is refuted, but the implication is proved. |
| S0365 | Unverifiable | yes | Only proof is private. Own short proof in the notes, from S0363, S0364 with the side exchange, S0318, S0323, S0372. |
| S0366 | Unverifiable | yes | Only proof is private. Own short proof in the notes, from S0363, S0364, S0350, S0318. |
| S0480 | Overclaimed | unknown | No relation between $\epsilon,\epsilon'$ and no large $n$ sealed. (i), (v) and the last inequality of (iv) need S4234(4): $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n\ge n_0$. All else proved; one-line repair. |
| S0481 | Correct | yes | Both level-set cases, the $g_2=\pm ig_1$ exclusion, the $q+c+1$ rule and the rigid corollary all re-derived. $i^{\pm q}$ is not Clifford since reduction mod 2 would make $q$ affine. |
| S0501 | Minor | yes | (i)-(v) re-derived, (v) built explicitly. Two slips: $B$ must be independent, as "two-dimensional" in (iv) presupposes; the parenthetical in (iv) needs $\min_sv(g_s)=0$. |

## 2. Clauses that stand

- **S0365:** all three clauses, by the proof in the notes, conditional on the `proved` computations S0323, S0372.
- **S0366:** all clauses, by the proof in the notes. The bound $\delta\le\frac23$ rests on $\gamma(3,6)\le5$ through S0350.
- **S0480:** for every $n$, with depth $e\ge1$ and no relation on $\epsilon,\epsilon'$: $e\ge e^*_T$; (ii); (iii); (iv) up to $\kappa\ge e/(C\log_2M)$; and $|W_{e-1}|\log_2|W_{e-1}|\ge e$. With $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n\ge n_0(\epsilon,\epsilon')$: all of (i)-(v), and $e\ge1$ is then automatic. Repair: add those three conditions to the first sentence.

## 3. `uses` corrections

- **S0360:** add S0041 (the layer $\Lambda_5$), notation only. Nothing to remove.
- **S0365:** add S0318 ($\gamma(1,6)=3$ for the cap on the left). Nothing to remove.
- **S0366:** add S0318 ($\gamma(3,2)=2$). Nothing to remove.
- **S0480:** add S0100 (definitions of $a_{\max}$, $e^{\min}$, also reached through S0101). Nothing to remove.
- **S0481:** none.
- **S0501:** S0126 is not needed: the private-point step is direct, and S0126's separation form would need a second point. Harmless.

## 4. Notes

**S0360.** Put $t=\mathbf 1_{\Lambda_5}$, $M=\chi(D^n_5)$, and $V$ a rank-attaining span; $V\subseteq\mathbb Q(i)^{2^n}$ by Cramer, as the pieces are independent. The hypothesis gives $a_{\max}(V)\le C\log_2M\le C'M^{1/4}$ for all $M\ge1$, and S4235(4)(b) with $\theta=\frac14$ gives $\epsilon>0$ with $\chi(D^n_5)\ge n^{2+\epsilon}$. In fact more holds: $M\le N\le n^5$ gives $e^{\min}(t)\le a_{\max}(V)\le5C\log_2n$, so S4235(3) and (1) apply for every $\epsilon'<\frac35$, hence every $\epsilon<3$; this also avoids the overclaim of route Cor 6.3. The Description is stale but not sealed: "third sufficient form in S0111" is now S4235(4)(b), and "any fixed $\theta<3/10$" needs $\theta>0$.

**S0365 (proof).** Let $d_L,d_R$ be the largest drops on an optimal $T$ over triples with $|u_L|\ge2$, $|u_R|\ge2$. Swapping registers is a qubit permutation taking $\psi_{a,b}$ to $\psi_{b,a}$, preserving optimality and drops and exchanging $u_L,u_R$, so S0363 and S0364 also hold with the sides exchanged. With $|T|=5$ (S0323): S0363 gives $d_L\le5-\gamma(1,6)=2$ (S0318), and swapped it gives $d_R\le5-\gamma(3,4)=1$ (S0372). S0364 gives $d_R\ge1$, and swapped at $(6,3)$ it gives $d_L\ge1$. By S0337, $T$ is $c$-separable iff $d_L\ge6c$ or $d_R\ge3c$, i.e. iff $c\le\max(d_L/6,d_R/3)=\frac13$. $\square$

**S0366 (proof).** Let $T$ be optimal for $\psi_{3,b}$, $b\ge3$. S0364 gives a triple with $|u_R|\ge2$ and drop $\ge1$; swapped S0363 caps that drop by $\gamma(3,b)-\gamma(3,b-2)$, so the difference is $\ge1$. Subadditivity (S0350) and $\gamma(3,2)=2$ (S0318) give $\le2$. Put $h(k)=\gamma(3,2k)$, $d_j=h(j)-h(j-1)$ and $D_k=\#\{2\le j\le k:d_j=2\}$. Then $h(k)=2+(k-1)+D_k$, so $D_k/k=h(k)/k-1-1/k\to2\lambda(3)-1$, as $\lambda(3)$ exists (S0350). So the density exists, the index $k=1$ does not affect it, $\lambda(3)=\frac12+\frac12\delta$, and $\lambda(3)\le\frac56$ (S0350) gives $\delta\le\frac23$. $\square$ Known differences $1,2,2,1$ at $b=3,\dots,6$ agree with S0318, S0321, S0372, S0323.

**S0480.** Checked: $b|_H$ solves the off-$U$ system, so $e\ge e_H(T)\ge e^*_T$ (S4234(1)); S4234(4) gives $e^*_T>\beta$ only in its range. If $\epsilon'\le\epsilon/5$ then $MD_5(T)$ can exceed $N$ and the count gives nothing; at $\epsilon\ge3$ the hypothesis on $M$ is empty and (i) would be an unconditional depth bound on every lattice-maximal rank-attaining decomposition. I have no counterexample, since $\beta\ge0$ needs $n$ in the hundreds, where no rank-attaining decomposition is known. S0174's History records the same omission. Readings: "level" means $0\le j<e$ and free runs stop at $e-1$, as S0164 defines $c_j$ only there; at $j=e$ the shadow clause would be false, since S4212 gives $\bar c_{e-1}=\bar t+\sum_{J_e}\mathbf 1_{A_h}$. (iii) is S0169 at $j+r_j<e$ with $W_{j+r_j}=W_j$, plus S4212. (ii) is equality on levels below $e$. In (iv), $C>0$ and $M\ge2$ are forced because $a_{\max}(V_{W_{e-1}})\ge e\ge1$. (v) is S4180 for $V_{W_{e-1}}$, of dimension $|W_{e-1}|$. The Description and pointer cite S0165, S0054, S0103; the current cards are S4212, S4234, S4180.

**S0481.** The two values of $u/s$ are $g_1\pm g_2$. One vanishes iff $g_1=\pm g_2$: then $u=2g_1s|_{\{q=c\}}$, and a level set is a flat iff $q+c+1=\ell_1\ell_2$, because $\deg\mathbf 1_F=\mathrm{codim}\,F$ and $q$ is non-affine (empty level sets would make $q$ constant). If neither vanishes the support is $A$, moduli agree and the ratio is in $\mu_4\setminus\{\pm1\}$, so $g_2=\pm ig_1$ and $u\propto i^{\mp q}s$. Clifford phases on $A$ form a group, and $i^q=i^\lambda(-1)^{q'}$ reduces mod 2 to $q=\lambda$: excluded. $\chi(u)\le2$ gives the rigid clause. Slip in the pointer only: at the lower sign the factor is $g_1\bar\varpi$, not $g_1\varpi$.

**S0501.** (i): the valuation count of the pointer holds. Further, on $Y_t=Q_t\setminus X_t$ one gets $\beta_X/\beta_Y=1+2u\alpha\in\mu_4$ with $v(\cdot-1)=2$, so $\beta_X=-\beta_Y$; this gives the third ray in (iv) and independence by peeling from $H$. (ii): the cells have distinct support patterns and $\rho=\tau_{P_t}$ on $Q_t$, $\tau_{P_0}$ on $H$ works. Slip 1: if a cell is empty the count fails, and with $L=1$, $n=3$, $P_0=\mathbf 1$, $P_1=Q_1=\delta_0$, $g=(-2,1,1)$, $t=i\mathbf 1_{\mathbb F_2^3\setminus0}$ the span is rigid by S0122 ($k=3$). This repeats a ray and contradicts "two-dimensional" in (iv), so I read $B$ as a basis, as S0100 and S0500 do; independent iff $H$, all $X_t$, all $Y_t$ are nonempty. Slip 2: $\varpi\cdot(\varpi^et)=\sum\varpi g_ss$ shows "$e=0$" needs $\min_sv(g_s)=0$. (v): build $Q_{t+1}$ by two fresh coordinates on $X_{t+1}=P_t\setminus Q_t$ and $P_{t+1}$ by one more; $\dim P_0=d+1$, $\dim Q_t=d+2t$, $\dim P_t=d+2t+1$ for $t<L$, $\dim P_L=d+2L$. With constants $c_t$: $g_{P_L}=1$, $g_{Q_t}=g_{P_t}$, $g_{P_{t-1}}=-2g_{P_t}c_t/c_{t-1}$, target a unit times $\mathbf 1_H$, depth $2L$. Overlaps $2^{-3/2}$ or $2^{-2}$ as in the Description; disjoint pairs have distinct dimensions. Instance: $n=3$, $P_0=\{0,e_3\}$, $P_1=Q_1=\langle e_1,e_2\rangle$, $t=i\delta_{e_3}$.

## 5. Flags outside the batch

- S0132 is refuted, so reduction S0360 carries no weight toward S0045.
- S0365, and S0366 through S0350, rest on S0323 and S0372, which are `proved` with private proofs and no referee.
- S0500 seals atoms without a domain; they must partition $\bigcup_sA_s$, or the outside class breaks $|\mathcal A|=|B|$.
- If the coordinator wants S0365, S0366 moved, the proofs above need a second referee: I am their prover.
