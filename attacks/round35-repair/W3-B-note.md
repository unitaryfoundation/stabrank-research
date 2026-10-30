# Round 35, W3-B note: proofs for S4041, S4043-S4047

Notation of S3797, S2880, S3883, S3887. Read, not run. $D_k(d)=\sum_{j\le k}\binom dj$ is non-decreasing in $d$. For $X,Y\subseteq\mathbb F_2^n$: $h_{X\cup Y}(k)\le h_X(k)+h_Y(k)$, $h_X(k)\le|X|$, and $h_X(k)=|X|$ for $X\subseteq\Lambda_k$ (route 30 Theorem 5.3; W2-K note, section 6). For a flat $B$, $h_B(k)\le D_k(\dim B)$ (S0047).

## 1. Slicing with the sector paid (S4041) {#sec-1}

This writes out the repair in `referee-X2.md`. Let $g:=g_{\mathrm{full},F}^{\mathrm{deep}}$, $a:=a_{\mathrm{full}}(F)$, $S:=F\cap\Lambda_k$.

**Expansion.** If $\rho=0$ then $g=0$; take the empty expansion. Let $\rho\ge1$. $V$ is spanned by the stabilizer states $\tau_l\mathbf 1_F$, so $L_S(V)$ has rank $\rho$ (S0100). It is finitely generated and torsion-free over the DVR $R=\mathbb Z[i]_{(\varpi)}$, so it is free. The finitely many rays of $\Sigma(V)$ generate it, so by Nakayama $\rho$ of them, $s_i=\sigma_i\mathbf 1_{B_i}$ with flats $B_i\subseteq F$, form an $R$-basis. By hypothesis $\varpi^{e_{\mathrm{sh}}}g\in L_V$, and $\varpi^aL_V\subseteq L_S(V)$ by definition of $a_{\max}$. So $g=\sum_{i\le\rho}b_is_i$ with $v_\varpi(b_i)\ge-(e_{\mathrm{sh}}+a)$.

**Split.** Let $I_{\mathrm{hi}}:=\{i:\dim B_i\ge\tau_a\}$ and $I_{\mathrm{lo}}$ the rest. For $i\in I_{\mathrm{hi}}$, $2(\dim B_i-a_N)/k\ge e_{\mathrm{sh}}+a+3$, so $\lceil2(\dim B_i-a_N)/k\rceil+v_\varpi(b_i)\ge3$.

**Closure.** As in W2-A note, section 11: $g\in\varpi^{-e_{\mathrm{sh}}}R$ puts the proper deep sum in $\varpi^{-e_{\mathrm{sh}}}R$ on $F\setminus U_{\le T_*}(F)$, and S2880 on $F$ gives $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ matching it off $E:=U_{\le T_*}(F)\cup\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$. Let $G$ be the sum of the shallow pieces with $\dim(A_l\cap F)>T_*$, the replaced proper deep pieces, and $\sum_{i\in I_{\mathrm{hi}}}b_is_i$. With $E':=E\cup\bigcup_{i\in I_{\mathrm{lo}}}B_i$, $G=\mathbf 1_S$ on $F\setminus E'$. Shallow and replaced pieces have dimension $\ge T_*+1=a_N+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$ and depth $\le e_{\mathrm{sh}}+2$, so they meet the hypothesis of S3783 at $a=a_N$; so do the pieces of $I_{\mathrm{hi}}$. If $S\subseteq E'$, then $|S|\le h_{E'}(k)$ at once. Otherwise S3783 gives $|S|\le h_{E'}(k)$, as $|S\setminus E'|\le\binom nk\le2^{a_N}$.

**Cost.** $h_{E'}(k)\le|L(F)|D_k(T_*)+\sum_{i\in I_{\mathrm{lo}}}D_k(\dim B_i)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)$. Each $\dim B_i\le\tau_a-1$, and $|I_{\mathrm{lo}}|\le\rho$. This is (1).

**Clause (2).** If $a\le2$ then $\tau_a-1=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil\le T_*$. $L(F)$ and $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ are disjoint since $d>T_*$, and $\rho\le|F_{\mathrm{full}}^{\mathrm{deep}}(F)|$, so $|L(F)|+\rho\le M$. $\square$

## 2. Trees (S4043, S4044) {#sec-2}

**S4043.** The leaves partition $\mathbb F_2^n$ (S2881(1) at each split), so $\binom nk=\sum_v|F_v\cap\Lambda_k|$. A low leaf has $|F_v\cap\Lambda_k|\le D_k(T_*)$ (S2420(1)). Sum with the hypothesis on regular leaves. If the last sum is $\le(1-\delta)\binom nk$, then $\delta\binom nk\le(|\mathcal L_{\mathrm{lo}}|+|\mathcal L_{\mathrm{reg}}|M)D_k(T_*)\le|\mathcal L_{\mathrm{term}}|MD_k(T_*)$, as $M\ge1$. $\square$

**S4044.** For $u\in\mathcal V$ set $W(u):=\sum_{v\ \text{in the subtree at}\ u}\big(MD_k(T_*)+|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_v)|+h_{\Delta_3^{\mathrm{out}}(F_v)}(k)\big)$. For every $u$, $\Delta_3(F_u)=\Delta_3^{\mathrm{in}}(F_u)\sqcup\Delta_3^{\mathrm{out}}(F_u)$ and $\Delta_3^{\mathrm{in}}(F_u)\subseteq\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)\cup\bigcup_{v\in C(u)}(F_v\cap\Lambda_k)$, so
$$h_{\Delta_3(F_u)}(k)\le h_{\Delta_3^{\mathrm{out}}(F_u)}(k)+|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)|+\sum_{v\in C(u)}|F_v\cap\Lambda_k|.\tag{$*$}$$
Induct from the leaves: for non-root $u$, the hypothesis and $(*)$ give $|F_u\cap\Lambda_k|\le W(u)$. At the root, S2880(3) gives $\binom nk\le|L|D_k(T_*)+h_{\Delta_3(H_{\mathrm{deep}})}(k)$, and $|L|\le M$; apply $(*)$ again. The total is $W(\mathrm{root})$, with $|\mathcal V|=B_{\mathrm{tot}}+1$. $\square$

