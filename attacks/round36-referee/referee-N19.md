# Referee N19 (round 36)

Batch: S3761, S3762, S3764, S3765, S3767, S3768, S3770, S3771. Pointer: route 35, Theorem 2.1, plus section 6.1 of the recard report for S3767 (that section is a `proofs` pointer of the card, so it was read before the verdict; section 1 was read only after the verdicts, see section 6; the rest was not read).

Process note: opening a card shows its History. For all eight batch cards the History is one creation line with no verdict. Dependency cards S2620, S2621 and S2401 showed round-36 verdict lines; they are other batches' cards and no argument below rests on those lines.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3761 | Minor | yes | Route asserts the sign and degree without deriving them, and the explicit formula is absent. Repaired by $i^{\lambda_{l_j}-\lambda_{l_1}}=i^{a_j}(-1)^{a_j\lambda_{l_1}}$ on the flat, checked at both parities. All clauses follow. |
| S3762 | Correct | yes | $\overline{\tau_{l_1}}\tau_{l_j}=(1-2\hat q_{1j})\zeta_{1j}^*$ plus the anchor equation from S2621(1) gives the identity. Route lines 158-161 prove exactly this, for arbitrary nonzero complex coefficients. |
| S3764 | Correct | yes | By S3762 nonvanishing is a function of the tuple. A Boolean function of $m-1$ bits has degree at most $m-1$; substituting quadratics gives $2(m-1)$. Route line 247. $m=1$ gives the constant 1. |
| S3765 | Correct | yes | Each term $2\hat q_{1j}c_{l_j}\zeta_{1j}^*$ has valuation at least $2-e_j\ge1$, so lies in $\varpi R$, and $\eta_0$ is a unit. Only $j\ge2$ matter since $c_{l_1}$ is eliminated. |
| S3767 | Correct | yes | Valuation tie is direct. The route's parity citation is out of range at $e_1\le2$, but report 6.1 proves constancy mod $\varpi^2$ for every $e_1\ge1$; I rechecked it. S3764 at $m=2$ gives the degree. |
| S3768 | Correct | yes | One sub-hull by S3767. S3762 gives value $\eta_0$ at $\hat q_{12}=0$ and valuation $2-e_1\le-1$ at $\hat q_{12}=1$; neither is zero. |
| S3770 | Correct | yes | Hypotheses force $e_1\ge3$ and $e_3=1$ or $e_3\ge3$, so $0$, $2-e_1$, $2-e_3$ are pairwise distinct and each $\Theta$ has a unique least term. |
| S3771 | Correct | yes | The three cases exhaust the range and each was checked term by term. At $e_1=2$, $e_3=1$ is forced, $\Theta(0,1)$ has least valuation $0$ uniquely, and $\Theta(1,0)-\Theta(1,1)=2c_{l_3}\zeta_{13}^*\ne0$. |

## 2. Clauses that stand

Not needed: every card is Correct or Minor, and every clause of every card stands.

## 3. `uses` corrections

