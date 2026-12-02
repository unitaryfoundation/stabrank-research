# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# referee-s42821

## Referee report: S42821

### Verdict

Correct. Items 1-4 of the Statement and their proof in `README.md#03-connected-chain-barrier` are right. The
Description and the section "Consequence for splitting" overclaim in two places (fixes below): $\Psi$ is a
*well-conditioned* list, so it refutes the heavy-Pauli step only in its unconditional cluster form, and a
re-basis is not the only way to certify it.

Fresh referee, 2026-12-02. Used the statements of [[S40641]] and [[S42820]] as given.

### Checks

1. **Identity and (*).** $i^\ell=(1+i)-i(-i)^\ell$: at $\ell=0$, $1+i-i=1$; at $\ell=1$, $1+i-i(-i)=1+i-1=i$. Multiplying
   by $\psi_{k-1}$ gives $\psi_k=\psi_{k-1}i^{\ell_k}=(1+i)\psi_{k-1}-i\,\psi_{k-1}(-i)^{\ell_k}=(1+i)\psi_{k-1}-iB_k$. Correct.
2. **Item 1.** (*) is a triangular change of basis between $\Psi$ and $\Phi$ (both start with $1$, diagonal entry
   $-i$), and $B_k=-i((1+i)\psi_{k-1}-\psi_k)$ inverts it. So $\mathrm{span}\,\Psi=\mathrm{span}\,\Phi$, of dimension $L+1$ by
   (1) of S40641, and the $L+1$ vectors of $\Psi$ are independent. Correct.
3. **Item 2.** If $\ell_k=0$ then $B_k=\psi_{k-1}\in\mathrm{span}(1,B_1,\dots,B_{k-1})$ (for $k=1$: $B_1=1$), contradicting
   independence of $\Phi$. All entries are unimodular, so $\langle\psi_{k-1},\psi_k\rangle/2^n=\mathbb E_x\,i^{\ell_k(x)}=\frac{1+i}2$
   since a nonzero linear form is balanced; modulus $2^{-1/2}$. Correct.
4. **Item 3.** With $(X^aZ^b\phi)(x)=(-1)^{b\cdot(x+a)}\phi(x+a)$ (any ordering convention gives the same
   character), a unimodular $\phi$ is an eigenvector of $g=\theta X^aZ^b$ iff $\phi(x+a)\overline{\phi(x)}=c\,(-1)^{b\cdot x}$ for a
   constant $c$; for Hermitian $g$ the eigenvalue is automatically $\pm1$, and $a=0,b\ne0$ never qualifies. Reading
   $\ell_j(x)\in\{0,1\}$ as integers: $\ell_j\cdot a=0$ gives exponent difference $0$; $\ell_j\cdot a=1$ gives $1-2\ell_j(x)$, and
   $i^{1-2\ell}=i(-1)^\ell$, $(-i)^{1-2\ell}=-i(-1)^\ell$. So both ratios are a constant times $(-1)^{\sum_{j\le k}(\ell_j\cdot a)\ell_j\cdot x}=(-1)^{v_k(a)\cdot x}$,
   with the same $v_k(a)$; the $k$-th factor only changes the constant. Distinct characters are not proportional,
   so for $k\ge1$ both are eigenvectors iff $v_k(a)=b$, and $\psi_0=1$ is $\Phi$'s first entry. The index sets fixed by
   $g$ coincide, and $\Phi$'s entries are distinct (independent), so (3) of S40641 transfers with bound $4n+1$. Correct.
5. **Stabilizer states.** The integer lift of $\ell(x)=x_{i_1}\oplus\dots\oplus x_{i_r}$ is $\sum x_i-2e_2(x)\pmod 4$, so
   $i^{\ell(x)}=i^{\sum x_i}(-1)^{e_2(x)}$, of the form $i^{\text{linear}}(-1)^{\text{quadratic}}$; products of such are again of
   this form. So each $\psi_k$ is an (unnormalized) full-support stabilizer state. Correct; the note's "same reason
   as for $B_k$" is adequate.
6. **Item 4 and the single event.** S42820 is one existence statement: there exist $\ell$'s with S40641's (1)-(3)
   *and* the extent bound on $\mathrm{span}\,\Phi$. The proof uses only these properties of one fixed choice, and
   item 4 is that bound on $\mathrm{span}\,\Psi=\mathrm{span}\,\Phi$. Correct.
