# Referee N32 (round 36, new cards)

Referee: N32. Date 2026-10-30. Each verdict was reached before reading any History, referee file or author report on the card. Nothing was run: scripts were read, not executed.

Summary: 5 Correct, 3 Minor, no Gap, no Overclaimed, no Wrong, no Unverifiable. All eight hold as sealed. S3882 holds through a computation that sits in the proof of S2221, not in its sealed Statement (flags 1 to 3).

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3882 | Minor | yes | Closure, kinds (A), (B) and the S2880 transfer check at $k\ge3$. Sealed S0425, S2221(2) bound only $a_{\max}$; full-support rays come from their proofs. Repaired in Notes. |
| S3903 | Minor | yes | One-line proof correct. Distinctness of $l_1,l_2,l_3$ is in the route, absent from the sealed text; $l_1=l_2$ would double-count. Read as distinct, as the title says. |
| S3905 | Correct | yes | Edge-by-edge isotropic reduction, coset count and tree-path product all check against S2860 and route 39 Theorem 4.1(2). |
| S3906 | Minor | yes | Arithmetic and size bounds correct. Route 41 names only S2345, S2346; $a_2=a_N$ for S2865, S2705, S2669 checked through routes 19, 21, 29. |
| S3931 | Correct | yes | Case split on $|J(x)|$ is complete, $G^+=\mathbf 1_{\Lambda_k}$ off $E$, S3621 applies at $a_\#$, branch and hull bounds check. |
| S3950 | Correct | yes | Set-theoretic on both branches; $p=2$ is covered through S3360. |
| S3951 | Correct | yes | Linear algebra on $\mathrm{Odd}(\mathbb F_2^p)$ re-derived: every equivalence, $\rho\ge2$, the codimension and the size bound hold. |
| S3972 | Correct | yes | Minimiser, basis inside it, zero-coefficient contradiction and Cramer over $\mathbb Q(i)$ all check; $\rho_{\mathrm{eff}}=0$ gives $I_F(T)=\emptyset$. |

## 2. Clauses that stand

No card in this batch is Gap, Overclaimed, Wrong or Unverifiable, so every clause of every card stands. For S3903, read $l_1,l_2,l_3$ as distinct.

## 3. `uses` corrections

- S3882: none needed. S4070 correctly replaces the refuted S2900, which only the Description and the route still name. S2462 and S0420 are reached through S4070 and S0425.
- S3903, S3905, S3906, S3931, S3972: none.
- S3950: S2841 is listed but not invoked. The proof needs only that $F_p$ is the hull of points of $\Omega\cap\Lambda_k$, and S2841(1) has $p\ge3$ while the card has $p\ge2$. Suggest removing it.
- S3951: S2841 is listed but not invoked; S3360 supplies $\iota$ and $\dim F_p=p-1$. Suggest removing it.

## 4. Notes

