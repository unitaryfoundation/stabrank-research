# Referee N45 (round 36)

Batch: S1665, S3512, S3769, S3841, S3952, S4061, S4147.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1665 | Minor | yes | (a) and (b) check against BKP Thm 3.8 (read in the PDF). Route misquotes the exceptions as all $n\le8$; $(9,120)$ needs $r=4$, which the binomial hypothesis excludes, as the Description says. |
| S3512 | Overclaimed | unknown | S0420 is applied on $\mathbb F_2^d$, where restricted phases can be dependent; independence is unstated. Repair works on $\mathbb F_2^n$ only. S2107 bounds $a_{\max}$, not the depth of a fixed basis. |
| S3769 | Correct | yes | Congruence mod $\varpi^2$ locks $\lambda_{l_1}\oplus\lambda_{l_2}$ on $\Omega_T^\circ$, hence on the hull; then $r_{\lambda,\mathrm{rel}}\le1$ and S2620(1) gives $4+1$. |
| S3841 | Correct | yes | On $A_{T,a}$ relative phases are signs of degree $\le2$, so $r_{\lambda,\mathrm{rel}}=0$; S2620(1),(3) on $F$ give the degree and support bounds. |
| S3952 | Correct | yes | Compression, Fourier case and exchange case of W2-I section 1 all recomputed; identities (1.1), (1.2) and both final polynomial inequalities hold. |
| S4061 | Correct | yes | Chain $B_i$: $X/(X\cap Z)$ injects into $Y/(Y\cap Z)$ for $X\subseteq Y$; telescoping from the root gives the bound. |
| S4147 | Correct | yes | Clause 1 is arithmetic. Clause 2 rederived before opening any pointer: cells of size $\le2$ cancel, S4170(3) at $e=2$, $a=a_N$, $E=U\cup\Delta_3$, then subadditivity of $h$. |

## 2. Clauses that stand

