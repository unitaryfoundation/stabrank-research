# Referee N89 (round 36)

Cards: S4042, S4104, S4115, S4134, S4141, S4142, S4143, S4161. Date 2026-10-30. Read, not run. Verdicts written before any History was read.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4042 | Correct | yes | All three clauses follow from weight of $(y,0)$, $\mathcal Q_T\subseteq A_l$ iff $0\in A_l$ and $e_i\in\mathrm{dir}(A_l)$, and S2560(2); $A_{T\cup\{l\}}\ne\emptyset$ since $l$ meets $\mathcal Q_T$. |
| S4104 | Correct | yes | Ceilings re-derived (S0420 minors, Hadamard, monotone in $r$). Row-submatrix solve, Moebius identity, relative-parity refinement and S4170(3) off $U^{\mathrm{cell}}\cup E_{\mathrm{ov}}$ all check; $D_{k-1}(n)$ is slack. |
| S4115 | Minor | yes | Clause 2 re-derived on $H_{\mathrm{deep}}$ with S4060; both counts hold. Clause 1 uses "Case-A", $\Gamma_2^{\mathrm{deep}}$, $C_T^{\mathrm{deep}}$, undefined in the card: read as S2343's components of depth $\ge e_{\mathrm{sh}}+3$. |
| S4134 | Correct | yes | RM count on $E_{\ker}^{(0)}$ gives $2^{\dim E_0-3\lvert T\rvert}\le M2^{d}$; $d_{\mathrm{cut}}(m)-d_{\mathrm{cut}}(m+1)=3m+\lceil\log_2M\rceil+1$ checked; clauses 2, 3 are S2761(1), S2560, S2562(1). |
| S4141 | Correct | yes | Clauses 1, 2 recomputed mod $\varpi^3$. Clause 3: $\lvert S\rvert\le\frac34\lvert F\rvert$ directly; (a) lock at every cell point when $e_1\ge e_{\mathrm{sh}}+3$; (b) lock off $\Lambda_k$ on the high cell. |
| S4142 | Correct | yes | S2621(1), S2824(2), S2303(2) give all bullets; closed form agrees with recursion; clause 2's count $<M2^D$ holds with $T'=T\cup\{l'\}$, and the hypothesis on flats is exactly what it needs. |
| S4143 | Minor | yes | All seven clauses hold. Clause 3 at $\delta=1$ cites S2681(4), sealed only for constant $\ell_{12}$ on $A_{123}$; the lock is pointwise, so S4141(2)(a) repairs it. Clause 1's edge cases rechecked. |
| S4161 | Correct | yes | Exact count, strict $D_k$ bound and $k\le\lceil s_v/2\rceil$ unimodality check. In (2), $d>T_*$ is forced by the hypothesis, $\mathrm{cl}_{\mathrm{par}}\subseteq H$, and disjointness in (a) follows from $g(x)=1$. |

## 2. Clauses that stand

Every card is Correct or Minor; every clause stands.

## 3. `uses` corrections

| id | invoked, not listed | listed, not needed |
|---|---|---|
| S4042 | none | S1640 (reached only through S2560) |
| S4104 | none | S0620: it concerns a span containing the layer, not a web equal to it off $E$. The step is S4170(3); the Description's "[[S0052]]" is stale |
| S4115 | none | none. S2240 is rightly absent: integrality is $r_{\mathrm{deep}}=\mathbf 1_{\Lambda_k}-\widetilde G$ |
| S4134 | S2781 is the sealed source of the degree bound (clause 2 at $F=E_0$); S4133 has it only in its proof, S2142 only in its Description | S2142, if S2781 is added |
| S4141 | none | S2341: its $\frac34$ is for one pair atom; at gap 1 the set $S$ is not one. Z7's direct degree-2 argument replaces it |
| S4142 | none | none |
| S4143 | S4141 (clause 2(a), for clause 3); S2860 (defines $\beta_{12}$, $W_{12}^0$, $r_{12}$) | S0001, S0004 (notation only) |
| S4161 | none | none |

## 4. Notes

**S4042.** $C_0$, column classes of $A_l\cap\mathcal Q_T$ are those of a flat in $\mathbb F_2^{C_0(A_T)}$; S2560's $d\ge1$ is harmless at a point, where the cone is empty on both sides. A class of $A_l\cap\mathcal Q_T$ avoids $C_0(A_l)$, so $e_i+e_j\in\mathrm{dir}(A_l)$ puts it inside one non-zero class of $A_l$. $s_0\ge k$ is never used.

**S4104.** Ceilings: $v(d_r)\le r\log_2r-(r-2)$, resp. $-2(r-2)$; the right sides with ceilings are non-decreasing in $r\ge2$, so the max over $r\le m$ is at $m$. Acell: $\bar\tau_{l_T}\tau_l=\gamma_l\sigma_l$, $\gamma_l\in\mu_4$, $\sigma_l=\pm1$ on $A_{T,a}$, since $i^{-1}=i\cdot(-1)$. On $A_{S,b}$ every $\lambda_l+\lambda_{l'}$ is constant, so $A_S\cap A_{T,a}$ is a union of $A_{S,b}$. Clause 3: drop flats of dimension $\le T_*$, take $E=U^{\mathrm{cell}}\cup E_{\mathrm{ov}}$; a point off $E$ lies in $\Omega_{\mu_0}$. $T_*\ge a_N-1+\frac k2(e_*+3)$ with strict $\dim>T_*$. At $T=\emptyset$ clause 2 needs $A_\emptyset=\mathbb F_2^n$; nobody uses it.

**S4115.** Clause 1: equal depth on components, $\hat c=0$ below $e_{\mathrm{sh}}+3$, $\hat c=c_{l_0}$ on a component above, anti-alignment gives 0 on 2-cells. Clause 2: $\sum_{S\subseteq J,\lvert S\rvert\ge3}\tilde g_S(x)=\tilde f_J(x)$ for $J=T(x)$, $\lvert J\rvert\ge3$, and 0 else, where $r_{\mathrm{deep}}=0$ by clause 1. Example E3 is consistent. S4060 applies at $e=e_*$, $T=T_*(\mu_0)$, with $\mathcal F=\{A_l\}_L\cup\mathcal F_{\mathrm{lo}}^{\max}$. Caution for users: the sealed $\bar e$ is the exact ceiling, unknown for most $\mu_0$. The proof works for any integer $\hat s\ge s$, as in S4104, so a user with a numeric $T_*$ needs that form.

**S4134.** $1+\lvert L\rvert2^{T_*}+\lvert H\setminus T\rvert2^d\le(1+\lvert L\rvert+\lvert H\rvert-\lvert T\rvert)2^d\le M2^d$ needs $d\ge T_*$ and $\lvert T\rvert\ge1$; both hold. "Meeting" means the flat $A_{T'}$ meets; the closure of $T\cup\{l'\}$ has the same flat and may exceed size $\mu_0$, which the hypothesis allows. $d_{\mathrm{cut}}$ is an integer: $(\mu_0-m+1)(\mu_0+m)$ is even. Tail: $d_{\mathrm{cut}}=O_{\mu_0}(T_*+\log M+1)$.

**S4141.** Gap 1: $1+\zeta_{12}+\varpi\zeta_{13}\equiv(\tilde q_{12}\oplus\tilde\lambda_{13})\varpi^2$ mod $\varpi^3$, using $1-i=\varpi-\varpi^2$, $2\varpi\equiv0$. Gap 2: $2\equiv\varpi^2$, so $\zeta_{12}=1$. Gap $\ge3$: $\zeta_{12}=-1$. S2781's $\tilde\kappa_l$ is absorbed: $i\cdot i^{\lambda}=i^{1\oplus\lambda}(-1)^{\lambda}$ keeps affine and degree 2. Clause 3(b): off $U\cup\mathrm{Ov}_4(H)\cup\Lambda_k$ the high active set is $T$, so no shallow piece is active and $t_{\mathrm{deep}}=0$. This covers $e=(2,2,1)$, where (a) does not apply.

**S4142.** The density bounds hold on one flat: $Q|_{F_*}\ne0$ by S2824(2) with $I_+$ off a top monomial, then $g|_{F_*}$ is a non-zero sum of $\lvert T\rvert$ phases for S2303(2). Clause 2 gets $2^{d-k-1-3\lvert T\rvert}<M2^D$, two better than sealed. N11's example fails the hypothesis, as it should.

**S4143.** Clause 1, last sentence: edge at $e_3\in\{3,4\}$ gives discrepancy $c_r(\tau_1+\tau_2)(x)=0$ (S4080(2) at cutoff 2), so $x\notin\Delta_3$. Edge at $e_3\ge5$: 2-cell gives $c_1-c_2\in\varpi^{-2}R$; Regime-A gives $\varpi^{-4}R$, then S2682(2) at cutoff 4, $e_1\ge8$. Clause 3 repair: S2681's $\hat q_{12}$ is $\tilde q_{12}$ of S4141 at $\ell_{12}=1$, and $e_3\ge3$ gives the lock pointwise. The $Ov_4$ inclusions are direct: an active set exactly $T$ at cutoff $e_1-2$, resp. $e_1-3$, forces the atom. Clause 4 for $c<r_{12}$: atom exclusion plus S2860(3) gives $\frac14$; size hypotheses remove $\frac18$. Clause 6 gets $+6$, sealed $+8$. Clause 7: branch (D) of S4151, S4156(1) with $m=3$; no $B_{l'}$ equals $A_{123}$ since the cell is non-empty.

**S4161.** At $r_0=0$ the bound is $1<D_k$; at $r_0\ge1$ Pascal gives two terms of $D_k(s_v-1)$ and $k\ge2$, $s_v-1\ge k+1$ a third, positive one. $d\le T_*$ would put $T$ in $L(F)$ and force $s_v-2-\psi>T_*$, a contradiction. Averaging over $F_{\mathrm{prop}}^H(F)$ gives codim $\le\psi+1+\lceil\log_2M\rceil$. Sanity: $n=7$, $k=4$, $s_v=6$, $r_0=3$: $20<31$, and the last sentence does not apply.

## 5. Flags outside the batch

- S2681(4), third bullet: pointwise in substance, sealed under "$\ell_{12}|_{A_{123}}\equiv1$". Users with non-constant $\ell_{12}$ should cite S4141(2)(a).
- S4152, S4153 are `proved`, unrefereed, and carry S4143(4). I re-derived only the branch $c<r_{12}$ used there; their citations of S3681, S3684 were not read.
- S2343's proof cites S2241 for facts I re-derived from S2240; S2343 has only the route 47 referee.
