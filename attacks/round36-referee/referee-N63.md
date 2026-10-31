# Referee N63 (round 36)

Cards: S0054, S0055, S0060, S0357. Proof pointer for all four: `attacks/round24-k5/10-exact.md`. Verdicts were reached from the sealed Statements and the pointer, before any History or referee file was read.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0054 | Overclaimed | unknown | Final clause "covered only through pieces" with deep coefficients is not in the route: the proof gives $\nu_T(y)>$ threshold, a depth global over $H$. Read per piece, it implies open S0045, by padding. |
| S0055 | Minor | yes | Prop 10.7 checked in full, with $L=2$ by hand. Needs $L\ge1$, as in the pointer: at $L=0$ one high piece cannot equal a $T$-flat indicator. |
| S0060 | Correct | yes | Thm 10.13 proves the bound for the $\rho_2$ of `main.tex` l. 1527; $N/D_2(a_N+2)\sim n^2/(4\log_2^2n)$ checked. $\Omega$ is for fixed $k$. |
| S0357 | Correct | yes | Both forms re-derived from S4170 clause 4, at $T=\lfloor n^{3/5-\eta}\rfloor$ and at $T=O(\log n)$, for $\eta<(\frac35-2\theta)/(1+\theta)$. Does not need S0054's failed clause. |

## Clauses that stand

**S0054.** Take $0<\epsilon<3$, $U$ the union of the low supports, $b$ arbitrary for items 1 to 3, and $\mathrm{thr}=\frac25(T+1-a_N)-3$.

1. Thm 10.1, all three rates, for every $G\in\mathcal W_T$.
2. $|\Lambda_5\setminus\mathrm{cl}_5(U)|\ge N-h_U(5)\ge N-M\,D_5(\lfloor T\rfloor)=(1-o(1))N$ for every $T\le n^{3/5-\epsilon}$.
3. Every such $y$ has $\nu_T(y)>\mathrm{thr}$, so $|\mathrm{Deep}_T|\ge(1-o(1))N$ (Cor 10.2).
4. Hence every $\mathbb Q(i)$-solution of the off-$U$ system has some high coefficient with $v<-\mathrm{thr}$, and $e_H(T)\ge e^*_T>\mathrm{thr}$ when $b\in\mathbb Q(i)^M$. This is one coefficient somewhere in $H$, not a coefficient at $y$.

## `uses` corrections

- **S0054.** Nothing to remove. Thm 10.1(2) invokes 02 Lemma 5.2 (and its Def 5.0), which has no card of its own. I rechecked it. Add a card only if a user needs the integer rate.
- **S0055.** None.
- **S0060.** None.
- **S0357.** Add S4170 (clause 4). The pointer's proof invokes Thm 4.2 and Cor 4.3(c), directly. S0054 is not invoked by the pointer, only by the Description, and it cannot supply the log form: there $M$ may be near $n^5$ while $T=O(\log n)$, outside its range. Replace S0054 by S4170.

## Notes

