# Referee T07, line L04 (S4480-S4484)

Proof note read: `attacks/round39-fullsupport/L04-note.md`, Sections 0-4. Prover: agent L04. This referee is independent of it.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4480 | Correct | yes | Items 1-3 checked on all $(a+b+c',q)$ cases, including $t=0$, out-of-range $w$, $n=3$. Item 4 by mod-4 congruence. Step count for the iteration holds: current $n\ge a+m+2\ge3$. |
| S4481 | Correct | yes | Base spans, induction constants, odd span, every $(n,k)$ case, and $S_{\mathrm{fs}}(4)=6$ recomputed. Dimension argument forces symmetric phases, which agree on weights 0 and 4. |
| S4482 | Correct | yes | Iteration, disjoint-layer count $|P|$, translates of $\delta_0$ and factor $2^a$ checked, with small instances. The Description remark on polynomial $Q$ is false near $k=n/2$, see Notes; it is not sealed. |
| S4483 | Correct | yes | Extension of $\tau$, pullback of $\delta_0$, $c=0$, monotonicity of $Q$, Fekete and the S0330 exponent step all check. |
| S4484 | Correct | yes | Three clauses are two-line consequences of S4483 and S4481(3). Constants hold in every case. Frontmatter `kind: corollary` is rejected by `build.py`, must become `proposition`. |

## Clauses that stand

All clauses of all five cards stand, so nothing is listed here.

## uses corrections

- S4480: S0001 is listed and never invoked, since the Statement defines its own phases. Harmless, because S0300 reaches it. May be removed.
- S4481: S2385 is invoked only for $Q(n)\le2^{\lceil n/2\rceil}$, a clause that card's repaired constant 144 does not touch, and the note re-proves it by tensoring. Keep.
- S4482: the Statement takes $\mathrm{fs}$ from S4481, listed only under `related`. This is notation, not a proof step. Either add S4481 or leave it.
- S4483: the Statement takes $S_{\mathrm{fs}}$ from S4480, which is reached through S4481. No change. The card's Evidence names Section 4, but the Fekete step is in Section 2 of the note, under "The exponent". Add Section 2 to Evidence.
- S4484: none.

Status of what the proofs cite: S0330 refereed; S2385 proved; S0001, S0004, S0300 definitions (`stated`, sound by the README); S4480, S4481, S4483 new cards of this round and all in this batch.

## Notes

**S4480.**
- Item 1: the four cases $a+b+c'=0,1,2,3$ give $(y,q)=(0,0),(1,0),(0,1),(1,1)$, and $y+2q$ returns the sum.
- Items 2, 3: split on $q$. At $q=0$ the right side is $P$, at $q=1$ it is $R$, with $P=\mathbf 1^{n-2}_w\circ\pi$, $R=\mathbf 1^{n-2}_{w-2}\circ\pi$. Out-of-range $w$ gives zero on both sides. Item 3 at $q=1$ gives $\frac{1+t^2}2-\frac{1-t^2}2=t^2$. At $t=0$ read $0^0=1$. The note says so, the sealed text does not, and nothing depends on it.
- Item 4: $\pi(x)=Mx-2w$ with $M$ an integer matrix and $w$ an integer vector, so $\pi(x)^TA\pi(x)\equiv x^TM^TAMx$ mod 4. $(-1)^q$ is a real phase, and a real phase is a phase with $A_{ii}=2a_i$, $A_{ij}=a_{ij}$.
- Item 5: the $j$-th step starts at size $3a+m-2j\ge a+m+2\ge3$, so the first inequality applies each time. The note's phrase "disjoint triples of the original variables" needs $m\ge0$, but the sealed range allows $a=2$, $m=-1$. This is harmless: the sealed claim follows from iterating $n\mapsto n-2$, with no disjointness.
- The note's four tests at $n=5$, $w=2$ recomputed: $1,0,0,1$.

**S4481.**
- Base $n=2$: on weights $0,1,2$ the three phases have determinant 4, so they are a basis of $\mathrm{Sym}_2$.
- Item 1 constants: $2^{(n-1)/2}\cdot2$ and $2^{(n-2)/2}\cdot3$. Item 2: $w,w-2$ are both odd, and the bases $n=1,2$ give 2 each, so $2^{\lceil n/2\rceil}$ for both parities.
- Item 3 by cases: $k$ odd uses item 2; $n$ odd uses item 1; $n$ even and $k\in\{0,n\}$ uses $\delta_{00}=\frac12(1-(-1)^{(1+x_1)(1+x_2)})$, and $\delta_{11}=\frac12(1-(-1)^{x_1x_2})$ for $k=n$; both evaluated. The remaining case is exactly the exception. $n=2$ has an empty exception.
- Item 4: $n=3$: the four phases $\Omega_\pm\{1,(-1)^y\}$ on weights $0..3$ are the rows $(1,1,1,1)$, $(1,-1,1,-1)$, $(1,1,-1,-1)$, $(1,-1,-1,1)$, independent. For $n\ge4$: $r\le n+1$ phases containing $\mathrm{Sym}_n$ have span equal to $\mathrm{Sym}_n$, so each phase is symmetric. $\phi(e_i)$ and $\phi(e_i+e_j)$ fix $A_{ii}$ mod 4, $A_{ij}$ mod 2, so $\phi=c\,i^{\ell w}(-1)^{b\binom w2}$, equal at $w=0,4$. So $\mathbf 1^n_0$ is missed. With item 1, $S_{\mathrm{fs}}(4)=S^{\mathbb R}_{\mathrm{fs}}(4)=6$.
- Check of the hand claim $n=4$, $k=2$: $(1,0,0,1)$ and $(-1,0,0,1)$ evaluated, 4 phases, correct.
- The bounds are not tight in general: two splits give $\mathbf 1^5_2=\frac12\mathbf 1[y'=0]\,(1-(-1)^{q+q'})$, 4 phases against the sealed 8. No conflict.
- Title, not sealed: it drops the even-even exception. At $(n,k)=(6,2)$ the bound $2^{\lceil n/2\rceil}=8$ is not proved; following the two splits and pricing the four leaves gives 10. Retitle.
- Description, generic-rank line: checked. Finitely many spans of phases, and the curve meets a proper subspace of $\mathrm{Sym}_n$ in at most $n$ points.

