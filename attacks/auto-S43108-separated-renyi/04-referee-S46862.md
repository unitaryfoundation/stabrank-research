# Referee report on S46862

Referee: independent agent, 2026-12-07. Proof read: `attacks/auto-S43108-separated-renyi/01-agent-renyi.md`, Sections 0 and 1.4; cited card S41400.

## Summary

The card states Theorem S of `01-agent-renyi.md` Section 1.4: for $f=\sum_{a=1}^mg_a$ unit, $g_a\ne0$ in a stabilizer
code $\mathcal C_a$ of dimension $2^{R_a}$, $R=\max R_a$, $\rho=\min_{a\ne b}\rho_{ab}$, $w_a=\|g_a\|^2$,
$M=\sum_aw_a^4\psi_a$ with $\psi_a=\Psi_2(\hat g_a)$:
$\Psi_2(f)\ge M(1-\theta)_+^4(1+\kappa)^{-3}$, $\theta=m2^{2R-\rho}+m^22^{R-\rho/2}$, $\kappa=m^{4/3}2^{2R-\rho}$;
$|1-W|\le m2^{-\rho/2}W$ with $W=\sum_aw_a$; and at $\rho\ge2R+4\log_2m+10$, $\Psi_2(f)\ge0.77(\sum_a\psi_a^{-1/3})^{-3}$.
I re-derived every step. All of them hold as written, with constants matching the card exactly. The
final constant is right but has little room ($0.7708$ with the stated $\theta,\kappa,W$ bounds), and the
proof leaves out the factor $W^4$ and the arithmetic. Neither is a gap.

## Checks

**Normalisation.** S41400: $\Psi_2(f)=2^{-n}\sum_P|x_P(f)|^4$ over the $4^n$ Hermitian Paulis $P_x$, $x\in\mathbb F_2^{2n}$.
The proof uses the same normalisation. Holder for the measure $2^{-n}\cdot$(counting) on $\mathbb F_2^{2n}$ (it need not be a
probability measure) gives $2^{-n}\sum_Py_Pz_P\le N_{4/3}(y)N_4(z)$ with the stated $N_4,N_{4/3}$, and
$N_4(x(f))=\Psi_2(f)^{1/4}$. Fact (P): $2^{-n}\sum_Px_P(\hat g)^2=1$, and $|x_P(\hat g)|\le1$. Both correct.

**Pairing rank.** $u\mapsto\omega(u,\cdot)|_{K_B}$ has kernel $K_A\cap K_B^\perp$, so
$\rho(\mathcal C_A,\mathcal C_B)=\dim K_A-\dim(K_A\cap K_B^\perp)$ is the rank of the pairing. Row rank equals column rank,
so $\rho_{ab}=\rho_{ba}=\dim K_b-\dim(K_b\cap K_a^\perp)$. Also $\rho_{aa}=0$.

**(F1).** $\|\Pi_aP\Pi_b\|^2=\|\Pi_aP\Pi_bP\Pi_a\|=\|\Pi_a\Pi_b'\Pi_a\|$, where $\Pi_b'=P\Pi_bP=2^{-\dim K_b}\sum_{h\in K_b}\sigma'_hP_h$
is the projector of the re-signed group. If $h\notin K_a^\perp$, pick $k\in K_a$ with $\omega(h,k)=1$ and its signed
element $\tilde k$, $\tilde k\Pi_a=\Pi_a$. Then $\Pi_aP_h\Pi_a=\Pi_aP_h\tilde k\Pi_a=-\Pi_a\tilde kP_h\Pi_a=-\Pi_aP_h\Pi_a$, which is $0$. What remains is
$2^{-\dim K_b}\sum_{h\in J}\sigma'_hP_h=2^{-(\dim K_b-\dim J)}\Pi_J$, $J=K_b\cap K_a^\perp$. $\Pi_J$ is the projector of a signed
subgroup of a stabilizer group, it commutes with $\Pi_a$ ($J\subseteq K_a^\perp$), and $\Pi_J\Pi_a$ is a projector. So
$\|\Pi_a\Pi_b'\Pi_a\|\le2^{-(\dim K_b-\dim J)}=2^{-\rho_{ab}}$, which gives $|\langle u|P|v\rangle|\le2^{-\rho_{ab}/2}\|u\|\|v\|$. Correct.

**(F2).** If $\omega(P,k)=1$ for some $k\in K_a$, with signed $\tilde k$ fixing $g_a$:
$\langle g_a|P|g_a\rangle=\langle g_a|P\tilde k|g_a\rangle=-\langle g_a|\tilde kP|g_a\rangle=-\langle g_a|P|g_a\rangle$. Correct.

