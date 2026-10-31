# Referee R04, round 37

Batch: S3740, S3741, S3742, S3743, S3746. Proof pointer: `attacks/round35-repair/succ-13-15-note.md`, and `writeup/qup2.tex` for S3742. Verdicts were formed from each Statement and pointer before any History line was read.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3740 | Correct | yes | Dimension count gives $\tilde d_1-d_{12}\le t_{0,2}+t_2(B)$ and its mirror; S3510 rederived by hand for $W=\widetilde U_1\cap\widetilde U_2$; restriction cannot raise rank; every complement is non-degenerate. |
| S3741 | Correct | yes | Coset sum and $\lvert G\rvert^2=2^r$ recomputed line by line, including nonzero $a_j(0)$; $r=0$ and an $n=1$ case checked. |
| S3742 | Correct | yes | With `qup2.tex` definitions, the $2^{s-1}$ elements of $a+2\mathbb Z_4^{s-1}$ all have $\rho=r\ne0$, so $\Sigma\ge2^{s-1-r/2}\ge2^{-1/2}$; both index cases checked. |
| S3743 | Minor | yes | Proof needs a rank-attaining decomposition with coefficients in $\mathbb Q(i)^\times$, which the note does not justify. S4170(2) plus minimality gives it in two lines. Rest is S2880(3) with $\lvert L\rvert\le M$. |
| S3746 | Correct | yes | S3744 times $M^R$, $n'>T_*\ge\log_2\binom nk$, S4147(1), and $5/2,\,7/3>2.1$ give the contradiction with thresholds uniform in the decomposition; S0623 finishes. |

## Clauses that stand

No card in this batch is Gap, Overclaimed, Wrong or Unverifiable.

## `uses` corrections

- S3740: none.
- S3741: none.
- S3742: none. S2324 is used for definitions only.
- S3743: add S2342 (clause 1, invoked by name in the proof). Add S4170 (clause 2, the repair below).
- S3746: none. The note and the Description cite the deprecated S3220(1); `uses` correctly has its successor S4147, whose clause 1 carries the same bound.

## Notes

**S3740.** Both inequalities follow from $\dim(\widetilde U_1+\widetilde U_2)=\tilde d_1+\tilde d_2-d_{12}\le n$ and $\tilde d_l=n-t_{0,l}-t_l(B)$.
S3510 rechecked. Write $M^{(l)}=G_lA_l^{-1}G_l^T$. For $u'\in\widetilde U_l$ this gives $\langle u',(Q_l+B)M^{(l)}z\rangle=\langle u',z\rangle$.
On $\mathcal Z_0=\{z:M^{(1)}z,M^{(2)}z\in W\}$ subtraction gives $z^T(M^{(1)}-M^{(2)})z'=(M^{(1)}z)^T(Q_2-Q_1)(M^{(2)}z')$, of rank at most $\mathrm{rk}((Q_1-Q_2)|_W)$. $\mathcal Z_0$ has codimension at most $(\tilde d_1-d_{12})+(\tilde d_2-d_{12})$ because $\mathrm{im}\,M^{(l)}=\widetilde U_l$.
Any complement of $K_l$ in $U_l$ is isometric to $U_l/K_l$, hence non-degenerate, so "every choice" is legal.
The $n=2$ example of the Description recomputed: rank 2 with $\widetilde U_2=\langle e_1+e_2\rangle$, rank 1 with $\langle e_2\rangle$; the sealed bound there is 3.

**S3741.** On $R=\ker N$, $f(z\oplus y)=f(z)+h(y)$ with $h$ additive into $2\mathbb Z_4$, so the fibre sum is $0$ or $2^{n-r}i^{f(z)}$.
Then $f$ descends to $\mathbb F_2^n/R$, and $\lvert G\rvert^2=\sum_ui^{f(u)-f(0)}\sum_w(-1)^{w^TNu}=2^r$; the $u=0$ term has phase 1 whatever $f(0)$ is.
Tests: $r=0$ gives modulus 0 or 1. At $n=1$, $a_1=0$, $a_2(x)=x$: $M_2=1$ and the modulus is $\lvert1+i\rvert/2=2^{-1/2}$.
The Description's claim that Walsh states qualify also checks: the phase is $-q(A^{-1}G^Ty)$ up to a constant, with $A=G^T(Q+B)G$, and its form is $GA^{-1}G^T$.

