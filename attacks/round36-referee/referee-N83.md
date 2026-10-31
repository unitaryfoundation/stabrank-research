# Referee batch N83: S3932, S3933, S3934

Proof pointer for all three: `attacks/round35-repair/W2-H-note.md`, section 6. It rests on S3931, section 5 of the same note. I read the sealed Statements, section 0, sections 3 to 6, and the cards S3920, S3921, S3927, S3929, S3930, S3931, S3750, S2240, S2342, S2400, S4080, S3620, S3621, S4170 up to their History. I rechecked the S3931 chain by hand, since all three cards are corollaries of it. No History and no referee file was opened before these verdicts.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3932 | Correct | yes | $\lceil\frac52(e_{\mathrm{cut}}+5)\rceil=13,18$ gives $a_\#+12,a_\#+17$; display is S3931 at $T_*=T^\flat$; hypothesis gives $\delta\binom n5\le|L|D_5(T_*)$ and $M\ge|L|$. |
| S3933 | Correct | yes | $\lceil\frac32(e_{\mathrm{cut}}+5)\rceil=8,11$ gives $a_\#+7,a_\#+10$; display is S3931 at $T_*=T^\flat$; $T^\flat\ge k$ and no degree hypothesis at $k=3$. |
| S3934 | Minor | yes | Display is S3931 plus its bound on $h_{\mathcal E^{\mathrm{lo}}}$; $a_\#=7$ for $n\ge10$, so $T_*=31$. The pointer states $M+2\binom M3\le M^3$ for $M\ge2$ only; it also holds at $M=1$. |

## 2. Clauses that stand

Not required: no card is below Minor. All clauses of all three cards stand.

## 3. `uses` corrections

- S3932, S3933, S3934: nothing invoked is missing. S3920 gives $T^\flat$, the setting and admissibility, S3931 the inequality, S0041 the function $D_k$.
- S3932, S3933, S3934: S3921 is listed but the sealed text does not need it. The Statement quantifies over every admissible shift, so S3921(1) only shows the quantifier is not vacuous (note section 6, first line). Keeping it is harmless; it may be dropped.

## 4. Notes

**Arithmetic common to all three.**
- $T^\flat=a_\#-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$. Values: $k=5$: $13,18$; $k=3$: $8,11$; $k=7$, $e_{\mathrm{cut}}=2$: $25$. All sealed offsets agree.
- $T^\flat\ge k$ always, so S3920 applies, including $n=k$, where $a_\#=0$. For $n\le T_*$ every piece is low, $H=\emptyset$, and the display is the trivial $\binom nk\le MD_k(T_*)$.
- $\mathcal E^{\mathrm{lo}}(d),\mathcal O(d)$ depend on $T_*$; the Statement fixes it first, so they are well defined.

**S3931 chain, rechecked (cards in `uses` of S3931).**
- S3621 hypotheses for $G^+$ with $a=a_\#$. Each coefficient has depth $\le e_{\mathrm{cut}}+2$: $\tilde c_l$ by (a), (b); $\gamma$ by S3929. Each flat has dimension $\ge T_*+1\ge a_\#+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$. Also $|P|\le\binom nk$ makes $a_\#\ge\min(k,\lceil\log_2|P|\rceil)$. Zero coefficients are allowed in S3620.
- $G^+=\mathbf 1_{\Lambda_k}$ off $E$. I redid the four cases. $|J|=3$ with $J\cap H_{\mathrm{top}}\ne\emptyset$ forces two leaders by parity (S2400(1)) alone, so $J$ is a branch cell. Other hulls of $J$ miss $x$ by S3930.
- S3930 redone: $w_+\equiv1$, $w_-\equiv-i\equiv i\pmod{\varpi^2}$, and $e_3-e_{\mathrm{cut}}\ge2$, so the parity of $\tau_{l_3}\overline{\tau_{l_1}}$ separates the two branches. The form is affine on $A_T$, so it separates the hulls.
- S3929 redone in both cases, from S3750 and S3927. $|\mathcal B^{\mathrm{lo}}|\le2\binom{|H_{\mathrm{deep}}|}3$: each $T$ has its leaders fixed and at most two values of $\zeta$.
- The case $\Lambda_k\subseteq E$ (S3621 needs $P\ne\emptyset$) is handled by $h_{\Lambda_k}(k)=\binom nk$.
- Test: three pieces on one flat with $c=(\varpi^{-6},\varpi^{-6},\varpi^{-4})$, $\tau=(1,1,i)$, sum zero. Then $\delta=2$, $\zeta=1$, $\eta=i$, $\tilde c=0$, in accord with S3750, S3927.

**S3932, S3933.** The "Consequently" clause: $\binom nk\le|L|D_k(T_*)+(1-\delta)\binom nk$ gives $|L|\ge\delta\binom nk/D_k(T_*)$, and $M\ge|L|$. The hypothesis is for the $d$ at hand, which is how the sealed sentence reads.

**S3934.**
- $H_{\mathrm{deep}}=H_{\ge3}$, $H_{\mathrm{top}}=H_{\ge5}$ follow from $e_l\ge e_{\mathrm{cut}}+1$, $e_l\ge e_{\mathrm{cut}}+3$.
- $n\ge10$ is sharp for $a_\#=7$: $\binom97=36<64$, $\binom{10}7=120>64$.
- $|L|+2\binom{|H_{\ge3}|}3\le M+2\binom M3\le M^3$. The repair: $M+\frac13M(M-1)(M-2)\le M^3$ iff $1+\frac13(M-1)(M-2)\le M^2$, true for every $M\ge1$; at $M=1$ both sides of the first form equal $1$. So the sealed "a decomposition with $M$ pieces" needs no $M\ge2$.

## 5. Flags outside the batch

- `W2-H-note.md` sections 1 and 5 still cite S2401(1), whose successor is S4080. S3931 lists S4080, and only the parity of S2400(1) is used. Stale text in the note, no effect on any card.
