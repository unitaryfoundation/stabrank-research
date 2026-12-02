# auto-S43021-floor-state-powers

**Claim (agent A, run 9, 2026-12-02).**

**Card.** S43021 (Q FID_poly: is $F(f)\ge A^{-1}\chi(f)^{-C}$?). Priority high. Refereed chain to S41800: S43023 → S42221 → S42223 → S41583 → S41584 → S41800. Tied to S43105: a fidelity bound of degree $C$ gives $c_T\ge\theta/C$ with $\theta=\log_2(4-2\sqrt2)$, and $0.07$ needs $C\le3.26$.

**Method: tensor powers of the floor state.** Let $w=|0^4\rangle-|{+}^4\rangle$. By [[S43190]] (PR 107, merged during this run) its normalisation has fidelity $3/8$, the least of any rank-2 vector. It is stabilizer-aligned, since $3/8\ge1/4$ (Bravyi et al., arXiv:1808.00128, Corollary 4), so $F(w^{\otimes L})=(3/8)^L$. The floor on the degree is therefore
$$C\;\ge\;\sup_L\frac{L\log_2(8/3)}{\log_2\chi(w^{\otimes L})}.$$
- At $L=1$ this is $1.415$.
- If $\chi(w^{\otimes2})=3$, the floor rises to $1.785$.
- An amortised rank rate $r$ gives the floor $1.415/r$.
- If $r<0.434$, the floor exceeds $3.26$ and the fidelity route to S43105 closes.
- If $r=0$, FID_poly is false.

Plan:
1. Compute $\chi(w^{\otimes2})$. It lies in $\{3,4\}$, since a rank-2 vector has fidelity at least $3/8>9/64$. The search is over rank-3 decompositions on 8 qubits, using the symmetry $S_4\wr S_2$ and $H^{\otimes8}$.
2. Look for rank-2 vectors $|0^d\rangle+z|{+}^d\rangle$ whose squares have rank at most 3.
3. Write the degree floor, or the barrier, as a card.

**Reserved ids:** S43780-S43819. The first block, S43540-S43579, collided with PR 115, which used S43540-S43542 on `main`, so it was released. Open PRs hold blocks up to S43779.

**Notes:** this file. The branch is cut from `main`.

## Log

- 2026-12-02 claimed.
- 2026-12-02 The card was renumbered from S43540 to S43780 after the id collision with PR 115. The referee report keeps the provisional id S43540 in its heading.
- 2026-12-02 S43780 (provisional id S43540) refereed by one fresh-context referee (`referees.md#02-referee-s43540`): Correct with minor fixes, both to the Description; applied. The Statement is unchanged.
- 2026-12-02 Method changed (Section 01). Clifford-move annealing fails on the known needle $\chi(T^{\otimes4})=4$, so a failed search for $\chi(w^{\otimes2})=3$ would show nothing; that method was dropped. Instead, the alignment hypothesis behind the degree floor was removed: the *aligned fidelity* $a=\max_mF_m$ is multiplicative for all states ([[S43780]]). The rank-3 search on 5 qubits finds nothing below the target.

## 01 aligned fidelity is multiplicative

Notation as in arXiv:1808.00128, Definition 9 (read in the published PDF, pp. 39–41). $S_{n,m}$ is the set of stabilizer projectors $\Pi$ on $n$ qubits with $\mathrm{Tr}\,\Pi=2^m$, and $F_m(\psi)=2^{-m/2}\max_{\Pi\in S_{n,m}}\langle\psi|\Pi|\psi\rangle$ for a unit vector $\psi$, $0\le m\le n$. So $F_0=F$ is the stabilizer fidelity of [[S0040]], and $\psi$ is aligned iff $F_m\le F_0$ for all $m$. Define the **aligned fidelity**
$$a(\psi)=\max_{0\le m\le n}F_m(\psi).$$

**Theorem 1.1 ([[S43780]]).**
1. $a(\phi\otimes\psi)=a(\phi)\,a(\psi)$ for all unit vectors $\phi,\psi$ on any numbers of qubits. Hence $F(\psi_1\otimes\dots\otimes\psi_L)\le\prod_ja(\psi_j)$.
2. $\max(F(\psi),2^{-n/2})\le a(\psi)\le1$, with $a(\psi)=F(\psi)$ iff $\psi$ is aligned.
3. $F(\psi\otimes\psi^*)\ge a(\psi)^2$. If $\psi^*=e^{i\gamma}C\psi$ for a Clifford $C$ (for example, $\psi$ has real amplitudes), then $F(\psi^{\otimes2L})=a(\psi)^{2L}$ for every $L\ge1$, and $F(\psi^{\otimes L})^{1/L}\to a(\psi)$.
4. If FID_poly ([[S43021]]) holds with constants $A$ and $C$, then $C\ge\log_2(1/a(\psi))/\log_2\chi(\psi)$ for every unit $\psi$ with $\chi(\psi)\ge2$. More generally, $\log_2\chi(\psi)$ can be replaced by $\liminf_L\frac1L\log_2\chi(\psi^{\otimes L})$.

