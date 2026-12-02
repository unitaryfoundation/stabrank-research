# 02. The positive model: nondeterministic AND circuits, a reduction and a counting bound

Agent B, 2026-12-02. Notation as in `01-dense-relaxation.md`.

## Definition (nondeterministic XOR-AND circuit)

Inputs $x\in\mathbb F_2^K$ and $y\in\mathbb F_2^g$ (existential). Wires are affine functions over
$\mathbb F_2$ of the inputs and of earlier AND outputs; AND gate $k$ ($k=1,\dots,m$) outputs
$z_k=a_kb_k$ for two wires $a_k,b_k$. Acceptance is a system of affine conditions on the wires.
The circuit accepts $S=\{x:\exists y,\ \text{the conditions hold at }(x,y)\}$. Only AND gates
are counted.

## Proposition B (four $T$ per AND)

If $S$ is accepted by such a circuit with $m$ AND gates, then $\psi_S=\sum_xN(x)|x\rangle$ with
$N(x)=\#\{y:(x,y)\text{ accepted}\}$ is an output on $4m$ copies of $|T\rangle$, and
$\mathrm{supp}\,\psi_S=S$.

*Proof.* (1) The AND state $|\wedge\rangle=\sum_{a,b\in\mathbb F_2}|a,b,ab\rangle$ is an output on
four copies. Put, with bits read as integers $0,1$,
$$F(a,b,y)=y+(y\oplus a\oplus b)-(y\oplus a)-(y\oplus b).$$
Since $1\oplus u=1-u$: $F(a,b,1)-F(a,b,0)=1+(1-2(a\oplus b))-(1-2a)-(1-2b)=2a+2b-2(a\oplus b)=4ab$,
and $F(a,b,0)=(a\oplus b)-a-b=-2ab$. Start from $|+\rangle^{\otimes4}$ on $a,b,y,c$ and apply
$\omega^{F}$, $\omega=e^{i\pi/4}$: each of the four terms is $T$ or $T^\dagger=S^\dagger T$ on a
linear form (CNOTs onto $y$, one gate, CNOTs back), one copy of $|T\rangle$ each by gate
teleportation with the correction-free outcome postselected. Apply $CZ(y,c)$, postselect $y$ on
$|+\rangle$. The amplitude of $|a,b,c\rangle$ is proportional to
$\sum_y\omega^{F(a,b,y)}(-1)^{yc}=\omega^{-2ab}(1+(-1)^{ab+c})$, i.e. $2i^{-c}$ if $c=ab$ and $0$
otherwise. An $S$ gate on $c$ removes $i^{-c}$.

