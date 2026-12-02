# Referee report on S42045

Verdict: Correct

Card: `ledger/cards/S42045-block-partition-certificates-give-SA-T-including-bell-pair-blocks.md` (Statement checked as written).
Proof: `attacks/auto-S41673-entangled-spans/01-block-certificates.md`, Theorem 1 and Proposition 2. Every value below was recomputed by hand; no script was run.

## Findings

1. **Part 1, reduction (kernel convention).** With $\tilde x_A=x_A/\langle T|x_A\rangle$ one has $\langle\tilde x_A|\tilde x_B\rangle=\langle x_A|x_B\rangle/(\overline{\langle T|x_A\rangle}\langle T|x_B\rangle)=\prod_jk(A_j,B_j)$, which matches the card's $k(a,c)=\langle a|c\rangle/(\overline{\langle T|a\rangle}\langle T|c\rangle)$ (conjugate on the bra side). For $\psi=\sum_Av_A\tilde x_A$: $\langle T|\psi\rangle=\sum_Av_A$ and $\|\psi\|^2=\sum_{A,B}\bar v_AK_{AB}v_B=v^*Kv$. Since $|T\rangle^{\otimes n}$ is a unit vector, $\|P_WT^{\otimes n}\|^2=\sup_{\psi\ne0}|\langle T|\psi\rangle|^2/\|\psi\|^2$, which is $(\ast)$. Correct.

2. **Part 1, Schur step.** $k_j\succeq0$ (a Gram matrix of the $\tilde a$, $a\in L_j$), $M_{L_j}=\sum w_PE_P\succeq0$ (nonnegative weights, each $E_P$ block diagonal with all-ones blocks), and $k_j\succeq M_{L_j}$ by the certificate. The identity $X\circ U-Y\circ V=X\circ(U-V)+(X-Y)\circ V$ uses $X\succeq0$, $U-V\succeq0$, $X-Y\succeq0$, $V\succeq0$, all available. On $L_1\times\dots\times L_m$ the product is really a Kronecker product (equivalently a Schur product of the pulled-back matrices $k_j(A_j,B_j)$, which stay PSD); the same identity holds for $\otimes$, and induction on $j$ gives $\bigotimes_jk_j\succeq\bigotimes_jM_{L_j}$. Restriction to the words $\mathcal A$ is a principal submatrix, so the inequality survives. Correct.

3. **Part 1, same-class matrix and Cauchy-Schwarz.** Expanding $\bigotimes_j\sum_Pw^{(j)}_PE_P$ gives $\sum_{(P_j)}\prod_jw^{(j)}_{P_j}E_{(P_j)}$ with $E_{(P_j)}(A,B)=\prod_j[A_j\sim_{P_j}B_j]$. The relation "$A_j\sim_{P_j}B_j$ for all $j$" is an equivalence relation on words (intersection of pulled-back equivalences), so on $\mathcal A$ this is exactly the same-class matrix of its $N\le R$ classes and $v^*E_{(P_j)}v=\sum_c|\sum_{A\in c}v_A|^2\ge|\sum_Av_A|^2/N$. Summing, $v^*Kv\ge\Xi^m\,\mathbb E[1/N]\,|\sum v_A|^2$ with $\Xi^m=\xi^{bm}=\xi^n$ and $\Pr[P_j=P]=w^{(j)}_P/\Xi$ a probability (weights $\ge0$, sum $\Xi$). Hence the capture is $\le F^n(\mathbb E[1/N])^{-1}\le RF^n$ as $\mathbb E[1/N]\ge1/R$. Correct.

4. **Part 1, dependent spanning words.** The lower bound $v^*Kv\ge\xi^n\mathbb E[1/N]|\sum v_A|^2$ holds for every coefficient vector $v$, so the ratio bound holds for every representation of every $\psi\ne0$; non-uniqueness of $v$ is irrelevant, and $v^*Kv=0$ (i.e. $\psi=0$) forces $\sum v_A=0$. Letters equal up to a phase are also harmless ($k$ is phase invariant). No gap.

