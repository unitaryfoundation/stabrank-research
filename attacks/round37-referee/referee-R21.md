# Referee R21 (round 37): S3976, S3978, S3986

Verdicts were written before any History, referee file or author report was opened. The only files read for the proofs are the pointer `attacks/round35-repair/W2-J-note.md` and the cards S3970, S3971, S2342, S2621, S2620, S4090, S0041 (and S2240, S2400 for notation).

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3976 | Correct | yes | $g_S^H=g_{T''}^H-g_P^H=0$ on $A_{T''}$; $S\neq\emptyset$; S3971(2) gives size and rank; $\tau_l(x)\in\mu_4\subset R^\times$ and residue field $\mathbb F_2$ give parity at one point. |
| S3978 | Correct | yes | Off $U$ only $T$ is active, S3971(3) gives two terms, strict valuations force equal depths, $\tau_{l_1}+\tau_{l_2}\in\varpi^3R$ forces $0$ by (F), then unit division. $l_1=l_2$ is vacuous. |
| S3986 | Correct | yes | Cells partition $\Lambda_k\setminus U$ by $T(x)=\{l\in H:x\in A_l\}$; $g_{T_{\mathrm{red}}}^H=1$ on $\Omega_T^\circ$; S4090(1) and $D_k$ monotone bound each part. $\mu_0$ only splits the sum. |

## 2. Clauses that stand

Not needed: all three cards are Correct.

## 3. `uses` corrections

- S3976: none. S3970 and S3971 are both invoked. The value $\tau_l(x)\in\mu_4$ comes through S3970 from S2620.
- S3978: none to the graph. S2342, S3970, S3971 are all invoked. $C_T^{\mathrm{deep}}$ for general $T$ is not defined in any listed card (see note). Do not add S2344: it is refuted.
- S3986: none. S2621, S3970, S3971, S4090 are all invoked. The prose in the card's Description and in note Section 7 says S2420(1), and should read S4090(1); S2420 is refuted on another clause, and its clause 1 is verbatim S4090(1).

## 4. Notes

**S3976.** Take $T=T''$, $F=A_{T''}$ in S3970; $A_{T''}\subseteq A_P$ since $P\subseteq T''$, so both $g$ vanish on $F$ and $S$ is local phantom on $F$, non-empty as $P\subsetneq T''$. S3971(2): singletons do not vanish ($c_l\ne0$, $|\tau_l|=1$), and $\sum_{l\in S}c_l\tau_l|_F=0$ has all coefficients non-zero, so $\rho_S(F)\le|S|-1$. Parity: with $e=e_{\max}(S)$, $\varpi^e c_l\tau_l(x)$ is a unit for $l\in S_{\max}$ and lies in $\varpi R$ otherwise; every unit is $1$ modulo $\varpi$, so $|S_{\max}|\equiv0$. The only input to attack is $\tau_l(x)\in\mu_4$, which S2620 states. Tested on $T''=\{a,b,a',b'\}$ with cancelling pairs: $S=\{a',b'\}$, $|S_{\max}|=2$.

**S3978.** Definition used: $C_T^{\mathrm{deep}}:=A_T\setminus\bigcup_{l\in H_{\mathrm{deep}}\setminus T}A_l$, as written in S3950 and S4151, and extending the 1-cell of S2240(2). The sealed text borrows the symbol from S2342 (2-cells) without a definition; the note's "active deep indices at $x$ are exactly $T$" fixes the meaning, so this is notation, not a gap.

Steps checked at $x$ in the cell: $t_{\mathrm{deep}}(x)=g_T^H(x)$ by definition of the cell and the zero of $\mathbf 1_{A_l}$ off $A_l$; S3971(3) with $F=A_T$ removes the $P_j$. Normalization replaces $(c_l,\tau_l)$ by $(\omega_l^{-1}c_l,\omega_l\tau_l)$, which preserves each product, hence every $g_S^H$, each phantom condition and $e_l$. Unequal depths: valuation $-\max\le-(e_{\mathrm{sh}}+1)$, outside $\varpi^{-e_{\mathrm{sh}}}R$. Equal depth $e\ge e_{\mathrm{sh}}+3$: $\varpi^e\cdot$ gives $\tau_{l_1}+\tau_{l_2}+\varpi^3(r_{l_1}\tau_{l_1}+r_{l_2}\tau_{l_2})\in\varpi^{e-e_{\mathrm{sh}}}R\subseteq\varpi^3R$. (F) holds: $1+\zeta$ has valuation $2,\infty,1,1$ for $\zeta=1,-1,i,-i$. Then $(c_{l_1}-c_{l_2})\tau_{l_1}(x)=g_T^H(x)$, and non-emptiness supplies the point for the last clause.

If $l_1=l_2$ is allowed in the sealed set notation, the cell is empty: the single term has valuation $\le-(e_{\mathrm{sh}}+3)$, so the card is vacuous there. The premise $t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ is part of the S2342 setting and is S2240(1) for an exact decomposition. Description's example ($n=5$, $k=2$, $T_*=2$, $e_{\mathrm{sh}}=0$) re-derived: the two pieces sum to $(1-i)\mathbf 1_{A\cap\{x_1=0\}}$, the shallow piece cancels it, and $e=1<3$, so the hypothesis excludes it.

**S3986.** For $x\in\Lambda_k\setminus U_{\le T_*}$ no piece of $L$ contains $x$, so $1=\sum_{l\in T(x)}c_l\tau_l(x)$, $T(x)\ne\emptyset$, and $T(x)$ is the only $T$ with $x\in C_T^H$. So $\Lambda_k\setminus U_{\le T_*}=\bigsqcup_{T\text{ active}}\Omega_T^\circ$. For $x\in\Omega_T^\circ$, S3971(3) with $F=A_T$ gives $g_{T_{\mathrm{red}}}^H(x)=1\ne0=g_\emptyset^H$, so $|T_{\mathrm{red}}|\ge1$, for every family, as S3970 reads it. $|\Lambda_k\cap U_{\le T_*}|\le\sum_{l\in L}D_k(\dim A_l)\le|L|D_k(T_*)$; $\Omega_T^\circ\subseteq F_*(T)\cap\Lambda_k$ and $F_*(T)$ is a non-empty flat, so S4090(1) applies. $\binom nk=|\Lambda_k|$ by S0041. Keeping $|\Omega_T^\circ|$ for $|T_{\mathrm{red}}|>\mu_0$ is the sum split, so any $\mu_0$ works. Tested on $\mathbf 1_{\Lambda_1}=\frac12(1-(-1)^{x_1+x_2})$, $n=2$, $T_*=0$: $T$ is both pieces, no phantom, $2\le2$ for $\mu_0=1$ and $\mu_0=2$.

## 5. Flags outside the batch

- `attacks/round35-repair/W2-J-note.md` Section 5 (S3982) also cites S2420(1); it should read S4090(1), and S3986's Description the same.
- $C_T^{\mathrm{deep}}$ for general $T$ has no definition card. S2344, the older definition, is refuted; S3950 and S4151 define it only inside their own settings.
- S2342 Part 2 cites S2241, which is not in its `uses` (reached only through S2242). S3978 does not rely on that step.
