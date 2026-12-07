# Referee: S46863 (explicit rank-two Renyi floor)

Referee file for card S46863. Proof under review: `01-agent-renyi.md`, Section 0 (facts C, A, O) and Section 2.1 (Proposition R2).

## Summary

Fresh referee, 2026-12-07, pure reasoning. The Statement of S46863 is proved: every case floor follows from the code floor S41400(3), the frame inequality S44140(1) and the orthogonal bound S44140(2), and the minimum over cases is the $d=5$ non-orthogonal value $0.0539825$. All quoted numbers check except a last-digit rounding at $d=7$ (proof file only). One sentence of the Description ("no tensor power of a rank-2 state refutes S43108") does not follow from the floor and must be reworded.

## Checks

**C1. Hulls.** Let $s_1,s_2$ have Lagrangians $L_1,L_2$, $d=n-\dim(L_1\cap L_2)$. Over each $v\in L_1\cap L_2$ the two groups contain $\epsilon_1(v)P_v$ and $\epsilon_2(v)P_v$; the ratio $\epsilon_1\epsilon_2$ is a character of $L_1\cap L_2$ (the phase cocycles cancel). The common signed group is the lift of its kernel.
- Characters agree (non-orthogonal, by fact (O)): common group has dimension $n-d$, hull has dimension $2^d$. Correct.
- Characters differ (orthogonal): kernel has codimension 1, so dimension $n-d-1$ and hull dimension $2^{d+1}$. Correct. This needs $d<n$, which holds since $d=n$ forces $|\langle s_1|s_2\rangle|^2=2^{-n}>0$.
- Code floor S41400(3) gives $1/D$, so $2^{-d}$ and $2^{-d-1}$. Correct.

**C2. Frame inequality S44140(1).** In S44140, $p_i=|\langle s_i|f\rangle|^2$ and $S=\sum_{i,j}|\langle s_i|s_j\rangle|^2$, for any stabilizer states (not nec. spanning $f$). I re-derived it: with $y_P=\sum_i\langle s_i|P|s_i\rangle$, $\sum_ip_i=2^{-n}\sum_Py_Px_P(f)\le N_{4/3}(y)\Psi_2^{1/4}$; $y$ has support $\le k2^n$ and $\sum_P|y_P|^2=2^nS$, so $N_{4/3}(y)\le k^{1/4}S^{1/2}$. So the form used in fact (A) is exact.
- For $k=2$ non-orthogonal: $S=1+1+2|\langle s_1|s_2\rangle|^2=2+2\cdot2^{-d}=2+2^{1-d}$. Correct.
- $f=c_1s_1+c_2s_2$, Gram $G$, $c^*Gc=1$, $\langle s_i|f\rangle=(Gc)_i$, so $\sum_ip_i=c^*G^2c$. Diagonalising the PSD $G$: $\sum_j\lambda_j^2|b_j|^2\ge\lambda_{\min}\sum_j\lambda_j|b_j|^2$. The eigenvalues of $G$ are $1\pm2^{-d/2}$, so $\sum_ip_i\ge1-2^{-d/2}$ (equality for $\lambda_{\min}$, not just $\ge$). Correct.
- Bound: $\Psi_2\ge(1-2^{-d/2})^4/(2(2+2^{1-d})^2)$. Matches the card.

**C3. Orthogonal span, S44140(2).** Orthonormal $s_1,s_2$: $S=2$, $\sum_ip_i=\|f\|^2=1$, so $1/(2\cdot4)=1/8$. Correct. Sanity check: $f=(|00\rangle+|{+}1\rangle)/\sqrt2$ ($d=1$, orthogonal); direct Pauli sum gives $\sum_Px_P^4=1+4\cdot\frac1{16}+4\cdot\frac14=2.25$, $\Psi_2=0.5625\ge\max(1/8,1/4)$.

**C4. Numbers.**
- $d=5$: $(1-2^{-5/2})^2=0.6776966$, fourth power $0.4592727$; denominator $2(2.0625)^2=8.5078125$; ratio $0.0539825$, $\log_2(1/\cdot)=4.2114$. Correct.
- $d=6$: $0.875^4=0.5861816$; denominator $8.2519531$; ratio $0.0710355$. Correct.
- $d=7$: $(1-2^{-7/2})^4=0.6906205$; denominator $8.1254883$; ratio $0.0849943$, which rounds to $0.084994$, not $0.084995$ (proof file only; not in the card).
- Monotone: numerator increases and denominator decreases in $d$, so the second term increases for all real $d\ge0$, not only $d\ge5$.
- $d\le4$: second term is $0.0350$ at $d=4$, $0.0172$ at $d=3$, below $2^{-d}$; so the max is $2^{-d}\ge1/16=0.0625>0.05398$. For $d\ge5$ the max is $\ge$ the $d=5$ value. Orthogonal: $\ge1/8$. So the global minimum of the case floors is $0.0539825$ at non-orthogonal $d=5$. Correct.

