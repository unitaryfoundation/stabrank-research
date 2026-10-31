# Referee N108

Batch: S3601, S3603, S3604, S3607. Proof file: `attacks/round33-xenon/01-hword-dictionaries.md`, Sections 1-5. Verdicts were reached from the Statement, `uses` and proof pointer, before any History or referee file was read. No History or referee file was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3601 | Correct | yes | Entries of rescaled stabilizer states lie in $\mathbb Z[i]$; solve over $K=\mathbb Q(i,\sqrt2)$ and compare $\{1,\sqrt2\}$-components. The spanning-number clause is then immediate from S0001 and S0300. |
| S3603 | Correct | yes | Functional with kernel $H_i$ applied in position $j$ gives an identity with at most $R_k-$killed words; pigeonhole over $t$ hyperplanes gives the rest. All clauses rechecked, including the $\gamma$ limit and $t=6$. |
| S3604 | Correct | yes | $W_1=2$; floor gives $W_k\ge k+1$; $k+1\le6$ distinct-slope powers span $\mathrm{Sym}^k$. Numerics $1.431$, $0.263$, $0.517$ rechecked. |
| S3607 | Correct | yes | $\Phi$ on first factor gives $W_{k+j-1}\le cW_k$; two letters give $W_j\le2c$. The $c_T$ clause is not in the route's lemma but is one line from S3600, which is in `uses`. |

## 2. Clauses that stand

Not applicable: every card is Correct, so every clause stands.

## 3. `uses` corrections

- S3601: S0002 is listed but not invoked by the proof of the sealed Statement. It appears only in Remark (i) and the Description, and the Statement never mentions cat states. Optional removal; harmless, since it is a definition. Nothing is missing.
- S3603: none.
- S3604: none. S0005, S0010, S0011 appear only in the Description's comparison, not in the proof.
- S3607: none.

## 4. Notes

**S3601.** Checked: $\omega^{2m}=i^m$ and $\omega^{2m+1}=\omega i^m$ give $T^{\otimes n}=E_n+\omega O_n$. Stabilizer entries are a common scalar times values in $\{0,\pm1,\pm i\}$ (S0001 Description), and span ignores scalars. Ranks do not change under field extension, so the system is solvable over $K$. With $\omega=\sqrt2\,(1+i)/2$ and $\sqrt2\notin\mathbb Q(i)$, components give $\sum_j a_j\phi_j=E_n$ and $\sum_j b_j\phi_j=\tfrac{1+i}2O_n$. Consequence: $T^{\otimes n}=\sum_{i\le r}c_i\phi_i$ forces $\Pi_n\subseteq\mathrm{span}(\phi_i)$, and conversely, so $\chi=S(\Pi_n)$. "Two-dimensional" needs $n\ge1$, implicit: $E_n,O_n$ are nonzero with disjoint supports. Small cases $n=1,2$ agree ($S=2$, with $E_2,O_2$ stabilizer). Remark (i) ($K_0=XS^\dagger$) and $Z^{\otimes n}$ as conjugation also check, though neither is sealed.

**S3603.** Checked: $f_i$ exists since $v\notin H_i$; a word's $j$-th letter is unique up to scalar (a rank-one tensor factorizes uniquely), so "lies in $H_i$" is well defined for $m>1$. Survivors are length-$(k-1)$ words with letters in $L(V)$, merging only helps, and $k=2$ gives letters. Pigeonhole: each word has its $j$-th letter in some $H_i$, so some $H_i$ kills at least $\lceil R_k/t\rceil$. Since $R_{k-1},R_k$ are integers, $R_{k-1}\le R_k-\lceil R_k/t\rceil$ and $R_k\ge\frac t{t-1}R_{k-1}$ are equivalent, so the "i.e." is exact. Iterating, $R_k\ge(\frac t{t-1})^{k-1}R_1$ gives the $\gamma$ bound. Edge case $t=1$: every letter lies in $H_1\not\ni v$, so all $R_k=\infty$ and the $k$-clause is vacuous; the $\gamma$ clause reads $\infty\ge\infty$. For $t=6$: slope of $u$ is $\omega$, not among $0,\infty,\pm1,\pm i$, so $u\notin H_i$. The Description's chain $W_7\ge12$, $W_8\ge15$, $W_9\ge18$, $W_{10}\ge22$ from $W_6\ge10$ checks arithmetically.

**S3604.** Checked: on weight classes $d^{\otimes k}$ has coordinates $(1,s,\dots,s^k)$, and slope $\infty$ is the last basis vector, so any $k+1$ distinct slopes give an invertible matrix (Vandermonde, expanding along that row for $\infty$). Hence $W_k\le k+1$ for $k\le5$. $\log_2(6/5)=0.26303\ge0.263$ and $\log_2(6)/5=0.51699\le0.517$, so the sealed interval is valid as rounded. $\rho\le W_5^{1/5}$ from the infimum in S3600. Direct check $W_2\ge3$: $u\otimes u=\alpha\,a\otimes b+\beta\,c\otimes d$ has rank one, forcing $a\propto c$ or $b\propto d$, hence $u$ a letter, contradiction.

**S3607.** Checked: $(\Phi\otimes\mathrm{id})u^{\otimes k}=u^{\otimes(k+j-1)}$; each $\Phi(w_1)$ has word rank at most $c$ whatever scalar the letter carries; a zero image only helps. $W_{1+l(j-1)}\le2c^l$ and existence of the limit (S3600) give $\rho\le c^{1/(j-1)}$, with $j\ge2$ from S3606. The clause $c_T\le\log_2(c)/(j-1)$ is $c_T\le\log_2\rho$ from S3600, which the route has in Section 1, not in the lemma. Converse: $u=\alpha d+\beta d'$ gives $u^{\otimes j}\in\mathrm{span}(\Phi(d),\Phi(d'))$, so $W_j\le2c$; integrality gives the ceiling.

## 5. Flags outside the batch

- S3608 needs $W_6\ge10$ (S3605), an external computation not re-run in this repository; the route says the brute-force re-check of the 8-word case is pending. Not chased.
