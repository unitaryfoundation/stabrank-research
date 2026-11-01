# Referee T12: line L06, cards S4505-S4509

Independent referee of `attacks/round39-fullsupport/L06-note.md`, Sections 0, 5, 6, 7, 8. I did not write these proofs. All computations are by hand.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4505 | Correct | yes | Lagrangian, count over $S(s)$, bound $2+2^{t-d}$, integrality to $\lfloor\Sigma\rfloor$, (5.1), Lemma 5.1, S3421(2), S4391 all rederived; hand count at $n=2$, $k=1$, $t=1$ gives $5/3$ both ways. |
| S4506 | Minor | yes | Every bound and Markov step holds. "An eigenbasis" must mean $\{C^\dagger\vert w\rangle\}$, $C$ Clifford, as in the note: free phases or labels would void the $\chi_{\mathrm{fs}}$ clause, not the pk clauses. |
| S4507 | Correct | yes | Pair and triple identities checked at all points; rest count equals $\lceil2r/3\rceil$; value set excludes two phases at $n=4$ (moduli $2,4$, ratio $2$); three phases exist; lower bound is S4260(1) with S0030. |
| S4508 | Correct | yes | All four witnesses rechecked; sieve identity by weights; radical arguments rederived; lower bounds S0315, S4201 match; $\tau_1,\tau_2$ also computed directly at sample points for $n=4,5,6$, moduli $2^{3/2},4,2^{5/2}$. |
| S4509 | Correct | yes | Clifford invariance of $F$, Cauchy-Schwarz chain, S3505(3) at $J=[n]$, Gershgorin $\lambda\ge\frac{s+1}{2s}$, and $\frac1{2F}=\frac4{225}\binom n3$ from S0063 all check; $\lambda=0$, $s=1$, $k=0$ fine. |

## Notes

**S4505.** $\mathcal L_{E,B}$: size $2^d2^t=2^n$; subgroup since both conditions are linear; isotropic since $a\cdot Ba'+a'\cdot Ba=0$ and $a\cdot E^\perp=0$. X-projection $E$, Z-part $\{[0,b]:b\in E^\perp\}$.

Count over $S=S(s)$. $[0,0]$ gives $1$. Each of $2^{t_0}-1$ elements $[0,b]$ gives $\frac{2^t-1}{2^n-1}$, since $E^\perp$ is a uniform $t$-space. Each of $2^n-2^{t_0}$ elements with $a\ne0$ gives $\frac{2^d-1}{2^n-1}2^{-d}$, by S2321 and independence of $E,B$. At $d=0$ this is $0$, as it must be.

Bound: third term at most $1$. Second term: the difference of cross-products is $2^n(2^{t_0}+2^t-1)-2^{t_0+t}\ge2^{n+t}-2^{t_0+t}\ge0$. Endpoints: $t=0$ gives $2-2^{t_0-n}$ (S2322), $t=n$ gives $2^{t_0}$.

Hand check, $n=2$, $k=1$, $S=\{I,XX,ZZ,YY\}$, $t_0=1$, $t=1$: direct count $1+\frac13+\frac16+\frac16=\frac53$, formula $1+\frac13+\frac13$. Bound $3$.

Integrality: the sum of intersections is an integer, some $(E,B)$ has it at most $\Sigma_t$, hence at most $s$. $g\ne0$, $s\ge2$ as $M\ge1$. S3421(2) is stated for $s$ phases; its proof goes through $\chi_C(D_g)\le s$, so "at most $s$" is covered and zero coefficients are harmless. Lemma 5.1: lower bound by Parseval on one coset, $\max_w|g(w)|^2\ge2^{-d}m_c$, $\mathbb E|g|^2=2^{-n}\binom nk$. S4391 gives the last inequality verbatim. Cards S2321, S2322, S3421, S4391 are refereed and say what is claimed.

**S4506.** First clause: $|g(w)|\le2^{-d/2}m_c$ and $m_c\le\binom nk$. Second: $S=\mathcal Z_n$ is a Lagrangian, so $\mathbb E_\mu2^{t(\mathcal L)}\le\kappa$. Third: $X(\mathcal L)=\sum_l|S_l\cap\mathcal L|$ has mean at most $\kappa M$; $\Pr[X>2\kappa M]\le\frac12$, $\Pr[\mathrm{pk}>4\kappa\binom nk]\le\frac14$; $\kappa\ge1$ since $|S\cap\mathcal L|\ge1$. Equality check, $k=0$: $\mathrm{pk}=2^t$ exactly.

Repair (one line): in the Statement read "$g_{\mathcal L}=C\mathbf 1_{\Lambda_k}$ for a Clifford $C$ with $C\mathcal LC^\dagger=\mathcal Z_n$, chosen for each $\mathcal L$". This is the note's definition. pk does not depend on $C$. $\chi_{\mathrm{fs}}$ does depend on the labelling: multiplying $F_{B,k}$ by an arbitrary unimodular function is also "an eigenbasis" of $\mathcal L_B$ in the loose sense, and (5.1) then fails. So the phrase needs the Clifford reading; on it the card holds.