**C5. Rank one and $d=0$.** $\chi(f)=1$: $\Psi_2=1$. Non-orthogonal $d=0$ means $s_2\propto s_1$, rank one; the code floor gives $1$ anyway (the second term is $0$). Orthogonal $d=0$: hull of dimension $2$, floor $1/2$. All covered; the card excludes non-orthogonal $d=0$ from the per-case clause, harmlessly.

**C6. Cross-check with S42225(2)** (case (A), distance $r$, floor $0.05398$ at $r=5$). At $r=5$: $c=-1$ gives $25.4417/(32\cdot7.3484)=0.1082$; $c=i$ gives $85.75/512=0.1675$; $c=-0.9767+0.2144i$ gives $0.1064$; $c=-0.5$ gives $0.3773$. At $r=1$, $c=-1$: $0.75\ge1/2$. No violation; the floor is far from sharp at $r=5$, as the card says.

**C7. Statement versus proof.** The headline floor, the orthogonal clause and the non-orthogonal clause are exactly Proposition R2 and its proof. $d$ ("Lagrangian distance") is defined only in the proof file (fact (O)), not on the card.

## Problems

**P1 (Description, not Statement).** "So no tensor power of a rank-2 state refutes [[S43108]]" (card Description; also proof file after R2) does not follow. A tensor power $f^{\otimes m}$ refutes S43108 iff $\Psi_2(f)^m\chi(f^{\otimes m})^5\to0$. The floor gives $\Psi_2(f)^m\ge2^{-4.211m}$, and the trivial count $\chi(f^{\otimes m})\le2^m$ bounds $\chi^{-5}$ from below, which is the wrong direction for this conclusion. If $\chi(f^{\otimes m})\le2^{\beta m}$ with $\beta<4.211/5=0.842$ (for the true rank-2 minimum $0.0947$: $\beta<0.680$), a refutation is not excluded. What the floor does show: no rank-2 tensor power refutes S43108 *through the count $\chi\le2^m$*, i.e. calibration-style (as in S42225(4)) rank-2 counterexamples are impossible, and a tensor-power refutation would need a nontrivial upper bound on $\chi(f^{\otimes m})$.

**P2 (cosmetic).** $0.084995$ at $d=7$ should be $0.084994$ (proof file).

**P3 (cosmetic).** The card does not define the Lagrangian distance $d=n-\dim(L_1\cap L_2)$; monotonicity holds for all $d$, not only $d\ge5$.

## Required fixes

1. Reword the Description sentence of P1 (mutable section), e.g.: "So no rank-2 state refutes [[S43108]] by tensor powers with the count $\chi(f^{\otimes m})\le2^m$; a tensor-power refutation from rank 2 would need $\chi(f^{\otimes m})\le2^{0.843m}$ eventually." Same wording in the proof file.

## Optional fixes

1. Define $d=n-\dim(L_1\cap L_2)$ in the Statement's successor if one is ever written, or in the Description now.
2. Correct $0.084995$ to $0.084994$ in `01-agent-renyi.md`.
3. Mention rank one ($\Psi_2=1$) and non-orthogonal $d=0$ (same state) explicitly in the proof.

## Novelty

Modest. It is a direct corollary of three refereed facts: S41400(3), S44140(1), S44140(2). Relative to S42225: S42225 has the exact closed form and tails ($(1-2^{-r})/8$ for case (B), $\ge0.1032$ for case (A) at $r\ge9$) but no uniform floor stated for all $r$. Combining S42225(3) with the code floor already gives about $0.046=2^{-4.44}$ (the case-(A) tail at $r=5$, with $2^{-r}$ for $r\le4$); S46863 improves this to $0.05398=2^{-4.211}$, without the normal form, and states it as a card, which is the useful part (rank-2 input to S43108, rank-3 theorem of the same run). Sharp value remains about $0.0947$ (numerical, S42225). Literature not checked.

## Verdict

The Statement is proved as written, with the constants. One Description sentence overstates a consequence and must be reworded (required fix 1); this does not affect the Statement.

Verdict: Correct