**S3512.**
- Clause 1 stands in full, $d=0$ included. Direct check: $\psi(u\oplus v)=\psi(u)+\psi(v)-\psi(0)+2u^TG^TM^{(j)}Gv$ for $\psi(u)=\phi_j(z_0\oplus Gu)$.
- In clause 2, $L=1$ and zero support-codimension disparity stand (trivial).
- The unconditional bound stands when the $\hat\tau_j$ are linearly independent on $\mathbb F_2^n$, as in S2323(2): then $v_\varpi(\alpha_W)=-\min_jv_\varpi(\tilde c_j)\le M'\log_2M'-(M'-2)$. It is the same number for every $W$.
- Not proved: the clause "$2\lceil\log_2M'\rceil$ under S2107".

## 3. `uses` corrections

- **S1665.** Listed, never invoked: S0373 (it enters only through S1664).
- **S3512.** None for the sealed proof. A repair invokes the proof of S0420, not its sealed display (note below). S2107 is a hypothesis of one clause and stays in `related`.
- **S3769.** Listed, never invoked: S4080. The hierarchy is a hypothesis; the Description's remark on it is context.
- **S3841.** None.
- **S3952.** None.
- **S4061.** Listed, never invoked: S0041. The card is about flats only.
- **S4147.** None needed. S4170 enters only at the last step of S2880(3); S2880 itself lists S3783 for that step.

## 4. Notes

**S1665.**
- BKP is arXiv:1705.02885. Its Thm 3.8 cites Dixon-Mortimer Thm 5.2A and lists the six exceptions the card quotes. I read it in the arXiv PDF, not the book. Route 03 says 5.2B and "$n\le8$"; the card's text is the right one.
- $H=G_{[s]}\cap A_n$ has index $\le|S_n\cdot[s]|$. At $n=9$ the hypothesis gives $\binom9{c+1}\le63$, so $r\le2$ and $120\ge\binom9r$. Case (2) contradicts the hypothesis. Case (1) gives $|\Omega|\ge n-c\ge6$.
- Perfectness makes $s$ $\mathrm{Alt}(\Omega)$-invariant as a function. Transitivity on weight classes gives $\mathrm{Sym}(\Omega)$-invariance, so all transpositions of $\Omega$ lie in one block of $Y(s)$. S1664(c) with $m\ge n-c$ gives the local and global bounds.

**S3512.**
- The Statement's relation has $\beta_{j,W}=\alpha_W\tilde c_j$, so restriction changes nothing: $\alpha_W$ does not depend on $W$. The route's step "S0420 on $\mathbb F_2^d$" cannot hold as written: at $d=0$ every $\hat\tau_{j,W}$ is a constant, so S0420's independence fails for $M'\ge2$. If the relation on $W$ may be re-chosen, adding a dependence of $\hat\tau_{j,W}$ makes $v(\alpha_W)$ arbitrary.
- Repair at level $n$, needing independence on $\mathbb F_2^n$: $N'c\in R^{M'}$ gives $v(c_j)\ge-v(d_{M'}(N'))$. This is the bound on the exponent of $L_V/L_B$ in S0420's Description. The sealed display bounds only $a_{\max}(V)$, which is about $L_S(V)$.
- Independence is essential. Take $n=2$, $k=1$, $B=0$: $F=(-1)^{z_1}+(-1)^{z_2}$. Since $2(-1)^{z_1z_2}=1+(-1)^{z_1}+(-1)^{z_2}-(-1)^{z_1+z_2}$, adding $\varpi^{-N}$ times this relation gives five full-support terms with $v(\alpha)=N$.
- This comes from a legal five-piece non-minimal decomposition (four point masses and $(-1)^{x_1x_2}$). All five stay full support, so $M'=5\le2\cdot5-1$. $N\ge12$ beats $M'\log_2M'$, and $N\ge29$ beats $(2M-1)\log_2(2M-1)$.
- I do not record Wrong, because S2323(2) supplies a basis with $M=\chi$, and the sealed text cites it. If the coordinator reads "Reduction" as the spanning family of S2320/S2322, this is a counterexample and the verdict is Wrong. $M$ is undefined in the card, and $c_l\in\mathbb Q(i)$ is unstated.
- S2107 clause: S2107 bounds the exponent of $L_V/L_S(V)$, hence $e^{\min}$, as S2323's Description says correctly. It gives nothing for a fixed non-lattice-maximal basis. Exchanging the basis replaces the $\hat\tau_j$ of the hypothesis.
- One-line fix: add "linearly independent", cite S0420's proof on $\mathbb F_2^n$, and restate the S2107 clause with $e^{\min}$.

**S3769.** Put $w_l=\varpi^ec_l$ with $e=e_1\ge2$. S2621(1) gives $\sum_lw_l\tau_l(x)=\varpi^e$ on $\Omega_T^\circ$. Mod $\varpi^2$ this is a constant plus $(i-1)(\lambda_1+\lambda_2)(x)$, because $w_3\in\varpi R$ and $-1\equiv1$. Since $i-1\notin\varpi^2R$, the parity is constant, and an affine form constant on a set is constant on its hull. Normalising the constant into $\omega$, the leader's relative $\lambda$ vanishes on $F_*(T)$, so $r_{\lambda,\mathrm{rel}}\le1$. With $\rho\le3$, S2620(1) gives $D_T^*\le5$; a smaller $\rho$ gives less. Route line 145 cites S2801(1), which is refuted, but report section 6.1 proves the step directly and that proof is the one that counts.

**S3841.** The direct proof agrees with S2620. Take a basis $I$ of the phases on $F$ and write $g_T=\sum_{j\in I}c_j'\tau_j$. Then $\bar\tau_{l_0}g_T$ is a function of $\rho-1$ Boolean values $q_j$ of degree $\le2$, and $\mu_4$-invariance of $\mathcal S$ removes $\bar\tau_{l_0}$. If $\lambda_j-\lambda_{l_0}\equiv1$ on $F$, then $i^{\lambda_j-\lambda_{l_0}}=i(-1)^{\lambda_{l_0}}$, still a constant times a sign. The sealed text allows any set of pieces where S2940 has $T\subseteq H_{\mathrm{deep}}$; the definition of $A_{T,a}$ and the proof do not need that. The Description's $d_0$ values at $k=3$ recompute.

