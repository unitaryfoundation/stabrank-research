# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s43860

## Referee report: S43860

Verdict: Correct

Card: `ledger/cards/S43860-orthonormal-pauli-split-frames-for-block-product-stabilizer-spans.md`.
Proof read: `attacks/auto-S41800-block-local-frames/README.md`, lines 35-113 (section 01-frame).
Definitions checked against the Statements of [[S0001]], [[S2301]] ($\xi=\Lambda_S^2$), [[S40887]] ($\tau_{\rm stab}$).

### Checks made

1. (F1), lines 56-62. If a Hermitian $P$ commutes with all of $S(w)$, it lies in the
   centralizer $\langle S(w),iI\rangle$, so $\pm P\in S(w)$; hence some $g\in S(w)$ anticommutes. The
   computation $\langle w|P|w\rangle=-\langle w|P|w\rangle$ is right (uses $g|w\rangle=|w\rangle$, $g$ Hermitian), so
   $\|\Pi_\pm w\|^2=\frac12$. $S_0$ has $2^{m-1}$ elements, $\pm P\notin S_0$, and $-I\notin\langle\pm P,S_0\rangle$
   (else $\mp P\in S_0\subseteq S(w)$), so the group is abelian, sign-free, of order $2^m$, and fixes
   the nonzero vector $\sqrt2\Pi_\pm w$. Correct.
2. (F2), lines 63-65. The Clifford group acts transitively on signed nonidentity Hermitian Paulis
   ($X_1$ flips the sign of $Z_1$). The range of $C(|x\rangle\langle x|\otimes I)C^\dagger$ is the $(-1)^x$
   eigenspace of $P=CZ_1C^\dagger$, and $\langle x|_1$ applied to a stabilizer state with $(-1)^xZ_1$ in its
   group gives an $(m-1)$-qubit stabilizer state. Correct (standard).
3. (F3), lines 67-69. The stabilizer group minus $I$ gives exactly $2^m-1$ of the $4^m-1$
   sign classes; averaging over a multiset of $k$ letters gives $\ge k/(2^m+1)\ge k/(2^b+1)$. Correct.
4. Children, lines 74-86. $\hat P$ acts on the letter at $B$ only, so $\Pi_\pm\phi_i=(\Pi_\pm w_B)\otimes(\text{rest})$:
   fixed letters go to one side unchanged, unfixed ones to both sides as $2^{-1/2}$ times a
   block-product state. After (F2) the children are block-product states for $\mathfrak B'$ (blocks
   still $\le b$; $B$ dropped when $m=1$). $k_\pm\le a_\pm+u$ gives $k_++k_-\le f+2u=2k-f$,
   $\min\le k-f/2\le k(1-\frac1{2(2^b+1)})=\theta_bk$, $\max\le a_\pm+u\le k$. Correct.
