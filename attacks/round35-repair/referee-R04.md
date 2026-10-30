# Referee R04, round 35

Batch: S2500, S2501, S2502, S2504, S2506 (route 31/11); S2520, S2522, S2524, S2525 (route 31/12).

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2500 | Correct | yes | Pointwise reduction mod $\varpi$ at one $x\in\Omega_T$ proves the parity law; clauses 1-3 are the case check $|T|\le3$. |
| S2501 | Correct | yes | Clause 1 is unit plus unit mod $\varpi$; clause 2 is S2500's pointwise argument on the collapsed sum; clause 3 covers both $e_k\ge1$ and $e_k\le0$. |
| S2502 | Wrong | no | Clause 2, third disjunct ($e_i>e_k\ge1$ real-phase) fails at $e_k=1$: $n=2$, $\chi_{10},1,\chi_{01}$ with $c=(\tfrac12,\tfrac i2,\tfrac{1-i}2)$. The route derives it only for $e_k\ge2$. All other clauses hold. |
| S2504 | Wrong | no | Clause 1 holds. Clause 2: a lower layer can tie with an earlier layer's residual. Five pieces, depths $7,7,4,4,1$, $t=0$: $|L_3|=1$. If $L_s$ is also paired the clause is a tautology. |
| S2506 | Overclaimed | no | Clauses 1, 2 Correct. Clause 3: hypothesis defined nowhere, no $E_{\max}\ge3$ premise ($\Delta\ge1$ impossible when $U_{\ge3}=\emptyset$), and clause 2 is invoked at sub-levels where it does not apply. |
| S2520 | Wrong | no | Clause 1 holds. Clause 2 fails for fixed $\tau_0$: $C$ the $+1$ space of $-YY$, $q_0=\ell_0=0$; $|01\rangle-|10\rangle$ takes three values, one affine form gives two. Route's span step is false. |
| S2522 | Minor | yes | All three clauses verified. Clause 2's last sentence needs $H_1\cap H_2=G_1\cap G_2$ from S2300's proof, and S2300 is absent from `uses`; repaired in two lines. |
| S2524 | Minor | yes | Clauses 1, 2 verified. Route omits the one line for $\xi$; card's "$L(f)=L_\mu(f)$" is true only as the mass of this decomposition ($\kappa_i=0$), false for infima. |
| S2525 | Correct | yes | Clause 1 is the leaf-measure sum; clause 2 follows with $2^{-s}\le\delta$; clause 3 uses Lemma 2.9 of the pointer and the derivative drop. Every inequality rechecked. |

## Notes per card

### S2500

Fix $x\in\Omega_T$: only pieces of $T$ contribute, and $g_l=\varpi^{e_T}c_l$ are units on $T_{\max}$ and lie in $\varpi R$ elsewhere; $\varpi^{e_T}t(x)\in\varpi R$; $\mu_4\to1$ in $R/\varpi R=\mathbb F_2$. $T_{\max}\ne\emptyset$ since $e_T$ is finite. Zero coefficients ($e_l=-\infty$) are harmless. Clauses 1-3 are parity in $\{1,\dots,|T|\}$. Cosmetic route slip: $1-i=-i\varpi$, not $\pm\varpi$; membership in $\varpi R$ is what is used. Uses S0100 for $R$; S2120's $R=\mathbb Z[i]$ differs but sits inside.

### S2501

Clause 1: $u_i\zeta+u_j\equiv0$ mod $\varpi$, including the case $c_i\zeta+c_j=0$. Clause 2: S2500 is stated for tuples of states, but its proof uses only one equation with $\mu_4$ phases, so it applies to the collapsed sum at any $x\in\Omega_T$. Clause 3: $e_k\ge1$ gives $e'_T\ge1$ and an even top among two terms, so a tie; $e_k\le0$ with $\tilde e\ge1$ would give a unique top term, a contradiction. $c_k=0$ falls under $e_k\le0$.

### S2502

