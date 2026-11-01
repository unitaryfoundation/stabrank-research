# Referee T02: round 39, line L01 (S4455-S4459)

Proof note: `attacks/round39-fullsupport/L01-note.md`, Sections 0, 2, 6-9. Prover: agent L01. Referee: T02, independent.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4455 | Minor | yes | Clauses 1-2 and the count are right. The proof's inequality covers integer $t$ only: at $n=1,2,4$ the floor of the threshold fails it. Using $\prod_k(1+2^{-k})<2.4$ repairs every real $t$. |
| S4456 | Correct | yes | $\mathrm{Tr}(axy)$ forms are additive and nondegenerate, so every pair has rank $m$ and overlap $2^{-m/2}$, except one orthogonal pair. $2^m+1$ distinct phases sit in dimension $2^m$. Checked at $m=1,2$. |
| S4457 | Wrong | no | $\mathcal B=3s-2$ needs $\mathbb E\pi=\pm\frac12$. Take $\pi=(-1)^{uv+w}$, form rank 2, with $L=q=1$: the family is orthonormal, so $\mathcal B=3\ne7$. The cluster and cost clauses stand. |
| S4458 | Correct | yes | The Schwartz-Zippel induction on the cube is complete, including $f_1=0$, $D=0$ and $D\ge n$. Both tight examples recomputed. |
| S4459 | Minor | yes, vacuously | The hypothesis never holds for $s\ge2$: $(a,a,c,c)$ with $a\ne c$ has form $0$. Excluding those quadruples gives a real theorem with density $\ge\frac1{16}$, not $\frac1{12}$. Replace by a successor. |

## Notes

### S4455

- Clause 1 is immediate. Clause 2: the $P_l$ are commuting and Hermitian, so $\Pi$ is an orthogonal projector. $\Pi\delta_0$ is a multiple of a stabilizer state, so "certificate" is read up to scalar, as in `IsStabP`. Then $\psi(0)=\|\Pi\delta_0\|^2\ne0$ and $\langle\psi,\phi\rangle=\langle\delta_0,\Pi\phi\rangle=0$.
- Clause 3, rechecked: $(m,q)\mapsto B$ with $B_{ii}=m_i$ mod $2$, $B_{ij}=q_{ij}$ is a surjective homomorphism onto symmetric matrices. Restriction to $A$ is onto, because a phase in coordinates of $A$ extends by ignoring the complement. So $\bar\tau\phi|_A$ has a uniform form.
- $P_1,\dots,P_4=\frac12,\frac12,\frac7{16},\frac7{16}$ from both the recurrence and the product; $k=2$ agrees with direct count $4/8$. The Schur complement steps are right. The limit is $0.4194$, so $1-P_k\le0.59$ for all $k$, and $k=0$ gives probability $0$.
- Count: $2^n\prod_k(2^k+1)$ is $6$ at $n=1$ and $60$ at $n=2$. It is a classical fact with no card.
- **Slip.** The proof draws "$t$ independent phases" and displays the inequality at the threshold. For real $t$ only $T=\lfloor t\rfloor$ phases are allowed. At threshold, $n=1,2,4$ give $T=5,9,21$ and $T\log_2(1/0.59)=3.81,6.85,15.98$, below $\frac12n^2+\frac32n+2=4,7,16$.
- **Repair.** $\frac23n^2$ has fractional part at most $\frac23$, so $T\ge\frac23n^2+2n+\frac73$. Since $\prod_{k\ge1}(1+2^{-k})<2.4$, there are at most $2^{n^2/2+3n/2+1.27}$ states, and $0.76\,T>\frac12n^2+\frac32n+1.27$.
- Small check: at $n=1$, $\{|+\rangle,|{+i}\rangle\}$ has no certificate, by inspection of the five candidates.

### S4456

Every step rechecked, including Lemma 0.2, by expanding the integer lift mod $4$. Distinctness: forms differ for $a\ne b$, and $\theta_0\chi$ differs from $\theta_0$ by a nontrivial character. $m=1$: phases $1,i^x,(-1)^x$, overlaps $2^{-1/2},2^{-1/2},0$. $m=2$: the forms $\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right),\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right),I$ are invertible and sum to $0$; $|\mathbb E\,i^{x_1+x_2}|=\frac12$.

### S4457

