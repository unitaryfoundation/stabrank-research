# auto-S41583: tiny-radius gap from the construction of the OAI26 price point

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02.
Card ids reserved: S42080 to S42119.

## Card

S41583 (Conj TE): there are $B>0$, $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for all $m$.
TE implies the fixed-error goal S41800 through the refereed reduction S41584.

## Why this card and what is different

Round 64 attacked TE and RG (S41575) axiomatically: S41658(4) shows that $\mathrm{TR}_\phi(\Psi)$ at one
tensor $\Psi\in V_j$, for a spectral point $\phi$ with EPR values at most $2^{2/3}$, implies TE; S41643
lists the axioms $\phi^\flat$ satisfies; and the notes (`attacks/round64-spectral-point/12-tiny-radius-spectral.md`,
Proposition 3.9) say a proof uniform in $\phi$ would give asymptotic subrank $n^{1-\eta}$ on an open set,
so **a proof must use low stabilizer rank or the particular $\phi$**. Round 64 had not seen the OAI26
preprint; its statements were matched on 2026-11-27 (S41562 to S41564) but nobody read how the point
is built.

Method: read how OAI26 constructs the Euclidean-price spectral point (Theorem 1.1, Theorem 3.1 exact
extension, Corollary 3.4) and how Liu-Zhou extract the strict-gap tensor (S41565, S41566). Decide
whether the value $\phi(\Psi)>2^j$ is certified by something stable under perturbation at radius
$2^{-BN}$ (an explicit restriction or degeneration of $\Psi^{\otimes k}$ to a tensor network of known
price, or a variational formula like the quantum functionals, which are exponentially lower
semicontinuous by S41650). If yes, $\mathrm{TR}_\phi$ holds and TE follows by S41658(4).

Hypothesis (no proof): the gap comes from the extension step, which is a supremum over restrictions to
weighted formats; restrictions are linear maps, so a gap certified by one restriction of a tensor power
transports to neighbours provided the target tensor (a network of EPR pairs and GHZ tensors) is itself
exponentially robust for $\phi$. The obstruction to watch: neighbours of unit tensors (generic
neighbours have small subrank).

## Log

- 2026-12-02 run 1: claim opened (PR 18). Read OAI26 `intro.tex`, `prices.tex` (sources from
  github.com/openai/math at 3344da5) and S41565, S41566. Findings below.

## Run 1: what the construction gives

1. Every spectral point in OAI26 is produced by duality. Lemma "Strict spectral comparison"
   (`prices.tex`, Section 2.4) is Strassen's theorem, proved by a Hahn-Banach-type extension over a
   well-ordering and an extreme point of a compact face. Theorem 3.1 (exact extension, S41563) adds
   generators with prescribed targets and shows by that lemma that some point attains all targets;
   larger spaces come from ultralimits (Section 2.3). No formula for $\phi(U)$ at a tensor $U$ that is
   not a generator survives. So the values of the Euclidean-price point at neighbours of $\Psi^{\otimes N}$
   are not constrained by the construction beyond the axioms. **The hope of the claim fails as stated.**
2. The strict-gap tensor is obtained by contradiction (S41566): no $j$, no $\Psi$, no size of gap.
3. A lower bound $\phi(\Psi)>2^j$ can never be certified from below by a restriction of $\Psi^{\otimes N}$
   to a network of EPR pairs and GHZ tensors on $A,B,C$: such networks in $V_{jN}$ have value at most
   $2^{jN}$ (the stabilizer cap S41568). So any robustness proof must transport the *duality*
   argument, not a certificate.
4. Reformulation that removes $\phi$. Let $\Delta_E$ be the spectral points on $\{A,B,C\}$ with
   $\phi(E_{ab})\le2^{2/3}$ (compact) and $F_E(U)=\max_{\phi\in\Delta_E}\phi(U)$. Liu-Zhou plus Theorem 1.1
   give $F_E(\Psi)>2^j$ for some $\Psi$, and $\chi(U)\ge2^{-n/3}F_E(U)$. By strict spectral comparison
   applied in the semiring with the added relation $E_{ab}^{\otimes3}\le\langle4\rangle$, $F_E$ is an
   asymptotic network rank: the least rate of GHZ bits plus $\frac23$ times EPR pairs in a network that
   restricts asymptotically to $U^{\otimes N}$. (Not checked in detail; the added relation must be
   compatible with Strassen's conditions.) TR for $F_E$ asks that $\Psi^{\otimes N}$ is not within
   $2^{-BN}$ of a restriction of a network of rate $2^j\rho$, a statement with no spectral point in it.
5. Every measure or height argument I tried hits the same count. A span is fixed by $R$ of the
   $2^{\Theta(N^2)}$ stabilizer states, so union bounds over spans need probabilities $2^{-N^2R}$, while
   radius $2^{-BN}$ gives $2^{-O(N)}$; Liouville and transcendence measures see the height of the Gram
   determinant of the span, $2^{\Theta(nR)}$. Refinement worth keeping: with $v_i$ the integral
   ($\{\pm1,\pm i\}$-valued) multiples of the stabilizer states, $t=2^{n/2}T^{\otimes n}$ and the Galois
   map $\zeta\mapsto-\zeta$ (which fixes the $v_i$ and sends $t$ to $Z^{\otimes n}t$), the norm of
   $\det\mathrm{Gram}(W\cup t)\in\mathbb Z[\sqrt2]$ gives
   $d(T^{\otimes n},W)\,d((ZT)^{\otimes n},W)\ge2^{-n}/\det\Lambda_W$, with $\Lambda_W=W\cap\mathbb Z[i]^{2^n}$.
   This beats S41579 exactly when the saturated lattice of $W$ has small covolume (computational-basis
   spans have covolume 1), and is S41579 in the worst case. Not carded; probably in round 64 file 10.

## Run 2 (2026-12-02)

Method (a), robustness of network rank at unit tensors, is the open question of the asymptotic
subrank of neighbours of unit tensors (generic orbits are not dense, so no torus degeneration
returns to $\langle r\rangle$; exact restrictions recover only a $D\times D\times2$ diagonal slice).
Not a run-sized target. Method (b), Liouville refinements, fails at the covolume of the span
lattice, which is $2^{\Theta(nR)}$ for spans of large supports.

Result instead: the tiny-error route needs much less than TE. With S41581, a rate
$\log\chi_{2^{-Ak}}(T^{\otimes k})\ge C\sqrt k$ with $C>2\sqrt{2A\log_215}$ already gives S41800, and
the converse shows that this square-root scale is the exact counterpart of polynomial rank at
constant error. File `01-wte-dictionary.md`; cards S42080 (WTE, stated), S42081 (WTE implies
S41800), S42082 (converse), S42083 (TE implies WTE). Referees: S42081 Correct twice
(`02-referee-S42081.md`, `04-referee-S42081.md`), S42083 Correct (`03`), S42082 Correct (`05`).
Attempts lines added to S41583 (three, stalled) and S41800 (reduced). Pull request marked ready.
Further work on TE or WTE is a new claim.

Old plan (superseded): decide between (a) TR for $F_E$ at a unit tensor or GHZ network (is the network rank of a
neighbour of $\langle r\rangle^{\otimes N}$ at least $r^{N(1-o(1))}$?), which would at least show that
network-side robustness is not the obstruction, and (b) a different method on TE. Record run 1 as a
`stalled` Attempts line on S41583 at close.
