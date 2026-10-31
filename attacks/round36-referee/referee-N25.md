# Referee N25 (round 36, new cards S4090, S4091, S4092)

Date 2026-10-30. Verdicts below were written before `referee-N02.md` was opened. That file is also a proof pointer of all three cards, so it is checked afterwards, in section 6, and only there.

Read before verdict: the three cards (Statement, Description), route `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md` Lemma 1.1, Theorems 2.1, 3.1, `attacks/round36-referee/Z2-note.md` sections 1-2, cards S0041, S0100, S2100, S2142, S2240, S2620, and `attacks/round30-structure/22-cell-closure.md` sections 1.1, 1.3 for the definition of $s$. `Z2-report.md` was not opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4090 | Correct | yes | RREF and the union bound prove both displays; $\min(d,T_*)$ is what the route's own first sentence gives; $T\ne\emptyset$ gives $|L|+|H'\setminus T|<M$, so the "in particular" is strict. |
| S4091 | Correct | yes | Clauses 1-2 re-derived from atoms and Reed-Muller distance. (3a) is the definition of $a_{\max}$. (3b) follows from $\mu_4$ nonsingular submatrices. The $T_*\ge k$ range gap in S2240 closes in one line. |
| S4092 | Correct | yes | Sentence 1 and clause 2 hold by a full count, with no overlap hypothesis. Z2-note section 2 proves the second sentence by strong downward induction; all three cases checked. Closed form equals the recursion. |

## 2. Clauses that stand

Not applicable: all three cards are Correct.

## 3. `uses` corrections

- S4090: none. S0041 is the only card needed.
- S4091: add S2620. Sealed S2142 does not state the atom-indicator degree (only its Description does); S2620(2) states it, and S2620 uses only S0001, so there is no cycle. The step is also proved inline, so the verdict does not depend on this edge. S2240 is invoked outside its sealed range ($T_*\ge k$), so its edge is a citation of the argument, not of the sealed text; the coordinator may move it to `related` with no loss.
- S4092: none. S0041, S2100 (definition of $s$), S2620(2), S4090(1), S4091(2), (3b) are all invoked, and nothing else is.

## 4. Notes

**S4090.** Clause 1: pivots of an RREF basis of $U$ give a bijection $\pi_I|_A$; $k>d$ gives $D_k(d)=2^d$ and the bound is trivial; $d=0$ and $k=0$ are fine. Clause 2: $A_T\setminus\Omega_T^{\mathrm{out}}$ is the union of $A_T\cap\Lambda_k$, $A_T\cap A_l$ ($l\in L$), of dimension $\le\min(d,T_*)$, and $A_T\cap A_l$ ($l\in H'\setminus T$). Empty intersections cost $0\le2^{d_{\mathrm{cut}}}$ under any convention for $\dim\emptyset$. The sets $T$, $L$, $H'\setminus T$ are disjoint in $[M]$, so $|L|+|H'\setminus T|\le M-1$; then $D_k(d)\le2^{d-C-1}$ and the remainder is $<M2^{\max(T_*,d_{\mathrm{cut}})}\le2^{d-C-1}$. The closure hypothesis on $T$ is not used.

**S4091.** Clause 1: $(a,b)\mapsto\omega i^a(-1)^b$ is a bijection $\mathbb F_2^2\to\mu_4$, so an atom is $\prod_{l\in I(T)}(1+\lambda_l+a_l)(1+q_l+b_l)$. The affine product is the indicator of an empty flat or one of codimension $r_\lambda(T)$, hence degree $\le r_\lambda(T)$. Off the puncture only pieces of $T$ among $L\cup H_{\mathrm{deep}}$ are active, so $g=\mathbf 1_{\Lambda_k}-t_{\mathrm{sh}}^H\in\varpi^{-e_{\mathrm{sh}}}R$; this needs neither $T_*\ge k$ nor S0052. Real case: either reading of "common unit" (a constant or a function) gives $\le2\rho_T$, the second through relative phases and $\mu_4$-invariance of $\varpi^{-e_{\mathrm{sh}}}R$. Clause 2: if $\deg$ exceeds $d$ the hypothesis makes the puncture empty, and clause 1 finishes. (3a): $L_S(V_T)$ has full rank in $V_T$ and $R$ is a DVR, so $\varpi^{a_{\max}}L_{V_T}\subseteq L_S(V_T)$. (3b): with $N'$ a nonsingular $\rho\times\rho$ row-submatrix, $\varpi^{v(d_\rho(N'))}N'^{-1}$ is integral, and $s(\rho)$ is the maximum of $v(d_\rho)$ over $\mu_4$ matrices (route 22, Lemma 1.4). Uniqueness of the expansion gives the last sentence, with $s(1)=0$ as a check.

