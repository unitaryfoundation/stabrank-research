# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47420-s47421

## Referee report: S47420 and S47421 (fresh context, 2026-12-09)

**Summary.** Both cards are correct. Every step of `README.md#02-proof-mixed-concentration` checks against the Statements. The fixes are wording only: the empty list, the meaning of $\oplus$, normalisation in step 4, and a notation clash.

### Verdicts

- [[S47420]]: Correct with minor fixes (issues 1-4, none affects the bound).
- [[S47421]]: Correct (issue 5, cosmetic).

### What was checked

Read: the Statements of S47420, S47421, S2303(2), S46460, S46461, S46462, S46464, S46466, S47380, S47381; Lemma 3.2 in `attacks/auto-S44260-mixed-lists/README.md` (section 01); Lemma A, Lemma B and Theorem C in `attacks/auto-S46463-concentrated-states/README.md` (section 02).

**Step 1 (spread across groups).** Lemma 3.2 gives $\ell_\sigma(s)+\ell_\tau(s)\ge n$, so $c_\sigma(s)\le\ell_\tau(s)$ for $s\in L_\tau$, $\tau\ne\sigma$. By the expansion in Lemma B, $s$ in the $\sigma$-basis is a combination of $2^{c_\sigma(s)}$ full-support $\mathbb Z_4$-quadratic phases $i^{m\cdot z+2q(z)}$, which is the class in S2303(2). Then $v\in V_\tau$ uses at most $\sum_{L_\tau}2^{c_\sigma}\le w_\tau\le w$ phases. $\mathcal B$ increases on $s\ge1$, and $\mathbb E_x|G|^2=2^{-n}\|v\|^2$, so $\max_x|\langle x|_\sigma v\rangle|^2\le\mathcal B(w)2^{-n}\|v\|^2$. Summing over the $|K_r|$ points gives $\|P_\sigma v\|^2\le\theta\|v\|^2$. Correct.

**(a) Near-orthogonality and the frame constant.** $u\in V_\sigma$ is supported in the $\sigma$-basis on $S_\sigma$ with $|S_\sigma|\le w_\sigma\le w$. Then $|\langle u,v\rangle|\le\|u\|\|P_{S_\sigma}v\|$ and $\|P_{S_\sigma}v\|^2\le|S_\sigma|\mathcal B(w)2^{-n}\|v\|^2\le\kappa^2\|v\|^2$. For three vectors with pairwise cosine at most $\kappa$: $\|\sum g_\sigma\|^2\ge\sum\|g_\sigma\|^2-2\kappa\sum_{\sigma<\tau}\|g_\sigma\|\|g_\tau\|$, and $ab+bc+ca\le a^2+b^2+c^2$. So the constant $1-2\kappa$ is right, and $\kappa<\frac12$ makes $V_X+V_Y+V_Z$ direct with $N\le\|g\|^2/(1-2\kappa)$. Correct.

**(b) Step 3.**
- (a) S46466(2) applies with $A=H^\sigma_r$ ($r<n/6<n/2$), $\mathcal L=L_\sigma$ (unit vectors), and a basis of $V_\sigma/(V_\sigma\cap A)$ chosen from $L_\sigma$. A spanning set contains such a basis, and a sub-sum of the $\ell_\sigma\ge0$ is at most $\delta n$. If $V_\sigma\subseteq A$, then $m=0$ and $\mu=1$. The definition of $\mu$ is that of S46461, so $\|P_\sigma r_\sigma\|^2\le(1-\varphi)\|r_\sigma\|^2$ for $r_\sigma\in V_\sigma\ominus I_\sigma$. Correct.
- (b) $\langle i_\sigma,P_\sigma r_\sigma\rangle=\langle P_\sigma i_\sigma,r_\sigma\rangle=\langle i_\sigma,r_\sigma\rangle=0$, so the two parts of $P_\sigma g_\sigma$ are orthogonal. Correct.
- (c) $I_\sigma\subseteq I$ gives $g\perp i_\sigma$, so $0=\langle i_\sigma,g\rangle=\|i_\sigma\|^2+\langle i_\sigma,r_\sigma\rangle+\sum_{\tau\ne\sigma}\langle i_\sigma,g_\tau\rangle$. The middle term is $0$. Step 2 applies because $i_\sigma\in V_\sigma$ and $g_\tau\in V_\tau$. This gives $\|i_\sigma\|\le\kappa T_\sigma$ with $T_\sigma=\sum_{\tau\ne\sigma}\|g_\tau\|$. Then $T_\sigma^2\le2\sum_{\tau\ne\sigma}\|g_\tau\|^2\le2N$. Correct.
- (d) $\|P_\sigma g\|\le\|P_\sigma g_\sigma\|+\sqrt\theta T_\sigma$. Squaring gives a cross term $2\sqrt\theta\|P_\sigma g_\sigma\|T_\sigma\le2\sqrt\theta\|g_\sigma\|T_\sigma$. By AM-GM, $\|g_\sigma\|T_\sigma\le\|g_\sigma\|^2+\frac12\sum_{\tau\ne\sigma}\|g_\tau\|^2\le N$. Then (a)-(c) with $\|r_\sigma\|\le\|g_\sigma\|$ and $1-\varphi\ge0$ give the display. Summing three copies of $(2\kappa^2+2\sqrt\theta+2\theta)N$ gives exactly $\eta N$, so $\eta=6(\kappa^2+\sqrt\theta+\theta)$ suffices.

