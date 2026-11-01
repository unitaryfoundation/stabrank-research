# Referee T08: round 39, line L04 cards S4485-S4489

Independent referee of `attacks/round39-fullsupport/L04-note.md`, Sections 5-8 and 10, with Section 0 for (P1)-(P3). I wrote none of it. Facts 5 and 6 of the brief were not used.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4485 | Correct | yes | Fano colouring proof of $Q(3)\ge4$ rechecked step by step, including the reference change and the odd-weight fact; the three failed recursions follow from the values $Q(1..4)$, $\mathrm{fs}(D^2_1)=2$, $\mathrm{fs}(D^4_1)=4$. |
| S4486 | Correct | yes | Count $(2N)^s=2^{sL_n}$ exact; $s=0$ branch covered, only the empty subset fails; middle-layer bound holds at $n/2$ odd and even; $\binom n{n/2}\ge2^n/(n+1)$. |
| S4487 | Correct | yes | Translate span equals character span of $\mathrm{supp}\,\hat f$, and (P2) puts it in $\sum_j2^{\mathrm{rk}\bar A_j}$ phases; $\bar A$ includes the diagonal; equality on $i^x$ and $(-1)^{x_1x_2}$. |
| S4488 | Minor | yes | Every clause proved for $0\le k\le n$, including the tight $k=0$ construction. The sealed text omits this range and $\mathbf 1^n_k=0$ outside it; read "layer" as in the title. |
| S4489 | Correct | yes | All five items rechecked: identity 1, flat restrictions $a=1$ and $(u,u,0)$, $q_t=u_tv_t\oplus c_t$, $|x|=|\pi x|+2|q|$ with $|\pi x|+2j\le3m$, and $3c_{\mathrm{fs}}\le2c_Q+c_{\mathrm{fs}}$. |

## Notes

**S4485.** (F): $\kappa=\kappa^2(\pm1)$ gives $\kappa=\pm1$. If $\kappa=-1$, $\rho|_P=(-1)^{s+t+st}$, and $\rho(e+sp+tp')/\rho(e)=(-1)^{st+\text{linear}}$, which is $-1$ on an odd number of points of $\mathbb F_2^2$, so both signs occur. Two-term case: $\kappa=1$ makes $\delta_0$ constant, $\kappa=-1$ contradicts constancy on a coset. Three-term case: two circles with distinct centres (as $\alpha\ne0$) meet in at most 2 points, and $\beta\rho_2$ fixes $\gamma\rho_3$. The seven lines of Fano are not 2-colourable. All of $(\pm1,\pm1)$ are handled: $(1,1)$ excluded by $\alpha+\beta+\gamma=1$; $(1,-1)$ and $(-1,1)$ moved to $(-1,-1)$ by dividing by $\rho_3$ or $\rho_2$, which keeps the coefficients nonzero with sum 1. On $e+P$ the values of $\rho_2$ are $\{-1,u'\}$ and opposite, so $u'=1$; likewise $v'=1$. Upper bounds: $\delta_{00}$ tensored; $Q$ monotone by restriction to $x_4=0$. $\mathbf 1^4_1$ pinned at $x_4=1$ is $\delta_0$; and $\mathbf 1^4_1=\frac14(1+(-1)^q)(1-(-1)^{y+x_4})$ has four real phases. Recursions: $4\ge4+g$ at $(4,0)$ and $(4,1)$, $2\ge2+g$ at $(2,1)$, all false. $D^n_0=|0^n\rangle$ by S0004. Line L08 proves the same values by another method (S4522), which I did not need.

**S4486.** $N=4^n2^{\binom n2}$: $A_{ii}$ mod 4, $A_{ij}$ mod 2. A set of at most $s$ phases is the entry set of a sequence of length $s$, so at most $N^s$ spans, each of dimension at most $s$, each holding at most $2^s$ Boolean vectors. With $M=\binom nk$ and $s=\lfloor M/(2L_n)\rfloor\ge1$: fraction at most $2^{sL_n-M}\le2^{-M/2}$. With $s=0$: every nonzero function has $\mathrm{fs}\ge1>M/(2L_n)$, and only $S=\emptyset$ fails, fraction $2^{-M}$. Small cases $n=0,1,2$ pass. Middle layer: $n/2$ odd gives $2^{n/2}$, $n/2$ even gives $3\cdot2^{n/2-1}$, by S4481(3). At $n=0$ the sealed bound reads $1\le\frac32$, outside the range of S4481 but trivial.

