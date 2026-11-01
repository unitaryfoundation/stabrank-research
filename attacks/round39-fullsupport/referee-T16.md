# Referee T16: batch of line L08 (S4525-S4529)

Independent referee, round 39, 2026-10-31. Proof note: `attacks/round39-fullsupport/L08-note.md`. I did not write these proofs. I did not read any History or report before the verdicts. Facts 5 and 6 of the brief are not used by any card here.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4525 | Correct | yes | Chevalley-Warning on $v$ quadrics, $u$ linear forms and $u$ second bits gives $3u+2v\ge n$, hence $2u+v\ge n/2$. Rechecked the second-bit formula and order-2 elements. Tight at $n=3$ with $\Gamma=\langle\lvert x\rvert\rangle$. |
| S4526 | Correct | yes | $2r-2<n$; the nonzero zero $x$ has $\Phi(x)\in\{0,y\}$ and $\Phi(x)\ne0$. Onto gives $F=\delta_0$ with all coefficients $2^{-r}$. Case $r=1$ (empty system) and examples at $n=1,2,3,4$ checked. |
| S4527 | Minor | yes | Every clause holds. Slip: entries of $t\bar\phi$ are conjugated in the note; repaired by naming $\bar\phi=(1,u,v,w)$. Interpolation, identity (1.1), pullback and both parity inductions recomputed. |
| S4528 | Minor | yes | Lucas digits, the three-factor identity, the sieve and the pinning to AND all check. Defect: sealed text leaves $Q$ undefined; it must be $\mathrm{fs}(\lvert0^n\rangle)$, not the real $Q$ of S2303. |
| S4529 | Minor | yes | Expansion into $2^p$ pinned tensor powers checks, including $b=1,2$ and $S=\emptyset$. Same defect: $Q$ undefined in sealed text; proved for $Q=\mathrm{fs}(\lvert0^n\rangle)$, not for a mixed reading with S2303's real $Q$. |

## Clauses that stand

Every clause of all five cards stands, with $Q(n)=\mathrm{fs}(|0^n\rangle)$ over $\mathbb Z_4$ phases as in S4522 and the round brief.

## `uses` corrections

- S4525, S4526, S4528, S4529: S0001 is vocabulary only, never a step. Harmless. No card is missing; Chevalley-Warning and Lucas are literature.
- S4527: S4520 is invoked only through identity (1.1), which is in its Description and Lemma 1.3 of the note, not in its sealed Statement. The note proves (1.1) in full, so the edge could move to `related`.
- S4528, S4529: append to the Description "Here $Q(n)=\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$ phases, as in S4522". Frontmatter and Description are not sealed.

## Notes

