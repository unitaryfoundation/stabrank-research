# Referee T04 (round 39), line L02: S4465, S4466, S4467, S4468

Independent referee of `attacks/round39-fullsupport/L02-note.md`, Sections 4.3, 7, 8, 9. No statement here rests on Facts 5 or 6 of the brief.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4465 | Correct | yes | Telescoping, the term count $t+r$, codimension $\le1$, S4394(A) with $t_0=1$, $\mathbb E_w\|(1-\tau_w)g\|^2=2\|D_jg\|^2$ and Cauchy-Schwarz all check; the constant $4q^2$ and both corollaries recomputed. |
| S4466 | Correct | yes | (1) Parseval on $M$ plus density $2^{-t}$. (2) $\dim W_k\ge n-(r+1)(k-1)>2r$ exactly for $k\le d$; Chevalley; cosets collapse on $A$; S3444(2) applies since $d\ge1$. |
| S4467 | Correct | yes | Counts $r(0)=s$, $r=c$, $r=2$, $r=2$ sum to $s^2$; the $E$ formula is exact; $K=19$, $E=89$, $E/s=17.8$; ratio at least $c^{1/2}/26$ along $m=\lceil c^{3/2}\rceil$. |
| S4468 | Correct | yes | $K=1/(p_0+h)$ rederived; Warning and $RM(2,n)$ constraints valid; vertex, derivative and $\frac1{16}+\frac9{112}=\frac17$ recomputed; equality at densities $(1,3,3,9)/16$. |

## Notes

**`uses` corrections:** none. Every listed card is invoked. S4271 (definition of $\Lambda_{\mathrm{fs}}$, $t$) is reached through S4394. Chevalley, Warning and the $RM(2,n)$ distance are external and standard.

**S4465.**
- $\bar\pi R$ is again $r$ phases. $\tau_a\phi$ is a phase up to a scalar. For $a\in Y_{<j}$, $w\in Y_j$: $p\in T_i$, $i\ne j$, is killed, and $\tau_ap=p$ for $p\in T_j$, so at most $t+r$ terms remain.
- Cases of $\psi(1-\zeta(-1)^\ell)$: $\ell=0$ gives a multiple of $\psi$. $\ell\ne0,\zeta=\pm i$ gives $(1-\zeta)\psi\, i^{\pm\ell}$, a phase since $\ell\equiv\sum_Ix_i-2\sum_{i<j}x_ix_j\pmod4$. $\ell\ne0,\zeta=\pm1$ gives $2\psi\mathbf 1_H$, $t(\cdot)=1$.
- Normalisation: $\||v\rangle\|^2=\|F\|_2^2$ and $|F(x)|\le\Lambda_{\mathrm{fs}}$. Tight at $t+r=1$, $\zeta=-1$: $|F(x_0)|^2=4=2\cdot1\cdot\|F\|_2^2$.
- Padding gives length exactly $t+r$, so monotonicity of $\mathcal B_{\mathrm{DP}}$ is not needed.
- Consistency: $q=1$, $Y_1=\mathbb F_2^n$, $T_1=\emptyset$ gives $K\le1+4\mathcal B_{\mathrm{DP}}(r)$, the first option of the recursion for $\mathcal B_{\mathrm{DP}}(r+1)$ in S3421(1).
- S4460 assumes $V\ne0$: since $1\in V$ after $\pi=1$, $E_*V\ne0$; if $(1-E_*)V=0$ the second term is simply absent. The step also uses monotonicity, S4460(a), as $V\subseteq E_*V\oplus(1-E_*)V$.
- Ranges: $k=0$ reproduces the $\delta_0$ clause. A negative bound on $\dim Y_0$ is vacuous. $k>n$ is excluded because the hypothesis has $\log_2 0$.

