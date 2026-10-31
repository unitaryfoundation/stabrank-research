# Referee N30 (round 36, new cards)

Referee: N30. Date 2026-10-30. Read and hand-checked only: nothing was run. No referee file was opened. Read returns whole cards, so the History of each batch card was visible; each held only its creation line. The History of S2880 and S0052, opened as `uses`, carries a remark on S0052 that overlaps the S3693 note below. The threshold computation there was redone here.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3624 | Correct | yes | S3621 at $a=a_\#$ with S3623 exactness; every piece clears its threshold, by S2343 and the selection rule; last clause is S3621(2). $T\ge k$ and $\Lambda_k\subseteq E$ checked. |
| S3626 | Correct | yes | An unselected atom has $\dim A_{Q,a}\le T_*(e)+\Delta_m$; the S3623 depth clause gives $e\le e_{\mathrm{sh}}+2$ or $+4$; atoms are fibres of an affine map to $\mathbb F_2^{\lvert Q\rvert-1}$. |
| S3693 | Minor | yes | Both clauses hold. The last step needs S3783: sealed S0052 has no exceptional set and its threshold fails at this $T_*$. $a_N$ is undefined on the card; read $\lceil\log_2\binom nk\rceil$ (route 30 line 198). |
| S3751 | Correct | yes | Swap-class argument and double count recheck, including uniqueness of $C$, the case $k'=1$, and $A\cap\Lambda_k\cong\widetilde A\cap\Lambda_{k'}$ from S2820(3). |
| S3752 | Correct | yes | Injectivity on $P$ gives the slices, the incidence count gives clause 1, the convex combination gives clause 2 ($k'=1$ by parity), clause 3 splits on $r_1$. |
| S3772 | Correct | yes | On $\{\hat q_{1j_*}=0\}$ the values of $\Theta$ are nonzero by valuations in all depth patterns; S3762 transfers this to $g_T^H$; degree-2 Reed-Muller distance, trivial at $d\le1$. |
| S3781 | Correct | yes | All branches recomputed, including that $\tilde\tau$ is Clifford in branch 1 and at $\zeta_0=\pm i$, $\omega(x)\omega(x+a)=1$, and the fibre clause. |
| S3782 | Minor | yes | Rank count, contraction and S3781 give every clause. Slip: the hypothesis says only "$\mu_4$-valued $\tau_l$"; the last decomposition needs Clifford phases, the convention of S0041 and route 04. |

## 2. Clauses that stand

Every card is Correct or Minor, so nothing to list.

## 3. `uses` corrections

- S3693: add S3783, the closure the last step applies. S3621 at $a=a_N$ would also do. Remove S0052: its sealed form cannot be applied here, and S3783 carries its proof.
- S3693: S2240 is notation only, already reached through S2880. Harmless.
- S3624, S3626, S3751, S3752, S3772, S3781, S3782: none.

## 4. Notes

**S3624.** Cutoff: $T=a_\#-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil\ge k$ for $k\ge2$, also at $n=k$, where $a_\#=0$. The rule is well defined: $g_{l,Q,a}$ depends only on lower levels. S3621 applies since $\min(k,\lceil\log_2\lvert P\rvert\rceil)\le a_\#$. Pieces of $H_{\mathrm{sh}}$ and $H_{\mathrm{deep}}$ have depth $\le e_{\mathrm{sh}}+2$ (S2343(2)) and dimension $>T$. A correction piece has $e_\alpha\le e(Q,a)$ and dimension $>T_*(e(Q,a))+\Delta_m\ge T_*(e_\alpha)$. If $\Lambda_k\subseteq E$ then $P=\emptyset$ and S3621 is out of range, but the claims are trivial: $\binom nk=h_{\Lambda_k}(k)\le h_E(k)$. The upper bound is subadditivity with $h_A(k)=D_k(\dim A)$. The last clause is not displayed in Theorem 4.1 of the note; it is S3621(2) at the same $a$, and S3621 is in `uses`.

**S3626.** By S3623 the 3-atom has $\bar\epsilon=2$ (S3622). A 4-atom has $\bar\epsilon=\max(2,\epsilon(Q,a))$, since its 3-sub-atoms have $\epsilon\le2$. So $e\le e_{\mathrm{sh}}+2$ off Hadamard atoms and $e\le e_{\mathrm{sh}}+4$ on them. $T_*$ is non-decreasing. A non-empty atom is a fibre of $A_Q\to W_Q$ (S2940), so $\dim A_Q\le\dim A_{Q,a}+\lvert Q\rvert-1$.

**S3693.** First clause, any cutoff: off $U_{\le T_*}$ no piece of $L$ is active, so $\mathbf 1_{\Lambda_k}-\widetilde G_d=\sum_{l\in T_{\mathrm{deep}}(x)}d_l\tau_l(x)$. Second: put $E=U_{\le T_*}\cup\Delta_d$, $e=e_{\mathrm{sh}}+2$. Every piece has dimension $\ge T_*+1=a_N+\lceil\frac k2(e+3)\rceil$ and valuation $\ge-e$, so S3783 applies with $F=\mathbb F_2^n$, $S=\Lambda_k$, $a=a_N$, at every $k\ge2$. (The form that fails at $k=2$ in S3783's Description is $\dim\ge a-1+\cdot$, not this one.) If $\Lambda_k\subseteq E$ the bound is trivial. Then use subadditivity. Sealed S0052 needs $T\ge\log_2N+\frac k2(e+3)$, false at this $T_*$ since $a_N-1<\log_2N$. The note's "word for word" means its proof, which is S3783. Description, not sealed: telescoping for the parent map and $d_{\mathcal K'}=\varpi^{e_{\mathcal K}-e_{\mathcal K'}}d_{\mathcal K}$ recheck.

**S3751.** $r_1<k$ forces $V\ne\emptyset$ and $s\ge1$. $\mathrm{dir}(A^{(k)})$ is supported on $V$, so $\mathrm{dir}(\widetilde A)$ is the same space. If $C'\setminus S=C\setminus S\ne\emptyset$ then $C\cap C'\ne\emptyset$, so $C=C'$: uniqueness needs $\mathrm{Ext}(S)\ne\emptyset$, which is assumed. Hand test: $A=\mathbb F_2^3$, $k=2$, $V=C=[3]$, $s=3$, $k'=2$: $\sum_S\lvert\mathrm{Ext}(S)\rvert=6=2\cdot3\le9$.

**S3752.** $z\mapsto\mathrm{supp}(z)\cap P$ is injective on $\widetilde A$. A point with $\lvert\mathrm{supp}(z)\cap P\rvert=k'-1$ lies in one pair, with $k'$ in $k'$ pairs. If $0\in\widetilde A$ it is the point of empty trace, so $m_0=0$; this enters only at $k'\ge2$. At $k'=1$, S2820(2) gives weights $\equiv k'$ on $\widetilde A$, so $0\notin\widetilde A$ and $m_0+m_1\le s$ is the clause. Clause 3 at $r_1\ge1$: S2820(3) with $s\ge1$. Hand test on the same flat, $P=\{1,2\}$: $(m_0,m_1,m_2)=(0,2,1)$, $m_1+2m_2=4\le6$, clause 2 gives $4$, clause 3 gives $5$, true count $3$.

**S3772.** $e_3=2$: $e_1\ge3$, and $\Theta(1,0)$ has unique least valuation $2-e_1<0$. $e_3\ne2$: $\Theta(0,1)$ has unique least valuation $\min(0,2-e_3)$, including $e_1=2$, $e_3=1$. $\Theta(0,0)=\eta_0$. $1\oplus\hat q_{1j_*}$ is nonzero of degree $\le2$ (S3761), value $1$ at $x_0$. At $d_*(T,a)\le1$: $\lvert Z_*\rvert\ge1\ge2^{d_*-2}$. The conclusion does not depend on S3771 beyond these lines.

**S3781.** With $\omega=\bar\tau\,\eta_g\,\tau(\cdot+a)$: $\tau(x+a)/\tau(x)$ is constant times $(-1)^{\text{affine}}$, as $\lambda(x+a)=1-\lambda(x)$ gives $i(-1)^\lambda$. Then $g^2=I$ gives $\omega(x)\omega(x+a)=1$, which excludes a constant $\pm i$. At $\zeta_0=\pm i$: $1-\omega\in\{\varpi,-i\varpi\}$, and $\tilde\tau=\tau(-i)^b$ is Clifford by $i^{\lambda+b}=i^{\lambda\oplus b}(-1)^{\lambda b}$. Branch 1: on $x_0+u'+ta$, $\tilde\tau=\tau(x_0+u')\,\rho^t(-1)^{t\,u\cdot u'}$, Clifford by the same identity. The route asserts this without computation. Fibres: $x_{i_0}$ differs at $x$, $x+a$ for $i_0\in J$. Tests: $g=Y$, $g=-Z$ on one qubit.

**S3782.** Kernel of $\pi_X$: each $u$ with $u\cdot x$ constant on the hull has one sign, so $\lvert H_{\mathcal C}\cap\mathcal Z\rvert\le2^{n-\dim\mathrm{aff}}$, and $\lvert H_{\mathcal C}\rvert=2^{n-\ell}$. Contraction: on $x_J=0$, $x+a$ has weight $\ge k+1$. Surviving pieces: S3781 with $y_J=0$ if $a\notin U_l$, $\tilde A\subseteq A_l$ if $a\in U_l$; $\gamma\in R$ gives $v(\tilde c_l)\ge v(c_l)$. A vanishing term takes $\tilde c_l=0$. Existence of $g$: RREF of $V_X$, sum of $k+1$ basis vectors. Edge $n=k+1$: the target is $0$. Repair of the slip: read "pieces of a decomposition in the sense of S0041", so $\tau_l$ Clifford; without that $(I-g)\phi_l$ need not be one state on one flat.

## 5. Flags outside the batch

- S2880: the sealed text uses $a_N$ without defining it. Same fix as S3693. `attacks/round35-repair/succ-01-note.md` section 0(c) records a different $a_N$ on S3261, so the definition should be explicit.
- S3771: every clause rechecked in passing, all hold. S3761: the relation and the degree bound recheck.
- S3772's Description cites S3766 for the off-layer inclusion. Not sealed, not checked.
