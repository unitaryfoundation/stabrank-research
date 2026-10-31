# Referee Q14 (group P07), round 38

Referee of S4383 against `attacks/round38-prove/P07-note.md`, section 7. Date 2026-10-31. I did not write the proof.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4383 | Correct | yes | S3401, S3403 give $\varpi^2c'\in R^7$ and $\varpi^{1+m}\alpha\in R$; mod $\varpi^2$ reduction makes $\{S\ne0\}$ a hyperplane; deficit count aligns a heaviest column, so $\psi$ is a stabilizer state in $V$. All steps checked. |

## Roots

The list names no root. S3404 is the root the card's Description addresses, so it is recorded here for information.

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3404 (not listed) | S4383 closes the alternative $S(A)\subseteq\{0,\pm8,\pm8i\}$ on the three realisable Class II profiles | yes for S4383's part | Whole-regime closure also needs S4381, a new card taken as given here and refereed in another batch. Not part of the sealed text of S4383. |

## Notes

Steps checked, in order of the proof.

1. **$\epsilon_0=1$.** Each profile has a coordinate of absolute value 1. Two profiles have $\max=3$, so $3k\le5$ gives $k=1$ by S3401(2), (3). For $(1^4,2^3)$ I did not rely on the card's "direct inspection" and rechecked it by hand. After column signs the rows are $\pm x_e$, $x_e=\mathbf 1-2e_j-2e_p$, $e\in K_{4,3}$. If $G$ is the edge set of six rows with $\kappa$ components, the kernel is $\{z:z_j+z_p=c,\ \sum z=2c\}$, of dimension $\kappa$. So rank 6 forces a spanning tree. For a tree and $l$ deleted, the matrix determinant lemma with $Bf=\mathbf 1$, $f_l=0$ gives $|\det|=64|1-\frac12\#\{\text{opposite side of }l\}|$, that is 32 or 64. So $k=1$.
2. **$c'$.** S3401(4) gives $2c'\in R^7$: rows lie in $K$, where $\tau_l$ is real and $t'=t$. The first column is all ones because $\tau_1\equiv1$. S3401 needs no hypothesis on $\rho_{\max}$.
3. **$\kappa\in\varpi R$.** S3403(1) at a point with $v(S(x))=m$ gives $\varpi^{1+m}\alpha\in R$. If $m\le5$ then $\varpi^6\alpha\in R$, and $\varpi^6c=\varpi^4d+(\varpi^6\alpha)w_0\in R^7$.
4. **$m\le6$.** $L^1$ is $10,10,12$. A non-zero $z$ with $v(z)\ge7$ is $8(1+i)z'$, with $|\mathrm{Re}|+|\mathrm{Im}|\ge16$. So if $m=6$, then $S(x)=8(p+qi)$ with $|p|+|q|\le1$.
5. **Hyperplane.** $\tau_l\equiv1+\varpi\ell_l\pmod{\varpi^2}$ holds since $i-1-\varpi=-2$. At $x=0$: $\sum d_l=\varpi^2t(0)$, so $D\equiv0\pmod{\varpi^2}$. Then $\kappa_1\psi\equiv\lambda\pmod\varpi$ with $\lambda$ linear. Since $m=6$, $\psi$ is $0$ or a unit, so $\{S\ne0\}=\{\lambda=1\}$. This agrees with Lemma 9.1 of `attacks/round35-repair/W2-A-note.md`, case $f=2$.
6. **Deficit.** $\sum a_lh_l=8$, so the real deficit is $L^1-8$ and $\sum a_l\mathrm{Im}\,h_l=0$. I rechecked the three cases. $(1^5,2,3)$: cost $\ge3>2$. $(1^4,2^3)$: $h=-1$ costs 4, $h=\pm i$ costs 2 and leaves imaginary sum $\pm2$. $(1^3,2^3,3)$: $h=-1$ costs 6; $h=\pm i$ costs 3 and leaves exactly one weight-1 column at $\pm i$, imaginary sum $\pm3\pm1\ne0$. The column $l_3$ is fixed in advance and the argument runs at each $x\in H$, so $S=8\,\mathrm{sgn}((w_0)_{l_3})\tau_{l_3}\mathbf 1_H$ on all of $A$.
7. **Conclusion.** $\tau_{l_3}\mathbf 1_H$ is a stabilizer state in the sense of S0100, lies in $V$, and $\psi$ is a unit multiple of it ($\varpi^6=-8i$). So $\varpi^2t\in L_S(V)$ in that branch. Otherwise $\varpi^6t=\varpi^4(\varpi^2t')+\varpi^6\alpha S\in L_B$. $L_S(V)$ has full rank, so $\varpi^6L_V\subseteq L_S(V)$ gives $a_{\max}(V)\le6$.

**Ranges.** $k=2$ is excluded for $(1^4,2^3)$ by note 1 and for the other two by $3k\le5$. $t=0$: $\alpha=0$, in the branch $\kappa_1\in\varpi R$. Fibres are non-empty and $0\in K$. All three profiles have full support, so $\mathrm{sgn}$ is defined. $S\not\equiv0$ by independence, so $m$ exists. $H$ is a proper hyperplane missing $K$, consistent with $S|_K=0$.

**Hypotheses.** The sealed text omits $\rho_{\max}=6$ from the setting of section 3. This is harmless: no step uses a fibre other than $K$, so the card holds for $\rho_{\max}=7$ as well.

**`uses`.** Complete: S0100 (lattices, $a_{\max}$), S2462 (normalisation, clause 1 on $K$), S3401 (2)-(4), S3403 (1), (3). S3402 enters only through S3403. "As in S3404(1)" in the note is notation only: that clause is rederived from S3401 and S3403, so S3404, which is `stated`, is rightly left in `related`. S4381 is not needed for the sealed text.

**Procedure.** The list points to no report section. The report is short and I read it whole before forming a verdict; nothing in the verdict rests on it.

## Flags

1. S3401 is declared `refereed`, but its effective status is `stated` through `uses: S3400`, so S4383 will build as conditional, and tainted if S3400 is deprecated. S3401's proof does not invoke S3400, and the $k=1$ needed here is rechecked by hand in note 1. Drop the edge S3401 to S3400.
2. S3401(3) and the Statement of S3404 still count 14 of 15 profiles and call nine realisable. These sealed labels are stale against S4381. They do not affect S4383.
3. The Description's "the Class II corank-1 regime at $M=7$ is finished" rests on S4381, a new card taken as given here.
