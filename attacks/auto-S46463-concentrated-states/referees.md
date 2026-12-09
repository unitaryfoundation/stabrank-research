# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47380-s47381

## Referee report: S47380 and S47381

Cards: [[S47380]] (three-ball form of FF; floor for lists concentrated in one Pauli basis) and [[S47381]] (mixed LOWCAP for a near-symmetric span plus a list concentrated in one basis).
Proof file: `attacks/auto-S46463-concentrated-states/README.md#02-proof-one-basis-concentrated` (Lemma A = S47380(1), Lemma B, Theorem C = S47380(2), Corollary D = S47381).
Referee: fresh-context referee, 2026-12-09. I did not write or see the drafting of these proofs. Read: both cards, the proof file, S46462, S46464, S46466 (cards and `attacks/auto-S44260-mixed-lists/README.md` sections 1-3, 6), S46463 dossier (S46460, S46461 statements), S2303, S35820, and `attacks/round55-beyond-linear/11-polynomial-gap.md` section 1.2 (S36820). Dossiers of S47380 and S47381 are not built in this worktree; I used the cards directly.

### 1. Lemma A (S47380(1))

- *$\epsilon=\epsilon_0$.* For $r<n/6<n/2$ the two balls $\{|x|\le r\}$ and $\{|x|\ge n-r\}$ are disjoint and each has $\binom n{\le r}$ points, so $|K_r|=2\binom n{\le r}$ and $\epsilon=|K_r|2^{-n/2}$ is exactly the $\epsilon_0$ of [[S46460]]. Checked.
- *Pairwise bound.* The single-qubit $X$, $Y$, $Z$ eigenbases are pairwise mutually unbiased, so product strings satisfy $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$ for $\sigma\ne\tau$. $P_\sigma P_\tau=\sum_{x,y\in K_r}\langle x_\sigma|y_\tau\rangle|x\rangle_\sigma\langle y|_\tau$ has $\|P_\sigma P_\tau\|_F^2=|K_r|^2 2^{-n}$, so $\|P_\sigma P_\tau\|\le\epsilon$ (this is also Lemma 1.1 of the S44260 README). Then $|\langle b_\sigma,b_\tau\rangle|=|\langle b_\sigma,P_\sigma P_\tau b_\tau\rangle|\le\epsilon\|b_\sigma\|\|b_\tau\|$. Checked.
- *$(*)$ with constant $2\epsilon$.* $\|\sum b_\sigma\|^2=\sum\|b_\sigma\|^2+2\,\mathrm{Re}\sum_{\sigma<\tau}\langle b_\sigma,b_\tau\rangle$, the cross term has modulus $\le2\epsilon(ab+bc+ca)\le2\epsilon(a^2+b^2+c^2)$ with $a,b,c$ the three norms. So $(1\pm2\epsilon)$ is right for three subspaces (the $3\times3$ matrix with zero diagonal and off-diagonal $\epsilon$ has top eigenvalue $2\epsilon$, so the constant is the natural one). Checked.
- *Lower bound.* If $P_{U_r}g=0$ there is nothing to prove. Otherwise $u=P_{U_r}g/\|P_{U_r}g\|$, any decomposition $u=\sum a_\sigma$; $(*)$ gives $\sum\|a_\sigma\|^2\le(1-2\epsilon)^{-1}$ (needs $\epsilon<\frac12$); $\langle a_\sigma,g\rangle=\langle a_\sigma,P_\sigma g\rangle$; Cauchy-Schwarz twice gives $\|P_{U_r}g\|\le(1-2\epsilon)^{-1/2}\Sigma(g)^{1/2}$. The line in the proof writes an equality between the real number $\|P_{U_r}g\|$ and a complex sum followed by $\le$; read it with a modulus. Correct.
- *Upper bound.* $H^\sigma_r\subseteq U_r$ gives $P_\sigma P_{U_r}=P_\sigma$, so $b_\sigma=P_\sigma u=P_\sigma g$ and $\sum\|b_\sigma\|^2=\sum\langle u,P_\sigma u\rangle=\langle u,\sum b_\sigma\rangle\le\|u\|(1+2\epsilon)^{1/2}\Sigma(g)^{1/2}$. Squaring and dividing by $\Sigma(g)$ (trivial if $0$) gives the claim. It does not need $\epsilon<\frac12$. Correct.
- The displayed consequence $1-\Sigma/(1-2\epsilon)\le\|P_{U_r^\perp}g\|^2\le1-\Sigma/(1+2\epsilon)$ for unit $g$ follows. Checked.

