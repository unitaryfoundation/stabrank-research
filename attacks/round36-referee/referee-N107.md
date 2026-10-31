# Referee batch N107: S3401, S3402, S3403

Proof pointer for all three: `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`. Verdicts written before any History or referee file was opened. No scripts run.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3401 | Minor | yes | All clauses check. "15 Class II profiles in S3400" is route Table 1; S3400 seals 9. Script for $(1,1,1,1,2,2,2)$ covers only subsets with the all-ones row; repaired, and proved by hand for all subsets. |
| S3402 | Minor | yes | Clauses 1, 3 check. $A_{M-1}$ is undefined and the proof gives the character identity, not $L_{\rm char}$ membership; membership follows at once from $(w_0)_{l_*}\ne 0$. |
| S3403 | Minor | yes | All three clauses check. The hypothesis writes $2^{\epsilon_0}c'=\varpi^{2\epsilon_0}c'$, false as an equality since $2=-i\varpi^2$; the proof reads it as membership up to a unit. |

## 2. Clauses that stand

Not needed: all three cards hold as sealed after the repairs in section 4.

## 3. `uses` corrections

- S3401: remove S0544 (never invoked; no Smith exponent $s_{\mathbb R}$ is used). Add S0100 ($L_V$, $R$, $\varpi$ are not defined on the card; S0100 is only `related`). S3400 supplies only the names of the nine Class II profiles: no step rests on its enumeration, realisability or script. It is `stated`, so it caps S3401's effective status; moving it to `related` would need "Class II" spelt out, which the coordinator can decide.
- S3402: none. S2162 gives $L_{\rm char}$ (definition at `attacks/round30-structure/25-single-flat-thin-cells.md` line 67), S2462 gives the fibre frame.
- S3403: add S0100 ($R$, $\varpi$). S2462 and S3402 are both invoked.

## 4. Notes

**S3401.**
1. Clauses 1-2: subtracting a column gives $2^{n-1}\mid\det$; the order-6 maximum is $160$ (Williamson 1946; Ehlich-Wojtas $(2n-2)(n-2)^{(n-2)/2}=160$). $(m_l)/32$ is a nonzero integer multiple of primitive $w_0$.
2. Slip: S3400 as sealed lists 9 Class II orbits, 8 with max $\ge 3$. The "15" is route Table 1, which also labels 6 non-realisable rows Class II; 14 of those 15 have max $\ge 3$ (checked row by row). Repair: name the table, or read "8 of the 9".
3. Profile $(1,1,1,1,2,2,2)$: route and script take subsets with the all-ones row and one signed representative; sealed $M_0$ is any rank-6 row set. Two-line repair: multiply columns by a row of $M_0$, which makes it all-ones and keeps $|{\rm minors}|$ and the profile, and the signed sum-zero representative is unique up to $\mathrm{Sym}_7$ and sign.
4. Independent hand proof. Up to column signs and row sign, $Q_{w_0}$ is $v(u,d)=b+2(e_u-e_d)$, $u\in[4]$, $d\in[3]$, $b=(-1^4;1^3)$: from $A=-2B$ with $A=\sum_Us$, $B=\sum_Ds$ forcing $B=\pm1$, which gives $|Q_{w_0}|=12$. These are the edges of $K_{4,3}$. A cycle in six edges gives an alternating row relation, so rank 6 means spanning tree.
5. For a tree and a unit column $l$: $M_l=2X_l+\mathbf 1b_l^T$ with $X_l$ unimodular, and $X_ly=\mathbf 1$ has $y=0$ on $U$, $y=-1$ on $D$. The determinant lemma gives $|\det M_l|=2^6|1+\tfrac12(-3)|=32$. So $k=1$. For a 2-column, $y=1$ on $U$, $0$ on $D$, giving $64$, consistent.
6. Clause 4: $B\equiv J\pmod 2$ has rank 1 mod 2, so $v_2(d_2),\dots,v_2(d_6)\ge1$ and they sum to 5, so $\mathrm{snf}_2=(0,1,1,1,1,1)$. $2B^{-1}=\pm\mathrm{adj}(B)/16$ is integral.
7. The displayed equivalence is a tautology. The content is the label $\epsilon_0=1$, i.e. $2c'\in R^7$, which holds: $M_{0,-l_*}c'_{\ne l_*}=(t(y_i))_i\in R^6$ since $M_0w_0=0$ and $\tau_l(y)=(-1)^{q_l(y)}$ on $K$. Only the six rows are used, so the card's silence on $\mathrm{rank}\,N^{\mathbb R}_{F_0}$ costs nothing.

