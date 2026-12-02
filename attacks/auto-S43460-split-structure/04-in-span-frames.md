# 04 In-span frames (S43822, S43823)

Agent C, run 26, 2026-12-02.

## Question IN-SPAN (S43822)

Are there constants $A\ge1$ and $C\ge0$ such that every subspace $V$ spanned by $k\ge1$
stabilizer states (any $n$) has a basis of unit stabilizer states, each lying in $V$, with Gram
matrix of least eigenvalue at least $A^{-1}k^{-C}$?

## Reduction (S43823): IN-SPAN implies $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$

*Proof.* Let $v\ne0$ with $\chi(v)\le k$, so $v=\sum_{i\le k'}c_i\phi_i$ with $k'\le k$ stabilizer
states, and put $V=\mathrm{span}\{\phi_i\}$.
- IN-SPAN gives a basis $P$ of $V$ made of unit stabilizer states in $V$, with
  $\lambda_{\min}(G(P))\ge A^{-1}k'^{-C}\ge A^{-1}k^{-C}$.
- Take $W=V$ in the definition of $\tau_{\rm stab}$ (S40887):
  $\tau_{\rm stab}(V)\le\dim V/\lambda_{\min}(G(P))\le k\cdot Ak^C$.
- S40887 gives $\xi(v)\le\tau_{\rm stab}(V)\|v\|^2\le Ak^{C+1}\|v\|^2$. $\square$

(NORM-BASED.) The bound is a positive answer to S42120. It is also case (a) of S43460 for every
$V$, with loss $Ak^{C+1}\le2^{C'k^\gamma}$ for every $\gamma>0$.

## How IN-SPAN sits among the other questions

- **Closed lists.** If the list $\phi_1,\dots,\phi_k$ is independent and closed (note 01), its
  members are the only stabilizer rays in $V$. So the only basis of $V$ made of stabilizer states in
  $V$ is the list itself, up to phases, and IN-SPAN on $V$ says $\lambda_{\min}(G)\ge A^{-1}k^{-C}$.
- **Closed lists and SPLIT.** On closed independent lists of even length:
  - case (b) of S43460 is a partition (S43820(2));
  - a spread near-null vector rules partitions out (S43820(3));
  - so an exponentially ill-conditioned closed list with a spread null vector refutes IN-SPAN and
    leaves SPLIT on that span to case (a) through a proper superspace $W\supsetneq V$.
- **HF.** The frame conjecture HF of PR 121 (S43742, not on main) asks for a frame $U$ of
  polynomial size, with $\mathrm{span}\,U\supseteq V$. IN-SPAN is the case $U\subseteq V$,
  $|U|=\dim V$, so it is stronger. The two known exponentially ill-conditioned lists that are one
  cluster have frames inside their spans:
  - the compressed chain (S40641; frame $u_0,\dots,u_L$ of S42820);
  - $\Phi^+$ of PR 121 (S43740(5): $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$).
  Both lists are not closed: they contain pairs at overlap $2^{-1/2}$, and by S43821 such pairs have
  extra stabilizer states in their span.
- **Evidence at small $n$ (note 03).** The heuristic search at $n\le4$, $k\le8$ finds closed lists
  with $1/\lambda_{\min}$ up to $26$ at $k=8$. That is below $k^{1.6}$, so it does not contradict
  IN-SPAN.

## What a counterexample must look like

By S43821, all pairwise overlaps of a closed list are $0$ or at most $2^{-3/2}$. So it must have
exponential ill-conditioning without any pair at overlap $2^{-1/2}$ or $\frac12$. The chain
mechanism of S40641 uses edges at overlap $2^{-1/2}$ (the steps $i^{\ell_k}$). A counterexample
needs a chain mechanism with steps of overlap at most $2^{-3/2}$.
