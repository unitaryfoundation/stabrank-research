# Referee N119: S4280, S4281, S4282, S4283, S4284, S4285

Round 36 successors. Date 2026-10-31. Read-only pass, nothing run. Each verdict was reached before reading any card's History. The referee files N84, N87, N97, N102, N110 were opened only as the cards' own proof pointers.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4280 | Minor | yes | Clauses 1-3 rechecked by valuations; clause 4 is S4020(B). Only slip: for $T_{\mathrm{red}}$, S3987 is sealed for strata over all of $T$, so it is rerun on coarser strata. |
| S4281 | Correct | yes | S2620 on $A_T$ and $A_{T,a}$, S2621(2) plus union bound, S3761-S3762. The new $r_{\lambda,\mathrm{rel}}\le\rho_T-1$ argument rechecked; all "In particular" cases recomputed from the anchor formula. |
| S4282 | Correct | yes | Part 1: De Morgan, S2560(2), S2722(1),(3) with Vandermonde. Part 2 is S3763 at a layer point. Sealed example of the Description recomputed. |
| S4283 | Correct | yes | Inversions for clauses 1, 3 checked; all eight crossing values recomputed by hand from the sealed $\mathcal B_{\mathrm{DP}}$ recursion, including the $r=3$, $r=4$ branches. |
| S4284 | Correct | yes | $2^t=\#\{[a,b]\in S_0:Ba=b\}$, S3500, linearity of $f$, integrality; the added Dicke hypothesis makes the last sentence immediate. $n=1$ checked by hand. |
| S4285 | Correct | yes | S3504(2) and $[z^S]=(-2)^k\Pi_S^{(-)}|_{z=0}$; $i^k\varpi^{2k}=(-2)^k$ verified; S3506 applies since the bilinear identity forces $\phi_j(0)=0$. |

## Clauses that stand

Every card is Correct or Minor; all clauses stand.

## `uses` corrections

- S4280: none needed. S3762 is reached through S3987(1).
- S4281: S3861 is listed and never invoked.
- S4282: S2621 and S3762 are reached only through S3763. They may stay or go.
- S4283: none. fs and $R_2$ are defined in the tex (line 78), which is a proof pointer.
- S4284: S2320 is listed and never invoked; the count is in S2322's Description.
- S4285: none.

## Notes

**S4280.**
- $\Sigma_T$ has three terms of valuations $-e_2,-e_3,-e_4$. I. Zero of $g$ needs $v(\Sigma)=-2$, excluded when $e_3,e_4\ne2$. If $e_3=2$ (then $e_4=1$) $g\ne0$ on $\{\hat q_{13}=0\}$; if $e_4=2$ (then $e_3\ge3$) on $\{\hat q_{14}=0\}$. Reed-Muller gives the quarter; trivial for $\dim\le1$.
- $P^{\in R^\times}=1$ iff $v(\Sigma)\ge-1$ (S3987(2)) gives the locks in 1(b), 2, 3(b). Off-layer parentheses: $g\in\{0,1\}$ on the punctured cell, so $v(\Sigma)\in\{-2\}\cup[-1,\infty]$, and $e_3\ge3$ or $e\ge3$ excludes the bit.
- 3(a) on $F_*(T)$: S4019's lock gives $\sum_j\rho_j\equiv\varpi\pmod{\varpi^2}$ from (F1), using $u_j\equiv1$, so $g$ is a unit. This is in the note, not S4019's seal; the note is a pointer.
- Clause 4. Branch B of S4020 needs only the lock on $a_2$ and $\Phi_T|_F\equiv0$, not the constants of $\Phi_T$. Second lock rechecked: $\rho_2$ fixed on $\Omega_T^\circ$, then $a_3$ (I) or $a_3\oplus a_4$ (II) fixed modulo $\varpi^2$.
- N84's CE2 has $c_2=(1+2i)\varpi^{-3}$, not normalized. Since $1+2i\equiv-1\pmod{\varpi^3}$, normalizing flips $\tau_2$, so $\tilde q_{12}=1\oplus s$, $\Phi_T=s$. Then $F$ has $s\equiv0$ and degree 5, as the Description says. Raw phases would give $\Phi_T(x_0)=1$.
- Repair for $T_{\mathrm{red}}$: S3987 and S3761 use only that $\lambda_{l_j}\oplus\lambda_{l_1}$, $j\in I$, is constant on the hull, $g_T^H=\sum_{l\in I}c_l\tau_l$ there (S3971(3)), and $g_T^H(x_0)=1$. All hold on the coarser strata, so every clause runs unchanged.