5. $U$, lines 88-91. Lifts $(C\otimes I)(|x_\sigma\rangle\otimes u)$ have letter $C(|x_\sigma\rangle\otimes u_{B'})$ at $B$,
   a stabilizer state on $B$, so they are block-product for $\mathfrak B$. The halves lie in the
   orthogonal ranges of $\Pi_\pm$ and $C\otimes I$ is unitary, so $U$ is orthonormal. $\Pi_\pm V=$
   $\mathrm{span}\{\Pi_\pm\phi_i\}\subseteq(C\otimes I)(|x_\pm\rangle\otimes\mathrm{span}\,U_\pm)$ gives $V\subseteq\mathrm{span}\,U$. Correct.
6. Counting, lines 93-96. $d_b$ is nondecreasing and $\beta_b(0,\cdot)=0$, so $\beta_b(\cdot,n-1)$ is
   nondecreasing; $k_{\min}\le\lfloor\theta_bk\rfloor$ since $k_{\min}$ is an integer. For $k\ge2$, $\theta_b\ge5/6$
   gives $\lfloor\theta_bk\rfloor\ge1$, and $d_b(\lfloor\theta_bk\rfloor)\le\lfloor\log_{1/\theta_b}k-1\rfloor=d_b(k)-1$ (here
   $d_b(k)\ge3$, as $\log_{6/5}2>3$). Pascal's rule with $\binom{n-1}{-1}=0$ gives the identity.
   Base cases: $k\le1$ gives $|U|\le1=\beta_b(1,n)$; $n=0$ forces $k\le1$ rays; $n=1$ works with the
   empty partition $\mathfrak B'$ on $\mathbb C^1$. Deduplication to rays only lowers $k$. Correct.
7. Tails, lines 49 and 97. $-\ln\theta_b\ge1-\theta_b=1/(2^{b+1}+2)$ gives $d_b(k)\le(2^{b+1}+2)\ln k$;
   $\sum_{i\le d}n^i/i!\le\sum_{i\le d}\binom di n^i=(n+1)^d$ since $d!/(d-i)!\ge1$; the sum is $\le2^n$.
   With $\binom ni=0$ for $i>n$ the proof's $\beta_b$ equals the card's $\min(d,n)$ sum. Correct.
8. Consequences, lines 99-101. Members of $U$ are normalized $n$-qubit stabilizer states, so
   $\xi(v)\le(\sum_u|\langle u|v\rangle|)^2\le|U|\|v\|^2$ by Cauchy-Schwarz; $P_V\preceq P_{\mathrm{span}U}$ gives item 2;
   $U$ is a normalized stabilizer basis of $W=\mathrm{span}\,U\supseteq V$ with $G=I$, and $V\ne0$ for
   $k\ge1$, so $\tau_{\rm stab}(V)\le|U|$ under [[S40887]]'s definition. Correct.
9. Statement versus proof. The card assumes $k\ge1$ (needed for $d_b$, $\ln k$ and $V\ne0$ in
   $\tau_{\rm stab}$); the proof covers $k\ge0$, a superset. $n\ge0$, the partition hypotheses, the
   $\min(d_b(k),n)$ upper limit and both tail bounds match what is proved. The Description's
   sketch and the $|0^n\rangle,|{+}^n\rangle$ remark ($n+1$ leaves, $\lambda_{\min}=1-2^{-n/2}$) check out.

### Required fixes

None.

### Optional remarks

- Line 82-83: "each nonzero $\Pi_\pm\phi_i$ is $(C\otimes I)(|x_\pm\rangle\otimes\phi_i^\pm)$" drops the factor
  $2^{-1/2}$ (and a phase) for unfixed letters, which line 80 states correctly. Read "is a nonzero
  multiple of". Harmless, since only rays are used.
- Line 71: say "induction on $n$, for all $k$ at once"; the step uses the hypothesis at $n-1$ for
  the two child sizes $k_\pm$, which can equal $k$.
- Line 62: add "and $-I\notin\langle\pm P,S_0\rangle$" so the order-$2^m$ group is visibly a stabilizer group.
- Line 97: the middle step $\sum_{i\le d}n^i/i!\le(n+1)^d$ deserves its one-line reason
  ($1/i!\le\binom di$). The sharper $(en/d)^d$ for $d\le n$ is available if ever needed.
- For $n=0$ the extent and $\tau_{\rm stab}$ consequences are trivial, while [[S40887]] states its
  theorems for $n\ge1$; the definition of $\tau_{\rm stab}$ itself is $n$-free, so no change is needed.

# 02-referee-s43861

## Referee report: S43861

Verdict: Correct with minor fixes

Card: `ledger/cards/S43861-block-local-capture-of-T-powers-needs-exp-n-over-2-to-b-log-n-terms.md`.
Proof: `attacks/auto-S41800-block-local-frames/README.md`, section `02-block-local-T` (lines 114-150).
S43860's Statement taken as given (refereed separately).

### Checks made

1. Projector (README line 130). $V=CV_0$ with $C$ unitary, so $P_V=CP_{V_0}C^\dagger$ and
   $\|P_VT^{\otimes n}\|^2=\|P_{V_0}C^\dagger T^{\otimes n}\|^2$. Correct.
2. Frame step (line 131). S43860 applied to $\psi=C^\dagger T^{\otimes n}$ gives
   $\|P_{V_0}\psi\|^2\le\sum_{u\in U}|\langle u|C^\dagger T^{\otimes n}\rangle|^2=\sum_u|\langle Cu|T^{\otimes n}\rangle|^2$.
   Each $u$ is a unit vector (orthonormal family) and a tensor product of stabilizer states, hence a
   stabilizer state; $Cu$ is then a stabilizer state. Correct.
3. Fidelity (lines 132-133). For an $n$-qubit stabilizer state $s$, $|s\rangle\langle s|=P_H$ with $H$
   its stabilizer group, $|H|=2^n$, $-I\notin H$; S4550 at $\ell=n$ gives $|\langle s|T^{\otimes n}\rangle|^2\le F_T^{\,n}$.
   For $T$: Bloch vector $(1/\sqrt2,1/\sqrt2,0)$, $F_T=\frac12(1+1/\sqrt2)=\frac{2+\sqrt2}4=\cos^2(\pi/8)$.
   Only the upper bound is used. Correct.
4. Constant. $1/\cos^2(\pi/8)=4/(2+\sqrt2)=2(2-\sqrt2)=4-2\sqrt2=1.171573$;
   $\ln(1.171573)=0.158347$, $/\ln2=0.228447$. So $\log_2(4-2\sqrt2)=0.22844\ldots$ Correct.
5. Logarithm step. With $D=2^{b+1}+2$: $\log_2(1-\delta^2)\le D\ln k\log_2(n+1)-n\log_2(4-2\sqrt2)$,
   which rearranges to the displayed inequality. At $k=1$ it reads $1-\delta^2\le F^n$, consistent
   ($d_b(1)=0$, $|U|\le1$). Correct.
6. Item 2 (line 134-137), each numeric step recomputed:
   - $0.22844-1/36=0.22844-0.02778=0.20067>0.2$, and $n\ge36\log_2\frac1{1-\delta^2}$ gives
     $\log_2(1-\delta^2)\ge-n/36$, so the right side is $\ge0.2n$. Correct.
   - $n/(\log_2n)^3$ at $n=4096$: $4096/1728=2.370\ge2$; it is increasing for $\ln n>3$
     (derivative sign $1-3/\ln n$), so $\ge2$ for all $n\ge4096$. Then
     $2\cdot2^b+2\le2n/L^3+n/L^3=3n/L^3$ with $L=\log_2n$. Correct.
   - $\log_2(n+1)-\log_2n\le1/(n\ln2)\le3.6\cdot10^{-4}\le0.01L$ for $n\ge4096$. Correct.
   - $\ln k\ge0.2n/(D\log_2(n+1))\ge0.2n/((3n/L^3)(1.01L))=0.2L^2/3.03=0.06601L^2\ge L^2/16=0.0625L^2$.
     Correct. Also $e^{L^2/16}=n^{L/(16\ln2)}$ (README line 126). Correct.
   - $2^b\le n/L^3$ iff $b\le\log_2n-3\log_2\log_2n$, matching the title. Correct.
7. Item 1 and item 3 (lines 124, 127-128; card Description). Item 1 is immediate from the display for
   fixed $b,\delta$. Item 3: put $\log_2(1-\delta^2)\ge-\eta n$ in the display. Both correct.
8. Tensor-power upper bound (card "What it says"; README lines 140-142). Expanding
   $\bigotimes_j(\sum_ic_{ij}s_{ij})$ over a fixed partition gives block-product terms, so the model
   contains these constructions and their global Clifford images. For $n=6m+r$, $0\le r<6$, blocks of
   6 qubits plus one of $r$ qubits; $\chi(T^{\otimes r})\le\chi(T^{\otimes6})=6$ (project the extra qubits
   on $\langle0|$), so $k\le6^{\lceil n/6\rceil}$ with exact capture, for $b\ge6$. Correct.
9. Limits paragraph. $b\ge\log_2n$ gives $1/(2^b+1)<1/n$. The rank-two chain claim matches S4544's
   Limit ($h\approx\frac12s^{-1/2}$). Correct as a pointer.
10. Statement vs proof. The Statement (main display plus the $n\ge4096$ clause) is exactly what lines
    130-137 prove, under the same hypotheses as S43860 (one partition, blocks of at most $b$ qubits,
    one global Clifford). Items 1 and 3 are in the Description only, which is fine.

### Required fixes

1. Comparison with S4544 overstated (card Description, "What it says", line 32: "This improves the
   capture bound $2^{\Omega(\sqrt n)}$ of [[S4544]] (boundedly many letters per block)"; README lines
   143-144, same claim). The models are incomparable. S4544 allows blocks of any size with at most $A$
   letters each; S43861 allows any number of letters but blocks of at most $b$ qubits, and its bound is
   vacuous once $2^b\gtrsim n/\log n$. A list with $A=O(1)$ letters on blocks of size $\gg\log n$ is
   covered by S4544 and not by S43861. The improvement holds on the intersection: for fixed $b$ the
   number of letters per block is at most the number of $b$-qubit stabilizer states, a constant, so
   S4544 gives $2^{\Omega(\sqrt n)}$ there and S43861 gives $2^{\Omega(n/\log n)}$.
   Proposed wording: "For fixed $b$ (where a block carries $O_b(1)$ letters, so [[S4544]] applies with
   $A=O(1)$) this improves S4544's capture bound $2^{\Omega(\sqrt n)}$ to $2^{\Omega(n/\log n)}$. The two
   models are otherwise incomparable: S4544 covers large blocks with few letters, this card covers small
   blocks with many letters, up to $b=\log_2n-3\log_2\log_2n$, where a block can carry $n^{\Theta(\log n)}$
   letters." The Description is not immutable, so this is an in-place edit of card and README.

No fix is needed in the Statement or in the proof.

### Optional remarks

- README line 133 / card line 30: say in one clause why $\max_s|\langle s|T^{\otimes n}\rangle|^2\le F^n$
  follows from S4550 (take $H$ the stabilizer group of $s$, so $P_H=|s\rangle\langle s|$ and $\ell=n$).
- The tensor-power comparison $6^{\lceil n/6\rceil}$ silently uses $\chi(T^{\otimes r})\le6$ for the
  leftover block of $r<6$ qubits; one clause (monotonicity in $n$) would close it.
- The proof never uses anything specific to $T$ beyond $F_T<1$: by S4550 the same bound holds for
  $\phi^{\otimes n}$ with $\log_2(1/F_\phi)$ in place of $\log_2(4-2\sqrt2)$, for any non-stabilizer
  qubit state $\phi$. Worth one sentence, matching S4544's "fixed non-stabilizer $\phi$".
- The title's "superpolynomial for $b\le\log_2n-3\log_2\log_2n$" needs $\delta$ fixed (or
  $n\ge36\log_2\frac1{1-\delta^2}$); the Statement has this, the title does not.
- S4544's Limit paragraph carries a History note that its chain hypothesis is stronger than GP of
  S4567; the Limits pointer here inherits that caveat. Harmless for this card.
