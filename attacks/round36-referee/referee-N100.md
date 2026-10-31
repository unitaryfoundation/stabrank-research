# Referee N100

Cards S4062, S4064, S4066. Proof file `attacks/round35-repair/W3-D-note.md`, sections 2, 3, 4.

No History of a batch card and no referee file or author's report was opened. For cited cards (S2880, S3906, S3832 and others) I read past `## History`; those lines give verdicts on the cited cards, not on this batch.

## 1. Table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4062 | Minor | yes | S2880(3) with cover $Y$ gives $\delta N\le\lvert L\rvert D_k(T_*)$; $T_*=T(e_{\mathrm{sh}}+2)$ of S3906. Slip: S2880 is sealed for normalized nonzero coefficients; the route needs that only on $H_{\mathrm{deep}}$. |
| S4064 | Correct | yes | Monotonicity chain checks, needing "at least 3" in $\mathrm{Ov}_3$ (S2243). S3832 at $T_1=T_2=T_0$ gives clause 1. $M(M+1)/2\le M^2$ and $4+2\epsilon<5$ give clause 2. |
| S4066 | Minor | yes | $h_Y\le h_{Y\cap\Lambda_k}+h_{Y_{\mathrm{off}}}$; layer points of $Y$ lie on a triple; each triple costs $\lvert A_T\cap\Lambda_k\rvert$, bounded by S2820(3), S2821(3). Same normalization slip as S4062. |

## 2. Clauses that stand

Not needed: every card is Correct or Minor, and every clause stands.

## 3. `uses` corrections

- S4062: nothing listed is unused. Definitions only, both reached through S2880: S0001 for $\chi$; S2240 for $L$, $U_{\le T_*}$, $H_{\mathrm{deep}}$.
- S4064: nothing listed is unused. $\mathrm{Ov}_3$ is defined in S2243, reached through S3832, and the monotonicity step needs that definition. Optional: add S2243.
- S4066: nothing listed is unused. S2240 for the definitions, as in S4062.

## 4. Notes

**S4062.** $T_*\ge k$ holds even at $n=k$: $a_N=0$ and $\lceil5k/2\rceil-1\ge k$.
Checked $\Delta_3\subseteq Y$ by definition, so S2880(3) gives $N\le\lvert L\rvert D_k(T_*)+h_Y(k)$; with the hypothesis, $\delta N\le\lvert L\rvert D_k(T_*)$.
Rate: $e=e_{\mathrm{sh}}+2$ in S3906 gives exactly $T_*$; $D_k(d)\le(1+d)^k$; $N\ge(n/k)^k$; $n\ge2$ keeps $\log n>0$.
Repair, in one line. The sealed S4062 allows $c_l=0$ and arbitrary $c_l$ off $H_{\mathrm{deep}}$. S2342(1) normalizes only $H_{\mathrm{deep}}$, while S2880 as sealed reads as if all $c_l$ were normalized. Route 30 Theorem 1.1 assumes the normal form only on $H_{\mathrm{deep}}$ and uses nothing about other coefficients; a zero coefficient is never deep. So S2880(3) applies with $L$, $U$, $H_{\mathrm{deep}}$ unchanged.
I also reran the S2880 chain: deep edges lock at $\varpi^{-(e_{\mathrm{sh}}+2)}$, and pieces of dimension $>T_*$ clear S4170(3) at $a=a_N$, $e=e_{\mathrm{sh}}+2$.

**S4064.** $H^{(T_0)}\subseteq H^{(T)}$ and $U_{\le T}\subseteq U_{\le T_0}$ are immediate. $U_{\le T_0}\subseteq U^{\mathrm{pair}}_{T_0,T_0}$ gives the first inclusion. $H^{>T_0}_{\mathrm{deep}}=H^{(T_0)}$ and $T_0$ is S3832's $T_*$.
Clause 2: $M\ge1$ since $\Lambda_k\ne\emptyset$; $T_0=a_N+18$; the constant in $O$ does not depend on $T$, $E$ or the decomposition.
S4064 rests wholly on S3832, which is only `proved`, so I read `W2-C-note.md`, section S3832. The steps hold. Off $E=U^{\mathrm{pair}}\cup E_{\mathrm{ov}}$, $x$ avoids $\mathrm{Ov}_3$ and every dropped $A_P$, so $W(x)=\mathbf 1_{\Lambda_k}(x)$. Pieces have dimension $>T_*$ and valuation $\ge-4$, and S4170(3) has margin one. S2243's $\tilde g_P$ lives on all of $A_P$: with two ratio values, $v(c_2)\ge-4$.
$n\ge k$ is implicit: $a_N$ needs $N\ge1$.

**S4066.** $e_{\mathrm{sh}}=0$ gives $T_*=a_N-1+\lceil5k/2\rceil$, the threshold of S2880(3). $D_*\ge T_*$ is never used, which is harmless.
Any $x\in Y\cap\Lambda_k$ has a triple $T\subseteq T_{\mathrm{deep}}(x)$ with $x\in A_T\cap\Lambda_k$. Either $T\in\mathcal T_{\mathrm{lo}}$, or $x\in E_{\mathrm{hi}}$ because $x\notin U_{\le T_*}$.
$h_X(k)=\lvert X\rvert$ on the layer, by monomials of degree $k$. The first entry of the min is S2820(3). The second is the last inequality of S2821(3), with $c_k$ as sealed; I rechecked $\frac{m-1}2+\frac1m\le c_k$ for $1\le m\le k$, and at $r_1=k$ the count is 1.
At $V_{\mathrm{var}}=\emptyset$, $s_{\max}^{(k)}$ is an empty maximum. Reading it as $0$ makes the min equal to $1$, the true count. Normalization as in S4062.

Sanity tests of the sealed texts. Point decomposition: $\lvert L\rvert=N$, $Y=\emptyset$. Walsh decomposition: $L=\emptyset$, $Y=\mathbb F_2^n$, and $h_Y(k)=D_k(n)\ge N$. Case $n=k=2$: all pieces low. All consistent.

## 5. Flags outside the batch

- S2880: sealed for normalized coefficients with no restriction, while route 30 assumes $c_l\in\mathbb Q(i)^\times$ and the normal form on $H_{\mathrm{deep}}$ only; cards citing it with $c_l\in\mathbb Q(i)$ need that reading.
- S2880's Statement leaves $L$, $H$, $U_{\le T_*}$, $H_{\mathrm{sh}}$, $\mathrm{Ov}_3$, $T_{\mathrm{deep}}$, $a_N$ undefined; they come from S2240, S2243 and route 30 section 1.
- S3832 is `proved`, not `refereed`, so S4064 stays effectively `proved` until S3832 is refereed. My reading found no fault, but that was not a referee pass.
- `W2-C-note.md` S3832 and `W3-D-note.md` section 1 still name S0052; the step is S4170(3).
- S3832 and S4064 omit $n\ge k$, which $a_N$ needs.
