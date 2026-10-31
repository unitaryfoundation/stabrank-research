# Referee N71 (round 36)

Date 2026-10-30. Cards S4012, S4014, S4018, S4021, S4022, S4023, S4024, S4029. Proof pointer: `attacks/round35-repair/W2-L-note.md`, with route 46 read as background. Judged before any History, referee file or author's report was opened.

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4012 | Correct | yes | Each clause is the definition of cell exponent with $|F\cap\Lambda_k|=1$, plus a union bound over $L\sqcup(H\setminus T)$; the parenthetical on $b^*(|T|)$ follows from S4011 and monotonicity. |
| S4014 | Correct | yes | $\Omega_T^\circ$ misses every $A_l$, $l\notin T$, so S3800 gives $c^*_l\ge2$. The set is $\{\alpha\in W_l^\perp:\alpha(v_l)=1\}$; $\alpha=0$ is excluded automatically. |
| S4018 | Correct | yes | S4017 dichotomy: A gives $2^{\dim F-2}$; B at $\delta=1$ is degree 3 and non-zero at $x_0$; B at $\delta\ge2$ is a two-term sum, S2781(3). Support lies in $\Lambda_k\cup\mathcal P_T$. |
| S4021 | Correct | yes | S4019 at type III, $e=1$; S4020 otherwise. I recomputed Phi, the degree-6 atoms and the second linear lock at $\delta\ge2$ that gives degree 5. |
| S4022 | Correct | yes | $b_{\mathrm{deep}}(m)$ is a cell exponent on $F_*(T)$; S4015 gives $>2^{d_*-b-1}$ punctures, the union bound gives $<M2^{d_{\mathrm{cut}}(m+1)}$; the two contradict. Strictness uses $T\ne\emptyset$. |
| S4023 | Correct | yes | S4012 with $F=E$ gives $2^{D-b}-1>2^{D-b-1}$ since $D-b-1\ge1$; same union bound. Upward flat has codimension at most $k-r_1(T)$ and is singleton-pinned. |
| S4024 | Correct | yes | $F\cap\mathcal P_T\subseteq U_{\le T_*}$, so $2^{\dim F-b}\le|L|2^{T_*}+2^{T_*}$. All hypotheses are stated; nothing further is claimed. |
| S4029 | Correct | yes | $c_1+\rho c_2+\sigma c_3\in\varpi^{-(e_3-2)}R$ and $2c_3\in\varpi^{-(e_3-2)}R$ give the congruence; $\rho$, $\sigma$ from S4080 and S4028, recomputed; all six values follow. |

## Clauses that stand

Not applicable: every card is Correct.

## `uses` corrections

- S4012, S4014, S4018, S4021, S4022, S4023, S4024: none. In S4012, S4011 is invoked only for the parenthetical. In S4023, S4022 supplies the definitions of $b_{\mathrm{deep}}$, $d_{\mathrm{cut}}$ and the union-bound step.
- S4029: none to `uses`. The note's text says "Insert $\rho$ from S2401", but `uses` rightly lists the successor S4080. The clauses used, S4080(2), (3), (4a), are what the note needs.

## Notes

**S4012.** $E\cap\Lambda_k=\{x_0\}$ and $x_0\in F\subseteq E$ give $F\cap\Lambda_k=\{x_0\}$. The Kraft sum follows from $|F\cap\mathcal P_T|\le\sum|F\cap A_l|$ over $L$ and $H\setminus T$, which are disjoint. For $W$: $0\ge2^{\dim W-b}-1$. $\dim F=0$ is fine since $b\ge0$. S4011 applies to every $F$ because $g_T^H(x_0)=1$.

**S4014.** With $x_0$ as origin, $B^*_l=v_l+W_l$ and $v_l\notin W_l$ because $x_0\notin A_l$. $\ker\alpha$ misses $B^*_l$ iff $\alpha\equiv1$ on it. Evaluation at $v_l$ is non-zero on $W_l^\perp$ since $(W_l^\perp)^\perp=W_l$. $\dim W_l^\perp=c^*_l$, so the dimension is $c^*_l-1$.