**S4466.**
- (1) The note's "$\ge$" is equality by Parseval. Normalisation at $0$ is not needed. $t=0$ gives $K\le s$, $s=1$ gives $K\le2^t$.
- (2) The largest $k$ with $(r+1)(k-1)<n-2r$ is $\lceil(n-2r)/(r+1)\rceil=d$, and $n>2r$ gives $d\ge1$. Bilinear expansion on $A$ checked. Tests: $(r,n)=(0,n),(1,3),(1,4),(1,5),(1,6)$ give $d=n,1,1,2,2$; the last three equal the Witt indices of the elliptic form on $\mathbb F_2^4$, the parabolic form on $\mathbb F_2^5$ and the elliptic form on $\mathbb F_2^6$.
- The note says "with phases $\theta_t|_A$" without proof. This is standard: project the stabilizer state onto $A$ and apply a CNOT circuit taking $A$ to $d$ coordinates.
- Direct check at $r=1,n=3$: the claim is $K\ge\mathrm{fs}(|0\rangle)=2$. $K=1$ is impossible: $|\delta_0|=|\alpha+\beta h|$ would be constant on the level set of $h$ through $0$, which has density $\ge\frac14$, so at least two points.
- Description, not sealed: the bound $K\le2s$ for $\{L_0L\}$ holds but is not sharp. All these phases equal $1$ on $M=\{L_0=0\}$, so the proof of (1) gives $K\le2$. The PFR remark recomputes to $n^{1/6-o(1)}$.

**S4467.**
- $\sum_ur(u)=s+(c-1)c+2mc+m(m-1)=s^2$. Low cases: $(a,m)=(0,0)$: $E=1$. $(1,0)$ and $(0,1)$: $E=8$, $K=4$. $(1,1)$: $E=21$, $K=7$. $(0,m)$: $E=3s^2-2s$.
- Non-vacuous: $\kappa=3$ iff $p$ is real with mean $-\frac12$ (rank-2 petal at the rare point). Order-4 phases have $m_0^2+m_1^2-m_0\le\frac74<2$, so $\kappa<3$, and $S$ is real as required.
- Growth: with $m=\lceil c^{3/2}\rceil$, $c^{3/2}\le s\le3c^{3/2}$ and $E\le26c^3$, so $E/s\le26c^{3/2}$ while $K\ge c^2$.
- Title, not sealed: "$K=E/s$ on groups" means the sharp value only. The group $\{1,\chi\}$ with $\chi$ a character has $K=2$, $E/s=4$. The Description does say "sharp". The letters $a,c$ are used twice in the sealed text, harmlessly.
- Description checks: $E\ge3s^2-2s$ in characteristic 2; factor $2$ for the monotone version on this family holds.

**S4468.**
- Span constraint $f_0-f_1-f_2+f_3=0$ checked on $\alpha+\beta a+\gamma b$. Lagrange gives $h=(\sum1/p_i)^{-1}$.
- If some $p_i=0$ then $t\ge\frac14$ by the level-set bound, so that case falls in $K\le4$. Example: $a=(-1)^{x_1}$, $b=(-1)^{x_1x_2}$, $x_0=0$: densities $(\frac12,\frac14,0,\frac14)$, $K=2$.
- For $t<\frac14$: harmonic-type $h$ is concave on a simplex with vertices $(\ell,\ell,\frac12+t)$ up to order, $\ell=\frac14-t>0$. $h(t)=N/D$, $N=\frac18-\frac t4-t^2$, $D=\frac54+t$; $h'$ matches the note.
- Equality: densities $(1,3,3,9)/16$, $h=\frac9{112}$, $K=7$; also $1+3+3$ by S4464(2).

## Flags

- New cards taken as given, whose clauses I also rechecked: S4460(a),(e),(f) (for S4465, S4466), S4460 definition of $K$ and (g) (for S4467, S4468), S4464(2) (for S4467 and the equality in S4468).
- S3444(2) is used through its inequality only. Its History records wrong citations in the sealed prose (Q15, Minor); the inequality stands.