- S3761: listed, never invoked: S2620. The phase form is part of the setting S3760, which already lists S2620. The route's proof of (1) does not cite it.
- S3767: listed, never invoked: S2242 (the Description says only "compare", and report 6.1 replaces the route's citation). Invoked, not listed: S2621, whose clause (1) gives the unit equation behind both the tie and the parity lock. S2621 is already in the chain through S3760 and S3764, so this is bookkeeping, not a soundness gap.
- S3771: no edge needed. The Description says "the middle case is S3770", and S3770 sits in `related`. See the note: the sealed S3770 does not supply that case, the valuation line does.
- S3762, S3764, S3765, S3768, S3770: no change.

## 4. Notes

**S3761.** An $\mathbb F_2$-affine form constant on a set is constant on its odd sums, which are the hull; so the first clause holds. On the hull, $a_j=0$ gives exponent $0$. $a_j=1$ gives $\lambda_{l_j}=1-\lambda_{l_1}$ as integers, exponent $1-2\lambda_{l_1}$, and $i^{1-2\lambda}=i(-1)^\lambda$. So $\overline{\tau_{l_1}}\tau_{l_j}=\bar\kappa_{l_1}\kappa_{l_j}i^{a_j}(-1)^{q_{l_j}\oplus q_{l_1}\oplus a_j\lambda_{l_1}}$ on the flat, and dividing by the value at $x_0$ gives the sealed formula, degree at most $2$, value $0$ at $x_0$. Spot check: $a_j=1$, $\lambda_{l_1}(x)=0$, $\lambda_{l_1}(x_0)=1$; the $i$-powers give $i/i^{-1}=-1$, and the formula's extra bit is $1$. The route gives none of this, which is why the verdict is Minor, not Correct. The two lines are in the card's Description and are right. Uniqueness: $\pm\zeta_{1j}^*$ are distinct.

**S3762.** $x_0\in(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$, so S2621(1) gives $g_T^H(x_0)=1$. Multiply by $\eta_0$, then subtract from $\overline{\tau_{l_1}(x)}g_T^H(x)=c_{l_1}+\sum_{j\ge2}(1-2\hat q_{1j}(x))c_{l_j}\zeta_{1j}^*$. Only the sign relation of S3761 is used, not its degree.

**S3764.** $P_T^{\ne0}$ tests the same zero as $\overline{\tau_{l_1}}g_T^H$, since $\tau_{l_1}$ is a unit. Degree is on the flat; $P(x_0)=1$, so the polynomial is nonzero and $D_T^*(a)$ is meaningful. The tuple depends on the anchor, $D_T^*(a)$ does not; the bound holds for any choice.

**S3765.** $R$ is the localization of $\mathbb Z[i]$ at $\varpi$, so an element of $\mathbb Q(i)$ of valuation at least $1$ lies in $\varpi R$. The bound covers $e_j\le0$ as well. No hypothesis on $c_{l_1}$ is needed; it lies in $\mathbb Q(i)$ automatically from the anchor equation.

**S3767.** Tie: if $e_2\ne e_1$ then $c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)$ has valuation $-\max(e_1,e_2)<0$, not $v(1)=0$. Lock: with $w_j=\varpi^{e_1}c_{l_j}\in R^\times$, $w_1\tau_{l_1}(x)+w_2\tau_{l_2}(x)=\varpi^{e_1}$. I rechecked (K): $2=-i\varpi^2$ kills the $(-1)^{q}$ modulo $\varpi^2$, $i^\lambda=1+\lambda(i-1)$, $i-1=i\varpi$, and a unit times $i-1$ is $\equiv i-1\pmod{\varpi^2}$. So $(i-1)(\lambda_{l_1}(x)+\lambda_{l_2}(x))$ is constant modulo $\varpi^2$, which fixes the parity because $i-1\notin\varpi^2R$. Test at $e_1=1$: $c_{l_1}=c_{l_2}=1/(1+i)$ forces $\{\tau_{l_1},\tau_{l_2}\}=\{1,i\}$, parity $1$ both ways. Then $\Omega_T^\circ=\Omega_{T,b_{12}}^\circ$, hence $F_*(T)=F_*(T,b_{12})$, and $D_T^*=D_T^*(b_{12})\le2$.

**S3768.** At $\hat q_{12}=1$ the valuations are $0$ and $2-e_1<0$, so no cancellation; the hypothesis $e_1\ge3$ is exactly what makes them differ.

**S3770.** $e_1>e_3\ge1$ gives $e_1\ge2$, and $e_1\ne2$ gives $e_1\ge3$, so $2-e_1\le-1$. $e_3=1$ gives $2-e_3=1$; $e_3\ge3$ gives $2-e_3\le-1$, and it differs from $2-e_1$ by $e_1>e_3$. The hypothesis $e_1=e_2$ is what fixes the second valuation. All four sign patterns have a unique least term.

**S3771.** $\Theta(0,0)=\eta_0$ always. Case $e_3=2$: $e_1\ge3$; $\Theta(1,*)$ has unique least valuation $2-e_1<0$; $\Theta(0,1)$ has two terms of valuation $0$ and may vanish. Case $e_1=2$: $e_3=1$; $\Theta(0,1)$ has valuations $0,1$; $\Theta(1,0)$ and $\Theta(1,1)$ may vanish but differ by $2c_{l_3}\zeta_{13}^*\ne0$. Middle case: as in S3770. The cases are exhaustive, so "at most one" holds throughout. Caution on the Description: the four $\Theta$ are abstract values, and sealed S3770 speaks only of points of $F_*(T,a)$, where some values may not occur. So the middle case rests on the valuation line (route line 168), not on S3770's statement. No hypothesis on the $\hat q$ is used.

## 5. Flags outside the batch

- S3770: `related` and the Description cite S2401(1), and S2401 is now refuted with successor S4080 (status proved). No logical effect, since S3770 assumes the valuation pattern. Re-point the link.
- S3767: `proofs` anchor `#6-1` is not an explicit anchor in `attacks/round35-repair/recard-35-report.md`. The file resolves and the section is plain: "6.1 Parity lock at the leader pair". `#thm-21` in the route does exist.
- Route 35 lines 139 and 165: the citation of S2241, S2242 is out of range for $e_1\le2$. This is already recorded in the recard report and at S3381; S3767 repairs it.
- Route 35 Theorem 4.1(3), line 249: $D_{\max}^*(3)=2$ on $F_*(T,a)$ is an effective degree, not the true degree. S3764 gives only $4$ at $m=3$. Not chased; users should not read it as $D_T^*(a)$.
- `scripts/r31_35_codim2_hull_kraft_check.py` is cited in Evidence of S3762, S3768, S3770, S3771 and was not run here. None of the eight cards rests on it.

## 6. Post-verdict check of Description examples

After writing the verdicts I read section 1 of the recard report. Examples E1 and E2 are consistent with the sealed cards; I recomputed both by hand.

- E1 ($A=\{10,01\}$, $\tau_1=(1,-i)$, $\tau_2=(1,i)$, $c_1=\frac{1+i}2$, $c_2=\frac{1-i}2$, $x_0=10$): $\hat q_{12}=(0,1)$, as the S3761 formula gives. At $01$ the value is $i=\eta_0-2c_2\zeta_{12}^*$, and $i\equiv\eta_0\pmod{\varpi R}$, as S3765 says with $\hat q_{12}\not\equiv0$.
- E2 ($\tau_1=(1,i)$, $\tau_2=(i,1)$, $c_1=c_2=\frac{1-i}2$, $x_0=10$): parity $a=1$, constant, as S3767 says at $e_1=1$. The extra term of the S3761 formula gives $\hat q_{12}(01)=1$, and S3762 gives $1-(1-i)i=-i=\overline{\tau_1(01)}g(01)$.