### 2. Lemma B

- $U_Z=I$, $U_X=H^{\otimes n}$, $U_Y=(SH)^{\otimes n}$ are Clifford and $SH|0\rangle=(|0\rangle+i|1\rangle)/\sqrt2$, a $Y$ eigenvector, so $\langle x|_\sigma|s\rangle$ is the computational amplitude of the stabilizer state $U_\sigma^\dagger s$, supported on a flat $P$ of dimension $\ell_\sigma(s)$ and codimension $c=c_\sigma(s)$. Checked.
- *Phase class.* On $P=y_0+V_P$, parametrised by $v\in\mathbb F_2^{\ell}$, the amplitude is $\lambda\,i^{m\cdot v+2q(v)}$ (the standard form; the proof file writes $i^{q(v)}$, a notational slip, see F1). Extending through a complement means: complete the parametrisation to an affine bijection $z\leftrightarrow(v,u)$ and let $\phi(z)=i^{m\cdot v+2q(v)}$, independent of $u$. The class $\{i^{m\cdot z+2q(z)}\}$ is closed under affine substitution over $\mathbb F_2$: for bits, $x\oplus y=x+y-2xy$, and the integer value of a parity of bits is the integer sum minus twice the sum of pairwise products, mod 4; the correction is $2\cdot$(quadratic) and is absorbed into $2q$; a translate adds a constant and $2\cdot$(linear). So $\phi$ is a full-support $\mathbb Z_4$-quadratic phase in $z$. Characters $(-1)^{a\cdot z}=i^{2a\cdot z}$ shift $m$, and constants go into the coefficients. Hence $\mathbf 1_P=2^{-c}\sum_{a\in V_P^\perp}(-1)^{a\cdot(z+y_0)}$ ($|V_P^\perp|=2^c$) writes the amplitude function as a combination of exactly $2^c$ phases $i^{a_j(z)}$, $a_j=m_j\cdot z+2q_j(z)$: the class of S2303(2). This is the same expansion as step (ii) of the S36820 proof (section 1.2 of the round-55 file). Checked.
- *Use of S2303(2).* $G_\sigma(x)=\langle x|_\sigma|g\rangle=\sum_j\alpha_j\langle x|_\sigma|s_j\rangle$ is a combination of at most $w_\sigma$ such phases. If $G_\sigma\equiv0$ the claim is trivial ($g=0$). Otherwise S2303(2) gives $\max|G_\sigma|^2\le\mathcal B(s)\,\mathbb E_x|G_\sigma(x)|^2$ for the actual number $s\le w_\sigma$ of phases, and $\mathbb E_x|G_\sigma|^2=2^{-n}\|g\|^2$ since $\{|x\rangle_\sigma\}$ is orthonormal. $\mathcal B$ is increasing on $s\ge1$, so $\mathcal B(s)\le\mathcal B(w_\sigma)$. The normalisation matches. Summing $|G_\sigma(x)|^2$ over $x\in K_r$ gives $\|P_\sigma g\|^2\le|K_r|\mathcal B(w_\sigma)2^{-n}\|g\|^2$. Correct.

### 3. Theorem C (S47380(2))