**(c) Step 4.** $\Sigma(g)\le(1-\varphi+\eta)N\le\frac{1-\varphi+\eta}{1-2\kappa}\|g\|^2$, with $1-\varphi+\eta\ge0$. S47380(1), lower half, needs only $\epsilon_0<\frac12$. Also $(1-2\kappa)(1-2\epsilon_0)\ge1-x>0$, where $x<\varphi\le1$ follows from the hypothesis. For unit $g$, $\frac{\varphi-\eta-x}{1-x}\ge\varphi-\eta-x>0$. The intersection claim: $I_\sigma\subseteq H^\sigma_r\cap V_\sigma\subseteq U_r\cap V_2$. For $v\in U_r\cap V_2$, write $v=i+g'$ with $i\in I$ and $g'\in V_2\ominus I$. Then $g'\in U_r\cap(V_2\ominus I)=0$. So $U_r\cap V_2=I$, $V_2\ominus(U_r\cap V_2)=V_2\ominus I$, and the bound is $\mu$ in the sense of S46461. If $V_2\ominus I=0$, then $\mu=1$. Correct.

**(e) Hypotheses and definitions.** $\ell_\sigma$ (dimension of the affine support in the $\sigma$-basis) is the same in S46466(2), S47380, Lemma 3.2 and S47420. $\mu$ is that of S46461 throughout. $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ are those of S46460. $\mathcal B$ is that of S2303 and equals $\mathcal S$ of S46464. The defect in S47421 is that of S46460 (S43700), as in S46464.

**Empty groups and dependent terms.**
- An empty group gives $V_\sigma=0$, $g_\sigma=0$ and $I_\sigma=0$, and every step goes through. The only gap is the list that is empty altogether (issue 1).
- Dependencies inside a group are harmless. Step 1 overcounts the phases, the support union in step 2 is unaffected, and S46466(2) picks a basis from the list.
- Across groups, step 2 holds with no hypothesis on independence, so $\kappa<\frac12$ itself forces $V_\sigma\cap\sum_{\tau\ne\sigma}V_\tau=0$. For example, a state in both $L_X$ and $L_Z$ gives $1=\langle s,s\rangle\le\kappa$. Its $Z$-amplitudes are $2^{-\ell_Z/2}$, so step 1 forces $\mathcal B(w)\ge2^{c_Z}$ and $|S_Z|\mathcal B(w)2^{-n}\ge1$. That is consistent with the bound.

So the Statement holds as written for every nonempty list.

