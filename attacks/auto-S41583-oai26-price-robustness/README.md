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

- 2026-12-02 run 1: claim opened. Next: read OAI26 Section 3 and Liu-Zhou's strict-gap tensor.
