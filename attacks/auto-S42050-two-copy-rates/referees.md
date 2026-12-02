# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42053

## Referee report on S42053

Verdict: Correct with minor fixes

Scope: the Statement of S42053 against `README.md#01-two-copy` and `power_outputs.py`, assuming the printed outputs are those of the Section 4 table. I could not run the script; I read it line by line.

### Findings

1. **Part 2 counts (48, 336) need a key-to-value argument that the proof file does not give.** Where: Section 3 and Section 4, the counts in Statement part 2. Severity: fixable.
   Section 3 proves only that a found $\lambda\notin\mathcal S_{17}$ is not rounded onto a key of $\mathcal S_{17}$. The counts also need three more facts.
   - (a) No false acceptances at $l=1$. This holds trivially, because every $w$ with $w(0)\ne0$ is a multiple of $P_\lambda$ with $\lambda=w(1)/w(0)$, but the file does not say so. Its sentence "False acceptances would only add values" covers only the emptiness claims.
   - (b) Two distinct true values never share a key. Write $\lambda=a/b$ and $\lambda'=a'/b'$ with all conjugates of $a,b,a',b'$ at most $2^n$. If $\lambda\ne\lambda'$, then $ab'-a'b$ is a nonzero element of $\mathbb Z[\omega]$ with conjugates at most $2\cdot4^n$, so $|\lambda-\lambda'|\ge1/(2\cdot16^n)$. That is $7.6\cdot10^{-6}$ at $n=4$, far above the $10^{-7}$ rounding grid. I checked this; it should be added to the file.
   - (c) One true value is never split over a 7-decimal rounding boundary by floating-point noise coming from different $\Psi$. The file does not exclude this, and a crude Diophantine bound for real parts in $\mathbb Q(\sqrt2)$ does not exclude it rigorously either. The strong evidence against a split: the set of 48 is closed under the single-qubit Clifford action on $\lambda$ (I checked $\lambda\mapsto i\lambda$, $1/\lambda$ and $(1-\lambda)/(1+\lambda)$ on every family), and 48, 384 and 336 are all multiples of 24. A split adds one stray key and would break both facts.
   - Fix: add (a) and (b) to Section 3. For (c), either dedupe the keys with tolerance $10^{-6}$ (safe by (b)) or report that no two printed keys lie within $10^{-6}$ of each other.
   - Parts 1 and 3 are not affected.
2. **Lemma 1.1 as stated drops scalars.** Where: Lemma 1.1, both directions. $\Psi_\Lambda$ is only a multiple of a stabilizer state, and ($\Leftarrow$) yields $2^{-m/2}\sum_xv_x\Psi(x,\cdot)$. The equivalence holds with "for some $\Psi$ that is a scalar multiple of a stabilizer state", or "up to a nonzero scalar". Corollary 1.2 already says "up to nonzero scalars", and that is the form used later. Severity: cosmetic.
3. **The residual bound in Section 3 item 2 is argued loosely.** Where: Section 3, item 2. With the bound $|\lambda|\le4^n$ the residual at $y=11$ could reach $10^{-8}$. The correct estimate: the computed prediction at $y=11$ is $(w_{01}+\varepsilon_1)^2/(w_{00}+\varepsilon_0)$, so the error is about $2|\lambda|\varepsilon+|\lambda|^2\varepsilon$, and $|\lambda|^2=|w(11)|/|w(00)|\le4^n$. This gives about $10^{-11}$ at $n=5$, as the file states. Severity: cosmetic.
4. **The proof of Corollary 5.2(a) cites the wrong inputs.** Where: Corollary 5.2(a). The proof says "$m_1\ge2$ because the (1,1) run…, so $4\le m_2$". The inequality $m_2\ge4$ comes from Proposition 5.1, because the 48 values lie outside $\mathcal S_{17}$. The bound $m_2\le2m_1=4$ needs $m_1=2$, which comes from the $(2,1)$ run, and the fact that a tensor product of stabilizer maps is a stabilizer map, up to a qubit permutation. Severity: cosmetic.
5. **The script's docstring disagrees with its code.** Where: docstring of `power_outputs.py`. The docstring writes $|Gu+t\rangle$, but the code and Lemma 2.1 use the row vector $uG+t$. Severity: cosmetic.
6. **The count check alone does not prove completeness.** Where: the sentence after Lemma 2.1. A generator that repeated some tuples and missed others could still hit the right total. Completeness follows from Lemma 2.1 together with the fact that `rref` and the loops enumerate exactly the canonical tuples, which I verified (below). The count is a consistency check. Severity: cosmetic.