Rechecked and correct: $r_{ii'}\le\log_2\Sigma_i+\log_2\Sigma_{i'}+2$, so $\varepsilon_{ii'}\ge\frac12$ across a tree edge. Degree at most $1$ plus connectivity gives $m\le2$. $I\ge\frac L2-\frac1{2(q+1)}\ge\frac{L-1}2$, also at $q=0$. Rank is twice the tree distance. $\sqrt s\le L+1$ at $L=q$. $L\le3$ is trivial.

**Counterexample to $\mathcal B=3s-2$.** The sealed text says "rank-$2$ real quadratic phases on pairwise disjoint blocks"; note Section 8 says pairs of variables, form $(-1)^{uv}$. Rank is the rank of $B$, the only rank in S4450 and S4270, and note Section 3 allows $\dim U=\rho+1$. Take $L=q=1$ on $\mathbb F_2^6$, $\pi_1=(-1)^{u_1v_1+t_1}$, $\pi_{1,1}=(-1)^{u_2v_2+t_2}$. Both forms have rank $2$ and both phases are real, on disjoint blocks. $\Phi=\{1,\pi_1,\pi_1\pi_{1,1}\}$, $s=3$. All three pairwise means vanish, so $\Phi$ is orthonormal, the leverage is $3$ everywhere, and $\mathcal B=3\ne7=3s-2$. Equality $|f|^2=3\mathbb E|f|^2$ holds at $f=1+\pi_1+\pi_1\pi_{1,1}$ where $\pi_1=\pi_{1,1}=1$.

Attacked: a real form-rank-$2$ phase is $\pm(-1)^{\ell_1\ell_2+\ell_3}$, with $\eta=\frac12$ if $\ell_3\in\langle\ell_1,\ell_2\rangle$ and $\eta=0$ otherwise. On a block of exactly two variables only $\eta=\frac12$ occurs, so the failure is the widening from the note's pairs to blocks.

**Clauses that stand.**
- Under the sealed hypotheses: size $s$; at most $2$ clusters; $e+\log_2\sum_i\Sigma_i\ge(L-3)/2$; at $L=q$, $\ge\frac12\sqrt s-2$. These use rank only.
- $\mathcal B=1+\sum_f(\frac2{1-\eta_f}-1)$, which lies in $[s,3s-2]$.
- $\mathcal B=3s-2$ when all $|\mathbb E\pi|=\frac12$, in particular on pairs, as in the note.

Successor: replace "blocks" by "pairs of variables", or add $|\mathbb E\pi|=\frac12$. The note's Theorem 8.1 stands for its own configuration.

### S4458

For $f\ne0$: if $f_1\ne0$ then $f(x',1)-f(x',0)=f_1(x')$, and the induction hypothesis for $f_1$ at degree $D-1$ closes it. Dividing by $\phi_*$ preserves density. Checks: $n=1$, $1-(-1)^x=2x$, density $\frac12=2^{-1}$; $D=0$, density $1$. Tight on $x_1x_2$, and on the tower, degree $2$ per block, $D=n$, $\delta_0$ of density $2^{-n}$. The example $\mathrm{span}\{1,(-1)^{x_lx_{l'}}\}$ has $D=2$.

### S4459

The written proof is valid under the sealed hypothesis: second moment $\ge\frac12\|c\|_2^2$, paired terms $\le2\|c\|_2^4$, rest $\le\|c\|_2^4$, then Cauchy-Schwarz.

**Defect.** Forms are over $\mathbb F_2$. For $a\ne c$ the quadruple $(a,a,c,c)$ has $\{a,a\}\ne\{c,c\}$ and form $B_a+B_a+B_c+B_c=0$, of rank $0<4\log_2s$. So no family with $s\ge2$ meets the hypothesis, and the card asserts nothing. The proof's "rest" bound $s^{-2}$ is false for these terms on real families: $\phi_a^2\bar\phi_c^2=1$.

**Repair, for a successor.** Require the rank bound only for quadruples with $\{a,b\}\ne\{c,d\}$ and not ($a=b$ and $c=d$). The excluded terms sum to at most $\sum_{a\ne c}|c_a|^2|c_c|^2\le\|c\|_2^4$, so $\mathbb E|g|^4\le4\|c\|_2^4$ and $\Pr[g\ne0]\ge\frac1{16}$. This is not vacuous: use a Sidon set $S\subseteq\mathbb F_{2^m}$ with $|S|\le2^{m/4}$ and the forms $S_a$ of S4456. I recommend deprecating S4459 with `superseded_by` rather than moving it to `refereed`, since its Description claims a result the sealed text does not give.

## Flags

- New cards taken as given: S4450 and S4451, cited by S4457. I rechecked only the clauses it uses. S4270 is `refereed`, and its defining identity is what the batch uses. S0001 is a definition.
- S4451 clause 3, last sentence, and its title: same flaw as S4457. S4457's successor must cite the $\eta_f$ formula. While grepping for users after reaching my S4457 verdict, I saw one line of `referee-T01.md` flagging the same point. I did not open that file.
- S4456 Description and note Section 7 Remarks: "the span is all functions, $\mathcal B=s-1$" is not proved for arbitrary $\theta_a$, as the Gram matrix is not diagonally dominant for $m\ge3$. I checked one lift at $m=2$. Not sealed.
- `L01-report.md` line 19 and the S4459 Description state density $\frac1{12}$ for Sidon-type families. That is empty until a successor exists, and then the constant is $\frac1{16}$.
- `uses`: S4455 and S4456 invoke the symmetric form of S4270, so add it. S4455 uses the stabilizer-state count, which has no card.