**(F3).** $\dim(K_a^\perp\cap K_b^\perp)=2n-\dim(K_a+K_b)=R_a+R_b+\dim(K_a\cap K_b)$. Since $K_b\subseteq K_b^\perp$,
$\dim(K_a\cap K_b)\le\dim(K_a\cap K_b^\perp)=n-R_a-\rho_{ab}$. Hence $\dim\le n+R_b-\rho_{ab}\le n+R-\rho$. So
$2^{-n}|K_a^\perp\cap K_b^\perp|\le2^{R-\rho}$. Correct.

**Holder step.** $y_P=\sum_aw_a^3x_P(\hat g_a)^3$ is real, and $x_P(f)$ is real. If the numerator $\mathcal N:=2^{-n}\sum_Py_Px_P(f)$
is $\ge M(1-\theta)\ge0$, then $\Psi_2(f)\ge\mathcal N^4/N_{4/3}(y)^4$ and $N_{4/3}(y)^4=(N_{4/3}(y)^{4/3})^3$. If $\theta\ge1$, the
claim is trivial. So the theorem follows from the two estimates below.

**Numerator.** $x_P(f)=\sum_bw_bx_P(\hat g_b)+\sum_{b\ne c}\langle g_b|P|g_c\rangle$.
- Diagonal, $a=b$: $\sum_aw_a^4\,2^{-n}\sum_Px_P(\hat g_a)^4=M$.
- Diagonal, $a\ne b$: by (F2) the summand $w_a^3w_bx_P(\hat g_a)^3x_P(\hat g_b)$ lives on $K_a^\perp\cap K_b^\perp$ and has modulus $\le w_a^3w_b$.
  By (F3) the sum is $\le\sum_aw_a^3\sum_{b\ne a}w_b2^{R-\rho}\le2^{R-\rho}W\sum_aw_a^3$.
- Cross terms: $|\langle g_b|P|g_c\rangle|\le2^{-\rho/2}\sqrt{w_bw_c}$ by (F1), and $\sum_{b\ne c}\sqrt{w_bw_c}=(\sum\sqrt{w_b})^2-W\le(m-1)W$.
  With $2^{-n}\sum_P|x_P(\hat g_a)|^3\le2^{-n}\sum_Px_P(\hat g_a)^2=1$, the total is $\le2^{-\rho/2}(m-1)W\sum_aw_a^3$.
So $\mathcal N\ge M-(2^{R-\rho}+m2^{-\rho/2})W\sum_aw_a^3$. Next:
- $\sum_aw_a^3\le m^{1/4}(\sum_aw_a^4)^{3/4}$ is Holder with exponents $4/3$ and $4$;
- $\sum_aw_a^4\le2^RM$, because $\psi_a\ge2^{-R_a}\ge2^{-R}$ by S41400(3) ($\hat g_a$ is a unit vector in a code of dimension $2^{R_a}$);
- $M\ge W^4(\sum_a\psi_a^{-1/3})^{-3}$, by Holder: $W=\sum_a(w_a\psi_a^{1/4})\psi_a^{-1/4}\le M^{1/4}(\sum_a\psi_a^{-1/3})^{3/4}$;
- with $\psi_a^{-1/3}\le2^{R/3}$ this gives $M\ge W^4m^{-3}2^{-R}$, so $M^{-1/4}\le W^{-1}m^{3/4}2^{R/4}$.
Hence $W\sum_aw_a^3\le Wm^{1/4}2^{3R/4}M^{3/4}=M\cdot Wm^{1/4}2^{3R/4}M^{-1/4}\le M\,m\,2^R$. Therefore
$\mathcal N\ge M\big(1-m2^{2R-\rho}-m^22^{R-\rho/2}\big)=M(1-\theta)$, which is exactly the card's $\theta$. Correct.

**Denominator.** Write $t_a=w_a^3x_P(\hat g_a)^3$; it is supported on $K_a^\perp$. If $P$ lies in $j$ supports, then
$|y_P|^{4/3}\le j^{1/3}\sum_a|t_a|^{4/3}$ (power mean). If $j\le1$ this is an equality, with no excess. So
$2^{-n}\sum_P|y_P|^{4/3}\le M+(m^{1/3}-1)\sum_aw_a^4\,2^{-n}\#\{P\in K_a^\perp:P\in K_b^\perp\text{ for some }b\ne a\}$, using $x_P^4\le1$.
By (F3) the count is $\le(m-1)2^{n+R-\rho}$. So the excess is $\le(m^{1/3}-1)(m-1)2^{R-\rho}\cdot2^RM\le m^{4/3}2^{2R-\rho}M=\kappa M$.
Then $N_{4/3}(y)^4\le M^3(1+\kappa)^3$, and $\Psi_2(f)\ge M^4(1-\theta)^4/(M^3(1+\kappa)^3)$. Correct.

**Normalisation claim.** $1=\|f\|^2=W+\sum_{a\ne b}\langle g_a|g_b\rangle$. Apply (F1) at $P=I$: $|1-W|\le2^{-\rho/2}(m-1)W\le m2^{-\rho/2}W$.
Correct. This gives $W\ge(1+m2^{-\rho/2})^{-1}$.