**(d) Numbers (recomputed).**
- $h(1/30)=0.210842<0.2109$ and $r=8\lfloor n/240\rfloor\le n/30<n/2$, so $|K_r|=2\binom n{\le r}\le2^{1+0.2109n}$ and $\epsilon_0\le2^{1-0.2891n}\le2^{1-0.289n}$.
- $\theta\le2^{1+0.2109n+0.23n-n}=2^{1-0.5591n}$, so $\sqrt\theta\le2^{0.5-0.27955n}\le2^{0.5-0.2795n}$.
- $\kappa^2\le2^{0.1n+0.23n-n}=2^{-0.67n}$, so $\kappa\le2^{-0.335n}<\frac12$.
- $\kappa^2$ and $\theta$ are each at most $2^{0.5-0.2795n}$ for $n\ge2$. So $\eta\le18\cdot2^{0.5}\cdot2^{-0.2795n}=25.5\cdot2^{-0.2795n}\le2^{5-0.2795n}$.
- Total: $\eta+2\kappa+2\epsilon_0\le(32+2+4)2^{-0.2795n}\le2^{6-0.2795n}$.
- $2^{6-0.2795n}\le2^{-\delta n-1}$ iff $(0.2795-\delta)n\ge7$. With $0.2795-0.1023=0.1772$ this needs $n\ge40$, so $n\ge300$ suffices. Then $\varphi>\eta+2\kappa+2\epsilon_0$ and $\mu\ge2^{-\delta n}-2^{-\delta n-1}=2^{-\delta n-1}$.
- $\beta=\log_2(1/\cos^2(\pi/8))=0.228447$, so $\mathcal B(w)\le2^{(\beta-\delta-\eta')n}\le2^{0.23n}$.
- From $w\ge1$ we get $\log_2(2w)\ge1$, so $12\sqrt w\le0.23n$ and $w\le(0.23/12)^2n^2<n^2$. Also $n^2\le2^{0.1n}$ for $n\ge144$, so certainly for $n\ge300$.
- S46464 hypotheses at $J=\lfloor n/240\rfloor$ ($\ge1$), $r=8J$: $n\ge6$; $J\le n/64$; $\rho\le\frac1{30}<1-F=0.146447$; $\epsilon_0\le2^{1-86.7}\le\frac18$. $D(\frac1{30}\|1-F)=0.102378$ (recomputed), which is $>0.1023$, and $D(\cdot\|p)$ decreases on $[0,p]$.
- Each list entry contributes $2^{\ell_\sigma}\ge1$ to $w$, so $k\le w$. $\mathcal S=\mathcal B$ is increasing, so $\mathcal S(k)\le\mathcal B(w)$ and $\mathcal S(k)F^n\le2^{-(\delta+\eta')n}$.
- $\mathrm{cap}\le2^{\delta n+1}(2^4\cdot2^{-0.1023n}+2\cdot2^{-(\delta+\eta')n})=2^5\cdot2^{-(0.1023-\delta)n}+2^2\cdot2^{-\eta'n}\le36\cdot2^{-\min(\cdot)n}\le2^6\cdot2^{-\min(0.1023-\delta,\eta')n}$. Correct.
- Theorem M's hypotheses in the corollary: $r<n/6$, $\epsilon_0<\frac12$, $\kappa<\frac12$ and $\varphi>\eta+2\kappa+2\epsilon_0$ all hold.

**Comparison with S47380.** The remark "with one nonempty group this is S47380(2), with slightly worse constants" is true. "Slightly" undersells the loss: $\sqrt\theta$ replaces $\theta$, which halves the error exponent. The margin still holds.

### Issues

1. **Empty list (S47420, repairable).** The Statement allows a finite list with all three groups empty. Then $w=0$, and $\mathcal B(0)=2^{12\sqrt{0\cdot\log_20}}$ is undefined (S2303 defines $\mathcal B$ for $k\ge1$). The conclusion is trivially true ($V_2=0$, $\mu=1$), but the quantities are not defined. Fix: add a line to the S47420 Description saying that for the empty list $\mathcal B(0):=1$ and the claim is trivial. The Statement is immutable, and no successor card is needed. Theorem M in the proof file should say "nonempty", as S47421 does.
2. **Meaning of $\oplus$ (S47420, cosmetic).** In "$V_2=V_X\oplus V_Y\oplus V_Z$" and "$\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$", the sums are direct but not orthogonal. The ledger uses $\ominus$ for orthogonal complements (S46461), so the reader may take $\oplus$ as orthogonal. Fix: in the Description and the proof file, say "direct (not orthogonal) sum".
3. **Normalisation in step 4 (proof file, cosmetic).** The display $\|P_{U_r^\perp}g\|^2\ge1-\frac{\Sigma(g)}{1-2\epsilon_0}\ge1-\frac{1-\varphi+\eta}{1-x}\|g\|^2$ mixes a unit $g$ with $\|g\|^2$. Fix: "for unit $g\in V_2\ominus I$: $\|P_{U_r^\perp}g\|^2\ge1-\frac{\Sigma(g)}{1-2\epsilon_0}\ge1-\frac{1-\varphi+\eta}{(1-2\kappa)(1-2\epsilon_0)}\ge\frac{\varphi-\eta-x}{1-x}\ge\varphi-\eta-x$". Also note that $x<\varphi\le1$ gives $1-x>0$.
4. **Theorem M omits one conclusion (proof file, cosmetic).** The card states $V_2=V_X\oplus V_Y\oplus V_Z$, but Theorem M in the proof file does not. Step 2 proves it. Fix: add it to Theorem M's conclusion. Also replace "slightly worse constants" by "with $\sqrt\theta$ in place of $\theta$". The S47420 Description has the same wording ("slightly better constants").
5. **Name clash $\eta$ (S47421 against S47420, cosmetic).** S47420 uses $\eta=6(\kappa^2+\sqrt\theta+\theta)$, and S47421 uses $\eta$ for the free margin. The proof file calls the margin $\eta'$; the cards do not. Fix: in the S47421 Description, say that its $\eta$ is the margin and not the $\eta$ of S47420. Neither Statement needs to change.

No fatal issue. The constants $1-2\kappa$ and $\eta=6(\kappa^2+\sqrt\theta+\theta)$ are exactly what the argument gives. Every cited card is used within its hypotheses: S2303(2), Lemma B, Lemma 3.2, S46466(2), S47380(1), S46464 and S46460. The $2^6$ in S47421 is in fact 36.