**S4281.**
- The rank repair: on a primitive $R$-relation modulo $\varpi^2$, signs vanish and $\bar\tau_{l_1}\tau_{l_j}\equiv\omega_ji^{\ell_j}$. Flipping one independent $\ell_{j_0}$ gives $b_{j_0}\omega_{j_0}(i-1)\equiv0$, so $\varpi\mid b_{j_0}$; then $\varpi\mid b_1$. Sound.
- Clause 1: $r$ over a basis is at most the card's $r$, since span over $T$ contains all differences. On $A_{T,a}$, S2620 with $r=0$ and $\rho_T(A_{T,a})\le\rho_T(A_T)$.
- Clause 2: $c_{l'}\ge1$ because $A_T\subseteq A_{l'}$ would empty $C_T^H$. Reed-Muller is applied with degree at most $D_T$.
- "In particular" recomputed directly from S3762 on $F_*(T,a)$: shallow, deep 2-cell, both deep 3-cell claims.

**S4282.**
- $|\Lambda_k^{(\ge2)}|\le\frac{s_{\max}}2\sum_{m\ge2}\binom{s_0}{k-m}\binom{n-s_0}{m-1}=\frac{s_{\max}}2(\binom n{k-1}-\binom{s_0}{k-1})$ by Vandermonde. The second term of $R_k$: S2722(3) minus the exact slices of S2722(1).
- Exact slices checked: if $0\in A$, a weight-1 rest vector would be a free direction.
- Part 2: differences of $\mu_4$ halved give the listed set. $\lambda_{l_1}$ equal gives $\tau_{l_1}(x)=\pm\tau_{l_1}(x_0)$. The last sentence is S3761's formula.
- Decomposition rechecked: $\hat q_{12}(010)=1$, both sides $-\frac{1+i}2$.

**S4283.**
- Clause 1: both branches $s\le n^2$, $s>n^2$ checked; $n\ge2$ gives denominator at least $96$. $W_m\otimes W_m$ works with $O(1)=32$, also at $m=1$.
- Clause 2, recursion by hand: $\mathcal B_{\mathrm{DP}}(10)=9104$, $(13)=67444$, $(19)=4336884$. $r=2$ wins through $t=33$; $r=3$ from $t=34$ ($1.3796\cdot10^{11}$); $r=4$ first at $t=93$ ($6.98799\cdot10^{22}$ against $8.128\cdot10^{22}$).
- Values against $2^n/\binom nk$: $(10)$ $9986$; $(13)$ $81940$; $(19)$ $5.17\cdot10^6$; $(60)$ $1.9379\cdot10^{16}>1.9215\cdot10^{16}$; $(61)$ $3.6168\cdot10^{16}<3.7801\cdot10^{16}$; $(76)$ $3.70\cdot10^{19}>2.65\cdot10^{19}$; $(77)$ $5.0661\cdot10^{19}<5.1646\cdot10^{19}$; $(92)$ $5.19\cdot10^{22}>3.94\cdot10^{22}$; $(93)<7.63\cdot10^{22}$; $(112)$ $5.31\cdot10^{25}>3.87\cdot10^{25}$; $(113)$ $7.156\cdot10^{25}<7.398\cdot10^{25}$.
- The $n=93$ crossing needs the $r=4$ branch. All smaller $n$ fail by wider margins.
- Clause 3: first inequality is exactness on $A$. $d=0$ is trivial since $\mathcal B_{\mathrm{DP}}\ge1$.

**S4284.**
- A symmetric $Q_0$ exists: the form on $U$ is symmetric by commutation and $\{b:[0,b]\in S_0\}=U^\perp$; extend by zero on a complement.
- Counts: Case A $1+2^{1-n}(2^n-2^{t_0})$, Case B $1+2^{1-n}(2^{n-1}-2^{t_0})$. $t_0=n$ falls in Case A with value $1$.
- $n=1$: $|0\rangle$, $|+\rangle$, $|{+i}\rangle$ give $1,2,1$, matching.

**S4285.** $(-2)^k=2^k(-1)^k=i^k(2i)^k=i^k\varpi^{2k}$. $k=0$ checked. S3505's Gauss modulus rechecked by squaring the sum over the nondegenerate part.

## Flags outside the batch

- S3987 is sealed for strata over all of $T$; S3381's "phantom-reduced core" reading needs the same coarser-strata remark as S4280.
- S4281 fixes $\lambda_l$ linear while S3760 allows constants; the labels $a$ can differ by a constant vector between the two.
