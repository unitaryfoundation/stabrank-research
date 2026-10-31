# Referee N78

Batch: S3883, S3885, S3886, S3899. Date 2026-10-30. Proof pointers read: `attacks/round35-repair/W2-F-note.md` sections 0-3, 7; route 37 sections 3-4; route 38 Theorem 5.1. Also read: `attacks/round25-exchange/05-small-rank-ground-truth.md` Theorem 2.1. Verdicts were reached before any History or referee file was opened.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3883 | Correct | yes | Root by S2880(3) with the sealed convention, other nodes by hypothesis; $h_S(k)=|S|$ on the layer, subadditivity, and a leaf-up induction give both inequalities. Nesting of flats is not needed. |
| S3885 | Correct | yes | (a)-(d) are S4119(2), S3881, S3882, S3886 verbatim; containment holds on every flat: full and proper deep sectors are disjoint, and full pieces contain $F$. |
| S3886 | Correct | yes | Restriction and additivity give the congruence; blocks expand exactly on $F_v$ into kind (A) rays (two ratio values, or route 05 case (c), codimension $\le1$); Lemma 1.1 closes with no accumulation in $p$. |
| S3899 | Correct | yes | S4134(2) caps $s_0$, $s_{\max}$ under the same hypothesis; S2821(1) caps $s_{\max}^{(k)}$; S2821(3) gives the bound. I rechecked S4134(1)-(2), including $d_{\mathrm{cut}}(m)-d_{\mathrm{cut}}(m+1)=3m+\lceil\log_2M\rceil+1$. |

## Clauses that stand

Not applicable: all four cards are Correct.

## `uses` corrections

- **S3883.** Listed, never invoked: S0001 (the setting comes through S2880). Invoked, not listed: none.
- **S3885.** Listed, never invoked: S0001. Invoked, not listed: none. The Statement names deprecated S3021 for notation only; S4119 in `uses` is the live citation and defines the same $g_{\mathrm{full},F}^H$.
- **S3886.** Listed, never invoked: S0001. S3881 is a pattern only: its conclusion is never applied, because the block expansion replaces its rank hypothesis, so it could move to `related`. Invoked, not listed: closure on a proper flat is proved in the note (Lemma 1.1) from S4170(1); S3783 is the card citation for that step per S4170 and could be added.
- **S3899.** Listed, never invoked: S0001. S2820 serves only as notation for $A^{(k)}$, $d^{(k)}$; keep it. Invoked, not listed: S2761, whose $E_{\ker}^{(0)}(x_0)$ is in the sealed hypothesis (now reached only through S4134), and S4133, the live form of the setting. Do not add S2763: it is refuted and its only role here is notation that S4134 repeats word for word.

## Notes

**S3883.**
- Write $N(u)=|F_u\cap\Lambda_k|$, with $N(\mathrm{root})=\binom nk$. For $S=\Delta_3(F_u)$, $h_S(k)\le|S\cap\Lambda_k|+h_{S\setminus\Lambda_k}(k)$, since monomials $x^I$, $|I|=k$, separate layer points.
- $\Delta_3^{\mathrm{in}}(F_u)$ splits into the remainder and parts inside $F_v\cap\Lambda_k$, $v\in C(u)$, so $N(u)\le|L(F_u)|D+|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)|+h_{\Delta_3^{\mathrm{out}}(F_u)}(k)+\sum_{v\in C(u)}N(v)$. Summing up the finite tree gives the first inequality; $|L(F_u)|\le M$ gives the second.
- The sealed text does not require $F_v\subseteq F_u$, and the proof does not use it. Repeated flats on two vertices are harmless.
- S2880(3) holds at the sealed $T_*$, and $T_*\ge k$ always. If $n\le T_*$ there are no non-root vertices and the claim is S2880(3).