No fatal gap found.

### What I checked and how

- **Lemma 1.1 against the definition of a stabilizer map in S42047.**
  - ($\Rightarrow$): $\Psi_\Lambda=(I\otimes\Lambda)\sum_x|x\rangle|x\rangle$ is a Bell state with $|0^b\rangle$ adjoined, then $I\otimes C$ applied, then a projection on $\langle0^a|$. So it is a multiple of a stabilizer state, and it is $0$ only if $\Lambda=0$. Also $\Psi_\Lambda(x,y)=\langle y|\Lambda|x\rangle$.
  - ($\Leftarrow$): $\langle\Phi^+|=\langle00|(H\otimes I)\mathrm{CNOT}$. The bra has real coefficients, so the pairing is bilinear and conjugates nothing. Moving the output qubits to the front costs only SWAPs, which are Clifford.
- **Corollary 1.2.** $\omega^{-|x|}i^{|x|}=\omega^{|x|}$, and $S|1\rangle=i|1\rangle$, so $\Psi\mapsto(S^{\otimes m}\otimes I)\Psi$ is a bijection on stabilizer states. The sign of the exponent is immaterial.
- **Remark 1.3.** Projecting $m-m'$ input qubits on $\langle0|$ commutes past $C$ (which does not act on them) to the output projection, so the composite is a stabilizer map; the scalar is $\langle0|T\rangle^{m-m'}\ne0$. So the $(m,l)$ census decides $m_l\le m$.
- **Lemma 2.1.**
  - The phase is $\prod_jS^{\ell_j}Z^{q_{jj}}\prod_{i<j}CZ^{q_{ij}}$ on the pivot qubits, because $x|_{\pi}=u$.
  - Injectivity: $f(e_j)$ takes the values $1,i,-1,-i$ for the four choices of $(\ell_j,q_{jj})$. For $i\ne j$, $f(e_i+e_j)/(f(e_i)f(e_j))=(-1)^{q_{ij}}$ fixes $q_{ij}$.
  - Count: the $q$-binomial theorem with $q=t=2$. Totals 60, 1080, 36720 and 2423520 for $n=2,\dots,5$. Also $8.13\cdot10^{10}$ for $n=7$ and $4.18\cdot10^{13}$ for $n=8$, as in Corollary 5.2.
- **Script, line by line.**
  - `rref` yields each RREF matrix once: increasing pivot tuple, identity at the pivots, free bits exactly at the non-pivot columns right of each row's pivot.
  - $k=0$ works: the shapes come out as $(1,0)$, with sign $1$ and phase $1$.
  - $t$ covers $\mathbb F_2^{\text{nonpiv}}$.
  - `U@G+t` is $uG+t$.
  - `win` is $\omega^{-|x|}$ on the first $m$ bits.
  - `yidx` is big-endian. Only `y=1` (weight 1) is used for $\lambda$, and `ywt` is a popcount, so the ordering is harmless.
  - `mono` includes $i=j$.
  - `sign` gives $(-1)^{q(u)}$, and `ipow` is $i^{(\ell\cdot u)\bmod4}$ with an integer dot product.
  - $V[q,y]=\sum_uf(u)\omega^{-|x_u|}[y_u=y]=w_\Psi(y)$.
  - `nstates` is incremented before `continue`.
  - numpy's complex power returns $0^0=1$, so $\lambda=0$ is handled.
  - The $\pm0.0$ keys are normalised.
  - The rounded $\mathcal S_{17}$ keys lie at least $10^{-8}$ from a rounding boundary.
