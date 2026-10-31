# Referee N84

Batch: S3381, S3382, S3383. Proof pointer: `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md`, sections 2, 3, 4. Verdicts were written before any card History or referee file was read.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3381 | Minor | yes | Ultrametric lock, the $m=2$ identity and the branch dichotomy all check against S3987, S3761, S3762. Only slip: the route cites S2242 for parity at $e_1\le2$, out of range; S3767, in `uses`, covers it. |
| S3382 | Minor | yes | All clauses check directly, including the $b=1$ valuation contradiction at $\delta\ge2$. The route cites S2801(1), S2981(4), S3202; the successors S3769, S3770, S3772, S4017 in `uses` do that work. |
| S3383 | Wrong | no | Clause 4 fails with the sealed S3203 $\Phi_T$ in type II: an explicit decomposition with $e=(4,4,2,2)$ has $\Phi_T\equiv0$ and degree 6, another with $e=(3,3,1,1)$ degree 7. Clauses 1-3 stand. Clause 4 holds with S4020's $\Phi_T$. |

## Clauses that stand

**S3383:** 1(a), 1(b), 2(a), 2(b), 3(a), 3(b), all proved. Clause 4 also stands literally in types I and III. In type II it stands once "Branch B of S3203" is replaced by Branch B of S4020: degree at most 6, and at most 5 at $\delta\ge2$. The only false content is clause 4 in type II under the sealed polynomial $\tilde\lambda_{34}\oplus\mathbf 1_{\delta=1}$.

## `uses` corrections

- **S3381:** listed, never invoked: S2341, S2342, S2400, S2781, S3861, S4156. Invoked, not listed: none. S2242 is sealed text only; S3767 carries the parity.
- **S3382:** listed, never invoked: S2341, S2342, S2781, S3861, S4156. S2620 is reached only through S3381. Invoked, not listed: none once S2801(1), S2981(4), S3202 are read as S3769, S3770 and S3772, S4017.
- **S3383:** listed, never invoked: S2341, S3861, S4156. S2400 is reached only through S4019. A successor should keep S4020 and S4019 and list no refuted card.

## Notes

