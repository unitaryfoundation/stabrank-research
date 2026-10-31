# Referee N102 (round 36)

Cards S3420, S3421, S3422, S3423, S3426. Pointers: route `attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md`, `writeup/mod3_dicke_extent_rank.tex`, and `scripts/round32_agent09_checks.py`, which was read and not run (rule: no scripts). Histories were not read.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3420 | Correct | yes | Clustering, block elimination, DP induction, $\mathcal S_{\mathrm{DP}}\le\mathcal S_*$ and the $4\sqrt{kL}$ closure all re-derived; the numbers at $k=13,25$ hand-checked. |
| S3421 | Minor | yes | Proof says $s>2L$ for $s\ge8$, but $s=8$ has $s=2L$, $r=1$; move $s=8$ to the first case. Deficit induction re-derived; $n=3$, $n\ge44$ recomputed by hand. |
| S3422 | Correct | yes | Parts 1, 2 re-derived; thresholds up to $\ge51$ checked by hand with exact $\mathcal S_{\mathrm{DP}}$. $n\ge9283$ rests on the script, logic inspected, not re-run; hand estimate agrees. |
| S3423 | Minor | yes | Card's quadratic and perfect square are false: the equation is $(2p-1)(Zp-c^2)=0$, $Z=c^2+(1-c)^2$. The root $p=c^2/Z$ stands, so every sealed clause holds. |
| S3426 | Overclaimed | unknown | Clause 1 squares $n-k\log_2n$, negative on $2k\le n<k\log_2n$; there the sealed bound exceeds the method (at $n=64,k=32$: claims 40, tools give 29). No counterexample. |

## 2. Clauses that stand

**S3426:**
- Clause 1 for $n\ge k\log_2n$ (all $n\ge2k$ when $k\le2$; $n\ge10$ when $k=3$), and $R_2\ge\mathrm{fs}$ always.
- The $W_m\otimes W_m$ bound, for all $m\ge1$.
- Clause 2 as first-crossing values $n=2,21,28,42$, and "exceeds $n$" at $61,77,93,113$ (sustained).
- Clause 3 chain, reading $s_A$ as all terms with flat $A$; the final "in particular" for $d\ge k\log_2(d+1)$, or everywhere if $O(1)$ may depend on $k$.

## 3. `uses` corrections

- S3420, S3421, S3422, S3423: none.
- S3426: S2303 is listed but not invoked (S3421(2) replaces it). The Proof cites S0348, `uses` has S3796, and neither sealed text states the pivot bound $|A\cap\Lambda_k|\le\binom{d}{\le k}$. It is proved in the tex, Lemma `lem:flat-pivot`(2); the three lines are correct.

## 4. Notes

**S3420.** $\mathcal S_{\mathrm{DP}}$ at $t$ is valid for fewer than $t$ terms by padding with zero coefficients, so monotonicity is not needed. $\mathcal S_{\mathrm{DP}}\le\mathcal S_*$: fix $r$, $D=(2k)^{4r-6}$; for $t<r$, $2^t-1<D$; for $t\ge r$ use $(2t)^{2(q-1)}\le D$ and $\lfloor(t-q)/r\rfloor\le\lfloor t/r\rfloor-1$. The tex skips the case $t<r$; it is trivial. $r\ge2$ needs $k>4L$; $k=4L$ has no integer solution ($k\le21$ has $k<4L$, $k\ge22$ has $k>4L$). Checked: $\mathcal S_*(25)=2500\cdot8191$, $k=24$ does not beat, $b_{13}=7324$, $b_{12}=5088>4095$.

**S3421.** Deficit: $a=\log_2|G_s\cap\overline{\mathcal P}_A|$ correct; $Q_g$ raises it by at most 1 (index argument); Pauli translates keep it. The induction gives $D+4b$, and the single-state step gives $1+4b$. $\mathcal B_{\mathrm{DP}}\le\mathcal B_*$ as for S3420. Slip: at $s=8$, $L=4$, so $r=\lceil1\rceil=1$. Repair: for $s\le8$ use $\log_2\mathcal B_*(s)<2s\le4\sqrt{2sL}$; for $s\ge9$, $s>2L$ holds. The clause "beating at $n=3$, exceeding $n$ for all $n\ge44$" concerns $\mathrm{fs}$ through $\mathcal B_{\mathrm{DP}}$, not the closed form $n^2/(64\log_2n+32)$ (about 5 at $n=44$). By hand: $\mathcal B_{\mathrm{DP}}=1,5,21,84,184,480,932,\dots$, so $\mathrm{fs}(|0^3\rangle)\ge3$; $\mathcal B_{\mathrm{DP}}(44)\le1.208\cdot10^{13}<2^{44}$, while $\mathcal B_{\mathrm{DP}}(43)\le8.83\cdot10^{12}$ with $r\le3$ does not beat $2^{43}$; beyond 44, $\mathcal B(t)\approx4\mathcal B(t-3)$ keeps it. $\chi_{\mathrm{diag}}$ is not defined on the card; the meaning is plain. $s=5$ ($16+100+144=260$) and $s=11$ ($484\cdot1365$) are checked.