**S0054.**
- Checked: Thm 10.1(1) pairing against $p_1p_2$ (flat dimension $d'\ge T+1-a$, valuation $\ge\lceil2d'/k\rceil-2$, S4170 clause 1); (2) through 02 Lemma 5.2 with $m=T+1$, $E\subseteq\Lambda\setminus U$; (3) through $\mathbf 1_\Phi p_2$. Cor 10.2's count, including the direction $a\le a_N$ and $\frac25$ rate, is right.
- The failed clause. The proof's output is $y\notin\mathrm{cl}_5(U)\Rightarrow\nu_T(y)>\mathrm{thr}$, and Lemma 10.0(b) gives $e^*_T\ge\nu_T(y)$. The pairing sums over all high pieces meeting the flat $\{p_2=1\}$, not those through $y$. So neither "every" nor "some" piece through $y$ is shown deep.
- Padding. From any exact decomposition with $M-3$ pieces, append $+\mathbf 1_{\mathbb F_2^n}$, $-\mathbf 1_{\{x_1=0\}}$, $-\mathbf 1_{\{x_1=1\}}$. This is legal and non-minimal, and every point now lies on a piece of coefficient valuation $0$. So the reading "every piece through $y$ is deep" implies no decomposition with $\le n^{2+\epsilon}-3$ pieces, which is S0045, open. No Wrong: no cheap decomposition is known.
- "Large negative" has no number; $\mathrm{thr}>0$ only for $T\ge a_N+7$, so the clause is empty at small $T$. The route's sharp form is $\nu_T(y)>\mathrm{thr}$.
- $b_l\in\mathbb Q(i)$ is not assumed. With dependent pieces $b_l\in\mathbb C$ may have no valuation, and S0041 defines depth only over $\mathbb Q(i)$. Items 1 to 3 above do not use $b$.
- $\epsilon$ is unquantified and $0<\epsilon<3$ is needed. At $\epsilon=3$: $M=N$ point pieces, $T=0$, $U=\Lambda_5$, so no layer point is outside the closure. I read $\epsilon$ as small, as the pointer does, so this is not recorded as Wrong.
- One-line fix for a successor: replace the final clause by "they lie outside $\mathrm{cl}_5(U)$ and satisfy $\nu_T(y)>\frac25(T+1-a_N)-3$", with $\nu_T$ as in Def 10.0 and $0<\epsilon<3$.

**S0055.**
- Checked: $2L+1$ coordinates and states; each set a flat of the stated dimension; cover sets of $H_0,X_s,Y_s$; values $0,0,1$ on $X_s,Y_s,H_0$; independence by induction on rows; $v(2^{-L})=-2L$, so depth exactly $2L$ on the unique representation.
- By hand at $L=2$, $T=0$: coefficients $1,\frac12,\frac12,\frac14,\frac14$ give $1$ on $H_0$ and $0$ on $X_1,Y_1,X_2,Y_2$; five pieces, depth $4$. Multiplicity is $3$ on $X_s$, $2$ on $Y_s$, $1$ on $H_0$; $U=\emptyset$ since all pieces have dimension $\ge T+1$.
- Repair: read "for every $L\ge1$", the pointer's range.

**S0060.**
- Checked: the definition of $\rho_2$ at `writeup/dicke/main.tex` l. 1527 is the pointer's. Off $U$, $\mathbf 1_O=\mathbf 1_\Lambda$, so $O\setminus U=\Lambda\setminus U$; high flats are orthogonal to $\mathrm{RM}(T,n)$; S0047 with $D=T=k+a_N$ gives $N\le h_U(k)\le\#\mathrm{low}\cdot D_k(T)$.
- $a_N=\lceil\log_2N\rceil$ is the pointer's notation, not defined in the sealed text. The implied constant is $\Theta(k^{-k})$, so $\Omega$ means fixed $k$ (the pointer writes $\Omega_k$).
- At $k=2$: $N\sim n^2/2$ and $D_2(a_N+2)\sim2\log_2^2n$.

**S0357.**
- Superquadratic form. Replace $\theta$ by $\max(\theta,0)$ and let $T=\lfloor n^{3/5-\eta}\rfloor$. If $M=\chi\le n^{2+\eta}$ then $e=e_H(T)\le Cn^{(2+\eta)\theta}$, and $(2+\eta)\theta<\frac35-\eta$ gives $T\ge a_N-1+\lceil\frac52(e+3)\rceil$ for large $n$. S4170 clause 4 gives $M\ge N/D_5(T)=(1-o(1))n^{2+5\eta}$, a contradiction.
- Rank-attaining pieces are independent, so $b\in\mathbb Q(i)^M$ by S4170 clause 2. The depth clause for S0056 is $e_H(T)\le$ depth.
- Log form: $M\le N$ gives $e\le5C\log n+O(1)$, so $T=O(\log n)$ and $M\ge N/D_5(T)=\Omega((n/\log n)^5)$.

## Flags outside the batch

- Any user reading S0054's "deep" per piece inherits the overclaim. Those citing $\nu_T$, $\mathrm{Deep}_T$ or the global $e^*_T$ form need only items 1 to 4 above.
- The pointer cites "41 Lemma 4.4"; it is reproved as the second bound of 04 Lemma 4.1 and is S4170 clause 1, so S0054 does not depend on file 41.