*Proof.*
1. ($\ge$) If $\Pi_1\in S_{n_A,m_1}$ and $\Pi_2\in S_{n_B,m_2}$, then $\Pi_1\otimes\Pi_2\in S_{n_A+n_B,m_1+m_2}$. So $F_{m_1+m_2}(\phi\otimes\psi)\ge F_{m_1}(\phi)F_{m_2}(\psi)$.

   ($\le$) This is the proof of Theorem 5 of the paper (eqs. 142–146), with alignment replaced by $F_j\le a$.
   - Let $\Pi\in S_{n_A+n_B,m}$. By Corollary 2 of the paper (Bravyi, Fattal and Gottesman's normal form for stabilizer projectors on $AB$), there are a local Clifford $U_A\otimes U_B$ and integers $\alpha_0,\beta_0,c,d\ge0$ with $m=\alpha_0+\beta_0+c$. After $U$, $\Pi=\sum_{\alpha,\beta,\gamma}|\omega_{\alpha\beta\gamma}\rangle\langle\omega_{\alpha\beta\gamma}|$, where $\omega_{\alpha\beta\gamma}=2^{-d/2}\sum_{\delta}|\alpha,\gamma,\delta\rangle_A|\beta,\gamma,\delta\rangle_B$, $\alpha<2^{\alpha_0}$, $\beta<2^{\beta_0}$, $\gamma<2^c$ and $\delta<2^d$.
   - Absorb $U_A,U_B$ into $\phi,\psi$; $F_j$ and $a$ are Clifford-invariant. Cauchy–Schwarz gives $|\langle\phi\psi|\omega_{\alpha\beta\gamma}\rangle|^2\le2^{-d}\langle\phi|\Pi^A_{\alpha\gamma}|\phi\rangle\langle\psi|\Pi^B_{\beta\gamma}|\psi\rangle$, with $\Pi^A_{\alpha\gamma}=\sum_\delta|\alpha\gamma\delta\rangle\langle\alpha\gamma\delta|$ and $\Pi^B_{\beta\gamma}$ alike.
   - For each $\gamma$, $\sum_\beta\Pi^B_{\beta\gamma}$ is a computational-basis stabilizer projector of rank $2^{\beta_0+d}$. So $\langle\psi|\sum_\beta\Pi^B_{\beta\gamma}|\psi\rangle\le2^{(\beta_0+d)/2}F_{\beta_0+d}(\psi)\le2^{(\beta_0+d)/2}a(\psi)$.
   - Likewise $\sum_{\alpha,\gamma}\Pi^A_{\alpha\gamma}$ has rank $2^{\alpha_0+c+d}$, so $\langle\phi|\sum_{\alpha,\gamma}\Pi^A_{\alpha\gamma}|\phi\rangle\le2^{(\alpha_0+c+d)/2}a(\phi)$.
   - Summing, $\langle\phi\psi|\Pi|\phi\psi\rangle\le2^{-d}\,2^{(\beta_0+d)/2}\,2^{(\alpha_0+c+d)/2}\,a(\phi)a(\psi)=2^{m/2}a(\phi)a(\psi)$. That is, $F_m(\phi\otimes\psi)\le a(\phi)a(\psi)$ for every $m$.
   - The bound on $F$ is $F=F_0\le a$, iterated.
2. $F_0\le a$, and $F_n(\psi)=2^{-n/2}$ since $S_{n,n}=\{I\}$. Equality $a=F$ is the definition of alignment.
3. Take $m$ with $F_m(\psi)=a(\psi)$ and $\Pi=C'(|0\rangle\langle0|^{\otimes(n-m)}\otimes I_m)C'^\dagger$. Put $\psi'=C'^\dagger\psi$, so $(\langle0^{n-m}|\otimes I)\psi'=\sqrt\Gamma\,\omega$ with $\Gamma=\langle\psi|\Pi|\psi\rangle=2^{m/2}F_m$ and $\|\omega\|=1$.
   - Label the registers of the first copy $A$ ($n-m$ qubits) and $B$ ($m$ qubits), and of the second copy $A'$ and $B'$, as in the paper. The state $\theta=(C'\otimes C'^*)\,|0^{n-m}\rangle_A|\Phi_m\rangle_{BB'}|0^{n-m}\rangle_{A'}$, with $|\Phi_m\rangle=2^{-m/2}\sum_z|z\rangle_B|z\rangle_{B'}$, is a stabilizer state, because $C'^*$ is a Clifford.
   - $\langle\theta|\psi\otimes\psi^*\rangle=2^{-m/2}\sum_z\sqrt\Gamma\omega_z\overline{\sqrt\Gamma\omega_z}=2^{-m/2}\Gamma=F_m(\psi)$. This is Lemma 10 of the paper, eqs. 147–149, which needs no hypothesis on $m$. So $F(\psi\otimes\psi^*)\ge a(\psi)^2$. Since $a(\psi^*)=a(\psi)$, part 1 gives equality: $F(\psi\otimes\psi^*)=a(\psi)^2$ for every $\psi$ (referee's remark).
   - If $\psi^*=e^{i\gamma}C\psi$, then $\psi^{\otimes2L}=e^{-iL\gamma}(I\otimes C^{\dagger\otimes L})(\phi\otimes\phi^*)$ with $\phi=\psi^{\otimes L}$. So $F(\psi^{\otimes2L})\ge a(\phi)^2=a(\psi)^{2L}$ by part 1, and $\le a(\psi)^{2L}$ by part 1.
   - For odd powers, $a^{2L}F(\psi)\le F(\psi^{\otimes 2L+1})\le a^{2L+1}$, which gives the limit.
4. $F(\psi^{\otimes L})\le a^L$ and $\chi(\psi^{\otimes L})\le\chi(\psi)^L$. FID_poly gives $a^L\ge A^{-1}\chi(\psi^{\otimes L})^{-C}$ for all $L$. Take $L$-th roots. $\square$

**What it changes.**
- The degree-floor argument of [[S43191]] needed $F\ge1/4$ for Corollary 4 of the paper. Part 4 removes that hypothesis: any state $\psi$ gives the floor $\log_2(1/a(\psi))/\log_2\chi(\psi)$.
- To beat $\log_2(8/3)=1.415$ with rank 3 needs $a<3^{-1.415}=0.2111$. With rank 4 it needs $a<0.1406$. Since $a\ge2^{-n/2}$, this needs $n\ge5$ (rank 3) or $n\ge6$ (rank 4).
- $a$ is multiplicative, so a product $\phi\otimes\psi$ beats its better factor only if $\chi(\phi\otimes\psi)<\chi(\phi)\chi(\psi)$. One example would be $\chi(w^{\otimes2})=3$ (floor $1.785$), which is open. Otherwise an improvement needs a single entangled low-rank state. (Referee fix.)
- Part 3: for real states, $a(\psi)$ is the exact per-copy fidelity rate of $\psi^{\otimes L}$.

**Search on 5 qubits (negative, numerical).** On 5 qubits, $F_1,F_2,F_3\le F_0$ (Lemma 11 of the paper), $F_4=(1+\max_{P\ne I}|\langle P\rangle|)/8$ (rank-16 stabilizer projectors are $(I\pm P)/2$) and $F_5=2^{-5/2}$. So $a$ is computable exactly:
- `stab_tools.py` enumerates all 2,423,520 five-qubit stabilizer states by (affine subspace, $\mathbb Z_4$-linear and quadratic phase). The count is checked.
- `rank3_align_search.py SAMPLES TOP SEED MAXOV` samples triples with pairwise overlaps at most `MAXOV`, ranks them by the Gram witness bound $1/\max_{|y_i|=1}y^*G^{-1}y$ and then by $a$ at the starting coefficients, and minimises $a(f)$ over the coefficients by Nelder–Mead.

Runs, 2026-12-02:

| MAXOV | triples kept | least $a$ found | $F_0$ | ratio $\log_2(1/a)/\log_23$ |
|---|---|---|---|---|
| 1 (pilot) | 19,993 | 0.6220 | 0.6220 | 0.432 |
| 0.25 | 294 | 0.3750 | 0.3750 | 0.893 |
| 0.36 | 14,941 | 0.3750 | 0.3750 | 0.893 |
| 0.18 (any supports) | 29,684 | 0.3494 | 0.3494 | 0.957 |

Notes on the runs:
- The equal-weight "simplex" triple with pairwise overlaps $-1/4$ has Gram witness bound $1/6$. Its true fidelity is $3/8$, because other stabilizer states see it.
- The best rank-3 vector found has $a=0.349$, slightly below the rank-2 floor $3/8$, and far above $0.211$.
- The search is heuristic and not exhaustive. Within it, no rank-3 state on 5 qubits improves the degree floor; $w$ (ratio $1.415$) stays best.

Does not move [[S41800]] or [[S43105]].
