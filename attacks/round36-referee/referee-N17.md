# Referee N17 (round 36, group B)

Cards: S3800, S3801, S3805, S3806, S3971, S4031.

Verdicts were written before opening any History, any referee file, or the round-35 notes. S4031 lists `attacks/round35-repair/referee-X4.md` in `proofs`; it was judged without that file, from route 17 and the card's own proof.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3800 | Correct | yes | Codimension 0 and 1 are excluded by non-emptiness of $E$ and hull minimality; both routes use nothing else. The size form holds because $G\cap F_E$ is a non-empty flat. |
| S3801 | Correct | yes | Three clauses follow from $T(x)=T$ on $\Omega_T$, and S3800 applies with $E=\Omega_T$, $G=A_l$, since $A_l\cap F_*=B_l\cap F_*$. |
| S3805 | Correct | yes | Functionals biject with linear forms on $\mathrm{dir}(A)/\mathrm{dir}(B_l)$ taking value 1 at a non-zero vector; $x_*\in F$ gives the coset and the codimension. |
| S3806 | Correct | yes | The formula is the dimension identity for $\mathrm{dir}(B)\cap\mathrm{dir}(F)$, valid because $B\cap F\ne\emptyset$; $\dim F\le\dim(\mathrm{dir}B+\mathrm{dir}F)\le\dim A$ gives the range and the equality case. |
| S3971 | Correct | yes | $F\subseteq A_T\subseteq A_P$; a singleton cannot vanish since $c_l\ne0$, $|\tau_l|=1$; subtract the sums. $T_{\mathrm{red}}=\emptyset$ is covered by $g_\emptyset^H:=0$. |
| S4031 | Minor | yes | Closed form and both size cases check. Two repairs: $\mathrm{Ov}_{\mu_0+1}(H)$ is undefined in the setting (read "at least"), and the support form needs S2420(1), absent from `uses`. |

## 2. Clauses that stand

Every card is Correct or Minor, so all clauses stand.

## 3. `uses` corrections

- S3800, S3805, S3806: none; each is self-contained, `uses: []` is right.
- S3801: none; S2100 supplies notation, S3800 the codimension bound.
- S3971: none; S2621 and S2620 reach it through the setting of S3970.
- S4031: add S2420. Part (1) of that card gives $|A_T\cap\Lambda_k|\le D_k(d)$, which the support form needs and S2621 does not state on its own. S0041 and S2621 are both invoked.

## 4. Notes

**S3800.** Route 10 Theorem 4.1(1) proves this for $E=\Omega_T$, route 28 Theorem 3.1(2) for $E\subseteq\Omega_T\cap\Lambda_k$. Each uses only $E\ne\emptyset$, $E\cap G=\emptyset$ and minimality of the hull, so the general form is verbatim. Tried to break it: $\dim F_E\le1$ is vacuous, because then $F_E=E$ and $G\cap F_E\ne\emptyset$ contradicts disjointness. The hypothesis $G\cap F_E\ne\emptyset$ is what makes the "equivalently" true.

**S3801.** $\Omega_T\ne\emptyset$ makes $A_T$ a non-empty flat, so $F_*\subseteq A_T$. For $x\in F_*$, $T\subseteq T(x)$ always, so $x\in\Omega_T$ iff $x$ lies in no $A_l$ with $l\notin T$. The false rank clause of S2484(1) is not in this sealed text.

**S3805.** Checked the count on $A=\mathbb F_2^2$, $B=\{00\}$, $x_*=01$: exactly $x_2$ and $x_1+x_2$, which is $2=2^{c-1}$. An affine functional vanishing at $y_l\in B_l$ equals $d\alpha(x-y_l)$, so the bijection with forms on the quotient is exact. $S=\emptyset$ gives $F=A$, $r=0$. Route 10 Theorem 3.1(1)-(2) proves all of it; the sealed text keeps only $r\le|S|$, which is what that proof gives.