**S4487.** $\mathrm{span}\{f(\cdot\oplus u)\}=\mathrm{span}\{\chi_y:y\in\mathrm{supp}\,\hat f\}$ since the characters on $\mathrm{supp}\,\hat f$ are independent as functions of $u$. (P2) verified: $(x+u-2w)^TA(x+u-2w)\equiv(x+u)^TA(x+u)$ mod 4. Checks: $\frac12(1+(-1)^x)$: 2, 2. $\mathbf 1^2_1$: 2, $\hat f=2-2|y|$ has support 2. $\delta_{00}$: $5\ge4$. Extra: $i^x$: $\bar A=(1)$, 2, 2. $(-1)^{x_1x_2}$: 4, 4. Last clause: $s\max_j2^{\mathrm{rk}\bar A_j}\ge2^n$.

**S4488.** Repair: in the second clause read $0\le k\le n$. Otherwise $\mathbf 1^n_k=0$ under the S4480 convention, and $n=4$, $k=8$, $f=1-1$ has $a=0<1$. The note says "if $k\le n$", and the title says "layer", so this is the intended statement. Twin set: invariance gives $A_{aa}\equiv\ell$ mod 4, $A_{ak}\equiv\beta_k$ mod 2, and $A_{aa'}\equiv A_{ba'}$ for distinct $a,a',b$, so all $P$-pairs agree when $|P|\ge3$. The formula for $\phi$ is right, and $\binom w2$ mod 2 has period 4. $|P|\le1$ is trivial. Symmetrisation: $\mathbb E_{|x|=w}x^T=\prod_{t<|T|}(w-t)/(n-t)$, with $n-t>0$ for $|T|\le n$. Weights $\equiv r_0$ in $[0,n]$ number $\lfloor(n-r_0)/4\rfloor+1$, as $r_0\le k\le n$. Removing $k$ leaves $\lfloor(n-r_0)/4\rfloor$ zeros of $\bar p$, which is nonzero as $\bar p(k)=1$. Tightness: $m=\lfloor n/4\rfloor$; on $|x|=4t$, $1\le t\le m$, $p=0$, and $p(0)=1$; every term $i^{t|x|}(-1)^{v\cdot x}$ has twin set $[n]\setminus\mathrm{supp}\,v$. Checks at $(n,k)=(4,0),(3,1),(5,1)$ pass.

**S4489.** Item 1: $q=0$ and $|\pi x|=1$ force exactly one triple of weight 1, the rest 0. Item 2: restriction $a_t=1$ gives $q_t=b_t\vee c_t$. Item 3: expanded, $uv\oplus uc\oplus vc\oplus c\oplus uc\oplus c\oplus vc\oplus c=uv\oplus c$. Item 4: a single family $\theta_l\cdot(\psi_i\circ\pi)$ spans all of $\mathrm{Sym}_{3m}$, and $\tilde g(|\cdot|+2j)\in\mathrm{Sym}_m$ since $|y|+2j\le3m$. Flat $(a,b,c)=(u,u,0)$ gives $q=u$, so carry functions go to $\mathbf 1^m_j$, which span $\mathrm{Sym}_m$. Upper bound: any function of $q$ is a combination of the $2^m$ real phases $(-1)^{e\cdot q}$. Item 5: Fekete for both sequences by tensoring; $\log_2S_{\mathrm{fs}}(3m)/m\to3c_{\mathrm{fs}}$, $\log_2Q(2m)/m\to2c_Q$, $c_Q\le c_{\mathrm{fs}}$ from $\delta_0\in\mathrm{Sym}_n$. $m=1$: $\mathcal L(1)=2$, $S_{\mathrm{fs}}(3)\le4$, exact. $m=2$: $\mathcal L(2)=4$, $S_{\mathrm{fs}}(6)\le12$.

**`uses`.** No corrections needed. S4489 and S4488 use (P2), (P3) of the note, inline. S4485 uses monotonicity of $Q$, inline in the note at Proposition 4 and repeated above.

## Flags

- Cited new cards taken as given, with the exact clause rechecked here: S4480(1) and (2), S4481(3) at $(4,1)$ and at $k=n/2$, S4483 (the limits $c_{\mathrm{fs}},c_Q$ and $c_Q\le c_{\mathrm{fs}}$).
- Cited definitions S0001, S0004, S0300 have status `stated`, as all definitions do.
- S4485 and S4522 (line L08) both claim $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$. Independent proofs agree; duplicate clause for the coordinator.
- S4484 has `kind: corollary`, which is not in `KINDS` of `ledger/build.py`, so the build will reject it. Use `proposition`.
- L04-note Section 2 "Conditional tightness", the paragraph after Corollary 5, and the Description of S4484 lean on Fact 6, which is known to be wrong. They are conditional and no sealed clause of S4485-S4489 uses them. Not chased.
