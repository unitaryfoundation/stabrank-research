# Round 37 referee batch R17

Cards S3686, S3687, S3689. Proof pointers: `attacks/round35-repair/succ-05a-note.md` sections 4 and 5, and route `attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md` Thm 2.2. Verdicts were written before any History or earlier referee file was read.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3686 | Correct | yes | Balance mod $\varpi^3$ gives even $\lambda$-weight and even $q$-sum; pairing with $\lambda_a=\lambda_b$, $\lambda_c=\lambda_d$ exists and there $\beta_{ab}\oplus\beta_{cd}=Q_T(x)=0$. Rederived from S2240(1), S2342(1). |
| S3687 | Correct | yes | $A_T\setminus\Omega_T^\circ\subseteq U\cup\mathrm{Ov}_5$; $\Omega_T^\circ\subseteq\{\Lambda_T=0,Q_T=0\}$; three cases on $\Lambda_T|_{A_T}$, Dickson when $\Lambda_T\equiv0$. Every case gives the bound, $r_T=0$ trivially. |
| S3689 | Correct | yes | Both constructions recomputed: $f\in\varpi^{-E}R$, piecewise constant on flats of dimension $>T_*$, S3688 applies, and each sealed clause checks at both $m$. |

## 2. Clauses that stand

Not needed: all three cards are Correct, so every clause stands.

## 3. `uses` corrections

- **S3686:** none needed. S2400 is notation only ($C_T^{\mathrm{deep}}$); no clause of it is invoked. The note cites S2683(2); `uses` rightly has S4122, whose clause 2 is the same text.
- **S3687:** none needed. S2400 is notation only ($\mathrm{Ov}_5$, $C_T^{\mathrm{deep}}$). S2683 is correctly absent from `uses`: only clause (3b) was refuted, and S4122(2) repeats clause (2) verbatim. S2860 is correctly only `related`: Dickson is applied directly.
- **S3689:** none needed. S2400 is notation only. S2860 is needed to give $\ell_{12},\beta_{12},W_{12}^0$ a meaning, since the sealed text does not link it.

## 4. Notes

**S3686.** At $x\in\Omega_T^\circ$ only $T$ is deep-active, so S2240(1) gives $\sum_jc_{l_j}\tau_j\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^e$: $\sum_j\tau_j+\varpi^3\sum_jr_j\tau_j\in\varpi^{e-e_{\mathrm{sh}}}R\subseteq\varpi^3R$, so $\sum_j\tau_j\in\varpi^3R$. Write $\tau_j=i^{\lambda_j}(-1)^{q_j}$, $\lambda_j,q_j\in\{0,1\}$. Checked on all four values: $\tau_j\equiv1+i\varpi\lambda_j+\varpi^2q_j\pmod{\varpi^3}$. With $4\in\varpi^4R$ and $2\varpi\in\varpi^3R$ this gives $\sum_j\lambda_j$ and $\sum_jq_j$ even. So I did not need to trust S4122(2).
Clause 1: $\ell_{ab}=\lambda_a\oplus\lambda_b$, so $\ell_{ab}\oplus\ell_{cd}=\bigoplus_j\lambda_j=0$. Clause 2: weight 2 gives one pairing, weight 0 or 4 gives all three. On such a pairing $\omega_{ab}=(-1)^{q_a+q_b}$, so $\beta_{ab}=q_a\oplus q_b$, independent of the order of $a,b$; the sum is $\bigoplus_jq_j=0$. Tested at $(1,1,-1,-1)$ on two pairings and at $(i,i,-i,-i)$. The Description's three points $(1,-1,i,-i)$, $(1,i,1,i)$, $(1,1,1,-1)$ recomputed: all as stated.

**S3687.** A point of $A_T\setminus U_{\le T_*}$ has $T_{\mathrm{deep}}(x)\supseteq T$, hence is in $\Omega_T^\circ$ or has at least 5 active deep pieces. So the left side is at least $|A_T\setminus\Omega_T^\circ|$. The balance above gives $\Omega_T^\circ\subseteq\{\Lambda_T=0,Q_T=0\}$. If $\Lambda_T|_{A_T}$ is nonconstant or $\equiv1$, at least half of $A_T$ is excluded, and $\frac12\ge\frac12(1-2^{-r_T})$. If $\Lambda_T\equiv0$, then $W_T^0=\operatorname{dir}(A_T)$; $Q_T$ has degree at most 2, because the lift of an $\mathbb F_2$-affine form to $\{0,1\}$ differs from the integer sum by $2e_2$. Dickson: a quadratic with polar rank $2r$ is balanced or has $|\{Q=1\}|=\frac12(1\pm2^{-r})|A_T|$. The note covers $\Lambda_T\equiv1$, which the route omits. The setting of S2683(2) adds only $n\ge k\ge2$ and $E_{\max}\ge3$; the latter is implied by $e\ge e_{\mathrm{sh}}+3$.

**S3689.** Blocks: fix $y$, $(w_1,w_2)$, then the value of $q$. Dimension is $n-r-3$ for $y\ne0$, $n-r-2$ for $y=0$, both $>T_*$; $w$ has at least 2 coordinates since $n\ge2r+2$. $m=4$: $f=\varpi^{-E-2}(1+(-1)^q)+\varpi^{-E-1}(1-1)=-i\varpi^{-E}\mathbf 1_{q=0}$. $m=3$: on $w_1=0$ the same $f$; on $w_1=1$, $q=0$: $2\varpi^{-E-1}=\varpi^{-E}(1-i)$; on $w_1=1$, $q=1$: $\varpi^{-E-2}(-i\varpi)+\varpi^{-E-1}=\varpi^{-E-1}(1-i)=-i\varpi^{-E}$. All in $\varpi^{-E}R$, all functions of $(q,w_1)$. S3688 then gives $H_{\mathrm{deep}}=D$ and $U_{\le T_*}=\Lambda_k$; block coefficients have valuation at least $-E$, so they are shallow.
Clauses, $m=4$: $A_T=\mathbb F_2^n$, codimension 0, $\ell_{12}\equiv0$, $\beta_{12}=q$ of rank $2r$. $m=3$: $A_T=\{w_1=1\}$, codimension 1, $\ell_{12}=w_1\equiv1$ on $A_T$, $\beta_{12}=q$, and $\operatorname{dir}(A_T)\cap W_{12}^0=\{w_1\text{-coordinate }0\}$ keeps rank $2r$. Normalization holds with $r_l=0$. $|H_{\mathrm{deep}}|=m$ gives $\mathrm{Ov}_{m+1}=\emptyset$ and $C_T^{\mathrm{deep}}=A_T$. Hand test: $k=T_*=2$, $r=1$, $E=0$, $n=7$, $m=4$: $f=-i$ on $yz=0$, $0$ on $yz=1$; adding $+i$ on the $q=0$ blocks and 1 on $\Lambda_2$ gives $\mathbf 1_{\Lambda_2}$ at every point. The Description's E3 variant also checks. The Description's list of false cards was not chased.

## 5. Flags outside the batch

- S3687 sealed text links the refuted S2683 for its setting. Harmless, since only (3b) fell, but its Description and note section 4 should read S4122(2).
- `succ-05a-note.md` section 4 cites S2683(2) throughout, not its successor S4122(2).
- S2400 uses $C_T^{\mathrm{deep}}$ without defining it; the general definition is in S3870 and S4151, while S3686 and S3687 take it from S2400 per the note.
- S3689 sealed text uses $\ell_{12},\beta_{12},W_{12}^0$ without a link; they are resolved only through `uses` S2860.