**S3742.** $D_a$, $\Lambda$, $\Sigma$ are at `writeup/qup2.tex` lines 55-69. They match S2324(2), whose sealed text does not define them. The map $a\mapsto D_a$ is additive and sees only parities.
Index 1 case: $a=e_j$. Otherwise $a=e_{j_1}+e_{j_2}$ gives $D_a=B_{j_1}+B_{j_2}-2B_1\equiv B_{j_1}-B_{j_2}$. The coset elements are distinct summands of $\Sigma$, all outside $\Lambda$.
The threshold is sharp at $s=2$, $r=4$: $a=\pm1$ contribute $\frac14+\frac14=\frac12$, and $a\in\{0,2\}$ lie in $\Lambda$.

**S3743.** Repair of the unstated step. Let $M=\chi(D^n_k)$ and take any rank-attaining decomposition over $\mathbb C$, with pieces $\tau_l\mathbf 1_{A_l}$ valued in $\mu_4\cup\{0\}$. By S4170(2) the same pieces admit coefficients in $\mathbb Q(i)$, and a zero coefficient would give fewer than $M$ pieces, so all lie in $\mathbb Q(i)^\times$.
S2342(1) is written for $l\in H_{\mathrm{deep}}$, but its argument normalizes every nonzero $c_l\in\mathbb Q(i)$, which is what the sealed S2880 assumes.
$T_*$ is verbatim that of S2880(3), and $T_*\ge\lceil5k/2\rceil-1\ge k$ meets the hypothesis $T_*\ge k$.
$a_N$, $D_k$, $h$ are not defined in this sealed text and are inherited from S2880; S4170 gives $a_N=\lceil\log_2\binom nk\rceil$.
If $M\ge B+1$ the claim is trivial. If $M\le B$ the hypothesis applies, and any root choice in S2880 serves. Then $\binom nk\le\lvert L\rvert D_k(T_*)+(1-\delta)\binom nk$ with $\lvert L\rvert\le M$.

**S3746.** S3745 supplies a decomposition and $\mathcal Q$ meeting all hypotheses of S3744 at $M=\chi(D^n_k)$. Multiplying S3744 by $M^R$ gives the displayed inequality.
$T_*=a_N-1+\lceil5k/2\rceil\ge a_N\ge\log_2\binom nk$ and $n'>T_*$, so $1-k^2/n'\ge\frac12$ for large $n$, uniformly in the decomposition. S4147(1) gives $D_k(T_*)=O_k((\log n)^k)$.
With $\binom nk\ge(n/k)^k$, $M\ge c(n/\log n)^{k/(R+1)}$ with exponents $5/2$ and $7/3$, both above $2.1$. So $\chi(D^n_k)>n^{2.1}$ past one threshold, which is S0622 with $\epsilon=0.1$.
S0623 gives $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$, the exact clause of S0023; the approximate version named there is not reached, matching S0623's own reading.

## Flags outside the batch

- S2324(2): the sealed text uses $\Lambda$ and $D_a$ without defining them; they are only in `writeup/qup2.tex` Section 2.
- S2880: the sealed text leaves $a_N$, $L$, $H$, $U_{\le T_*}$ undefined and assumes normalization for all $l$, while S2342(1) states it only for $H_{\mathrm{deep}}$. The extension is immediate.
- S3745: it inherits $M=\chi$ and a rank-attaining decomposition "in the setting of S2880"; any proof must also pass to $\mathbb Q(i)$ through S4170(2).