**S3882.**
1. Lemma 1.1 of the W2-F note: the sum over $F$ against $p=p_1p_2$ equals 1. Each inner sum has $v\ge2(\dim B_i-a)/k-2$ by Lemma 4.1 of round 24 route 04, and integrality of $v$ on $\mathbb Q(i)$ gives the contradiction. Kind (A) gives sum $\ge1$. Kind (B) gives $\ge1-2/k$, positive exactly for $k\ge3$, which is the sealed hypothesis.
2. S2880 on $F$: at $x\in F\setminus U_{\le T_*}(F)$ the active pieces are shallow, proper deep and full deep only. So the proper web sum is $\mathbf 1_{\Lambda_k}(x)$ minus shallow terms minus $g$, in $\varpi^{-e_{\mathrm{sh}}}R$. The 2-cell and Regime-A locks are pointwise, so they transfer. Discrepancy needs at least 3 proper deep pieces at $x$, which gives the last inequality of the chain.
3. Fibres: apply S4070 to $t=\varpi^{e_{\mathrm{sh}}}\overline{\tau_{l_0}}g\in R^F$, not to $g$. For odd $e_{\mathrm{sh}}$, real parts of $\varpi^{-e_{\mathrm{sh}}}R$ have depth $e_{\mathrm{sh}}+1$, so the route's "$\varpi^{-e_{\mathrm{sh}}}L^{\mathbb R}$" must be read this way. Depth is then $e_{\mathrm{sh}}+a$. The table is non-decreasing, so a fibre of lower rank is harmless.
4. The slip: $a_{\max}$ counts subflat rays, as the card's own Description says. Rank $\le5$ needs the Smith bound, not sealed S0425. By hand, $\{\pm1\}$ matrices of rank $1,\dots,5$ have top exponent $0,2,2,4,4$ (order 5: $\det=2^4\det B$, $|\det B|\le3$, all of $d_2,\dots,d_5$ even), so basis rays suffice. Ranks 6, 7: sealed S2162(3) states $L_{\mathrm{char}}$. Rank 8: sealed S2221(2) does not.
5. Repair at rank 8: a $c\in L_V$ of depth $\ge8$ has $P\subseteq Q(c)=P_z$, one of the deep sets of S2221's proof, with $\epsilon_{\mathrm{char}}=4$, so $\varpi^4c\in L_{\mathrm{char}}(Q(c))\subseteq L_{\mathrm{char}}(P)$ by S2162(2). Depth $\le6$ gives $\varpi^6c\in R^M$. Hence $\varpi^6L_V\subseteq L_{\mathrm{char}}(V)$. Route 37's proof of (2c) says this. The enumeration by $z$ in `scripts/r30_28_real_M8.py` is the complete dual one of route 25.

**S3903.** At $x$ only $l_1,l_2,l_3$ are active, so $\mathbf 1_{\Lambda_k}(x)=C_{123}\tau_{l_1}(x)$ and both cases follow from $|\tau|=1$. Literal reading: $l_1=l_2=l$, $l_3=l'$, $x$ off-layer gives $c_l+\zeta_{13}c_{l'}=0$, so $C_{123}=c_l\ne0$ while $x\notin\Lambda_k$. Route 39 Theorem 3.1 has $l_1\ne l_2$ and $l_3\notin\{l_1,l_2\}$, and the card's title says three pieces, so this is a one-word repair. No user should pass repeated indices.

**S3905.** $\mathrm{codim}_{W_C}W_C^0\le m-1$. An alternating form of rank $2r$ has an isotropic subspace of codimension $r$, and restriction does not raise rank, so the iteration costs at most $\sum r_{uv}(A_C)$. On a coset of $U$, each $\ell_{uv}$ is constant and each $\beta_{uv}$ is affine. The $m-1$ cuts then give the count. The ratio to $\tau_{l_1}$ is a product along the tree path, conjugating reversed edges. The pair $(\ell,\beta)$ is unique with $\ell\in\{0,1\}$, so $r_{uv}(A_C)$ is well defined.

**S3906.** $\binom nk\le n^k\le2^{k\lceil\log_2n\rceil}$ gives the threshold bound. $\binom dj\le d^j\le\binom kjd^j$ gives $D_k(d)\le(1+d)^k$, with $D_k$ as in S0041. $n\ge2$ gives the $O$. For $a_2$: route 03 line 191 defines $a_N=\lceil\log_2\binom nk\rceil$ at this threshold, and S2346 writes $a_2$ for it. S2669's sealed text cites S2346. Routes 21 and 29 (line 12 of each) take the threshold from S2343, S2346 as $O(\log n)$. Route 26 line 181 makes the identification explicit. None of the three is the $e_{\max}$ usage of S2802, S2805.

**S3931.** With $x\notin E$ and $J=J(x)$:
- $|J|\le2$: no hull contains $x$, and $\Delta_d(x)=0$ by S3921(2). I re-derived this from parity of the deepest pieces, S2342(2) and condition (c).
- $|J|=3$ with no top piece: $\Delta_d(x)=0$ and no hull, since a branch has two top leaders.
- $|J|=3$ with a top piece: S4080(1) makes $(J,\zeta_x)$ a branch, S3930 removes the other hull, and S3929 gives $\Delta_d=\gamma\sigma$, so the correction cancels it exactly or $\gamma=0$.
- $|J|\ge4$: the definition of $\mathcal O(d)$.

