# Referee N28 (round 36, new cards)

Batch: S3680, S3681, S3683. Proof pointers: `attacks/round35-repair/succ-05a-note.md` sections 0, 1, 3, and `attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md` Thm 1.3. Every step below was redone by hand; no script was run.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3680 | Correct | yes | The S2240(1) balance reduced mod $\varpi^2$, using $e_1\ge e_{\mathrm{sh}}+2$, gives $(\ell_{12}+m_1)\varpi\equiv0$. Every term and the facts F1-F3 were rechecked on all four values of $\mu_4$. |
| S3681 | Correct | yes | The balance mod $\varpi^3$, split on the parity of $m_1$ by S3680, was rederived in both cases, including odd $m_1\ge3$. The floor $+3$ is sealed and used. |
| S3683 | Correct | yes | $A_T\setminus\Omega_T^\circ$ is exactly the sealed set. Either $\ell_{12}$ puts half of $A_T$ off the locked fibre, or $F=A_T$ and Dickson bounds the opposite level set at rank $2\rho$. |

## 2. Clauses that stand

Not needed: all three cards are Correct, with every clause standing.

## 3. `uses` corrections

- S3680: nothing missing. S2240(1) is invoked. S2342(1) and S2860 supply the normalization and the definitions. S2400 supplies only the symbol $C_T^{\mathrm{deep}}$; no clause of it is invoked.
- S3681: nothing missing. S2240(1), S2342(1), S2860 as above, S3680 is invoked for the case split. S2400 is notation only.
- S3683: nothing missing. S3680 and S3681 are invoked, S2860 supplies $W_{12}^0$ and $B_{\beta_{12}}$. S2400 is notation only ($\mathrm{Ov}_{m+1}$). Dickson's theorem is textbook and needs no card.

## 4. Notes

**Procedure.** Reading the three cards whole showed their History, which holds only the creation line and no verdict. Reading the Statements of S2400 and S2860, which are not in this batch, showed their History too. No referee file was opened. The checks below do not rest on any of that.

**S3680.**
- Balance: on $\Omega_T^\circ$ only pieces of $T$ are active and none of $L$, so S2240(1) gives $\sum_{l\in T}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiplying by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ gives (0.1). Normalization keeps each $c_l\tau_l$, so S2240 still applies.
- Mod $\varpi^2$: the remainders $\varpi^3r_l$ and every $j$ with $e_j\le e_1-2$ vanish, leaving $1+\omega_{12}+\varpi\sum_{J_1}\omega_{1j}$.
- F1, F2, F3 on $\omega\in\{1,i,-1,-i\}$: $1+1=-i\varpi^2$, $1-1=0$, $1+i=\varpi$, $1-i=\varpi(-i)$; $-i\equiv1+\varpi\pmod{\varpi^2}$. So $1+\omega_{12}\equiv\ell_{12}\varpi$, and the rest is $m_1\varpi$.
- The bits are well defined: $\ell$ is the class of $\omega$ in $\mu_4/\mu_2$, unique.
- Check on the note's E2 at $e_1=e_{\mathrm{sh}}+2$, on $\{w_1=1\}$: $f\in\{\varpi^{-E}(1-i),-i\varpi^{-E}\}$ and $\ell_{12}=1=m_1$.

**S3681.**
- (1.1) holds: the $J_1$ remainders carry $\varpi^4$, and $j$ with $e_j\le e_1-3$ carry $\varpi^3$.
- Even $m_1$: the left side is $\varpi^2\bigl[(1\oplus\beta_{12})+\sum_{J_1}\ell_{1j}+m_2\bigr]$ mod $\varpi^3$, since $m_1\varpi\in\varpi^3R$.
- Odd $m_1$: dividing by $\varpi$ gives $(1+m_1)+\varpi(\beta_{12}+\sum_{J_1}\ell_{1j}+m_2)$ mod $\varpi^2$, and $1+m_1\in\varpi^2R$.
- Test at $m_1=3$, $e=(E+3,E+3,E+2,E+2,E+2)$: $\omega_{12}=-i$, $(\omega_{13},\omega_{14},\omega_{15})=(i,1,1)$ gives $1-i+\varpi(2+i)=2\varpi\in\varpi^3R$, with both sides of the lock $0$. With $\omega_{12}=i$ the sum is $2+4i$, valuation 2, and the lock forbids it.
- Label check: $\beta_{21}=\beta_{12}\oplus\ell_{12}$ and $\ell_{2j}=\ell_{1j}\oplus\ell_{12}$, so swapping $l_1,l_2$ changes the left side by $(1+m_1)\ell_{12}$, which is $0$ by S3680.
- The floor is needed: $e_1=e_{\mathrm{sh}}+2$, phases $(1,i,i)$ has sum $\varpi^{-E}$ and $\beta_{12}\oplus\ell_{13}=1\ne0$.

**S3683.**
- For $x\in A_T$: $x\notin\Omega_T^\circ$ iff $x\in U_{\le T_*}$ or some $l'\in H_{\mathrm{deep}}\setminus T$ has $x\in A_{l'}$, that is $|T_{\mathrm{deep}}(x)|\ge m+1$. So the sealed left side equals $|A_T\setminus\Omega_T^\circ|$.
- $\ell'=\bigoplus_{J_1}\ell_{1j}$ is affine on $A_T\subseteq A_{1j}$, so $f=\beta_{12}\oplus\ell'$ keeps the polar form of $\beta_{12}$.
- $\ell_{12}|_{A_T}$ nonconstant or constant $\ne a$: at least $\frac12|A_T|$ is off the fibre, and $\frac12\ge\frac12(1-2^{-\rho})$.
- $\ell_{12}|_{A_T}\equiv a$: then $\operatorname{dir}(A_T)\le W_{12}^0$, so $U^0=\operatorname{dir}(A_T)$. If $f$ is nonconstant on the radical it is balanced; otherwise it descends to a nondegenerate form in $2\rho$ variables, with level fractions $\frac12(1\pm2^{-\rho})$.
- Description, $\rho\ge r_{12}-c$: $U^0$ has codimension at most $c$ in $W_{12}^0$, and each codimension drops the rank by at most 2.
- The note's "this is S2860(3) directly" is loose, since S2860(3) is a per-fibre bound. The proof does not use it: the case split above carries the claim.

## 5. Flags outside the batch

- S2400 uses $C_T^{\mathrm{deep}}$ and $\mathrm{Ov}_{m+1}$ without a defining formula; S2240(2) defines only singletons, S2243 only $\mathrm{Ov}_3$. The note's section 0 and S3870 fix the reading, $\{T_{\mathrm{deep}}(x)=T\}$ and $\{|T_{\mathrm{deep}}(x)|\ge r\}$. Harmless here.
- S3683's Description says it gives route Thm 1.1(2). It gives the displayed inequality, not that theorem's sharper $\frac58$ fraction for nonconstant $\ell_{12}$, which needs the fibre count added to the half off the fibre.