Description, last bound: $\Psi_\Phi(4\kappa\binom nk)\le\lceil4\sqrt{\kappa\binom nk}\rceil$, so $\frac1{2\kappa}\lceil4\sqrt{\kappa\binom nk}\rceil$ is right.

**S4507.** Pair at $(0,0),(1,0),(0,1),(1,1)$: $\psi=1,i,-i,-1$ and $u_1+iu_2=(1+i)\psi$. Triple: $\mathrm{Maj}$ by weight $0,1,2,3$ gives $+,+,-,-$, equal to $(-1)^{\binom w2}$. Rest: $r=3a+b$, cost $2a+b=\lceil2r/3\rceil$ for $b=0,1,2$. Value set: $c_2=-c_1/\lambda$, so $|F|=|c_1||1-\rho/\lambda|$, valid only because $\tau_j$ are $\mu_4$-valued, as in S4260. At $n=4$, values $4,2,0,-2,-4$; one phase is excluded by the zero, and $4=2\cdot2$ is not in the ratio set $\{1,\sqrt2,1/\sqrt2\}$. Three phases: $2\mathrm{Maj}_{123}+u_1u_2u_3+u_4$. Alternating $B$ has $q=0$, so $F_{B,1}=\sum_ju_j$. Edge $n=1$: value $1$, bound $0+\lceil\frac23\rceil=1$.

**S4508.** Sieve by weight: $e_2$ even, odd, even, odd at $0,2,4,6$. Polar form of $q_B$ is $B$; of $2e_2$ is $J+I$, equal to dot on $E_n$. S3507(1) gives $t=\dim\mathrm{rad}$. $E_n^\perp=\{0,\mathbf 1\}$.

- $n=3$: $B=\mathrm{diag}(0,0,1)$, weight-2 coefficients $1,i,i$; the note's two phases follow from the pair identity.
- $n=4$: $B_4v$ and $(B_4+I)v$ as in the note; radicals zero. Direct: with $q=x_1+x_2+2x_2x_3$, $F=-u_1u_2+iu_1u_3+iu_1u_4-iu_2u_3+iu_2u_4+u_3u_4$, and $\tau_{1,2}=1+u_1u_2u_3u_4\pm F$ have modulus $2\sqrt2$ at $y=0000,1000,0100,0010,0001,1100,0011,1010$.
- $n=5$: the $\mathbb F_{16}$ argument holds; the three products in the note recomputed. Direct: $\tau_1,\tau_2=-4,-4$ at $0$; $4,4$ at $e_1$; $-4,4$ at $e_1+e_2$; $4,-4$ at $e_1+e_3$. Both are invariant under $y\mapsto y+\mathbf 1$.
- $n=6$: $\ker A=\{0,\mathbf 1_5\}$, $\mathrm{im}A\subseteq E_5$, $A+I$ invertible. Direct: $\tau_{1,2}(0)=-4\pm4i$, modulus $2^{5/2}$.

Lower bounds: $\chi(D^3_2)\ge2$ by S0315; $(4,2),(5,2),(6,2)$ give $2,2,3$ by S4201, $\lceil(n-k+1)/2\rceil$. Description overlaps $-\frac12,-\frac12,-\frac14,0$ recomputed. The claim that no $B$ works at $n=3$ recomputed: all four invertible symmetric $2\times2$ matrices plus $\sigma$ are singular.

**S4509.** Unit vectors $f=2^{-n/2}\binom nk^{-1/2}F$ and $t_l=2^{-n/2}\tau_l$ give $|\langle t_l,f\rangle|^2=\binom nk^{-1}|\mathbb E\bar\tau_lF|^2\le F(D^n_k)$. Chain as in the note. S3505(3) at $J=[n]$ applies to $(-1)^{|y|}\bar\tau_l\tau_{l'}$: the projector gives $(-1)^{|z|}$ times the mean of $(-1)^{|u|}\hat\tau$, and a linear term keeps $M$, with $\rho_J=\mathrm{rk}M$. Off-diagonals at most $\frac1{2s}$, so $\lambda\ge1-\frac{s-1}{2s}$. $s=1$ forces $F=1$. S0063 is refereed with range $n\ge10$.

## Flags

- S4506 cites new card S4504, only for the definition of pk and, in the Description, Lemma 4.2. Taken as given. No other new card is cited in this batch.
- `uses`: S4505, S4506 lack S0004 ($D^n_k$). S4506 lacks S4260 ($\chi_{\mathrm{fs}}$) and S2322 ($\overline{\mathcal P}_n$, $\mathcal Z_n$). S4507, S4508, S4509 are complete.
- S4505 Description: the squared inequality needs $t\ge\log_2\binom nk$, as in note Corollary 5.3. Description only.
- S4509 Description: "superquadratic for $\theta<\frac k2-1$" needs $F(D^n_k)=\Theta_k(n^{-k})$, S3796, which is only in `related`. Description only.