**S3952.**
- $\iota$ is a bijection and S3951 gives $|A\cap Y_3|=\Theta(a)$; triples are lines because every $u_i\ne0$.
- Step 1: with $a_{u+v}=0$, $\Theta$ has no cross term in $a_u,a_v$, so moving mass is affine.
- Step 2: $t^3\le\frac13t^2+\frac59t+\frac19$ on $t\le1$ reproduces $\Theta\le p^3/54+\alpha p^2/18$; the last step is $3p^2\ge6p+4$.
- Step 3: expanding gives $\Theta(a+e_v-e_u)-\Theta(a)=\partial_v-\partial_u-a_{u+v}$; summing gives $3\Theta\le(p+2)\partial_u$; $g(j+1)-g(j)=-(q-2j)\le0$ gives $\partial_u\le g(3)$; the final expansion and $28p^2\ge93p+314$ at $p=7$ check.
- $(p/3)^3<\binom p3$ is $7p^2-27p+18>0$, with roots $6/7$ and $3$.

**S4061.** Route 03 Thm 5.1(2),(3) has the chain. The inequality holds because all flats contain a common point of $A_{[t]}$, so direction spaces may be used. The Description's warning about S2345's dual display is outside the sealed text.

**S4147.**
- $T_*$ here is $T_*$ of S2880(3) at $e_{\mathrm{sh}}=0$; $T_*\ge k$ holds.
- Off $U$: a deep 1-cell is empty, since $c_l\tau_l$ would be the only non-integral term. A deep 2-cell with $\max e\ge3$ has $e_1=e_2$ and $\tau_2=-\tau_1$ (S2342(2)) and is an edge, so its discrepancy vanishes. Cells inside $H_{\le2}$ have none. So all discrepancy lies in $\Delta_3$.
- Edge differences lie in $\varpi^{-2}R$, which gives S4170(3) with $e=2$, $T=T_*$.
- Zero-coefficient low pieces: drop them, then $h_{\Delta'}\le h_\Delta+(|L|-|L'|)D_k(T_*)$.
- Roots: $\Delta_3$ depends on the root choice, and the inequality holds for each choice.
- Clause 1: $D_k$ is nondecreasing; for fixed $k$, $\sum_{j\le k}\binom Xj=\Theta_k(X^k)$.
- The second inequality is monotonicity of $h$.

**Independence and pointers.** Each verdict above was written to this file before any referee file was opened. For S4147 the pointers are themselves referee files, so I opened them after writing its row: file 47 lines 315-335, the S3220 notes of N10, the S2880 note of N14. They changed nothing. File 47 cites S2343(2) for clause 2; it is not needed. For S3769, section 6.1 of the report is a proof pointer, so I read it. Route 13 was read at lines 1-252 and 565-609. Disclosure: my line limits on three used cards, S2880, S0420 and S0047, ran into their History, so I saw N14's Minor on S2880 and its repair note before writing the S4147 row; I rederived clause 2 by hand regardless. No batch card's History was read.

## 5. Flags outside the batch

- S3513(3) and S3519(1) inherit S3512's bound, both with the S0420-on-$\mathbb F_2^d$ step; S3519(1) repeats the "under S2107" clause.
- S3512's fix needs a check that S3513 uses the level-$n$ relation.
- S2880 lists S3783 for the closure step and S4147 lists S4170; the two should be reconciled.
- S3769's Description cites refuted S2401(1) and S2801(1) in prose only.
- S4147 rests on S4170, which is `proved`, not `refereed`.
