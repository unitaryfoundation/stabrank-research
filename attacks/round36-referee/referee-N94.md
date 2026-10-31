# Referee N94 (round 36): S4043, S4044, S4045, S4046

Verdicts were written before reading any History or other referee file. Proof pointers: `attacks/round35-repair/W3-B-note.md` sections 2, 3, 4 and `attacks/round35-repair/W2-K-note.md` section 6. Read, not run.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4043 | Correct | yes | Leaves partition by S4160(1), low leaves cost $D_k(T_*)$ by S4090(1) and monotonicity, regular leaves by hypothesis; $M\ge1$ and $|\mathcal L_{\mathrm{term}}|\ge1$ give the last line. |
| S4044 | Correct | yes | $(*)$ checked; induction from the leaves gives $|F_u\cap\Lambda_k|\le W(u)$; S2880(3) at the root with $|L|\le M$ gives $W(\mathrm{root})$, and $|\mathcal V|=B_{\mathrm{tot}}+1$. |
| S4045 | Correct | yes | $|\mathcal Q\cap\Lambda_k|=\binom{n_{\mathcal Q}}k$, S4041(2) plus the hypothesis give both inequalities; rate needs only $n_{\mathcal Q}>T_*\ge k$ and $T_*=O_k(\log n)$. |
| S4046 | Correct | yes | S4041(2) at $\mathcal Q$, subadditivity, $\Delta_3\subseteq\mathrm{Ov}_3$ by definition, and the S3993 partition. S2883(2) of the older proof is not needed. |

## 2. Clauses that stand

All clauses of all four cards stand; every verdict is Correct.

## 3. `uses` corrections

- S4043: none. All of S0001, S3797, S3887, S4090, S4160 are reached, S3887 and S3797 for setting and notation only.
- S4044: S0047 is listed but not invoked as a lemma. Only the symbol $h_X(k)$ comes from it; subadditivity on arbitrary sets is the one-line fact in W2-K note, section 6. Removal is harmless. Nothing missing.
- S4045: none. S0004 and S0001 serve only the "in particular" ($D^n_k$, $\chi$); S4090 only the symbol $D_k$. S0623 is in the Description only and rightly not in `uses`.
- S4046: S0047 as for S4044. S3992 is reached through S3993 for the symbols $\Lambda_k^{(m)}$; no change needed.

## 4. Notes

**S4043.** The setting is S3887's: root $\mathbb F_2^n$, each split a proper non-empty subflat with its telescoping cosets. S4160(1) at each split gives $F_u=A_*(u)\sqcup\bigsqcup_jF_j$, so by induction the leaves partition $\mathbb F_2^n$ and $\binom nk=\sum_v|F_v\cap\Lambda_k|$; the choice of $T_u$ plays no role. Low leaf: $|F_v\cap\Lambda_k|\le D_k(\dim F_v)\le D_k(T_*)$. Last line: $\delta\binom nk\le(|\mathcal L_{\mathrm{lo}}|+|\mathcal L_{\mathrm{reg}}|M)D_k(T_*)\le|\mathcal L_{\mathrm{term}}|MD_k(T_*)$; $M\ge1$ because $n\ge k$ makes the target non-zero. Edge cases checked: the root alone as a leaf; $\mathcal L_{\mathrm{reg}}=\emptyset$, where the claim is $M\ge$ a number $\le1$.

**S4044.** With $\mathcal V$ a finite tree, the definition of $\Delta_{3,\mathrm{rem}}^{\mathrm{in}}$ gives directly $\Delta_3^{\mathrm{in}}(F_u)\subseteq\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)\cup\bigcup_{v\in C(u)}(F_v\cap\Lambda_k)$; no nesting of $F_v$ in $F_u$ is needed, and overlap of children only loses. Then $h$ is monotone, subadditive and $\le|X|$. Induction on the height of $u$, non-root: hypothesis, $(*)$, then $|F_v\cap\Lambda_k|\le W(v)$ for children. At the root the hypothesis is not assumed: S2880(3) applies since $T_*$ is the value there, and $T_*\ge k$ holds as $a_N\ge0$ and $\lceil5k/2\rceil-1\ge k$. The root convention $\Delta_3(F_{\mathrm{root}})=\Delta_3(H_{\mathrm{deep}})$ is inherited from S3883 and is what makes S2880(3) and $(*)$ match.

**S4045.** First line: weight is unchanged on $\mathcal Q$, and $\delta\binom{n_{\mathcal Q}}k\le(|L(\mathcal Q)|+\rho)D_k(T_*)$ with $D_k(T_*)>0$. $M\ge|L(\mathcal Q)|+\rho$ is the second part of S4041(2). I checked that part: $L(F)$ and $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ are disjoint for $d>T_*$, and $\rho\le|F_{\mathrm{full}}^{\mathrm{deep}}(F)|$. Rate: $\binom ak\ge(a/k)^k$ for $a\ge k$, with $n_{\mathcal Q}>T_*\ge k$; $T_*\le k\log_2n+3k$ at $e_{\mathrm{sh}}=0$; $D_k(d)\le(k+1)d^k$ for $d\ge1$. The constant depends on $k,\delta$ only. The restriction $k\in\{3,5,7\}$ is unused, hence harmless. The "in particular" inherits all earlier hypotheses, including the bound on $h$.

**S4046.** $n_{\mathcal Q}>T_*\ge k\ge2$ meets the setting of S3992. $\mathcal F$ is an indexed family of non-empty flats (dimension $>T_*$), so $T_{\mathcal F}(y)$ counts the same indices as the web, and $\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q))\cap\Lambda_k=\mathrm{Ov}_3(\mathcal F)\cap\Lambda_k^{s_0}$ on $\mathcal Q$. $\Delta_3\subseteq\mathrm{Ov}_3(\dots)\setminus U_{\le T_*}(\mathcal Q)$ is the definition in S2880(3) transported by S3797, so the citation of the refuted S2883(2) in W2-K section 6 is not needed. The S3993 partition is by $m=0,1,\ge2$, which is exhaustive and disjoint; only this partition is used, not the free-cone bound. So $|\Delta_3^{\mathrm{in}}|\le|\mathrm{Ov}_3^{\mathrm{cone}}|+|\mathrm{Ov}_3^{\mathrm{shift}}|+|\Delta_3^{\mathrm{in},(\ge2)}|$. Checked on Example E ($n=12$, $k=2$): $66\le4096\,D_2(11)$, with all other terms zero.

## 5. Flags outside the batch

- `W3-B-note.md` section 2 still cites the refuted S2881(1), S2420(1), and S4045's Description says "S2420's definition"; the cards' `uses` correctly hold the successors S4160, S4090. The clauses used are unchanged. Cosmetic.
- `W2-K-note.md` section 6 opens from the refuted S2883(2); S4046 reuses only its later sentences. Any reader of that pointer alone would see the false display.
- S4045 and S4046 have S4041(2) as sole substantive input. I relied on it as a `refereed` card and rechecked only $|L(F)|+\rho\le M$ and $\tau_a-1\le T_*$ for $a\le2$.
- S3993 is `proved`, not `refereed`; S4046's use of it (the partition) is definitional, so this does not affect S4046.