## 3. Coordinate subcube (S4045) {#sec-3}

On $\mathcal Q=\mathbb F_2^S\times\{0\}$, weight in $\mathbb F_2^n$ is weight in $\mathbb F_2^S$, so $|\mathcal Q\cap\Lambda_k|=\binom{n_{\mathcal Q}}k$. S4041(2) and the hypothesis give $\delta\binom{n_{\mathcal Q}}k\le(|L(\mathcal Q)|+\rho)D_k(T_*)$, and $|L(\mathcal Q)|+\rho\le M$.

For the rate: $n_{\mathcal Q}\ge k$ gives $\binom{n_{\mathcal Q}}k\ge(n_{\mathcal Q}/k)^k\ge n^{2+\epsilon_0}/k^k$. With $e_{\mathrm{sh}}=0$, $T_*=a_N-1+\lceil5k/2\rceil=O_k(\log n)$, so $D_k(T_*)=O_k((\log n)^k)$. $\square$

## 4. Three regimes and the cascade (S4046, S4047, and E against S4006, S4007) {#sec-4}

**S4046.** S4041(2) at $F=\mathcal Q$ gives $\binom{n_{\mathcal Q}}k\le(|L(\mathcal Q)|+\rho)D_k(T_*)+h_{\Delta_3}(k)$. The rest is W2-K's proof of S4006: $h_{\Delta_3}(k)\le|\Delta_3^{\mathrm{in}}|+h_{\Delta_3^{\mathrm{out}}}(k)$; by S3797, $\Delta_3\subseteq\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q))\setminus U_{\le T_*}(\mathcal Q)$, so $\Delta_3^{\mathrm{in}}\subseteq\mathrm{Ov}_3(\mathcal F)\cap\Lambda_k$, and the partition of S3993 splits it into three parts, the first two inside the cone and shift sets. $\square$

**S4047.** As W2-K's proof of S4007 (note, section 6), with S4046 for S4006: $\binom{n_R}k\le(|L(\mathcal Q_R)|+\rho)D_k(T_*)+(1-\delta_0)\binom{n_R}k$, and $|L(\mathcal Q_R)|+\rho\le M$. The size estimates are unchanged. $\square$

**Example E against S4006.** X2's Example E: $k=2$, $n=12$, $e_{\mathrm{sh}}=0$, $a_N=7$, $T_*=11$, all 4096 characters, $\mathcal Q=\mathbb F_2^{12}$, $a_{\mathrm{full}}=0$. Then $n_{\mathcal Q}=12>11$, $12\ge9$, $g=\mathbf 1_{\Lambda_2}\in R$. $F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q)=\emptyset$ and $L(\mathcal Q)=\emptyset$, so every term on the right of S4006 is 0, and the left is 66.

**Example E against S4007.** Same data, $\delta_0=1/4$. In S3997 at step 0: $n_0=12>T_*$; $g^H=\mathbf 1_{\Lambda_2}\not\equiv0$, so $D_0=\emptyset$; there is no proper piece, so the cascade stops at $R=0$. The hypotheses of S4007 hold, the rest display reading $0\le33$. The first conclusion reads $0\ge\frac{66}4$.

The same scheme works at $k=3$, $n=19$ (X2, attempt 2): 969 on the left of S4006.

## 5. Changed steps in S3744, S3875 {#sec-5}

**S3744.** In `succ-13-15-note.md`, section S3744, only the paragraph *Slicing* changes. By S4041(2) with $F=\mathcal Q$ (hypothesis 1), $N\le(|L(\mathcal Q)|+\rho)D_k(T_*)+h_\Delta(k)$. As there, $h_\Delta(k)\le|\mathcal C|+|\mathcal N|+h_{\Delta\setminus\Lambda_k}(k)$, so $N\le(|L(\mathcal Q)|+\rho)D_k(T_*)+\delta_0N+(1-2\delta_0)N$. Hence $MD_k(T_*)\ge(|L(\mathcal Q)|+\rho)D_k(T_*)\ge\delta_0N$. The free-cone count and the size of $N$ are unchanged.

**S3875.** The full sector of $F_q$ is $\{l_{1,q},l_{2,q}\}$, so $\rho\le2$, and $\dim F_q>T_*$. S3881(i) gives $h_{F_q\cap\Lambda_k}(k)\le|L(F_q)|D_k(T_*)+h_{\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_q))\setminus U_{\le T_*}(F_q)}(k)$. The last set is empty, by the overlap argument of the card's Description. Sum over $q$ by subadditivity. This is the argument of W2-E note, section 7, second paragraph, with S3881 in place of the threshold of S2883(2).
