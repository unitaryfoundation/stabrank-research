# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47780

### Referee report on S47780 (fresh context, 2026-12-09)

Card: `ledger/cards/S47780-Friedrichs-floor-for-well-conditioned-stabilizer-lists-and-frames-with-any-profile-of-support-dimensions.md`. Proof: `README.md#02-proof-conditioned-floor`.

#### Verdict

**Correct with minor fixes.** Every clause of the Statement is true and is proved. The fixes below concern the Description and the commentary in the proof file (one missing "large $n$", one overstated comparison, one self-contradictory tag line) and one trivial edge case of $f_r$. None touches the Statement.

#### Checked

1. **Step 1 (coefficients).** $G_{ij}=\langle u_i|u_j\rangle$ and $\|\sum_i\beta_iu_i\|^2=\beta^*G\beta\ge\lambda\|\beta\|^2$. $\lambda>0$ gives independence, so $\beta$ is unique. Correct. Note $\lambda\le1$ (unit diagonal), so $N/\lambda\ge N$.
2. **Step 2 (one basis).**
   - Amplitudes: $|x\rangle_\sigma=C_\sigma|x\rangle$ with $C_\sigma$ a product of single-qubit Cliffords ($I$, $H$, $SH$, up to phases of the basis vectors). So $\langle x|_\sigma u\rangle=\langle x|C_\sigma^\dagger u\rangle$, and $C_\sigma^\dagger u$ is a unit stabilizer state. By the Dehaene–De Moor form its computational amplitudes have modulus $2^{-\ell/2}$ on an affine flat of dimension $\ell$ and vanish off it. Any relabelling of the eigenvectors by bit flips maps flats to flats, so $A_\sigma(u)$ is a flat whatever convention [[S46460]] uses. Correct.
   - Cauchy–Schwarz over $\{i:x\in A_\sigma(u_i)\}$ and the exchange of sums are correct, and $\|P_{H^\sigma_r}a\|^2=\sum_{x\in K_r}|g(x)|^2$ because $\{|x\rangle_\sigma\}$ is orthonormal.
   - $w_\sigma(u)\le1$ since $|K_r\cap A|\le|A|=2^\ell$.
3. **Step 3 (three bases, floor).**
   - I could not open the card file of [[S47581]] (no search tool in this run). Its Step 2 is quoted, with a full proof, in Step 2 of the proof of [[S47620]] (`attacks/auto-S46463-dimension-windows/README.md#02-proof-dimension-windows`), and the same inequality is in the refereed Description of [[S46460]]. I re-derived it: for $u=P_{U_r}a=\sum_\sigma u_\sigma$, $|\langle u_\sigma|u_\tau\rangle|\le2^{-n/2}\|u_\sigma\|_1\|u_\tau\|_1\le|K_r|2^{-n/2}\|u_\sigma\|\|u_\tau\|$, so $\|u\|^2\ge(1-2\epsilon_0)\sum\|u_\sigma\|^2$, and $\|u\|^2=\sum_\sigma\langle u_\sigma|P_{H^\sigma_r}a\rangle$ finishes it. Correct.
   - Hypotheses: only $\epsilon_0<\frac12$ is used; $r<n/6$ only gives $K_r$ as the disjoint union of two balls, so $|K_r|=2\binom n{\le r}$ and the two definitions of $\epsilon_0$ (proof file: $|K_r|2^{-n/2}$; [[S46460]]: $2\binom n{\le r}2^{-n/2}$) agree.
   - Floor: with $\mu$ as in [[S46461]] ($B'=V\ominus(U_r\cap V)$, minimum of $\|P_{U_r^\perp}b\|^2$ over unit $b\in B'$). $\theta_C<1$ forces $U_r\cap V=0$, so $B'=V$ and $\mu=1-\max_{b}\|P_{U_r}b\|^2\ge1-\theta_C$. $V=0$ is covered by the convention $\mu=1$. Correct.
4. **Size.**
   - $|K_r\cap A|\le2V(\ell,r)$: the information-set Lemma of [[S47620]] (pivot columns $I$, $a\mapsto a_I$ bijective, $\mathrm{wt}(a)\ge\mathrm{wt}(a_I)$, and the complement trick for $\mathbf 1+B_r$). Checked, correct.
   - $V(\ell,r)\le2^{\ell h(r/\ell)}$ for $r\le\ell/2$: the standard entropy bound, also at $\ell=2r$. So $w_\sigma\le2\cdot2^{-\ell}2^{\ell h(r/\ell)}=2\cdot2^{-f_r(\ell)}$. Correct.
   - Monotonicity: with $p=r/\ell$, $\frac d{d\ell}[\ell h(r/\ell)]=h(p)-ph'(p)=-\log_2(1-p)$ (checked by expanding $h'(p)=\log_2\frac{1-p}p$), so $f_r'=1+\log_2(1-p)\ge0$ iff $p\le\frac12$, and $f_r(2r)=0$. Correct.
   - Uniform bound $\theta_C\le6N2^{-f_r(L_*)}/(\lambda(1-2\epsilon_0))$: three bases times $N$ states times $2$. Correct.