**S4525.** $\Gamma$ has exponent dividing 4, so $\Gamma\cong\mathbb Z_4^u\times\mathbb Z_2^v$. An order-2 element $b=m\cdot x+2q$ has all $b(e_i)$ even, so all $m_i$ even and $b=2g$ with $g=(m/2)\cdot x+q$ a quadric, $g(0)=0$. For order 4, $m_i=m_i'+2m_i''$ gives $a\equiv w_0+2(\binom w2+m''\cdot x+q)$, with $w=\sum m_i'x_i$, and $\binom w2\equiv e_2(x_{\mathrm{supp}\,m'})$. So the second bit is a quadric vanishing at 0. $Z$ is the common zero set of the generators. If $3u+2v<n$ then $|Z|$ is even, so $Z\ne\{0\}$. Tests: $n=2$, $g=x_1\vee x_2$, size 2. $n=3$, $a=|x|$, size $4$, equal to the bound. $n=4$, $\mathbb Z_4$ fails at $1111$, as $3<4$ predicts; $\mathbb Z_2^2$ works with two ORs.

**S4526.** Hypothesis $q_i(0)=0$ is what makes 0 a common zero of the $u_t\cdot\Phi$. $\Phi(0)=0$ covers the origin of $\mathbb F_2^r$. Uniqueness of $F$: on $y\ne0$ pick $x\ne0$ in the fibre, so $F(y)=\delta_0(x)=0$. Tests: $n=3$ with $(\pi,\theta)$ hits all four values at weights $0,1,2,3$. $n=4$ with two ORs is onto.

**S4527.** The $f(2)\ge3$ argument: $z=t\bar\phi(x)$ has $|z|=1$ and $|z-\alpha|=|\beta|$, with $\alpha\ne0$, so at most two values. The note lists the entries as $1,\zeta_8u,\zeta_8v,iw$ for $\phi=(1,u,v,w)$. They are $1,\zeta_8\bar u,\zeta_8\bar v,i\bar w$.

Repair: write $\bar\phi=(1,u,v,w)$, which is again a normalised phase with $w=\pm uv$. The rest is word for word: $\zeta_8u,\zeta_8v$ are odd powers of $\zeta_8$ and $1,iw$ even powers, so $u=v$ and $iw=1$, while $w=\pm u^2=\pm1$. Contradiction.

Direct cross-check with $\phi=1$: $u'=v'$, $w'=-1$, $\alpha=(1+i)/2$, $\beta=(1-i)/2$, and $\alpha+\beta u'\in\{1+i,0,i\}$ for $u'=i,-i,-1$, never $\zeta_8$.

Upper bound, explicit: $t(w)=A+Bi^w+C(-1)^w$ on $w=0,1,2$ with $A=\zeta_8/2$, $B=(1-i)/2$, $C=(1+i)/2-\zeta_8/2$. Recursion: $i^{\theta}=\frac{1+i}2+\frac{1-i}2(-1)^\theta$. Pullback: $a(x+y)=a(x)+a(y)+2B(x,y)$ gives $a(x)=\sum_ia(e_i)x_i+2\sum_{i<j}B(e_i,e_j)x_ix_j$ by induction on the support. Hence: $m=n-2$, $p=1$ already suffices for $n\ge3$. Values $f(3)\le4$, $f(4)\le6$, $f(6)\le12$, $f(8)\le24$ agree with the closed forms.

**S4528.** Clauses (b), (c) of the card are clauses (c), (d) of Proposition 4.1; clause (b) of the note is not sealed. (a): $|x|\equiv b_0+2b_1+4b_2\pmod8$ with $b_j=e_{2^j}\bmod2$, and $\zeta_8^{\pm b_0},i^{\pm b_1}$ are 2-term, so each direction costs a factor 4. For $n<4$, $E_2=1$ and $f(n)\le4$ agrees. (b): $n<2^m$ makes $x=0$ iff all $m$ digits vanish; digits $0,1$ give four phases. (c): $j=0,1$ give $1\ge1$, tight; pinning preserves phases; $\delta_{1\cdots1}=\frac12(1-g)$; translation preserves fs since $a(x+h)=a(h)+a(x)+2B(x,h)$.

**S4529.** $\frac12(1-g_b)=\mathbf 1[x_B=1\cdots1]$. Pinning all coordinates outside $S$ to 0 bounds $\mathrm{fs}(g_b^{\otimes|S|})$, and extension to the other blocks is trivial. $b=1$: $Q(p)\le2^p$. $b=2$: $Q(2p)\le2^p$, the tower. The Description's rates $1/2$, $1$ recomputed from $2^pF<2^{bp/2}$.

**Why Minor on S4528, S4529.** The mixed reading (S2303's real $Q$ with complex fs on the right) is not proved. Only $\mathrm{fs}(\delta_0)$ is. Real on both sides also follows by the same proof. The repair is the one-line Description append above.

## Flags

- Cited new card taken as given: S4520 (by S4527), and S4522 for the definition of $Q$ only. S0001 is a definition with status `stated`, as usual.
- Ledger notation clash: S2303 has $Q(n)=\mathrm{fs}^{\mathrm{real}}(|0^n\rangle)$; S4522 and the round 39 brief have $Q(n)=\mathrm{fs}(|0^n\rangle)$. Other round 39 cards may share this.
- S4526 Description, "a decomposition below $2^{\lceil n/2\rceil}$ must have a spectrum spanning more than $\lceil n/2\rceil$ dimensions": proved for real phases only. Over $\mathbb Z_4$ the map need not be onto. Not sealed.
- S4528 Description, "so it cannot beat the tower": conditional on $Q(2^j)=2^{2^{j-1}}$, as the note says. Not sealed.