I re-derived S3927, S3929 and S3930 pointwise. S3930 needs $e_{l_3}\ge e_{\mathrm{cut}}+2$, automatic at $\delta=1$. S3621: $a_\#\ge\min(k,\lceil\log_2|P|\rceil)$, and every flat has dimension $\ge T_*+1\ge a_\#+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$ with depth $\le e_{\mathrm{cut}}+2$. Each $T$ has at most two branches, since $\delta$ fixes $\zeta$ except for $\pm i$. Hulls lie on two top leaders, which gives $\mathcal O(d)\subseteq\mathrm{Ov}_2(H_{\mathrm{top}})$.

**S3950.** $C_T^H$ is from S2621. Each $x_i$ avoids $U_{\le T_*}$ and the other pieces of its branch, so $e_i\notin W_{l'}$ for $l'\in\mathcal E$. Flatness of $A_l$ gives $F_p\subseteq A_l$ for $l\in T$. Route Theorem 1.1 has $p\ge3$, but that part of its proof does not use it, and S3360 gives $\iota$ at $p=2$. S2240 asks $T_*\ge k$, the card $T_*\ge0$; only the definitions are used, so this is harmless.

**S3951.** With $\phi(c)=\sum c_iu_i$: $\phi(\mathrm{Even})=\Delta U$, and $\mathrm{Odd}=e_1+\mathrm{Even}$, so $W\ne\emptyset$ iff $u_1\in\Delta U$. Since $U=\langle u_1\rangle+\Delta U$, this holds iff $\dim\Delta U=\rho$. Then $W$ is a coset of a subspace of dimension $p-1-\rho$. $\rho=1$ forces all $u_i$ equal and non-zero, so $\Delta U=0\not\ni u_1$. The equivalences also hold when the system $My=b$ is inconsistent.

**S3972.** The note's proof is complete. Coefficients: full column rank plus unique solution gives $\mathbb Q(i)$ by Cramer. The first clause needs no hypothesis on $c_l$. The last needs $c_l\in\mathbb Q(i)$ only for $l\in T$.

## 5. Flags outside the batch

1. S2221(2) seals only $a_{\max}(V)\le6$; the form $\varpi^6L_V\subseteq L_{\mathrm{char}}(V)$ that S3882 needs at $\rho=8$ is in no sealed Statement, and likewise real full-support bounds for S0425. Worth sealing.
2. `scripts/r30_28_real_M8.py` never checks that `Y_mat` has rank 8, and `snf_2_exponents` returns pivots only, so a rank-deficient character set would still print a small $\epsilon_{\mathrm{char}}$. Sets with $|P_z|=8$ are safe. S3882 at $\rho=8$ rests on this. Not run.
3. S2221's proof text describes $P_z$ as cosets $(z+C^\perp)\cup\{0\}$ with linear $\ell_j$, while its script enumerates the dual sets $\{p:p\cdot z\equiv0\bmod2^{k-1}\}$ of route 25. The quoted counts need matching to the script. It also cites S2160(3), absent from sealed S2160.
4. S2221(1) proof: "$4\mid d_j$ for $j\ge3$" is false, since the order-8 Hadamard matrix has Smith form $(1,2,2,2,4,4,4,8)$. The ceiling 10 still follows from $\det=2^7b$, $b\le32$ with $b=32$ Hadamard, and $d_2,\dots,d_7$ even. Route 25 line 179 says $s_{\mathbb R}(8)=12$.
5. S0052 sealed has threshold $\log_2N+\frac k2(e+3)$; route 04 Theorem 4.2 has $\lceil\log_2N\rceil-1+\frac k2(e+3)$. Users at $T(e)$ rest on the route, or on S3621, not on the sealed text.
6. S3906 names S2865, which is now refuted (its Evidence, N13). The clause is about notation only and is unaffected.
