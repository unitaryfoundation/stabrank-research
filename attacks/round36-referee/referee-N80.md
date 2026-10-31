# Referee batch N80

Referee N80, round 36, 2026-10-30. Read, not run. Cards judged from Statement and proof pointer, History read only after each verdict.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3732 | Correct | yes | $|F_x|=1$ on the atom, S2282(3), S3731 give $d=0$, $|\sigma_l|=1$; $\sigma_l\in\mathbb Z[i]$ gives $\mu_4$; S1542 applies to $\sigma_l^{-1}\tilde s_l$ in the piece basis. Every step rechecked. |
| S3744 | Minor | yes | Free-cone count, S4041(2) slicing (W3-B sec. 5) and the size estimate all check. $C_0$ is undefined in the sealed text; read as S2560's free cone. |
| S3773 | Correct | yes | Three choices of $\pi$ cover every case of the atom values of S3762; $\deg\pi\le2$, $\pi(x_0)=0$, Reed-Muller gives one quarter, also at $d\le1$. $P_T^{\ne0}$ is the nonzero indicator. |
| S3796 | Correct | yes | Note 7 Theorems 1, 4, Corollary 2, Proposition 3 prove every clause; $C_1=9/4$ rechecked; odd-parity block projector keeps exactly block weights 1. |
| S3802 | Correct | yes | Double count of $\sum_{l\notin T}\mathbf 1_{B_l\cap F}$ over $F$, as route Theorem 4.1(2). The hypothesis $F\cap\Omega_T\ne\emptyset$ is not even needed for the identity. |
| S3807 | Correct | yes | Term 1 is excluded by $<2^{-d_0}\le\frac12$; S2480(2) inside $F$; S3806 gives $\mathrm{codim}_F\ge c_l-r$ for the parenthesis. Inactive $l$ miss $F$ anyway. |
| S3813 | Minor | yes | Route's translate formula omits the constant $(-1)^{b(y)\cdot a(y)}$ for the order $X^aZ^b$; it goes into $\zeta_y\in\mu_4$. Dual Paulis, $\ell_y$ linear in $x$ and $y$ rechecked. |
| S3814 | Correct | yes | N2 checked line by line: $K_X$, coset forms, twist $\bigoplus_m\lambda_mL_m$, $\ell_y=\ell_k\oplus\bigoplus_mc_mL_m$; $\ell$ forms in total, uniform in $v$. Example of the Description verified by hand. |

## 2. Clauses that stand

Every card is Correct or Minor; all clauses stand.

## 3. `uses` corrections

- S3732: none needed. S0921 is reached only through S1542, whose conclusion already contains $\chi(c)\le2L+3$; harmless. $\sigma_l\in\mathbb Z[i]$ needs no card: $\sigma_lr_l(x)$ is a sum of $\mu_4$ values and $r_l(x)\in\mu_4$.
- S3744: add S2560 (definition of $C_0(A)$, the free coordinate cone).
- S3773: none.
- S3796: S0032 is listed but not invoked; Note 7 Corollary 2 proves that clause itself. Removal is optional.
- S3802, S3807, S3813, S3814: none.

## 4. Notes

**S3732.** Setting: regime (R) of S3729, $\gamma\in\mu_4$. S3730: $b_z(x)=\gamma s'_{u^0}(x,z)$ with $|s'_{u^0}|=1$, Parseval gives $|F_x|=|\gamma|^2=1$. S2282(3) with $\gamma\ne0$: $F_x=F_{u^0}(x)$. I rechecked S3731's alignment since the card rests on it. Sign laws invert under Walsh; at a three-piece point $\tilde t(x,y)=P\hat s+x_B\hat s_B$ with $v(P)=v(x_B)<0$ by integrality of $c$, and $v(\sigma_l)\ge0$, so a $y$ in one fibre only gives a non-integral value. Level $L$ likewise, with S1541(3). Strands connect all $4L+2$ pieces. Overlaps across levels do not exist and $T^k_1\sqcup T^k_2$ is disjoint. So $d=0$; directly then $|\sigma_l|=|\sum_y\varphi(y)\tilde s_l(x,y)|=1$. S1542's hypotheses hold verbatim. $2L+3<4L+2$ for $L\ge1$.

**S3744.** Free cone: with $C_0(A)=\{i:e_i\in\mathrm{dir}\,A\}$, $y\in A_l$ and $\mathrm{supp}\,y\subseteq C_0(A_l)$ give $0\in A_l$. Each $y\in\mathcal C$ is counted at least 3 times because $\Delta\subseteq\mathrm{Ov}_3(\mathcal F)$. $\lfloor\alpha m\rfloor-i\le\alpha(m-i)$ holds for $\alpha\le1$. Slicing: the note's paragraph citing S2883(2) is replaced by W3-B section 5; $N\le(|L(\mathcal Q)|+\rho)D_k(T_*)+\delta_0N+(1-2\delta_0)N$, and $|L(\mathcal Q)|+\rho\le M$ by S4041(2). Size: $\frac{n'-i}{n-i}\ge\frac{n'}n(1-\frac i{n'})$, Weierstrass with $\sum i/n'\le k^2/n'$, $\alpha^{Rk}=(3\delta_0/M)^R$. Repair of the symbol: S2560's $C_0$. Under the other ledger convention (S3480) $\mathcal C=\emptyset$, $\mathcal N=\Delta\cap\Lambda_k$, and the proof still gives the conclusion, so the Statement holds under either reading.