- **Section 3.**
  - $N(a)=|\sigma_1a|^2|\sigma_3a|^2\ge1$ gives $|a|\ge2^{-n}$.
  - Item 3: $|\lambda-\lambda'|\ge1/((2+\sqrt2)4^n)=2.86\cdot10^{-4}$ at $n=5$.
  - At $l=1$ the acceptance test is vacuous apart from the exact $w(0)\ne0$ check.
- **Parts 1 and 3, Proposition 5.1, Corollary 5.2.** These follow from the $(3,2)$ run being empty outside $\mathcal S_{17}$, together with $m_2\le2m_1$.
- **Part 2 list.** It matches Section 4 family by family. The 48 values are distinct: $16+8+24$, with $i^s(1+i)$ and $i^s(1-i)$ giving the same 4 points. No value lies in $\mathcal S_{17}$. The set is closed under $S$, $X$ and $H$. Spot checks:
  - $H(\sqrt2)=-(3-2\sqrt2)$.
  - $H(i\sqrt2)=-i(2\sqrt2-i)/3$.
  - $H((1+i)(1+2^{-1/2}))=-(\sqrt2+i)/3$.
  - $H(\sqrt2+i)=-(1+i)(1-2^{-1/2})$.
  - $3+2\sqrt2$ is reachable with 2 T states, as a parity postselection of two copies of $P_{\sqrt2+1}$.

### Re-check

I re-read the revised `README.md#01-two-copy` and `power_outputs.py`, and I take the reported outputs as given: 65 keys and 65 merged values at $(2,1)$, 401 and 401 at $(3,1)$, with unchanged class counts.

Verdict: Correct

1. **Resolved.**
   - Section 3 item 4 states that $l=1$ admits no false acceptance.
   - Item 5 proves that distinct values are at least $(2\cdot16^n)^{-1}$ apart, which is $7.6\cdot10^{-6}$ at $n=4$, so the $10^{-6}$ merge cannot join two true values in the $l=1$ runs.
   - Equal key and value counts at $(2,1)$ and $(3,1)$ rule out split values. That makes the 48 and the $384-48=336$ counts of true values.
   - At $(3,2)$, merging and classifying by distance $10^{-6}$ cannot hide a new value. Item 3 puts such a value at least $2.8\cdot10^{-4}$ from $\mathcal S_{17}$, so it can neither merge into a record of $\mathcal S_{17}$ nor be classified as one.
   - A new cosmetic slip: the script comment says the $(2\cdot16^n)^{-1}$ separation exceeds $10^{-6}$ for $n\le5$, but at $n=5$ it is $4.8\cdot10^{-7}$. This is harmless, because counts are only taken at $n\le4$ and the $(3,2)$ conclusion is emptiness outside $\mathcal S_{17}$. The comment should say $n\le4$.
2. **Resolved.** Lemma 1.1 now says "up to a nonzero scalar" on both sides.
3. **Not changed, cosmetic.** Item 2 still argues with $|\lambda|\le4^n$. The stated $10^{-11}$ residual is right by the estimate in finding 3 above. No effect on the Statement.
4. **Resolved.** The proof of Corollary 5.2(a) now takes $m_2\ge4$ from Proposition 5.1 and $m_2\le2m_1=4$ from the $(2,1)$ and $(1,1)$ runs.
5. **Resolved.** The docstring now writes $uG+t$.
6. **Resolved.** The remark after Lemma 2.1 now presents the count as a check of the loops, and completeness as the lemma.

The rest of the revised script is unchanged: the enumeration, the test and the rounding. Parts 1, 2 and 3 of the Statement are established, given the reported outputs.