Checked true: (1a), (1b) including $|\Theta|=2$, $\zeta_2=-\zeta_1$, $e_i=e_k+1$, and the orthogonal $\omega$ claim for $e_k\ge2$ via $2c_j=A_1+A_2$; clause 2's first two disjuncts (contrapositives) and the S2501(3) tail.
Clause at fault: third disjunct of clause 2. The route's Theorem 2.2(2) does not contain it; the card imports the sentence after (1b), whose derivation needs $e_k\ge2$.
Counterexample: $n=2$, $s_i=(-1)^{x_1}$, $s_j=1$, $s_k=(-1)^{x_2}$ (independent, real, $\Omega_{\{i,j,k\}}=\mathbb F_2^2$), $c_i=\tfrac12$, $c_j=\tfrac i2$, $c_k=\tfrac{1-i}2$. Then $(e_i,e_j,e_k)=(2,2,1)$, $t=(1,0,i,i-1)$ on $00,10,01,11$, in $\mathbb Z[i]^4$, and $\Theta_{ij}=\{1,-1\}$.
$0/1$ version with a repeated piece: $n=1$, $(\chi_1,1,1)$, same $c$, $t=\mathbf 1_{x=0}$. For an independent real tuple with $0/1$ target the coefficients are rational, depths are even, and the disjunct reduces to the second one.
Repair for a successor: replace $e_i>e_k\ge1$ by $e_i>e_k\ge2$, which (1b) proves.

### S2504

Clause 1: $|T_{\max}|\in\{2,4\}$; under (1b) with $e_i\ge\max(e_k,0)+3$ all other terms and $\varpi^{e_i}t(x)$ vanish mod $\varpi^3$, $\mu_4$ injects mod $\varpi^3$, and S2501(2) on three terms gives exactly two tied, $e_m\le e_k$ excluding $\tilde e=e_m>e_k$. Correct.
Clause at fault: clause 2. The hypothesis cannot apply to $r=s$ ($e(L_{s+1})$ does not exist), so it covers $r<s$.
Counterexample: $M=5$, all $s_l=\mathbf 1$ on $\mathbb F_2$, $T=[5]$, $c=(\varpi^{-7},\,-\varpi^{-7}+\varpi^{-1},\,\varpi^{-4},\,-\varpi^{-4},\,-\varpi^{-1})$, $t=0$. Layers $L_1=\{1,2\}$, $L_2=\{3,4\}$, $L_3=\{5\}$; depths $7,4,1$, gaps $3$; $c_1+c_2=\varpi^{-1}$ has depth $1<4$; $c_3+c_4=0$. $|L_3|=1$. The effective top at the last step is $\{p_{12},5\}$, even, not $L_3$; the "induction on $r$" fails because a residual need only sit below $e(L_{r+1})$, not below later layers. The statement assumes no independence.
If $L_s$ is also a union of pairs, every layer is even by hypothesis and the clause says nothing. It needs residuals below every later layer. S3521 and S2683 use this card; check which clause.

### S2506

Clause 1: Correct ($T_{\max}=T\cap W_{\max}$; each $l\in W_{\max}$ lies in a realised cell, so has an edge).
Clause 2: Correct. Rechecked every step: $E_{\max}\ge3$ puts $W_{\max}$ in $U_{\ge3}$, so every cell meeting $C_r$ is a pair plus at most one third piece of depth $\le E_{\max}-3$; the congruence mod $\varpi^3$; $\alpha_l$ well defined by injectivity; $\alpha_i\zeta+\alpha_j\equiv0$ mod $\varpi^3$ forces $=0$; $S_{C_r}=0$ contradicts independence.
Clause 3: fault. "Sub-level top component" and "steps down" appear in no other card (not in S0164, S0165). The route's only sufficient condition is dropped from the card and unproved. Read over all levels the hypothesis fails at the lowest level, so the clause is vacuous; read for levels $\ge3$, it fails at $E_{\max}\le2$: the $n=2$ example under S2502 has $E_{\max}=2$, top pair stepping to $k$, $U_{\ge3}=\emptyset$, no chain with $\Delta\ge1$.
Missing step at $E_{\max}\ge3$: clause 2 speaks of the top slice only. The carry $\varpi^{d_2-1}\sum_{e_l\ge d_2}c_ls_l$ has the same top slice $W_{\max}$, so it says nothing at depth $d_2$, and $k_1$ need not have a partner of depth $d_2$. Existence of $P_2$ is assumed, not proved. Granting the chain, the arithmetic $E_{\max}\le2\Delta+2\le M+2$ is right.
Whether a no-gap law holds at sub-levels is open here; my hand trials at $E_{\max}=5$ only produced dependent $B$, not a counterexample.

### S2520