7. **Consequence / Description.**
   - *Close graph connected below $2^{-1/2}$, also on consecutive sublists:* correct (edge iff normalized overlap
     $\ge\eta$, as in note 02's $\|P_iP_j\|<\frac1{2t}$ convention). But the graph is not "a path": it *contains* the
     Hamiltonian path $\psi_0-\dots-\psi_L$ and may have more edges (for $\ell_{j+1},\dots,\ell_k$ independent,
     $|\langle\psi_j,\psi_k\rangle|/2^n=2^{-(k-j)/2}$). The note says "contains"; the card's "(a path, ...)" should too.
   - *Any code containing more than $4n+1$ of the $\psi_k$ is the whole space:* correct. A proper code has a
     stabilizer element $g\ne\pm I$ (Hermitian signed Pauli) fixing every code vector, contradicting item 3.
   - *Rank regime:* $s=L+1=\lfloor n^{2-\epsilon}\rfloor$ meets $L\ge2$ and $n\ge9\log_2(2L)+14$ for large $n$; $4n+1=O(s^{1/(2-\epsilon)})$
     is $o(s^{1-\gamma})$ exactly for $\gamma<\frac{1-\epsilon}{2-\epsilon}$, and $<n^{1+\delta}$ for large $n$. Correct.
   - **Overclaim A: $\Psi$ is well-conditioned.** From $i^\ell=\beta+\alpha(-1)^\ell$ ($\alpha=\frac{1-i}2,\beta=\frac{1+i}2$),
     $\psi_k=\beta\psi_{k-1}+\alpha u_k$ with $u_k=\psi_{k-1}(-1)^{\ell_k}$ the vectors of S42820. So $u_0=\psi_0$,
     $u_k=\alpha^{-1}(\psi_k-\beta\psi_{k-1})$: the matrix taking $\Psi$-coefficients to $u$-coefficients has inverse of norm
     $\le\sqrt2+1$. With $\lambda_{\min}(G(u))\ge\frac34$ (S42820, normalized Gram) this gives
     $\lambda_{\min}(G(\Psi))\ge\frac34(3-2\sqrt2)\approx0.129$. Hence a plain Gram leaf test on $\Psi$ itself certifies it
     ($\xi(v)\le 7.8\,s\|v\|^2$ by Cauchy-Schwarz), with no Pauli, no code and no re-basis. Consequences:
     (i) "Such a cluster can be certified only by a re-basis of its span" (card) and "must therefore certify such
     clusters as leaves by a re-basis ... (*) maps $\Psi$ to $\Phi$ and S42820 re-bases $\Phi$ to the $u_k$" (note) are
     wrong as stated: the trivial re-basis (the list itself) works, and $\Phi$ is the ill-conditioned list, not $\Psi$.
     (ii) Note 02 (line 30) states the needed condition for *ill-conditioned* lists; $\Psi$ is not a counterexample
     to that, nor to "every ill-conditioned large cluster has a heavy Pauli". It refutes the *unconditional* step
     "every large close-graph cluster on $m$ qubits has a Pauli fixing $m^{1+\delta}$ states", which bites only on
     splitting schemes whose leaf test is a code/S2300 test with no Gram test (as in notes 01-02). The card's
     claim that it "bars the cluster form of the heavy-Pauli step" must say which form.
   - **Overclaim B (minor):** "Unlike $\Phi$, whose consecutive entries are orthogonal": $\langle1,B_1\rangle/2^n=\frac{1-i}2$ has
     modulus $2^{-1/2}$. Only $B_{k-1}\perp B_k$ ($k\ge2$, $\ell_{k-1}\ne\ell_k$) holds.
   - *Does not refute S42125, S39565, S4581, nor move S41800/S41810:* correct.

### Required fixes

1. Card Description and note 03 "Consequence": state that $\Psi$ is well-conditioned
   ($\lambda_{\min}\ge\frac34(3-2\sqrt2)$, via $\psi_k=\beta\psi_{k-1}+\alpha u_k$ and S42820), and drop "can be certified only by a
   re-basis of its span" / "must therefore certify ... by a re-basis". Replace by: it cannot be certified by a
   Pauli or a proper stabilizer code, but its own Gram matrix certifies it.
2. Say precisely what is refuted: the unconditional heavy-Pauli step for large close-graph clusters (relevant
   to code-only leaf tests), not note 02's condition for ill-conditioned lists (S40641's $\Phi$ already refutes that
   in list form; a counterexample that is both ill-conditioned and a single cluster is still open here).
3. "is connected (a path, ...)" -> "contains the spanning path $\psi_0-\dots-\psi_L$ (also on every consecutive sublist)".
4. "$\Phi$ itself, whose consecutive entries are orthogonal" -> "whose consecutive entries $B_{k-1},B_k$ ($k\ge2$) are
   orthogonal".

These touch only the Description and note 03's commentary; the Statement stands and need not be superseded.

### Optional remarks

- Item 4 also follows directly (constant $\approx7.8$ instead of $\frac43$) from the $\lambda_{\min}$ bound above.
- "For the linear forms given by S42820" would read better as "for any $\ell_1,\dots,\ell_L$ satisfying the conclusion
  of S42820"; the proof uses nothing else.
- In item 2 of the proof, say that $\ell_k\ne0$ uses only $\psi_{k-1}\in\mathrm{span}(1,B_1,\dots,B_{k-1})$ from (*), not item 1's
  full conclusion (it does, harmlessly, as written).
- Not checked against S2300's text directly: the close-graph convention (edge iff overlap at least the threshold)
  was taken from note 02; at overlap exactly $2^{-1/2}$ and thresholds strictly below it, $\ge$ vs $>$ does not matter.