**S4018.** I rechecked the S4017 inputs at (0.1): $a_2=\mathbf 1_{\delta=1}$ modulo $\varpi^2$ on $\Omega_T^\circ$, and $\Phi_{123}=0$ at zeros in all three gap ranges, using (F1), which I verified on all of $\mu_4$. Case B at $\delta\ge2$: S2781 is stated for arbitrary $c_l\in K$, so the coefficient $c=c_{l_1}\pm c_{l_2}$ is legal. Directly: the zero set is one atom $\{\tilde\lambda=a,\tilde q=b\}$, of density at most $\frac34$ when $g$ is not identically zero.

**S4021.** Types are exhaustive by even top multiplicity. Hand tests of Phi on exact zeros: $(1,i,i,-1)$ and $(1,-i,1,i)$ at $e=(3,3,2,1)$; $(1,-1,1,-1)$ and $(1,1,-1,i)$ at $e=(2,2,1,1)$; $(1,i,-1,-i)$ and $(1,1,-1,-1)$ in type III. All give $\Phi_T=0$. Second lock: $\rho_2(x)=\epsilon$ with $\epsilon$ depending only on type and $\delta$, so $w$ is one constant on $\Omega_T^\circ$. Type I: $w$ a unit fixes $a_3$. Type II: $w\in\varpi R$ fixes $a_3\oplus a_4$. Degree $1+2+2=5$.

**S4022.** $d_{\mathrm{cut}}$ is non-increasing in $m$, so $T_*\le d_{\mathrm{cut}}(m+1)$. $d_*\ge d_{\mathrm{cut}}(m)+1$ gives $d_*-b-1\ge d_{\mathrm{cut}}(m+1)+\lceil\log_2M\rceil+1$. $k-r_1(T)\ge0$ since the constant coordinates lie in $\mathrm{supp}(x_0)$. Replacing the sharper $b$ of S4018, S4021 by $b_{\mathrm{deep}}(m)$ is legal, since a cell exponent stays one when increased. The negation of the two supposed inequalities is exactly the max.

**S4023.** The "in particular" assumes the displayed hypothesis for that $E$. It is also implied by the hypothesis of S4022: $E\cap A_l\not\subseteq U_{\le T_*}$ forces $F_*(T)\cap A_l\not\subseteq U_{\le T_*}$ and $\dim(E\cap A_l)\le\dim(F_*(T)\cap A_l)$. So the $d^+$ term of S4022 can always be dropped at the price $k-r_1(T)$.

**S4024.** One line. The Description's use of $\binom nk\le2^{a_N}\le2^{T_*}$ is right: $a_N=\lceil\log_2\binom nk\rceil$ (route 46, Theorem 6.1) and $\lceil5k/2\rceil\ge1$.

**S4029.** $t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ is S2240(1), and $e_3-2\ge e_{\mathrm{sh}}$. Normalized units give $\zeta_{12}=-1$, so S4080(2), (3) give $\rho=-1$, $\rho=1$. At $\delta=1$: $1+\rho+\varpi\sigma\equiv0\pmod{\varpi^3}$ gives $\sigma\equiv-1$ at $\rho=i$ and $\sigma\equiv i$ at $\rho=-i$, modulo $\varpi^2$, using $1-i=-i\varpi$. So $\omega=1$, $\omega=i$. $i(c_1-ic_2)=ic_1+c_2$ gives the sixth value. S4028's sign lock agrees with S4080(4b), with $s_{\mathrm{S4080}}=-s_{\mathrm{S4028}}$.

## Flags outside the batch

- S4028 is still `proved`, so it caps S4029's effective status. Its clause was recomputed here and agrees with S4080(4b), whose $s$ has the opposite sign; if S4028 is not refereed, S4029 can use S4080(4b) instead.
- S4028 and S4029 name the refuted S2401 in their sealed text, for the setting only. That setting is S2400's and S4080's, and neither card lists S2401 in `uses`, so nothing is tainted.
- S4015, S4017, S4019, S4020 (refereed, used here): the steps this batch rests on were recomputed and hold; S4011's Sinha-Lovitz input S2303(2) was not rechecked.
