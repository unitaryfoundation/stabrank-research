# Referee batch N58 (round 36)

Cards: S0203, S0204, S0208, S0210. Proof: `attacks/round25-exchange/06-projections.md`. Chain definition read in `attacks/round24-k5/10-exact.md` Prop 10.7.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0203 | Wrong | no | Clause "induced decompositions are rank-attaining" fails for dependent images (route's "after discarding dependent images" dropped): $t=(3,7,1,1)$, $\chi=3$, $P=Z_1$ gives 3 induced terms, $\chi(\Pi_+t)=2$. Equalities, exchange, $e^{\min}$ bounds stand. |
| S0204 | Correct | yes | Each clause follows from $\chi(w_W)=\lvert W\rvert$ with $w_W=\Pi_{\epsilon P}w_W$ or $w_W=w_W\mathbf 1_F$; (3) takes $F$ the odd coset. |
| S0208 | Wrong | no | Uniqueness clause false: $c_L\equiv0$ on every piece, so $Z^{c_0}Z^{c_L}$ also kills all $2L$ decorating pieces. Other clauses stand; exclusion needs only $\chi(\mathbf 1_{H_0})=1<2L+1$. |
| S0210 | Overclaimed | unknown | $Z_i$ statement holds after a depth repair. For non-$Z$ Pauli the depth equality in "same dichotomy" is unproved: Cor 3.2 gives only $+2$, and the analogue fails for $t=\lvert0\rangle+2\lvert1\rangle$, $P=X$. |

## 2. Clauses that stand

**S0203.** Stand: $\chi(\Pi_{\pm P}w_W)=\dim\Pi_{\pm P}V_W$; $\lvert W\rvert=\chi(\Pi_{+P}w_W)+\chi(\Pi_{-P}w_W)$; the depth bounds $e_W+2$, $e_W$ for the literal induced coefficients; the exchange clause; $e^{\min}(t)\le\max(e_{[M]\setminus W},e^{\min}(\Pi_{+P}w_W),e^{\min}(\Pi_{-P}w_W))$; $e^{\min}(\Pi_{\pm P}w_W)\le e_W+2$ (and $\le e_W$ for $Z$-type), the last by the repair in Notes. Fails only: "the induced decompositions are rank-attaining". True form: they are rank-attaining iff the images are independent; in general a basis $B$ of the induced family carries a rank-attaining decomposition of the same depth bound.

**S0208.** Stand: all pieces except $P_0$ lie in $\{c_0=1\}$; $\Pi_{+Z^{c_0}}$ kills the $2L$ and halves $P_0$ to $\mathbf 1_{H_0}$; $V_W$ is $Z^{c_0}$-invariant, $\dim\Pi_+V_W=1$, $\dim\Pi_-V_W=2L$, $\Pi_-w=0$; no rank-attaining decomposition contains the chain with its coefficients (up to a scalar), or a decoration, as a sub-web. Fails only: uniqueness of $Z^{c_0}$.

**S0210.** Stand: everything for $Z_i$, including the depth equality; "exactly one holds" for every Pauli $P$; for every $P$, case (1) gives existence of a $P$-invariant rank-attaining decomposition and case (2) excludes one; the depth equality for $Z$-type $P$. Not proved: the depth equality for $P$ with nonzero $X$-part.

## 3. `uses` corrections

- S0203: none.
- S0204: none.
- S0208: S0203 and S0204 are listed and cited by the route, but the exclusion needs only minimality in sub-sum form, and (a)-(c) only S0055 and S0201. S0203 can be removed in a successor. S0001 is invoked ($\chi$) and reached only through S0041.
- S0210: add S0204 if the general-$P$ existence clause is proved by projecting into $E_\pm$ (Notes). All listed cards are invoked.

## 4. Notes

**Depth repair (S0203, S0210).** The route bounds the depth of the induced coefficient vector, which is not a rank-attaining decomposition when images are dependent, and an arbitrary extracted basis fails: below, $\pi_3=\frac12(\pi_1+\pi_2)$ costs valuation $-2$. Repair: write $\Pi_\epsilon s_l=u_l\pi_l$, fix $\mathbb Q(i)$-coordinates on $Y=\Pi_\epsilon V_W$, $d=\dim Y$, and take $B\subseteq W$, $\lvert B\rvert=d$, with $\det\pi_B\ne0$ of least valuation. Cramer gives $\pi_j=\sum_{i\in B}c_{ji}\pi_i$ with $v(c_{ji})\ge0$, so $\Pi_\epsilon w_W=\sum_{i\in B}\beta_i\pi_i$ with $v(\beta_i)\ge\min_lv(b_lu_l)\ge-e_W-2$ ($-e_W$ if $Z$-type).

**S0203.**
- Equalities: $V_W=\Pi_+V_W\oplus\Pi_-V_W$, $\chi(\Pi_\epsilon w_W)\le\dim\Pi_\epsilon V_W$, $\lvert W\rvert=\chi(w_W)\le\chi(\Pi_+w_W)+\chi(\Pi_-w_W)$. Checked, including $\Pi_\epsilon w_W=0$. Exchange: $M$ terms represent $t$.
- Counterexample, with S0200's definition (only zero terms dropped). Two qubits, order $00,01,10,11$: $s_1=(1,1,1,1)$, $s_2=(1,-1,1,1)$, $s_3=(1,0,0,0)$, $t=4s_1-3s_2+2s_3=(3,7,1,1)$, $W=[3]$, $P=Z_1$. $V=\langle e_{00},e_{01},e_{10}+e_{11}\rangle$ is $Z_1$-invariant.
- $\chi(t)=3$. Let $t=\lambda\phi+\mu\psi$, $\mu_4$-normalised; supports cover 4 points. $(1,4)$: three equal moduli, no. $(2,2)$: modulus 3 has no partner. $(2,4)$: $\psi$ alone on $\{10,11\}$, $\lvert\mu\rvert=1$, $\lvert\lambda\rvert\le4$ from entry 3, so entry 7 is at most 5, no.
- $(4,4)$: $c=\psi/\phi\in\mu_4$ has cross ratio $\pm1$, $g(c)=\lvert\lambda+\mu c\rvert^2$ has $g(c)+g(-c)$ constant, $g\circ c=(9,49,1,1)$. $c(00),c(01),c(10)$ are distinct, so two are antipodal. $c(00)=-c(10)$: fourth value has $g=10-49<0$. $c(01)=-c(10)$: then $c(11)=c(10)$ and the cross ratio is $\pm i$. $c(00)=-c(01)$: $c(10)=c(11)=\kappa c(00)$, $\kappa=\pm i$; scaling, $\lambda+m=3$, $\lambda-m=7u$, $u\in\mu_4$, and $\lvert\lambda+\kappa m\rvert^2\in\{29,50,8\}$, never 1.
- Induced: $\Pi_{+Z_1}$ gives $4(1,1)-3(1,-1)+2(1,0)=(3,7)$ on $x_1=0$, three pairwise non-proportional terms, $\chi=\dim=2$. $\Pi_{-Z_1}$ gives 2 terms, $\chi=1$. Merging like terms does not rescue the clause.
- Hypothesis dropped by the card: the route's Thm 3.1 has "after discarding dependent images". $e_W$ is undefined in S0200; the route means the depth of $b|_W$.

**S0204.** (1) $\chi(w_W)\le\mathrm{rank}\{\Pi_{\epsilon P}s_l\}$, images are stabilizer multiples or 0 (S0201), and $\chi(w_W)=\lvert W\rvert$ forces rank $\lvert W\rvert$. (2) The same with $w_W=\sum_Wb_ls_l|_F$. (3) $\Lambda_5$ lies in the odd coset; the hypothesis $n\ge6$ is not needed.

**S0208.**
- Checked: cover sets and sum on $H_0,X_s,Y_s$; $Z^{c_0}\mathbf 1_{P_0}=2\cdot\mathbf 1_{H_0}-\mathbf 1_{P_0}\in V_W$ and $Z^{c_0}=-1$ on decorating pieces, so $V_W$ is invariant; $\dim\Pi_-V_W=2L$ from the direct sum.
- Counterexample: $c_L$ is never free. Every $X_t,Y_t,Q_t,P_t$ has $c_L=0$ ("later bits 0"; $P_L=Q_L$ has $c_L=0$). So $P'=Z^{c_0}Z^{c_L}$ has $P's=-s$ on all $2L$, killed by $\Pi_{+P'}$; also $Z^{c_L}s=s$, killed by $\Pi_{-Z^{c_L}}$. Repeat at $T=L=1$: qubits $h,c_0,a_1,c_1$, $P_1,Q_1$ on $\{c_0=1,c_1=0\}$.
- Up to sign these three are all: decorating free directions are $h$, all $a_t$, $c_1,\dots,c_{L-1}$. Route 5.1(4) says "later bits free", which misses $c_L$. True form: unique up to the factor $Z^{c_L}$, trivial on the chain.
- Exclusion: $\chi(w_W)=1<2L+1$. "Chain" must carry its coefficients, as the route says; with pieces only it is false, since $\mathbb Q(i)$-points of $V_W$ outside finitely many proper subspaces have rank $2L+1$.

**S0210.**
- $Z_i$: subadditivity and $\chi(\psi\otimes\lvert0\rangle)=\chi(\psi)$ give "exactly one"; (2) is Thm 3.1 with $W=[M]$; (1) is concatenation. Depth $\ge$ needs the repair above with $u_l=1$. $e^{\min}(D^{n-1}_k)$ means $e^{\min}(\mathbf 1_{\Lambda_k})$.
- General $P$, rank part: "concatenate" needs pieces in $E_\pm$; conjugate $P$ to $Z_n$ by a Clifford, or project and use S0204(1).
- General $P$, depth: Cor 3.2 gives only $e^{\min}(\Pi_{\pm P}t)\le e^{\min}_{P\text{-inv}}(t)+2$, and a minimal-depth decomposition of $\Pi_+t$ need not have pieces in $E_+$. The clause has content at $n=10$, $P=X^{\otimes10}$, $Pt=t$: invariant spans lie in $E_+$ (as $\dim\Pi_-V=0$), and it asserts a minimal-depth decomposition by $P$-eigenpieces. Nothing proves this.
- General target: $t=\lvert0\rangle+2\lvert1\rangle$, $P=X$: pair $\{\lvert0\rangle,\lvert1\rangle\}$ is invariant of depth 0, while $\Pi_{\pm X}t$ have coefficients $\frac32,-\frac12$ on single pieces, depth 2. So any proof needs layer structure. Not a counterexample for $\mathbf 1_{\Lambda_5}$: at $n=5,6$ no $P$ with nonzero $X$-part is in case (1) (each $\Pi_{\pm P}t$ has rank $\ge2$ at $n=6$, against $\chi=3$).

## 5. Flags outside the batch

- `attacks/round24-k5/10-exact.md` Prop 10.7 consequence 3: the chain uses $2L$ spare directions, not $2L+1$ ($c_L$ unused). Harmless.
- Users of S0203 quoting "the induced decomposition is rank-attaining" need the basis form; depth arguments should cite the Cramer basis. Not chased.
- `06-projections.md` Cor 3.2 last clause and hand-back item 9 repeat the two failed phrasings.