**S3422.** $\mathcal S_{\mathrm{DP}}(1..5)=1,3,7,15,31$, $\mathcal S_{\mathrm{DP}}(10)=910$, $\mathcal S_{\mathrm{DP}}(20)=52896$, $\mathcal S_{\mathrm{DP}}(50)<3.23\cdot10^9$ give all thresholds up to $\ge51$. $n=16,32,44,55,66$ are sharp for this method; $116,182$ are not ($\mathcal S_{\mathrm{DP}}$ gives $115,173$), because section 5 of the script uses the stepwise bound, not $\mathcal S_{\mathrm{DP}}$ as the Proof says; the sealed claims remain true. For $n\ge9283$ the DP code matches the definition and restricting $r$ only raises the value. A stage-by-stage hand estimate gives $\log_2\mathcal S_{\mathrm{DP}}(9283)\approx926.7$ against the needed $927.0$; this supports the integer but does not prove it, and the coordinator should run the script once. The script stops at the first $n$; "for all $n$" follows from $r=15$, slope $1/15<0.1$, up to $n\approx26000$, then the universal bound.

**S3423.** With $p=\sin^2\theta$: $g_0(p)=\tan\theta/(1+\tan\theta)$, strictly increasing, which proves the monotonicity the card only asserts and gives $\tan\theta=c/(1-c)$, so $p=c^2/Z$. Direct: squaring yields $2Zp^2-(Z+2c^2)p+c^2=(2p-1)(Zp-c^2)$; $p=1/2$ is spurious for $c<1/2$. The card's $Zp^2-2c^2p+c^2$ does not vanish at $c^2/Z$. Value $1-H_2(c)$, $g_0(p_H)=2p_H=c^*$, the corner at $p_H$, and match with S2440(3) all re-derived.

**S3426.** Missing step: from $4\sqrt{2s\log_2(2s)}\ge n-k\log_2n$ squaring needs $n\ge k\log_2n$. At $n=2k$ the sealed right side is about $n^2\log_2n/256$, while $4\sqrt{2s\log_2(2s)}\ge n$ can never give more than about $n^2/(64\log_2 n)$. Example $n=64,k=32$: right side $16384/416=39.4$; best available is restriction to $|0^{32}\rangle$ with $\mathcal B_{\mathrm{DP}}(28)<2^{32}\le\mathcal B_{\mathrm{DP}}(29)$, giving 29. A counterexample would need an explicit small decomposition; none exists at hand. Fix: $\max(0,n-k\log_2n)^2$.
Clause 2, "starting at": as sustained thresholds, false for the $\mathcal B_{\mathrm{DP}}$ bound: $k=1,n=3$ ties at 2 and $n=3..13$ all fail, sustained from 14; $k=3,n=29$: $2^{29}/3654<\mathcal B_{\mathrm{DP}}(14)=148752$; $k=5,n=43$: $9.14\cdot10^6<\mathcal B_{\mathrm{DP}}(20)=9.54\cdot10^6$. True as first crossings, so not recorded as Wrong.
Clause 3 needs $s_A$ = all terms with flat $A$, which the proof uses and the text does not say. For a proper subset it fails: $n=2,k=1$, $1_{\Lambda_1}=\frac14+\frac14-\frac12(-1)^{x_1+x_2}$; the first two terms give $1/2\ge1$. With absolute $O(1)$ the last clause fails ($d=1$, $s_A=2$, $k$ large).

## 5. Flags outside the batch

- S3426's Statement compares with S2545, which is refuted and superseded by S4103. If S4103 keeps $(n-k\log_2n)^2$ on $n\ge2k$, check the same sign defect.
- S3427 item 3 inherits "beat the linear bounds" as exact thresholds, with the "starting at" issue above; its item 1 ($\mathcal S_{\mathrm{DP}}\le\mathcal S_*$) is not tested by the script, though it is true by the proof.
- tex, Lemma `lem:psi3-fidelity`: the explicit $\lambda_1=\sqrt3/2$, $\lambda_2$ are wrong and $\sqrt3/2+(\sqrt6-\sqrt2)/2\ne1.0731$. Correct: $|\lambda_1|=1/\sqrt2$, $|\lambda_2|=(\sqrt3-1)/2$. Card S1701 has the right weight.
- tex Theorem `thm:dicke-fs-main` and S3425-type squarings may share the same unsigned step; not checked.