- *$c_X,c_Y\le\ell_Z$.* Lemma 3.2 of the S44260 README (in the proof of [[S46462]]) gives $\ell_\sigma+\ell_\tau\ge n$ for every pair $\sigma\ne\tau$; its proof uses only mutual unbiasedness, which holds for $(X,Z)$, $(Y,Z)$ and $(X,Y)$. So $c_X=n-\ell_X\le\ell_Z$ and $c_Y\le\ell_Z$ termwise, hence $w_X,w_Y\le w$, and Lemma B with monotone $\mathcal B$ gives $\|P_Xg\|^2,\|P_Yg\|^2\le\theta\|g\|^2$ for every $g\in V_2$. Checked.
- *Use of S46466(2).* S46466(1) takes a spanning set $\mathcal L$ of unit vectors (here the stabilizer states $s_1,\dots,s_k$) and any $s_{j_1},\dots,s_{j_m}\in\mathcal L$ whose images form a basis of $V_2/(V_2\cap A)$; such a sub-basis exists because the images of a spanning set span the quotient. S46466(2) at $A=H^Z_r$ ($r<n/6<n/2$) gives $\mu(H^Z_r,V_2)\ge2^{-\sum_{i\le m}\ell_Z(s_{j_i})}$, the sum running over the chosen basis only. Since $\ell_Z\ge0$ the sum is at most $\sum_{j\le k}\ell_Z(s_j)\le\delta n$. I rechecked the S46466(2) argument for this use: $P_{A^\perp}=Q_Z$ is diagonal in the $Z$ basis, Cauchy-Binet writes $\det M$ as $\sum_X|\det S_X|^2$, each column of $S_X$ is $e^{i\theta_j}2^{-\ell_j/2}$ times entries in $\{0,\pm1,\pm i\}$, and some $\det S_X\ne0$ because the $Q_Zs_{j_i}$ are independent. Correct.
- *The $Z$ ball.* For unit $g\in V_2\ominus I$, $I=H^Z_r\cap V_2$: $\|Q_Zg\|^2\ge\mu(H^Z_r,V_2)\ge2^{-\delta n}$ by the definition of $\mu$ in [[S46461]] (the minimum is over exactly $V_2\ominus(H^Z_r\cap V_2)$). So $\|P_Zg\|^2\le1-2^{-\delta n}$ and $\Sigma(g)\le1-2^{-\delta n}+2\theta$. Checked.
- *Final inequality.* Lemma A (lower half) gives $\|P_{U_r}g\|^2\le\Sigma(g)/(1-2\epsilon)$, so $\|P_{U_r^\perp}g\|^2\ge\big((1-2\epsilon)-(1-2^{-\delta n}+2\theta)\big)/(1-2\epsilon)=(2^{-\delta n}-2\theta-2\epsilon)/(1-2\epsilon)$. The numerator is positive by hypothesis and $0<1-2\epsilon\le1$, so this is $\ge2^{-\delta n}-2\theta-2\epsilon>0$. Algebra checked.
- *$U_r\cap V_2=H^Z_r\cap V_2$.* "$\supseteq$": $H^Z_r\subseteq U_r$. "$\subseteq$": for $v\in U_r\cap V_2$ write $v=i+g'$, $i\in I$, $g'\in V_2\ominus I$; $g'=v-i\in U_r$, so $P_{U_r^\perp}g'=0$, and the strict positivity above for $g'/\|g'\|$ forces $g'=0$. Then $V_2\ominus(U_r\cap V_2)=V_2\ominus I$, and the bound on every unit vector there is the bound on $\mu(U_r,V_2)$. Correct.
- *$X$ and $Y$.* Every ingredient is symmetric in $\sigma$: $K_r$, $U_r$ and $\epsilon_0$ do not depend on $\sigma$, Lemma B holds for each $\sigma$, uncertainty holds for each pair, and S46466(2) is stated for every $\sigma$. Replacing $Z$ by $X$ (resp. $Y$) and the other two bases accordingly gives the same proof. Correct.

### 4. Corollary D (S47381)