**S3806.** With $s=\dim(\mathrm{dir}B+\mathrm{dir}F)$: $\mathrm{codim}_F(B\cap F)=\dim F-(\dim B+\dim F-s)=s-\dim B=c-(\dim A-s)$. Checked on $\mathbb F_2^3$, $F=\{x_3=0\}$: $B=\{x_1=x_2=0\}$ gives 2 (formula $2-0$), $B=\{x_1=x_3=0\}$ gives 1 (formula $2-1$). Route 10 Theorem 3.1(3) has the same computation. The route's extra lower bound 1 needs $x_*\in F\setminus B$; the card rightly drops it.

**S3971.** Route 44 Theorem 1.2(1) proves all three clauses. Clause 2 needs $F\ne\emptyset$ and non-empty $P$, both in S3970. The relation in clause 2 has all coefficients non-zero, so the indexed family is dependent and $\rho_P(F)\le|P|-1$. Clause 3 uses $P_j\subseteq T$ and disjointness for the cardinality, and clause 2 for the bound $|T|-2r$.

**S4031.** Clause 1: $\sum_{j=m}^{\mu_0}3(j-1)=\frac32(\mu_0^2-\mu_0-m^2+3m-2)=\frac32(\mu_0-m+1)(\mu_0+m-2)$; the difference of consecutive values is $3(m-1)$, and $m=\mu_0+1$ gives $T_*$.
Clause 2, with $b=d-3(m-1)$ and $b\ge d_{\mathrm{cut}}(m+1)+\lceil\log_2M\rceil+3$. If $d\le d_{\mathrm{cut}}(1)+1$, $D_k(d)<2^{T_*-2}<2^{b-2}$, since $b>T_*$. Otherwise $D_k(d+1)=D_k(d)+D_{k-1}(d)\le2D_k(d)$ gives $D_k(d)<2^{d-d_{\mathrm{cut}}(1)+T_*-3}\le2^{b-3}$, since the $j=m$ term gives $d_{\mathrm{cut}}(1)-T_*\ge3(m-1)$.
Union step: $l\in H\setminus T$ with $A_T\cap A_l\subseteq U_{\le T_*}$ is absorbed by $A_T\cap U_{\le T_*}$; the rest have closures $T'_l$ of dimension at most $d_{\mathrm{cut}}(m+1)$. So the union is at most $M2^{d_{\mathrm{cut}}(m+1)}\le2^{b-3}$. The sealed sum form of S2621(2) would not do here, because $|U_T^H|$ alone is uncontrolled. The support form is S2621(1) containment, the lower bound in S2621(2), and S2420(1).
Clause 3 with $d_{\mathrm{cut}}(\mu_0+1)=T_*$: $|L|2^{T_*}+(M-|L|)2^{T_*}=M2^{T_*}\le2^{b-3}$. The identity $U_T^H=A_T\cap\mathrm{Ov}_{\mu_0+1}(H)$ needs "at least $\mu_0+1$ flats"; an "exactly" reading fails at multiplicity $\mu_0+2$. S2486 and S2580 fix the "at least" convention for $H_{\mathrm{deep}}$, and the card's proof uses it.
Route 17's own size step (monotonicity of $2^d/D_k(d)$ for $d\ge2k$) does not cover small $d$; the card's case split replaces it, so the card's proof is what carries clause 2.

**After the verdicts.** Read the History of S3800, S3971 and S4031, and `attacks/round35-repair/referee-X4.md`, section S2622. X4 agrees on the closed form and the size step. Neither of the two S4031 repairs is in X4. No verdict changed. The History of S3801, S3805 and S3806 and the W2 notes were not opened, and no verdict rests on them.

## 5. Flags outside the batch

- `Ov` on the full web: no card defines $\mathrm{Ov}_m(H)$ for $H$; S2486 and S2580 define it only for $H_{\mathrm{deep}}$, and S2621 and S0041 do not mention it, yet S2622 and many later cards use it.
- S2621(2): the converse is sealed in sum form. Any card that applies it after bounding only the union $(A_T\cap U_{\le T_*})\cup U_T^H$ needs the support form and S2420(1), as here.
- Route 17 Theorem 3.1(2): the size step via monotonicity for $d\ge2k$ has no cover for $d<2k$, so cards citing that route alone for the step inherit a gap.
