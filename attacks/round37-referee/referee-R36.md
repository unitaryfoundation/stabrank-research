# Referee R36 (round 37)

Cards S4310, S4311, S4312, S4313 (new successors from round 37). Read each card up to `## History` only. Opened: the proof pointers (route 02 §4, route 06 §4, route 03 §4, route 28 §2.1, route 10 §2, Y15-note, referee-R08, referee-R10, referee-R22), and S0041, S0100, S0101, S2100, S4170, S4192, S4234 up to History. Also S2220 and S2481 up to History, for the Description claims. No other referee file or report was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4310 | Correct | yes | Telescoping redone: the $\tau_k\mathbf 1_{Z_k}$ coefficient cancels exactly, hand-checked at $L=1,2,3$. $t+w\in L_V$ and $\varpi^2t=\pm i(u_L+u_L')\in L_S(V)$, so S0101 gives $e^{\min}\le2$. |
| S4311 | Correct | yes | Clauses 1, 2: sum over $C_y$ with S4170(1), $\dim(A_l\cap C_y)\ge\dim A_l-5$. Clause 3: $p_1$ kills low pieces; inner sums have $v\ge\lceil2(T-4)/5\rceil-2\ge1$ at $T\ge10$. |
| S4312 | Correct | yes | Mode equation, identity and bound re-derived, identity tested at $k=2$. Distinct linear parts give $m_S\le2^c$, so odd $m_S$ implies clause 2's hypothesis. The $\rho,\gamma_l$ form is proved on the card only; proof checked. |
| S4313 | Correct | yes | Block identities need no (O). (E1), (E2), Sylvester and both bounds re-derived. Clause 3's inverse $2^{-c}(I+J/(2^{c-1}-m_\sigma))$ and clause 4's bijection $F/U_0\to\prod_iF/\mathrm{dir}(S_i)$ rechecked. |

## 2. Clauses that stand

All four cards are Correct: every clause stands.

## 3. `uses` corrections

- **S4310:** none. S0100 and S0101 are invoked.
- **S4311:** S0001 is listed and not invoked directly (harmless; S0041 carries it). Nothing to add: $\mathrm{cl}_5$ comes with S4170.
- **S4312:** none. S4192 supplies only a one-line orthogonality display, which is fine.
- **S4313:** none.

## 4. Notes

**S4310.**
- $u_k+u_k'=2\tau_k\mathbf 1_{Z_k}$ uses only that $q_k$ is $\mathbb F_2$-valued. $u_{k+1}=\sum_jB^k_j-\frac12(u_k+u_k')$ gives $u_k\in V$ by induction.
- Let $P_k$ be the sum through pair $k$. Then $P_{k-1}=(-2)^{k-1}2^{-L}(u_k+u_k')$. Adding pair $k$, the coefficient of $\tau_k\mathbf 1_{Z_k}$ is $2^{-L}(-2)^{k-1}(2-2)=0$, so $P_k=(-2)^k2^{-L}(u_{k+1}+u_{k+1}')$.
- By hand: $L=1,2,3$ give $\frac12(u_1+u_1')$, $-\frac12(u_2+u_2')$, $\frac12(u_3+u_3')$. The sign $(-1)^{L-1}$ is right.
- $t\in V$ has entries in $\mu_4\cup\{0\}$ and $w\in L_S(V)\subseteq L_V$, so S0101 applies to $t+w$. $u_L$ and $u_L'$ lie in $\Sigma(V)$ up to units, and $\varpi^2=2i$.
- Description: $|Z_2|=2^3+2=10$ (hyperbolic rank-4 form on $\mathbb F_2^4$). The log it cites exists.

**S4311.**
- $\Lambda_5\cap C_y=\{y\}$, so $1=\sum_{l\in W_y}b_l\sum_{A_l\cap C_y}\tau_l$. S4170(1) bounds each inner sum by $v\ge\dim(A_l\cap C_y)$, which gives clause 1.
- Clause 2: $A_l\cap C_y\ne\emptyset$ and $\mathrm{codim}\,C_y=5$ give $\dim(A_l\cap C_y)\ge T-4$. It holds for every integer $T$.
- Clause 3: low terms vanish since $A_l\subseteq U$ and $p_1|_U=0$. $\sum_{A'}\tau p_1=\frac12(\sum\tau-\sum\tau(-1)^{p_1})$; integrality of $v$ gives the ceiling. At $T=10$: $\lceil12/5\rceil-2=1$. At $T=9$ the formula gives $0$, so $T\ge10$ is exactly what "$<0$" needs.
- $U$ may exceed the low union: the proof uses only that $p_1$ vanishes on low pieces. The clause is slightly more general than R22's and proved the same way.
- S4170 takes $\mu_4$-valued phases. A $\mu_8$ constant in a $\tau_l$ would change nothing, with $v$ extended, so the reading is not delicate.

**S4312.**
- Clause 1: $(M_S^\top v_\psi)_l=2^{k-c}\sigma_l\mathbf 1[\psi_l=\psi]$, then apply $M_S$ and use $\sigma_l^2=1$. This needs no distinctness.
- Identity: $M_F^\top M_F=2^kI$ and $(M_S^\top M_Sa)_l=2^{k-c}\sigma_lw_{\psi_l}$ give the mode equation $2^{k-c}(2^c-m)w_\psi=\sum_{\psi_l=\psi}\sigma_l(\widehat y_0)_l$. Substituting gives the sealed display.
- Test: $k=2$, $\chi=(1,(-1)^{x_1})$, $S=\{00\}$, $a=(1,0)$, $\widehat y_0=(3,-1)$: $l=1$ gives $8=6+2$, $l=2$ gives $0=-2+2$.
- Bound: $\tau_l=\overline{\gamma_l\rho}\chi_l$, so $N_Tb=\overline\rho\,M_{F\setminus S}a$ on $F\setminus S\subseteq\Omega_T$ with $a_l=\overline{\gamma_l}b_l$. Then $\widehat y_0\in R^T$ and the identity bounds $v(b_l)$.
- Clause 3 has no stated $m_S<2^c$: linear parts with one $\psi$ lie in a coset of $U_S^\perp$, so $m_S\le2^c$, and odd excludes equality.
- Beyond the pointers: route 28 §2.1 has the same display as S2220, off by $2^{k-c}$, and no $\rho,\gamma_l$. Y15 N1 says "In the card". So the full proof is the card's Description, which I checked.
- Description: both S2220 counterexamples rechecked (A gives $4=6$ with $G_S=M_S^\top M_S$; B has proportional columns).

**S4313.**
- Direct: $(M_S^\top v_{p,\psi})_j=2^{k-c}\tau_j(x_p)\mathbf 1[j\in T_\psi]$, and $\psi_j$ does not depend on $p$. Applying $M_S$ at $x_{p'}+u$ gives $G_Sv_{p,\psi}=2^{k-c}\sum_{p'}(G_\psi)_{p',p}v_{p',\psi}$.
- (E1) is $2^kc'=\widehat y_0+M_S^\top M_Sc'$ block by block. The first display does not need the determinant; the second does. Sylvester at $\lambda=2^c\ne0$ makes $C_\psi$ invertible.
- Bounds: each $j$ lies in $T_{\psi_j}$; $N_Tb$ integral on $\Omega_T$ makes $M_{F\setminus S}b$ integral; $C_\psi^{-1}\in d_m^{-1}\mathbb Z^{m\times m}$. Reading $d_r$ as the determinantal divisor only weakens the bound.
- Test: $k=c=2$, $\tau=(1,(-1)^{x_1},(-1)^{x_2})$, $S=\{00\}$: true $\epsilon_T=2$, both bounds give $4$.
- Clause 2: $m\le1$ gives distinct linear parts, $C_\psi=2^c-q$, determinant $2^{c(q-1)}(2^c-q)$.
- Clause 3: $q<2^c$ forces $c\ge2$. $d=x_1+x_2\notin U_0$ gives $m_\sigma\le2^{c-1}$. Conjugating by $\mathrm{diag}(\tau_j(x_1))$ gives $2J_{m_+}\oplus2J_{m_-}$. Sherman-Morrison gives the inverse and $v(c'_j)\ge-2k-2v_2(2^{c-1}-m_\sigma)$.
- Clause 4: $\dim U_0=k-c$ since $\bigcap_iS_i\ne\emptyset$; $m(\psi)$ does not depend on the base point.

## 5. Flags outside the batch

- S2905, S2950 and S3224 still have S2220 (refuted, superseded by S4312) in `uses`.
- S4312's Description says every clause S2481 invokes stands. That needs pairwise separating $U$ in S2481(3); route 10's proof of Thm 1.2(2) builds only one-against-rest separation, which does not meet S4312's distinct linear parts.
- Route 28 §2.1 still carries the wrong "cancellation equation", and it remains a `proofs` pointer of S4312. Cards outrank it; a reader should use the card's display.