**S3885.**
- (a): S4119(2) first display, same $T_*$, same $L(F)$ and $\Delta_3$; I rechecked it with $G$ = non-full shallow pieces plus replaced proper deep pieces. (b), (c): the middle inequality of S3881, S3882. (d): S3886.
- Containment: $\Delta_3\subseteq\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))\setminus U_{\le T_*}(F)$ by definition (S3797). A point lies in $\ge3$ proper deep pieces and in all $s_{\mathrm{deep}}$ full ones, disjoint sets, and $\operatorname{Ov}_r$ means multiplicity $\ge r$ (S2243, S2424).

**S3886.**
- Transfer of S2880 to $F_v$, rechecked by hand: off $U_{\le T_*}(F_v)$ the proper deep sum lies in $\varpi^{-e_{\mathrm{sh}}}R$. No 1-cell has $e_l\ge e_{\mathrm{sh}}+3$. A 2-cell with $e_1=e_2\ge e_{\mathrm{sh}}+3$ forces $\tau_1=-\tau_2$ by $\varpi^3$-normalization. Mixed 2-cells are impossible. So $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ and all discrepancy lies in $\operatorname{Ov}_3$.
- Block with $\dim V_i=1$: unit phase, depth $\le e_{\mathrm{sh}}$. With $\dim V_i=2$: the ratio has at least two values $\zeta\ne\zeta'$ in $\mu_4$ (more is harmless), $v(\zeta-\zeta')\le2$, depth $\le e_{\mathrm{sh}}+2$ on $F_v$.
- With $\dim V_i=3$: the codimension claim is not in S0183's sealed Statement. It comes from route 05 Theorem 2.1, same-flat case (c): presented depth $\ge3$ only for (T1) (exchange stays full-support) or (T2) (halves, codimension 1). I rechecked the (T1) identities and the real-triple depth $\le2$. So codimension $\le1$ here, and $\dim F_v\ge T_*+3$ is more than enough.
- Kind (A): $2(T_*+1-a_N)/k\ge e_{\mathrm{sh}}+5$, so each term has valuation $\ge1$ at every $k\ge2$. Lemma 1.1 is S4170(3) on a flat; $G$ matches off $W$; $h_W(k)\le|L(F_v)|D_k(T_*)+h_{\Delta_3}(k)$.
- The case $p=0$ or empty blocks is fine: S2880 on $F_v$ alone.

**S3899.**
- S4134's proof: $g_T^H\ne0$ on $E_0$ has degree $\le3|T|$, is non-zero at $x_0$, and support points $\ne x_0$ are off the layer, so lie in $U_{\le T_*}$ or in some $A_{l'}$. The flat closure of $T\cup\{l'\}$ is a proper flat-closed superset meeting the sealed set. Size $\le M2^{d_{\mathrm{cut}}(|T|+1)}$ gives clause 1; S2761(1) and $d_{\mathrm{pair}}\ge s_{\max}-1$ give clause 2.
- S2821(3), second form, is the bound; monotone in $s_{\max}^{(k)}$. At $r_1=k$: $|A_T\cap\Lambda_k|=1\le$ bound, since $D_{k-1}(0)=1$.
- $x_0$ supplies $A_T\cap\Lambda_k\ne\emptyset$ for S2821. S4134 needs no flat-closed hypothesis on $T$. The settings of S2763 (via S2762) and S4134 (via S4133) agree, with the same $d_{\mathrm{cut}}$.
- Card's Description still says "Proof: S2763(2)"; `uses` correctly has S4134 instead.

## Flags outside the batch

- S4134 is `proved`, unrefereed. S3899 rests on its clause 2; I rechecked clauses 1-2 only, not clause 3.
- S3797: "discrepancy locus ... on $F$" must be read with only the web coefficients replaced and the full sector kept in $\widetilde G_H$ (route 37 Theorem 3.1(2)). Taking $\widetilde G_H$ as shallow pieces plus web alone would omit $g_{\mathrm{full},F}^{\mathrm{deep}}$.
- S3899 seals a notation pointer to refuted S2763, S3885 one to deprecated S3021. No mathematical effect; both are immutable, so they stay.
- S2880's Statement uses $L$ and $a_N$ without defining them; route 30 and S3797 supply them.