**S4482.**
- One step sends $\mathbf 1_w$ to two combinations of $\mathbf 1_w,\mathbf 1_{w-2}$, and $\Omega_\pm$ are linear, so there are $2^a$ branches with $g_\sigma\in U$. Sizes stay $\ge3$ before each step, by $n'\ge1$.
- Distinct $j$ give distinct weights, so $|P|$ is the sum. Translates: (P2) rederived, $x\oplus u=x+u-2w$. $k>n$ gives the zero function on the left, a degenerate case read as $0$.
- Instances: $(n,k,a)=(3,1,1)$: 4. $(3,0,1)$: 4, equal to $Q(3)$. $(5,2,2)$: 8. $(5,3,2)$: 8. $(4,2,1)$: 8. All are consistent with S4481.
- Description correction. "Helps only when $Q(n)\ge2^{n/2}/\mathrm{poly}(n)$, and says nothing for polynomial $Q$" is false for large $k$. For $n$ even, $k=n/2$, $a=n/2-1$ the bound is $2^{n/2+1}$ for every $Q$, against at least $2^n/(n+1)$ at $a=0$. At $(n,k)=(8,4)$: 32 against $70\,Q(8)$. The same slip is in the note, Section 3, "a=0 is best unless n is small". Repair: insert "for fixed $k$" in both. For fixed $k$ the remark holds: one step multiplies the bound by about $2^{1-2\alpha}(1-2k/n)$.

**S4483.**
- $A=u+V$: a complement of $V$ gives the affine retraction $\rho$; $\gamma\circ\rho$ is affine, so $\tilde\tau$ is a phase by (P3), with translation by (P2). $\mathbf 1_A=\delta_0\circ L$ for $L$ affine with $L^{-1}(0)=A$.
- $c=0$: one phase. $Q$ nondecreasing: restriction to $x_m=0$. So $Q(\mathrm{codim}A_i)\le Q(n)$.
- Exponents: $Q$ and $S_{\mathrm{fs}}$ are submultiplicative ($\mathbf 1^{a+b}_w=\sum_{u+v=w}\mathbf 1^a_u\otimes\mathbf 1^b_v$), so Fekete applies; $Q\le S_{\mathrm{fs}}$ since $\delta_0\in\mathrm{Sym}_n$. S0330 with $a=1$, $q=m-1$ is exactly $S(m+4)\le3S(m)$, $m\ge1$, and the limit along $4t+1$ gives $\frac14\log_23$.
- Examples recomputed: $\mathbf 1^2_1$: bound 2. Pairing for $W_n$: lines have codim $n-1$. $\mathrm{fs}(D^n_3)$ bound from S0064.
- Black-box paragraph checked: $\prod_\beta Q(m_\beta)\ge Q(\sum m_\beta)\ge Q(\mathrm{codim})$.

**S4484.**
- Clause 1: $gQ(n)\le\chi Q(n)$ and $gQ(n)\le\frac32 2^{\lceil n/2\rceil}$, the second covering both branches of S4481(3), with $3\cdot2^{n/2-1}=\frac322^{n/2}$.
- Clause 2: the same, with $Q(0)=1$ at $k=n$. Clause 3: $k$ odd is never the exception, so $\mathrm{fs}\le2^m$.
- Frontmatter: `kind: corollary` is not in `KINDS` in `ledger/build.py` (line 37; line 178 errors on it). No existing card has it. Set `kind: proposition`.
- Description correction. "$Q(m)\ge c2^{m/2}$, which is what [[S2107]] would give up to rounding" is false; it inherits Fact 6. By S0100, $a_{\max}$ is measured against all stabilizer states in $V$. Take $V$ all functions: $\Sigma(V)\ni\delta_u$, so $L_S(V)=L_V$ and $a_{\max}(V)=0$, while $\delta_0$ has depth $2n$ in the character basis. S1481's full-support clause needs a full-support basis. Repair: state $Q(m)\ge c2^{m/2}$ as a bare hypothesis and delete the S2107 clause. The arithmetic $g\le\frac32\sqrt2\,2^{k/2}/c$ is right.

## Flags outside the batch

- S4485 is cited only in the Description of S4481, as a check ("exact by S4485"). It is a new card outside this batch, taken as given, and no sealed clause rests on it.
- S4521 (L08) overlaps S4481(1). At even $n$ it gives $2^{n/2+1}$, weaker than $3\cdot2^{n/2-1}$; at odd $n$ they agree. The coordinator may want one card.
- `L04-note.md` Section 2, "Conditional tightness", and the paragraph after Corollary 5 also rest on Fact 6. They are not carded, and should not be cited as following from S2107.
- Name clash: S2303 uses $Q(n)$ for the real rank $R_2(\mathrm{AND}_n)$; round 39 uses $Q(n)=\mathrm{fs}(|0^n\rangle)$.