Numbers recomputed by hand: $1-F=\sin^2(\pi/8)=0.1464466$; $H(1/30)=0.163563+0.047280=0.210843<0.2109$; $D(\tfrac1{30}\|1-F)=0.173552-0.071177=0.102375>0.1023$ (margin $7\cdot10^{-5}$, enough).

- *Hypotheses of [[S46464]] at $J=\lfloor n/240\rfloor$, $r=8J$, $n\ge300$.* $n\ge6$; $J$ is an integer with $1\le J\le n/240\le n/64$; $r=8J\le n/30$, so $\rho\le\frac1{30}<1-F$; $\epsilon_0\le2^{1-0.2891n}\le\frac18$ (next item). All hold. $V_1$ is spanned by states of defect $\le J$, as S46464 needs.
- *$|K_r|\le2^{1+0.2109n}$.* $|K_r|=2\binom n{\le r}$ and $\binom n{\le r}\le2^{H(r/n)n}\le2^{H(1/30)n}$ since $r/n\le\frac1{30}\le\frac12$ and $H$ increases on $[0,\frac12]$. Checked. Hence $\epsilon_0\le2^{1-0.2891n}\le2^{1-0.289n}$, and $r<n/6$, $\epsilon_0<\frac12$, so S47380 applies.
- *$\theta$.* The hypothesis $12\sqrt{w\log_2(2w)}\le(\beta-\delta-\eta)n$ gives $\log_2\mathcal B(w)\le(\beta-\delta-\eta)n<\beta n<0.5n$ ($\beta=0.2284$, $\delta,\eta>0$). So $\theta\le2^{1+0.2109n+0.5n-n}=2^{1-0.2891n}$, and $2\theta+2\epsilon_0\le4\cdot2^{1-0.289n}=2^{3-0.289n}$. Checked.
- *$2^{3-0.289n}\le2^{-\delta n-1}$.* Equivalent to $(0.289-\delta)n\ge4$; with $\delta<0.1023$ it suffices that $0.1867n\ge4$, i.e. $n\ge22$. True for $n\ge300$. Then $2^{-\delta n}>2^{-\delta n-1}\ge2\theta+2\epsilon_0$ (the strict hypothesis of S47380(2)), and $\mu(U_r,V_2)\ge2^{-\delta n}-2^{-\delta n-1}=2^{-\delta n-1}$. Checked.
- *$\mathcal S=\mathcal B$.* [[S46464]] defines $\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$ and [[S2303]] defines $\mathcal B(k)=2^{12\sqrt{k\log_2(2k)}}$: the same function. Checked.
- *$k\le w$.* $w=\sum_{j\le k}2^{\ell_Z(s_j)}\ge k$ since every term is $\ge1$, and $\mathcal S$ is increasing, so $\mathcal S(k)\le\mathcal B(w)\le2^{(\beta-\delta-\eta)n}$. The card has $k\ge1$, so $\mathcal S(k)$ is defined. Checked.
- *Final constant.* S46464: $\mathrm{cap}_{V_1+V_2}\le\big(2^4\,2^{-D(\rho\|1-F)n}+2\mathcal S(k)F^n\big)/\mu$. $D(\rho\|1-F)\ge D(\frac1{30}\|1-F)>0.1023$ because $D(\cdot\|q)$ decreases on $[0,q]$. $\mathcal S(k)F^n\le2^{(\beta-\delta-\eta)n-\beta n}=2^{-(\delta+\eta)n}$. Multiplying by $\mu^{-1}\le2^{\delta n+1}$: $\le2^5\,2^{-(0.1023-\delta)n}+2^2\,2^{-\eta n}\le36\cdot2^{-\min(0.1023-\delta,\eta)n}\le2^6\cdot2^{-\min(\cdot)n}$. Checked.
- *$X$, $Y$ versions.* S46464 does not refer to a basis, and S47380(2) holds for each basis, so the same chain applies. Correct.

### 5. Edge cases