**S4092.** Closed form: $(a+1)b-a(b+1)=b-a=2m$ with $a=\mu_0-m$, $b=\mu_0+m$, so the step is $3m+\lceil\log_2M\rceil+1$; $d_{\mathrm{cut}}(m)$ is an integer since the two factors have odd sum. Sentence 1: for $l\in H_{\mathrm{deep}}\setminus T$ with $F=A_T\cap A_l\ne\emptyset$, the closure of $T\cup\{l\}$ is flat-closed, proper, with flat $F$; the count $(M-m)2^{d_{\mathrm{cut}}(m+1)}$ uses $T_*\le d_{\mathrm{cut}}(m+1)$. Clause 2: the same with $W=H$; a flat $F$ missing $A_T\setminus U_{\le T_*}$ adds nothing beyond $A_T\cap U_{\le T_*}$, which is why the hypothesis may be restricted. Then $|A_T\setminus\Omega|<2^{d-3m-1}+2^{d-3m-2}<2^{d-3m}$, and $B_T,P_T^{\ne0}$ vanish on $\Omega$. Note section 2: the case $|\bar T|>\mu_0$ needs $|L|\ge1$, which $A_T\ne\emptyset$ gives. Absorbing remark: coefficient-$0$ pieces on flats of dimension $\le T_*$ keep the sum exact and go into $L$, and $d_{\mathrm{cut}}$ then uses the larger $M$. Smoke test $\mu_0=1$: the band is empty, and a large deep flat has a point off $U_{\le T_*}$ where $c_l\tau_l$ is integral, a contradiction.

## 5. Flags outside the batch

- S2100: the sealed Statement never defines $s$; the definition is only in route 22, Lemma 1.4. S4091 and S4092 rest on that definition.
- S2240: clause 1 holds for every $T_*\ge0$, and the sealed $T_*\ge k$ is not needed there.
- S2142: atom-degree bound is in the Description, not the sealed text; S2620(2) is the sealed form, so users citing S2142 for atoms should cite S2620.

## 6. Check of the pointer `referee-N02.md` (after verdicts)

Opened only after the verdicts above were on disk. No verdict changed. I read this file as a proof pointer and as a source of test cases; nothing in the verdicts rests on it.

- S4090: its section 2 lists exactly the sealed text. Its $n=6$, $k=1$, $T_*=4$ decomposition satisfies the corrected display: $0\ge16-5-16-0$.
- S4091: its corrected clause 3 is the sealed (3a), (3b). Its sketch, a nonsingular row-submatrix of the atom matrix, is the argument in section 4. Its $n=8$ example agrees with (3b): depth $2\le0+s(2)=2$, attained.
- S4092: its two conditions on the "in particular" are the sealed $\bar s$ and band hypothesis. Its $n=13$, $\mu_0=2$ example now fails the hypothesis, since $v_\varpi(\frac12)=-2$ lies in the band $[-2,-1]$; so does its band warning, whose third piece has valuation $-2$. Neither contradicts the card. Its base-case note ($|T'|>\mu_0$, non-closed $T$) is what Z2-note section 2 handles in its first and third cases.
- Same flags as mine: S2240 range, S2142 atom degrees. New here: S2620 as the sealed source for atom degrees.
