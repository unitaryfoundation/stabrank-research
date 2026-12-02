# 02 Which pairs are closed

Agent C, run 25, 2026-12-02.

## Lemma 4 (normal form of a pair)

Let $\phi_1,\phi_2$ be stabilizer states on $n$ qubits with $|\langle\phi_1|\phi_2\rangle|=2^{-j/2}$,
$0\le j\le n$. There is a Clifford $U$ and a phase $\omega$ with $U\phi_1=|0^n\rangle$ and
$U\phi_2=\omega\,|{+}^j\rangle|0^{n-j}\rangle$.

*Proof.*
1. Take a Clifford $U_0$ with $U_0\phi_1=|0^n\rangle$. Then $\psi=U_0\phi_2$ is a stabilizer state.
   Its amplitudes have modulus $|S|^{-1/2}$ on its support $S$, which is an affine subspace.
2. $|\langle0^n|\psi\rangle|=2^{-j/2}\ne0$, so $0\in S$. Hence $S$ is a linear subspace of size $2^j$.
3. A CNOT circuit $U_1$ fixes $|0^n\rangle$ and maps $S$ to $\mathbb F_2^j\times\{0\}$.
4. Now $U_1\psi=\omega2^{-j/2}\sum_{x\in\mathbb F_2^j}i^{L(x)}|x\rangle|0^{n-j}\rangle$ with $L(0)=0$ and
   $L(x)=\sum_ia_ix_i+2\sum_{i<l}b_{il}x_ix_l\bmod4$. This is the standard form of the phases of a
   stabilizer state on its support (Dehaene and De Moor).
5. The diagonal Clifford $D=\prod_iS_i^{-a_i}\prod_{i<l}CZ_{il}^{b_{il}}$ fixes $|0^n\rangle$ and
   removes the phases. So $U=DU_1U_0$ works. $\square$

## Lemma 5 (closed pairs)

With $\phi_1,\phi_2$ as in Lemma 4 and $j\ge1$, the plane $\mathrm{span}\{\phi_1,\phi_2\}$ contains a
stabilizer state that is not a multiple of $\phi_1$ or $\phi_2$ if and only if $j\in\{1,2\}$. There
are 4 such rays for $j=1$ and 1 for $j=2$.

*Proof.* By Lemma 4 we may take $\phi_1=|0^j\rangle$ and $\phi_2=|{+}^j\rangle$, the last $n-j$ qubits
being $|0\rangle$ throughout. Let $v=a|0^j\rangle+b|{+}^j\rangle$ with $a,b\ne0$ and put
$\beta=b2^{-j/2}$. Then $v$ has amplitude $a+\beta$ at $0$ and $\beta$ at the other $2^j-1$ strings.
- If $a+\beta=0$, the support has size $2^j-1$. That is a power of 2 only for $j=1$, giving $|1\rangle$.
- Otherwise the support is all of $\mathbb F_2^j$. The moduli must be equal, so $a+\beta=\eta\beta$
  with $|\eta|=1$ and $\eta\ne1$. The phase pattern is $\eta$ at $0$ and $1$ elsewhere.
  - $j=1$: $\eta\in\{-1,i,-i\}$, three rays.
  - $j\ge2$: the phases of a full-support stabilizer state are $i^{L(x)}$ up to a constant, with
    $L$ as in Lemma 4 step 4. So $\eta=i^e$ with $e\in\{1,2,3\}$, and after fixing the constant,
    $L(0)=0$ and $L(x)\equiv-e$ for every $x\ne0$.
    - At $e_i$: $a_i\equiv-e$.
    - At $e_i+e_l$: $a_i+a_l+2b_{il}\equiv-e$, so $2b_{il}\equiv e\pmod4$. Hence $e=2$, $b_{il}=1$
      and $a_i=2$.
    - For $j\ge3$, at $e_1+e_2+e_3$: $L=3\cdot2+3\cdot2\equiv0\not\equiv-2$. No ray.
    - At $j=2$ the constraints are consistent: $L=2x_1+2x_2+2x_1x_2$ takes the values $0,2,2,2$. It
      gives the state $(|00\rangle-|01\rangle-|10\rangle-|11\rangle)/2$.

Hence there is one ray at $j=2$, none at $j\ge3$, and four at $j=1$. $\square$

**Corollary 3.** In a closed list, every two states are orthogonal or have overlap modulus at most
$2^{-3/2}$. Gershgorin then gives $\lambda_{\min}(G)\ge1-(k-1)2^{-3/2}$, which is useful only for
$k\le3$. The $n=3$ search below agrees: the best closed pair has $\lambda_1=1-2^{-3/2}$.