- *Terms in $H^Z_r$.* They lie in $I$ and never enter $V_2\ominus I$; their $\ell_Z$ still counts in $\sum_j\ell_Z$ and in $w$, which only makes the hypothesis stronger than necessary. No error.
- *Terms in $U_r$ but not in $H^Z_r$.* The theorem says none exist under its hypotheses. Sanity checks agree: $|{+}\rangle^{\otimes n}\in H^X_r$ has $\ell_Z=n$, so $w\ge2^n$, $\mathcal B(w)$ is huge, $\theta>1$, and the hypothesis $2^{-\delta n}>2\theta+2\epsilon_0$ fails. A state $(|x\rangle+|y\rangle)/\sqrt2$ with $|x|=r$, $|y|=r+1$ has $\ell_Z=1$ and the theorem correctly puts it outside $U_r$ (its $X$ and $Y$ ball weights are $O(|K_r|2^{-n})$, its $Z$-ball defect is $\frac12$).
- *$V_2\subseteq U_r$.* The proof shows $V_2\ominus I=0$, i.e. $V_2\subseteq H^Z_r$; then $\mu(U_r,V_2)=1$ by the convention of [[S46461]], and $1\ge2^{-\delta n}-2\theta-2\epsilon_0$. Consistent. Likewise $V_2\subseteq H^Z_r$ gives $\mu=1$ directly.
- *$r=0$.* $K_0=\{0^n,1^n\}$, $\epsilon_0=2^{1-n/2}<\frac12$ for $n\ge5$; Lemma A, Lemma B and S46466(2) ($r<n/2$) apply unchanged. In Corollary D, $r=8J\ge8$ since $J\ge1$ for $n\ge300$.
- *$G_\sigma\equiv0$ or $\Sigma(g)=0$ or $P_{U_r}g=0$.* Each is a trivial case of the inequality it appears in; noted in sections 1-2.

### 6. Statement versus proof

- S47380(1) is exactly Lemma A; the hypothesis $\epsilon_0<\frac12$ is in the card (only the lower half needs it).
- S47380(2) is exactly Theorem C, with the hypotheses $0\le r<n/6$ (inherited from S46460's notation) and $\epsilon_0<\frac12$; the extra sentence for $X$, $Y$ is covered (section 3). Nothing is stronger than the proof.
- S47381 matches Corollary D: $n\ge300$, $0<\delta<0.1023$, $\eta>0$, $k\ge1$, defect $\le\lfloor n/240\rfloor$, the $w$ condition, and the constant $2^6$ (the proof gives $36$). Nothing is stronger than the proof.
- The Description of S47380 says "$w=o(n^2/\log n)$ makes the other two balls negligible"; this is a heuristic gloss (what is used is $\log_2\mathcal B(w)\le(\frac12-0.2109)n-O(1)$), not part of the Statement. Harmless.

### 7. Errors

No fatal errors. Wording fixes (none affects a statement):
- F1 (fixable, notation). Lemma B writes the amplitude on $P$ as $\lambda i^{q(v)}$. The standard form is $\lambda i^{m\cdot v+2q(v)}$ (a $\mathbb Z_4$-quadratic phase). Fix: write it so, and add one line that the class $i^{m\cdot z+2q(z)}$ is closed under affine substitution over $\mathbb F_2$ because $x\oplus y=x+y-2xy$ (correction absorbed into $2q$), which is what "extend through a complement" uses.
- F2 (fixable, notation). Lemma A, lower bound: write $\|P_{U_r}g\|=|\sum_\sigma\langle a_\sigma,P_\sigma g\rangle|\le\dots$; the unsigned equality between a norm and a complex sum is a slip.
- F3 (fixable, citation). The numbers paragraph relies on "the PR 216 check" for $D(\frac1{30}\|1-F)>0.1023$. Recorded here: $D=0.102375$, and $H(1/30)=0.210843$. Citing S46460(3) or this report would make the proof file self-contained.

Verdict S47380: Correct
Verdict S47381: Correct