**S3381.**
- Clause 1: the tail lies in $\varpi^{-e_3}R$, so $\hat q_{12}=1$ gives $v(\Sigma)=-e_1\le-2$, excluded by S3987(2). For $e_1\ge3$ it also differs from $-2$, the value at off-layer points by S3987(4). A point of $F_*(T,a)$ outside $C_T^H\setminus U_{\le T_*}$ lies in $U_{\le T_*}$ or in $A_T\cap A_{l'}$ with $l'\in H\setminus T$, hence in $\mathrm{Ov}_{m+1}(H)$ ($\ge$ form, S3766).
- Clause 2: $\mathcal N=\{0\}$ is direct. $\hat q_{12}=0$ on $\Omega_T^\circ$ gives $\Sigma=0$, so $\tau_{l_1}$, $\tau_{l_2}$ are constant, and $\tau_{l_1}^2$ constant gives the parities. At $e_1=1$, $v(2\Sigma)\ge1$ gives a unit. Parity at $e_1\in\{1,2\}$: reduce $\varpi^{e_1}=w_1\tau_{l_1}+w_2\tau_{l_2}$ modulo $\varpi^2$ (S3767).
- The sealed equality $\deg P=\deg\hat q_{12}$ needs the convention $\deg0=0$ when $\hat q_{12}\equiv0$. The bound $\le2$ is what matters.
- Clause 3: Reed-Muller distance plus $\hat q_{12}=0$ on $\Omega_{T,a}^\circ$; Branch B: $\tau_{l_2}=\zeta_{12}^*\tau_{l_1}$ on $F$, so $S=T$ (or $T_{\mathrm{red}}$) gives $\rho_{\mathrm{eff}}\le m-1$.
- Reading of "phantom-reduced core": the relation $g_T^H=g_{T_{\mathrm{red}}}^H$ on $A_T$, as route line 61, with parities taken over the core. Then all of the above is S3987 with $I=T_{\mathrm{red}}$, $b_l=c_l$.

**S3382.**
- Clause 1: $2qc_{l_2}\zeta_{12}^*+(1-i^b(-1)^{q'})c_{l_3}\zeta_{13}^*=\eta_0-\overline{\tau_{l_1}(x)}\in\varpi R$. If $b=1$ the second term has valuation $1-e_3\le0$, the first $+\infty$ or $2-e_1\le-e_3$, so the left side has valuation $\le0$: contradiction. The leader-pair constancy is S3769.
- Support claims: S3770 at $e_3\ne2$ (here $e_1\ge3$), S3772 at $e_3=2$.
- Clause 2: (a), (b) are direct from valuations. (c) is S3381(3) at $m=3$; in Branch B, $P^{\in\mu_4}|_F$ is $1$ or $1\oplus\hat q_{13}$.
- Clause 3: S3202's normalization ($-i$) differs from S4017's ($i$), but under either, Branch B makes $\overline{\tau_{l_1}}\tau_{l_2}|_F$ a function of $\tilde\lambda_{13}$, so $\overline{\tau_{l_1}}g|_F$ is a function of $(\tilde\lambda_{13},\tilde q_{13})$. Degree $\le3$; non-zero at $x_0$.

**S3383.**
- Clauses 1-3: valuations rechecked case by case, including the off-layer extensions at $e_3\ge3$, $e\ge3$. The 3(a) parenthesis: route cites S3203(1), which gives only $g\ne0$; the proof of S4019 in `attacks/round35-repair/W2-L-note.md` has $\varpi\overline{\tau_{l_1}}g\equiv\varpi\pmod{\varpi^2}$ on $F_*(T)$, so $g$ is a unit there.
- Clause 4, the defect: sealed S3203 type II has $\Phi_T=\tilde\lambda_{34}\oplus\mathbf 1_{\delta=1}$, which is linear, so Branch B removes no quadratic bit. The route proof is one line citing S3203(2).
- CE1: $n=8$, $k=2$, $T_*=2$, $s=x_1x_2$, $t=x_3x_4$, $w=x_5x_6$. Four pieces on $\mathbb F_2^8$ with $f:=\frac14-\frac54(-1)^s+\frac12(-1)^t+\frac32(-1)^w$, plus a singleton at each $p$ with $f(p)\ne\mathbf 1_{\Lambda_2}(p)$, coefficient the difference. Then $H=T$, $e=(4,4,2,2)$, $\delta=2$.
- CE1 values at $(s,t,w)$: $000\mapsto1$, $001\mapsto-2$, $010\mapsto0$, $011\mapsto-3$, $100\mapsto\frac72$, $101\mapsto\frac12$, $110\mapsto\frac52$, $111\mapsto-\frac12$. So $f=1$ and $f\in\mu_4$ exactly at $000$, $\Omega_T^\circ$ is $\Lambda_2$ minus $e_1+e_2$, $e_3+e_4$, $e_5+e_6$, $F_*(T)$ is the even-weight flat, and $P_T^{\in\mu_4}|_{F_*(T)}=(1\oplus x_1x_2)(1\oplus x_3x_4)(1\oplus x_5x_6)$ has degree 6 ($x_1,\dots,x_7$ are free there). The clause claims $\le5$.
- Attack on CE1: non-minimal, but S3383 assumes no minimality. Normalization only moves constants into $\tau_l$: $c=\varpi^{-4},5\varpi^{-4},\varpi^{-2},-3\varpi^{-2}$, phases $-1,(-1)^s,i(-1)^t,-i(-1)^w$. $\tilde\lambda_{34}$ is $0$ read from $\overline{\tau_{l_3}}\tau_{l_4}$ or as $\tilde\lambda_{13}\oplus\tilde\lambda_{14}$. Independently, $y=e_3+e_4+e_7+e_8$ is an unpunctured zero of $g_T^H$ and S3203 says $\Phi_T(y)=0$; $\Phi_T$ is constant, so $\Phi_T\equiv0$ under any convention for the constant.
- CE2 (kills $\le6$ too): $n=9$, $k=2$, $T_*=2$, $\ell=x_7$, $c=(\varpi^{-3},(1+2i)\varpi^{-3},\frac{3+i}2,\frac{-1+i}2)$, $\tau=((-1)^\ell,(-1)^{\ell+s},(-i)^\ell(-1)^t,(-i)^\ell(-1)^w)$, same style of singletons. $e=(3,3,1,1)$, $\delta=2$. $\overline{\tau_{l_1}}g\in\mu_4$ exactly at $(s,\ell,t,w)=0000,0100,0101$ (values $1,-1,i$), and $g=1$ iff $s=t=w=0$, so $F_*(T)$ is the even-weight flat. $P_T^{\in\mu_4}=(1\oplus s)(1\oplus t)(1\oplus w\oplus\ell w)$, degree 7, with $\tilde\lambda_{13}=\tilde\lambda_{14}=\ell$, $\tilde\lambda_{34}=0$.
- Repair: S4020(B) has $\Phi_T=1\oplus\tilde q_{12}\oplus\mathbf 1_{\delta=1}(\tilde\lambda_{13}\oplus\tilde\lambda_{14})$. CE2 under it has $s|_F\equiv0$ and degree 5, so the bound is sharp. Types I, III literal: Branch B still fixes $\tilde q_{12}$, resp. $\tilde q_{14}$, as a function of the other bits, and the second lock of S4020 gives $\le5$ in type I at $\delta\ge2$.

## Flags outside the batch

- $\mathcal N_{\mu_4}$, $\mathcal N_{\varpi^{-1}}$ are defined only in deprecated S3380; S3987 omits them, yet sealed S3381 and S3382 use them.
- S4020's Description says its Branch B "is what S3383(4) needs": true for a repaired clause, but it is not the sealed polynomial.
- S4019's sealed text states only $g\ne0$ at $e=1$; the unit conclusion is in its note, and S3383(3a) needs it.
- S4010 fixes $T_*\ge k$ for S4020; S3760 and S3383 do not. The S4020 proof does not use it, but a successor of S3383 should say so.