(2) Simulation. Prepare $x$ and $y$ in $|+\rangle$. Affine wires are computed into fresh
$|0\rangle$ qubits by CNOTs and $X$. For AND gate $k$, take a copy of $|\wedge\rangle$ on
$(a',b',c')$, CNOT $a_k\to a'$ and $b_k\to b'$, postselect $a',b'$ on $|0\rangle$: this keeps
$a'=a_k$, $b'=b_k$ and leaves $c'=a_kb_k=z_k$. Each acceptance condition is a parity computed
into a fresh qubit and postselected in the $Z$ basis. Finally postselect every qubit other than
$x$ on $|+\rangle$. All amplitudes before the last step are equal on the accepted $(x,y)$ (the
wires are functions of $(x,y)$) and $0$ elsewhere, so the result is $\propto\sum_xN(x)|x\rangle$.
Total: $4m$ copies. $\square$

The AND gadget is the 4-$T$ AND of Jones (2013) and Gidney (2018) in postselected form; it is
re-derived above so that nothing rests on the literature.

## Corollary (card S42087, reduction S42086 -> S42085)

If for all large even $K$ and every $w\le t_K$ some $S_{K,w}\subseteq B(K,t_K)$ with
$|S_{K,w}\cap L_w|\ge2^{-\varepsilon K-o(K)}|L_w|$ is accepted with at most $aK+o(K)$ AND gates,
then Proposition A holds with $\tau=4a$: $c_T\ge(0.02298134-\varepsilon)/(4a)$. It reaches
$0.014$ when $0.02298134-\varepsilon>0.056a$; at $\varepsilon=0$, when $a<0.410381$.

## Lemma C1 (affine subsets of a ball)

An affine subspace $A\subseteq B(K,r)$ of $\mathbb F_2^K$ has $\dim A\le r$.

*Proof.* Let $A=x_0+V$, $d=\dim V$, and $I$ an information set of $V$ ($|I|=d$, the coordinate
projection $V\to\mathbb F_2^I$ bijective). Then $x\mapsto x_I$ is a bijection $A\to\mathbb F_2^I$,
so some $x\in A$ has $x_I=1^I$ and $|x|\ge d$. Hence $d\le r$. $\square$

## Proposition C (counting bound in the positive model; card S42088)

If a nondeterministic XOR-AND circuit with $m$ AND gates accepts $S\subseteq B(K,r)$, then
$|S|\le3^m2^r$. Consequently a family as in the Corollary has
$$a\ \ge\ \frac{h(\rho)-\rho-\varepsilon}{\log_23}\ =\ 0.3276143\ldots-0.6309298\ldots\varepsilon .$$

*Proof.* Branch on the gates in order. On a branch, the earlier outputs $z_{<k}$ are constants,
so $a_k,b_k$ are affine in $(x,y)$, and the current set splits into the three affine pieces
$\{a_k=0\}$ ($z_k=0$), $\{a_k=1,b_k=0\}$ ($z_k=0$), $\{a_k=1,b_k=1\}$ ($z_k=1$). After $m$ gates
the $(x,y)$-space is partitioned into at most $3^m$ affine sets on each of which every wire is
affine; adding the acceptance conditions keeps each affine. So the accepted set in $(x,y)$ is a
union of at most $3^m$ affine sets $P_j$, and $S=\bigcup_j\pi_x(P_j)$, where each projection
$\pi_x(P_j)$ is affine and lies in $S\subseteq B(K,r)$, hence has at most $2^r$ points by Lemma C1.

For the family: $|S_{K,w}|\ge2^{-\varepsilon K-o(K)}|L_{t_K}|$ at $w=t_K$, and
$|L_{t_K}|=2^{h(\rho)K-O(\log K)}$ since $t_K=\rho K-O(1)$. With $r=t_K\le\rho K$:
$m\log_23\ge(h(\rho)-\rho-\varepsilon)K-o(K)$. Numerically ($\rho=0.197359895$, `constants.py`)
$h(\rho)=0.71661636$, $h(\rho)-\rho=0.51925646$, divided by $\log_23=1.58496250$ gives
$0.32761435$. $\square$

## What this says about S42161

- The positive model is a sub-case of S42161 via Propositions A and B. In it, $c_T\ge0.014$ needs
  $a<0.410381$ ANDs per qubit, and no construction can do better than $a\ge0.327614$
  (at $\varepsilon=0$). The window $[0.3276,0.4104)$ is not empty, so counting does not close the
  positive route; the known exact comparator (Boyar-Peralta weight, $K-H(K)$ ANDs, plus an
  $O(\log K)$ comparison) has $a\approx1$.
- The bound is in a model with free conjunction (postselection) and free existential guessing,
  so it is far below the degree-based estimate $\deg-1\approx0.8K$ of the S42161 attempt; that
  estimate applies to computing the threshold bit, not to postselecting onto a support.
- The same projection limits free postselection in the full model (not carded): if
  $D\subseteq B(K,t)$ lies in an affine subspace of codimension $c\le K-2t$, projecting onto an
  information set of size $K-c$ gives $|D|\le|B(K-c,t)|\le(t+1)\binom{K-c}t\le(t+1)(1-t/K)^c\binom Kt$,
  using $\frac{K-i-t}{K-i}\le1-\frac tK$. So if $|D|\ge2^{-\varepsilon K-o(K)}|L_t|$ then
  $c\le(\varepsilon K+o(K))/\log_2\frac1{1-\rho}$ ($\log_2\frac1{1-\rho}=0.3172$): Pauli
  postselection supplies at most about $3.2\varepsilon K$ of the $(1-h(\rho))K=0.283K$ bits of
  support reduction; the rest must come from the $T$ gates.