**Numerics at $\rho\ge2R+4\log_2m+10$, $m\ge2$.**
- $2^{2R-\rho}\le m^{-4}2^{-10}$ and $2^{R-\rho/2}\le m^{-2}2^{-5}$.
- $\theta\le m^{-3}2^{-10}+2^{-5}\le2^{-13}+2^{-5}=0.03137\le0.033$.
- $\kappa\le m^{-8/3}2^{-10}\le1.6\cdot10^{-4}\le0.001$.
- $m2^{-\rho/2}\le m^{-1}2^{-5-R}\le2^{-6}$, so $W\ge(1+2^{-6})^{-1}$. The proof's $(1+2^{-5})^{-1}$ is weaker and still valid.

**From $M$ to the cube-root parallel sum (weights do not sum to 1).** This passage is handled correctly, but only
implicitly. The proof's "weights optimised" is the inequality $M\ge W^4(\sum\psi_a^{-1/3})^{-3}$ above, and that inequality keeps
the factor $W^4$. With the proof's numbers:
$\Psi_2(f)\ge(32/33)^4\cdot0.967^4/1.001^3\cdot(\sum\psi_a^{-1/3})^{-3}=0.88419\cdot0.87439/1.00300\cdot(\ldots)=0.7708\,(\sum\psi_a^{-1/3})^{-3}$.
So $0.77$ holds, by a margin of $8\cdot10^{-4}$. With the sharper bounds ($\theta\le0.03137$, $W\ge64/65$) the constant is
about $0.83$. If $W>1$, the factor $W^4\ge1$ only helps, and the bound $W\ge(1+\cdot)^{-1}$ covers both signs of $1-W$.

**Card versus proof.** The card's hypotheses ($m\ge2$, $g_a\ne0$, codes of dimension $2^{R_a}$, $R=\max R_a$, $\rho$
the minimal pairwise pairing rank) and its three conclusions match Section 1.4 exactly. The title's "dimension
at most $2^R$" agrees with $R=\max_aR_a$. Nothing in the card claims more than the proof gives.

## Problems

None that affect correctness. Presentation only:
1. The last paragraph of Section 1.4 asserts the $0.77$ without the computation. It does not say that the
   factor $W^4$ from $M\ge W^4(\sum\psi_a^{-1/3})^{-3}$ is where $\sum w_a\ge(1+2^{-5})^{-1}$ enters. The margin is small
   ($0.7708$), so a reader cannot check the constant without redoing the arithmetic.
2. In (F1), "$\Pi_J$ a projector commuting with $\Pi_a$" should say that $\Pi_J\Pi_a$ is then a projector, so its norm is $\le1$.
   The step is standard but is the only place the norm is actually bounded.
3. The pair bound uses $|x_P(\hat g_a)^3x_P(\hat g_b)|\le1$ and the count (F3) with $\rho_{ab}\ge\rho$. Both are implicit.

## Required fixes

None.

## Optional fixes

- Display the final arithmetic in the proof:
  $\Psi_2(f)\ge W^4\frac{(1-\theta)^4}{(1+\kappa)^3}(\sum\psi_a^{-1/3})^{-3}\ge(\frac{32}{33})^4\frac{0.967^4}{1.001^3}(\ldots)^{-3}=0.7708(\ldots)^{-3}$.
  Note that $W\ge(1+2^{-6})^{-1}$ and $\theta\le2^{-5}+2^{-13}$ actually give about $0.83$.
- Replace $m$ by $m-1$ in the cross-term and normalisation bounds. This is harmless, but it is what is proved.
- In (F1), add one line that $\Pi_J\Pi_a$ is a projector.

## Novelty

The ingredients are standard: Holder duality against a cubed test vector, the anticommutation vanishing of
Pauli expectations on a code, and the overlap bound $\|\Pi_aP\Pi_b\|\le2^{-\rho/2}$ through the commutation-pairing rank.
I know of no published statement of a stabilizer-Renyi ($\Psi_2$, i.e. $M_2$) lower bound for sums over
pairwise-separated stabilizer codes in terms of the cube-root parallel sum. Results on the magic of superpositions
(for example stabilizer-entropy bounds for linear combinations) are related in spirit. A literature check was not
done here. Within the ledger, the card generalises S46860 to $m$ codes at the cost $\rho\gtrsim2R+4\log_2m$, and it
is consistent with the S44140(2) orthogonal value $k^{-3}$ as $\rho\to\infty$.

## Verdict

The statement of S46862 as written is proved by Section 1.4 together with Section 0 and S41400(3). Every
inequality was re-derived independently, and the constants $\theta$, $\kappa$, the normalisation bound and the
numerical constant $0.77$ (actual value $0.7708$ from the proof's bounds) all check out.

Verdict: Correct