5. **Numbers.** $h(1/3)=\log_23-\frac23=0.918296$, so $f_r(n/10)=0.1n\cdot0.081704=0.0081704n$; "0.00817n" is right. Then $N/\lambda\le2^{(0.0081-\gamma)n}$ gives $\theta_C\le\frac6{1-2\epsilon_0}2^{-0.0000704n}2^{-\gamma n}$, which is $\le2^{-\gamma n}$ only for $n\ge\log_2(6.0\ldots)/0.0000704\approx3.7\cdot10^4$ (see Issue 1). At $r=n/30$, $\epsilon_0\le2^{1-(1/2-h(1/30))n}$ is negligible. The general threshold $\kappa=(2+c)\rho(1-h(\frac1{2+c}))>0$ is correct.
6. **Remarks.** Remark 2 matches HF [[S43742]] as titled in the index ("span of $t$ stabilizer states lies in the span of at most $At^C$ unit stabilizer states with least Gram eigenvalue at least $1/(At^C)$"), so $N/\lambda\le A^2t^{2C}$. The frame is a superspan, which is exactly what $V\subseteq\mathrm{span}\,\mathcal U$ needs (in-span bases are refuted, [[S43822]], [[S46340]], and are not used). Remark 3 is right: a flat inside $B_r$ has $w_\sigma=1$. Remark 1's claim about [[S2303]] concerns the other cards; I did not check it.

#### Issues

1. **Card Description, Example: "large $n$" missing.** The card says the list "has $\theta_C\le2^{-\gamma n}$" with no size condition. The margin is $0.0081704-0.0081=0.0000704$, so this holds only for $n\gtrsim3.7\cdot10^4$ (the proof file does say "$n$ is large"). *Fix:* write "has $\theta_C\le\frac{6}{1-2\epsilon_0}2^{-(\gamma+0.00007)n}$, so $\theta_C\le2^{-\gamma n}$ for large $n$" (or "$\theta_C\le7\cdot2^{-\gamma n}$").
2. **Card Description, "What is gained": overstated comparison.** "Dimensions may go down to $(2+c)r$" is listed as a gain over [[S47620]], but S47620 (Size, item 1) already covers equal dimensions $\ell_\sigma\ge\beta n$ with $\beta>\frac1{15}=2r/n$ at $r=n/30$, and windows with $L h(r/L)\le m-\gamma n$. The gain over S47620 is dense or multi-scale profiles above $(2+c)r$ and $N$ beyond $n^{2-\epsilon}$, at the price of $\lambda$. *Fix:* say "dense profiles anywhere above $(2+c)r$ (S47620 reaches $(2+c)r$ only for equal dimensions or narrow windows)".
3. **Proof file, last line: self-contradictory tag.** "Not NORM-BASED in the sense of [[S2303]]; it is a direct coefficient bound (NORM-BASED: Gram eigenvalue)." It says both. *Fix:* keep one classification, e.g. "NORM-BASED (Gram eigenvalue); does not use [[S2303]]."
4. **Statement, edge case of $f_r$ (cosmetic, optional).** At $r=0$, $\ell=0$ the formula $f_r(\ell)=\ell(1-h(r/\ell))$ is $0\cdot(1-h(0/0))$. The bound $w\le2$ is trivially true there, so nothing is wrong; a later restatement could add "with $f_r(0)=0$". The Statement is immutable and need not change.
5. **Proof file, General threshold (optional).** For $r=\rho n$ the hypothesis $\epsilon_0<\frac12$ needs about $h(\rho)<\frac12$, i.e. $\rho<0.110$, not all $\rho<\frac16$. Worth one clause; the Statement already carries $\epsilon_0<\frac12$ as a hypothesis.

No issue affects the Statement or the proof's logic.

#### Novelty

- I had no search tool in this run (no Bash, Glob or Grep), so I could not grep `ledger/cards` for "lambda_{\min}", "Gram", "Friedrichs", "w_\sigma", "conditioned". I read the index rows S45420–S47021 and S43290–S43316, and the cards S46460, S46461, S46463, S46466, and the proofs of S47620, S47660, S47701. The index on this branch stops at S47021, so cards S47022–S47779 were not visible to me except through those proof files.
- Closest cards found:
  - [[S46466]]: a Friedrichs floor by Gram determinants (Cauchy–Binet), for one-basis containers $H^\sigma_r$ only. Different mechanism and different container; not a duplicate.
  - [[S47581]], [[S47620]], [[S47660]], [[S47701]]: container-mass floors via the peak bound [[S47580]], with $k\le n^{2-\epsilon}$ or $o(n^2/\log n)$, needing no $\lambda$. S47780 replaces the peak bound by the coefficient bound $\|\beta\|^2\le\|a\|^2/\lambda$; incomparable, not a duplicate.
  - [[S43743]], [[S43823]] use the same coefficient bound from a Gram eigenvalue, but for extent, not for the container $U_r$.
- No duplicate found within what I could read. A grep over all cards for the terms above should be run before refereeing is recorded, as a check I could not do.