**S3402.**
1. Clause 1: $y=0$ gives $\sum(w_0)_l=0$; $1-2q_l$ gives the integer law; $\gcd=1$ and $|I_{\rm odd}|\equiv\sum(w_0)_l\pmod 2$ give even and $\ge2$. Checks.
2. Clause 2, slip: $A_{M-1}$ is not defined on the card or in the route, and "Immediate" proves only the character identity. Repair: $A_{M-1}:=N^{\mathbb R}_{F_0}$ minus column $l_*$. Since $(w_0)_{l_*}\ne0$, column $l_*$ lies in the $\mathbb Q$-column span, so it is in $\mathcal C(Q)$, and $c=-(w_0)_{l_*}^{-1}(w_0)_{l\ne l_*}$ maps to it.
3. If $l_*$ is the constant column, renormalise by another reference column; the identity survives because $|I_{\rm odd}\setminus\{l_*\}|$ is odd.
4. Clause 3: $\tau_l(x_a)\equiv i^{a_l}\pmod 2$ gives the parity criterion. $S(x_a+y)-S(x_a)=-2\sum(w_0)_l\tau_l(x_a)\tilde q_{a,l}(y)$ gives the mod-4 criterion in both directions. The clause does not use the nullvector hypothesis.
5. The hypothesis has $q_l:K\to\mathbb F_2$, while clause 3 needs $q_l$ and $B_{q_l}$ on $A$; read from the S2462 frame, which is in `uses`.

**S3403.**
1. Hypothesis, slip: read "$2^{\epsilon_0}c'\in R^M$, equivalently $\varpi^{2\epsilon_0}c'\in R^M$". The route's proof uses $2^{\epsilon_0}=(-i)^{\epsilon_0}\varpi^{2\epsilon_0}$ correctly. Read literally the hypothesis is only stronger, so the conclusions hold either way.
2. Clause 1: $t'(0)=t(0)\in R$ since $S(0)=0$; $\tau_l(x)-1\in\{0,-2,\pm i-1\}\subset\varpi R$; so $2^{\epsilon_0}t'(x)\in\varpi R$. Subtraction from $t(x)\in R$ needs $2\epsilon_0-1\ge0$. Checks.
3. Clause 2: S2462(1) gives differences in $\{0,\pm2\tau_l(x_a)\}\subset2R$; subtraction needs $2\epsilon_0-2\ge0$. Checks.
4. Clause 3 is not in Lemma 4.1 but in the proof of Theorem 5.2 (route lines 196-202), as the card's sketch says. On $F_a$ all $\ell_l$ are constant, so $J_0$ terms are real and $J_1$ terms imaginary; the triangle inequality finishes. Checks.
5. Test: $M=2$, $A=\mathbb F_2$, $\tau_2=i^x$, $w_0=(1,-1)$, $l_*=1$. Then $c'=(0,t(0))$ and $\varpi\alpha S(1)\in R$ directly.

## 5. Flags outside the batch

- S3400 is `stated`, so S3401 and users show that status although S3401's proof needs only the profile list.
- S3400(1): `scripts/r32_08_corank1_m7_m8_check.py` takes the 21 profiles as input and enumerates nothing over $\binom{63}{5}$, so "exactly 21" has no runnable evidence there.
- S3400(2): the script checks $\mathbb F_2^3$ only; the "$\mathbb F_2^4$ via 2-plane compatibility" step is not in it, and the route's all-$m$ argument (Theorem 1.1 proof) is unfinished and leans on it.
- S3400 sealed text and route Table 1 disagree on the size of Class II (9 versus 15).
- Route 08 Theorem 5.2(2): "$\varpi^5\alpha\in R\subset\varpi^6R$" is false as written; check S3405.