**S3773.** Atoms $(\hat q_{12},\hat q_{13})$ have values $\eta_0,\eta_0-2A,\eta_0-2B,\eta_0-2A-2B$. $\{\hat q_{13}=0\}$ holds the first two, $\{\hat q_{12}=0\}$ the first and third, $\{\hat q_{12}\oplus\hat q_{13}=0\}$ the first and fourth. If $\eta_0=2A=2B$ the fourth is $-\eta_0\ne0$. Multiplying by the unit $\overline{\tau_{l_1}}$ keeps zeros. No valuations used, complex $c_l$ allowed by S2621.

**S3796.** $|A\cap\Lambda_k|\le\sum_{j\le\min(k,d)}\binom dj$ by projection to $d$ pivot coordinates. $d\mapsto2^{-d}(d+1)^2$ peaks at $d=2$ with $9/4$, and $d=0$ gives $1$. Plane $\{e_1,e_2,e_3,e_1+e_2+e_3\}$ attains $9/(4n)$, needing $n\ge3$. Cauchy-Schwarz gives $r\|a\|_2^2\ge1/F$. A weight-$k$ string with $k$ odd block weights has all block weights 1; Note 0 Lemma 1 covers Pauli projections.

**S3802.** $\sum_{l\notin T}|B_l\cap F|=\sum_{x\in F}(|T(x)|-|T|)$, and the summand vanishes on $F\cap\Omega_T$. $|B_l\cap F|/|F|=2^{-\mathrm{codim}_F(B_l\cap F)}$ for a non-empty intersection.

**S3807.** Independent check by averaging: over cosets of $U$ in $F$, the mean of $|W\cap\bigcup_l(B_l\cap F)|$ is at most $2^{d_0}\sum_l2^{-\mathrm{codim}_F(B_l\cap F)}<1$. Parenthesis: $\dim(B_l\cap F)\le\dim B_l$ gives the codimension bound.

**S3813.** $H_{\mathcal C}\le H_{u_0}$, independent images in $\mathbb F_2^{2n}$, so dual Paulis exist. Distinct eigenvalue tuples give orthonormality. With $P^y=i^{c(y)}X^{a(y)}Z^{b(y)}$: $(P^yu)(x)=i^{c(y)}(-1)^{b(y)\cdot(x+a(y))}u(x+a(y))$. The route drops $(-1)^{b(y)\cdot a(y)}$ from its displayed $\zeta_y$; the sealed text only asks for some $\zeta_y\in\mu_4$. $i^{\ell_0(x+a)}=i^{\gamma_0\cdot a}i^{\ell_0(x)}(-1)^{(\gamma_0\cdot a)\ell_0(x)}$ and polarization of $q_0$ checked.

**S3814.** $\dim K_X=\ell-\ell_X$ since $y\mapsto a(y)+V_0$ is onto $(V_0+W_X)/V_0$. $\mu_m$ exist since the classes of $a(y^{(m)})$ are independent mod $V_0$. On $A_{\mathcal C}$ the tuple $(\lambda_1,\dots,\lambda_{\ell_X})$ is a bijection from cosets of $V_0$ onto $\mathbb F_2^{\ell_X}$. Example: $P=iX_1Z_1$ gives $L_1=x_1$, $\lambda_1=x_1\oplus x_2$, and $(|01\rangle-|10\rangle)$ is $(-1)^{q_0'}$ times a function of $\lambda_1$.

## 5. Flags outside the batch

- S2282(2), route 31 line 217: in the exceptional case $k_*=1$, $\tilde N_{0,z}=(T^1_1\sqcup T^1_2)\times\{1\}$, the proof uses $h^1_a\not\equiv n^1_a$ mod 2, which S1541 gives only at the leaf ($L=1$). Even $L$ closes by leaf parity; odd $L\ge3$ is not covered. S3729-S3733 inherit this. Not chased.
- S3480 defines $C_0(A)$ as the coordinates pinned to $0$ on $A$; S2560, S1640 and route 45 use the free cone. Same symbol, different sets.
- `attacks/round31-argon/12-approx-degree-feature-clustering.md` Lemma 2.1(2): the displayed $\zeta_y$ lacks $(-1)^{b(y)\cdot a(y)}$ for the order $X^aZ^b$. Any card quoting the explicit $\zeta_y$ should be read with this sign.
- `attacks/round35-repair/succ-13-15-note.md`, S3744 *Slicing*, still cites S2883(2); W3-B section 5 replaces it, and the text there should say so.