Clause 1 checked: $H_{\mathcal C}\le H_{u_0}$, duals $P_r$ (Lemma 2.4 of the pointer: conjugate to $Z_i$, take $X_i$), orthonormality, $\zeta_y$, and $\ell_y$ with $(\gamma_0\cdot a(y))(\gamma_0\cdot x)$ and $B_0(x,a(y))$ linear in $y$. Correct.
Clause 2: flat statements correct. Fault at the final sentence. The route spans $\{\ell_y:y\in K_X\}$ and asserts that every $\ell_y$ follows; it does not for $y\notin K_X$.
Counterexample: $n=2$, $\mathcal C$ the $+1$ space of $-Y\otimes Y$, $\ell=1$, $|u_0\rangle=(|00\rangle+|11\rangle)/\sqrt2$ written with $q_0=\ell_0=0$, $\tau_0\equiv1$. The orthogonal partner in $\mathcal C$ is forced: $(|01\rangle-|10\rangle)/\sqrt2$, so $A_{\mathcal C}=\mathbb F_2^2$. This vector has three distinct values on $\mathbb F_2^2$; $\Psi(\lambda_1)$ has at most two.
True form: replace $q_0$ by $q_0'=q_0\oplus\sum_m\lambda_mL_m$, with $\lambda_m$ the $\ell_X$ coset forms and $L_m=\ell_{y^{(m)}}$ for $y^{(m)}$ a complement of $K_X$. Then $q_0'=q_0$ on $A_0$, and $\ell$ forms suffice. With $\tau_0$ fixed, $\ell+\ell_X$ forms suffice.
S2521 only needs $\deg q\le2$, so it should survive by re-pointing to that form. That is for the coordinator; I did not referee S2521.

### S2522

Clause 1: from $p_s(x\oplus a)-p_s(x)=p_s(a)-p_s(0)+2x^T\tilde B_sa$ on $A_s$, the phase condition is $b+\tilde B_sa\in V_s^\perp$. It is independent of the extension of $p_s$ off $A_s$. Size $2^n$ checks.
Clause 2 identity: fibre over $a\in V_1\cap V_2$ is nonempty iff $a$ lies in the radical, and then has size $|(V_1+V_2)^\perp|$. Rechecked.
Clause 2 last sentence: route cites S2300, not in `uses`, and S2300's statement gives only $|H_1\cap H_2|/2^n$. Repair: $|\langle s_1|s_2\rangle|^2=2^{-n}\sum_{p\in G_1\cap G_2}\sigma(p)$ with $\sigma$ the sign character, so a nonzero value forces $\sigma\equiv1$ and the value is $|G_1\cap G_2|/2^n$. Add S2300 to `uses` or adopt this line.
Clause 3: $\sigma$ is a homomorphism with kernel $H_1\cap H_2$; $-I\notin H_1\cap H_2$; $\dim\mathcal C=2^n/|H_1\cap H_2|$. Correct.
Unsealed slip: the route's $\tilde B_s=B_s\oplus\gamma_s\gamma_s^T$ is wrong for its parametrisation (the right form is $B_s+B_s^T$ plus $\mathrm{diag}(d\bmod2)$). The proof does not use it.

### S2524

Clause 1: Dickson on $A_i$; fixing the $d_i$ odd coordinates gives nonempty subflats of codimension $\kappa_i+d_i$; mass is exactly $\sum_i|c_i|2^{d_i}2^{-(\kappa_i+d_i)/2}$. Correct.
Clause 2: each $\tilde s_i$ has at most $2^{2d_i}\cdot2$ characters; Parseval gives $\delta(f)$; S1483's full-support clause (in `uses`, status refereed) applies with $L\le\sqrt{\sigma\delta(f)}$ and is monotone in $L$.
Repair 1: $\xi(\hat f)\le(\sum_\gamma|\hat{\tilde f}(\gamma)|)^2/\delta(f)\le\sigma$, for $f\not\equiv0$; the route skips this line.
Repair 2: the card's "$L(f)=L_\mu(f)$" is not in the route. It holds for the mass of this decomposition, since $\kappa=0$, and that is how I read "with ... coefficient mass". For infima it fails: $f=\mathbf 1_{x=0}$ has inf $\sum|c_i|=1$ and $L_\mu(f)\le2^{-n/2}$. The coordinator should record that reading in History.

### S2525

Clause 1: leaves partition with measure $2^{-d_L}$; $\mathbf 1_L$ has degree $d_L$; no union-bound loss. Clause 2: $B_j$ telescoping, $r$ terms vanish on each $B_j$, restrictions are stabilizer or $0$; first bullet: error $\le2^{-s}+(1-2^{-s})(\epsilon-\delta)\le\epsilon$ with $s\ge1$; second bullet: clause 1 with leaves $B_j$, $A_{\mathcal C}$. Clause 3: Lemma 2.9 of the pointer gives $\chi(Q_gf)\le k-r$; both signs of $c$ reduce to $\oplus$ mod $2$; $\Delta_ap$ drops degree, and $x\oplus a$ is uniform. For $2\epsilon\ge1$ the bound is trivial with the same definition.