5. **Part 2, kernel values** ($\omega=e^{i\pi/4}$). $\langle T|+\rangle=(1+\bar\omega)/2$, $\langle T|{+i}\rangle=(1+\bar\omega i)/2=(1+\omega)/2$, $|1+\omega|^2=2+\sqrt2$, so $|\langle T|+\rangle|^2=|\langle T|{+i}\rangle|^2=(2+\sqrt2)/4=F$ and $k(+,+)=k(+i,+i)=\xi=4-2\sqrt2=1+\kappa$. $(1+\omega)^2=\omega(2+\sqrt2)$ and $\langle+|{+i}\rangle=(1+i)/2=\omega/\sqrt2$, so $k(+,+i)=\frac{\omega/\sqrt2}{\omega(2+\sqrt2)/4}=\frac{2}{1+\sqrt2}=2\sqrt2-2=1-\kappa$ (real, so symmetric). Products: $k(a,b)=k(b,c)=\xi(1-\kappa)$, $k(a,c)=(1-\kappa)^2$, diagonal $\xi^2$.
   Bell letter $\beta=(|00\rangle+i|11\rangle)/\sqrt2$ (stabilizer: $(I\otimes S)$ of a Bell state). $\langle TT|\beta\rangle=(1+\bar\omega^2i)/(2\sqrt2)=1/\sqrt2$, so $k(\beta,\beta)=2$. $\langle a|\beta\rangle=(1+i)/(2\sqrt2)=\omega/2$, $\overline{\langle TT|a\rangle}=\omega(2+\sqrt2)/4$, giving $k(a,\beta)=\frac{2\sqrt2}{2+\sqrt2}=1-\kappa$. $\langle c|\beta\rangle=(1+(-i)^2i)/(2\sqrt2)=(1-i)/(2\sqrt2)=\bar\omega/2$, $\overline{\langle TT|c\rangle}=\bar\omega(2+\sqrt2)/4$, so $k(c,\beta)=1-\kappa$. $\langle b|\beta\rangle=(1+(-i)i)/(2\sqrt2)=1/\sqrt2$, $\overline{\langle TT|b\rangle}=|1+\omega|^2/4=F$, so $k(b,\beta)=1/F=\xi$. All agree with the proof; all off-diagonal values are real.

6. **Part 2, distances.** With $\Xi=(1+\kappa)^2$: $d(a,b)=d(b,c)=\xi(\xi-1+\kappa)=2\kappa\xi$; $d(a,c)=(1+\kappa)^2-(1-\kappa)^2=4\kappa$; $d(a,\beta)=d(c,\beta)=1+2\kappa+\kappa^2-1+\kappa=\kappa(3+\kappa)$; $d(b,\beta)=\xi(\xi-1)=\kappa\xi$. All as stated.

7. **Part 2, cut weights.** Separated pairs per cut: $\{a\}$ ($2\kappa$): $ab,ac,a\beta$; $\{c\}$ ($2\kappa$): $ac,bc,c\beta$; $\{a,c\}|\{b,\beta\}$ ($\kappa^2$): $ab,a\beta,bc,c\beta$; $\{\beta\}$ ($\kappa$): $a\beta,b\beta,c\beta$; $\{b\}$ ($\kappa^2$): $ab,bc,b\beta$. Sums: $ab$: $2\kappa+2\kappa^2=2\kappa\xi$; $ac$: $4\kappa$; $bc$: $2\kappa+2\kappa^2$; $a\beta$, $c\beta$: $3\kappa+\kappa^2$; $b\beta$: $\kappa+\kappa^2=\kappa\xi$. All six match $d$ exactly.

8. **Part 2, total and PSD.** Total cut weight $5\kappa+2\kappa^2$; the remainder on the one-class partition is $\Xi-5\kappa-2\kappa^2=1-3\kappa-\kappa^2=18\sqrt2-25\approx0.456>0$ (using $\kappa^2=17-12\sqrt2$; $18\sqrt2=\sqrt{648}>25$). Numerically $5\kappa+2\kappa^2\approx0.9167<\Xi=24-16\sqrt2\approx1.3726$. Then $M(x,y)=\Xi-d(x,y)=k(x,y)$ off the diagonal, $M(x,x)=\Xi$, and $k-M=\mathrm{diag}(0,0,0,2-\Xi)$ with $2-\Xi=16\sqrt2-22\approx0.627>0$. PSD holds.

9. **Definition of "certified".** The Statement's definition (weights $w_P\ge0$ on set partitions of $L$, $\sum_Pw_P=\xi^b$, $k|_{L\times L}-\sum_Pw_PE_P\succeq0$) is word for word the proof's "partition certificate" with $\Xi=\xi^b$. Part 1 uses exactly nonnegativity (for $M\succeq0$ and the probability), the total $\xi^b$ (to get $\xi^n$), and the PSD gap; Part 2 supplies all three. Consistent.

## Remarks (not affecting the verdict)

- The proof names a letter $b$ while $b$ is also the block size; harmless but worth renaming in a later revision.
- The Description's claims that $1/2$ is the largest fidelity of an entangled two-qubit stabilizer state with $T^{\otimes2}$, and the Corollary on symmetric images of $L_\beta$, are outside the Statement and were not refereed.
