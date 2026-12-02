# Weighted gadgets: a two-way check costs two $T$ (proofs of S42261, S42263, S42264, S42265)

Agent D, 2026-12-02. Notation as in `01-gadget-cost.md`: $\omega=e^{i\pi/4}$,
$|T\rangle=|0\rangle+\omega|1\rangle$, model of S42084/S42087 (Clifford gates, stabilizer
ancillas, Pauli postselections). Prompted by the Gap in `02-referee-S42260.md`: the route only
needs the support of a gadget, not its weights.

## 1. The weighted check state from two $T$

**Lemma 3.** $|\chi\rangle=2|00\rangle+\sqrt2|01\rangle+\sqrt2|10\rangle$ is an output on
$|T\rangle^{\otimes2}$.

*Proof.* With bits read as integers put $G(a,b,y)=2y-(y\oplus a)-(y\oplus b)$. Then
$G(a,b,0)=-(a+b)$ and $G(a,b,1)=2-(1-a)-(1-b)=a+b$, so
$$\sum_{y\in\{0,1\}}\omega^{G(a,b,y)}=\omega^{-(a+b)}+\omega^{a+b}=2\cos\tfrac{\pi(a+b)}4
=2,\ \sqrt2,\ \sqrt2,\ 0\quad\text{at }ab=00,01,10,11 .$$
Start from $|+\rangle^{\otimes3}$ on $a,b,y$ and apply $\omega^G$: $\omega^{2y}=i^y$ is an $S$ on
$y$, and each of $\omega^{-(y\oplus a)}$, $\omega^{-(y\oplus b)}$ is a $T^\dagger=S^\dagger T$ on a
linear form (CNOT onto $y$, the gate, CNOT back), one copy of $|T\rangle$ each by gate
teleportation with the correction-free outcome postselected, exactly as in Proposition B of
`../auto-S42161-dense-ball-synthesis/02-positive-model.md`. Postselect $y$ on $\langle+|$: the
amplitude of $|a,b\rangle$ is $\propto\sum_y\omega^{G(a,b,y)}$. $\square$

$G$ is the phase $F$ of the 4-$T$ AND gadget with its two terms $y$ and $y\oplus a\oplus b$
replaced by the Clifford term $2y$: the interference at $ab=11$ survives, the $c$ output does not.

**Lemma 4 (two is optimal).** No vector with support exactly $\{00,01,10\}$ (any weights) is an
image of $|T\rangle^{\otimes1}$.

*Proof.* By Lemma 1 of `01-gadget-cost.md` an image of $|T\rangle^{\otimes1}$ on 2 qubits is
$\psi(z)=\sum_x\omega^{x}S(x,z)$ with $S$ stabilizer on 3 qubits. `stab_contract.py 1 three
support` runs over all $1080$ stabilizer vectors on 3 qubits (the known count) and finds no
$\psi$ whose nonzero set is $\{00,01,10\}$ (`support_hits=0`). Nonzero values of $\psi(z)$ are
sums of at most two eighth roots of unity, so they have modulus $\ge2\sin(\pi/8)=0.765$; the
script's threshold $0.03$ separates them from rounding errors (printed: largest "zero" $0$,
smallest nonzero $0.765$). $\square$

Controls: `2 three support` finds $384$ vectors with that support (e.g. weights
$(1,1/\sqrt2,1/\sqrt2)$, which is $|\chi\rangle$), `3 three support` finds $27648$; `2 tt support`
finds $27968$ full-support vectors.

## 2. Circuits with checks

In a nondeterministic XOR-AND circuit (S42086), call product gate $k$ a *check* if its output
$z_k$ enters exactly one acceptance condition, $z_k=0$, and no wire and no other condition. A
check therefore imposes $a_kb_k=0$ and does nothing else.

**Proposition 5.** If such a circuit with $m$ product gates that are not checks and $c$ checks
accepts $S\subseteq\mathbb F_2^K$, then a vector $\sum_xW(x)|x\rangle$ with $W(x)>0$ for
$x\in S$ and $W(x)=0$ otherwise is an output on $|T\rangle^{\otimes(4m+2c)}$.

*Proof.* Run the simulation of Proposition B (`02-positive-model.md`) with the non-check gates
unchanged (one AND state each, four copies) and with this step for each check $k$: take a copy
of $|\chi\rangle$ on fresh $(a',b')$, CNOT $a_k\to a'$ and $b_k\to b'$, postselect $a',b'$ on
$\langle0|$. On a basis state in which the wires take values $a_k,b_k$ this keeps the branch
$a'=a_k$, $b'=b_k$ and multiplies its amplitude by $\chi(a_k,b_k)$, which is $0$ if
$a_kb_k=1$ and lies in $\{2,\sqrt2\}$ otherwise. The output $z_k$ is never used, so the check's
condition $z_k=0$ is replaced by this factor; the other conditions are postselected as in
Proposition B. Before the final $\langle+|$ postselections the amplitude of an $(x,y)$ is
$2^m\prod_{\text{checks}}\chi(a_k,b_k)$ if all non-check conditions hold, else $0$ (the AND
states contribute the constant $2$ each after the $S$ fix). This is $>0$ exactly when $(x,y)$
is accepted. Summing over $y$ gives $W(x)=\sum_{y}(\cdots)$, a sum of nonnegative terms,
positive iff some $y$ accepts $x$. Copies: $4m+2c$. $\square$

**Corollary (S42262 implies S42084).** If for all large even $K$ and all $w\le t_K$ some
$S_{K,w}$ as in S42086 is accepted by such a circuit with at most $aK+o(K)$ non-check products
and $bK+o(K)$ checks, then S42084 holds with $\tau=4a+2b$ and the same $\varepsilon$. The
condition $0.02298134-\varepsilon>0.014\tau$ reads $0.02298134-\varepsilon>0.056a+0.028b$.
With $a=0$ and $\varepsilon=0$: $b<0.820762$.

Every circuit of S42086 is one of S42262 with $c=0$, so a yes to S42086 is a yes to S42262.

## 3. Counting bound with checks

**Proposition 6.** If a circuit with $m$ non-check products and $c$ checks accepts
$S\subseteq B(K,r)$, then $|S|\le3^m2^c2^r$. Consequently a family as in the Corollary has
$a\log_23+b\ge h(\rho)-\rho-\varepsilon=0.51925646-\varepsilon$, and the cost satisfies
$0.056a+0.028b\ge0.028(0.51925646-\varepsilon)$, i.e. $0.014\tau\ge0.014539-0.028\varepsilon$.

*Proof.* As Proposition C of `02-positive-model.md`: branch on the gates in order. A non-check
gate splits the current affine set into three affine pieces. At a check, the accepted part of
the current set is $\{a_k=0\}\cup\{a_k=1,b_k=0\}$, two affine pieces (the piece $a_k=b_k=1$ is
rejected), and $z_k=0$ on both. So the accepted set in $(x,y)$ is a union of at most $3^m2^c$
affine sets, each projecting to an affine subset of $S\subseteq B(K,r)$, of size $\le2^r$ by
Lemma C1. For the family, as in Proposition C,
$m\log_23+c\ge(h(\rho)-\rho-\varepsilon)K-o(K)$. Minimising $0.056a+0.028b$ under
$1.58496a+b\ge0.51926-\varepsilon$: a non-check product costs $0.056/1.58496=0.03533$ per bit
of branching and a check $0.028$, so the minimum is at $a=0$. $\square$

So in the check model the counting floor is $0.014539$, against $0.018346$ for products only
(Proposition C), and the open window for check-only circuits at $\varepsilon=0$ is
$0.51926\le b<0.82076$ (for products only: $0.32761\le a<0.41038$).

## 4. Weighted AND and ball gadgets from three $T$

**Proposition 7.** No vector with support exactly $\{000,010,100,111\}$ (the support of the AND
state, read $(a,b,ab)$), with any weights, is an image of $|T\rangle^{\otimes k}$ for $k\le3$;
the same holds for the support $\{000,001,010,100\}$ of the ball state.

*Proof.* By Lemmas 1 and 2 of `01-gadget-cost.md` it suffices to take $k=3$ and run over all
$315057600$ stabilizer vectors on 6 qubits. `stab_contract.py 3 and support` finds none whose
nonzero set is $\{000,010,100,111\}$ (`support_hits=0`). Nonzero values are sums of at most 8
eighth roots of unity, of modulus $>0.035$ by the bound in `02-referee-S42260.md`, Check 3
(printed: largest "zero" $6\cdot10^{-8}$, smallest nonzero $0.448$), so the threshold $0.03$
classifies every value correctly. The CNOTs $(a,b,p)\mapsto(a\oplus p,b\oplus p,p)$ permute basis
states and map the first support onto the second; Cliffords on the output preserve the set of
images (Lemma 2), so the second claim follows. $\square$

So, unlike the check, the product gate and the 3-qubit ball gadget stay at four $T$ even with
free weights. A gadget with junk qubits, $\sum_jw(a,b,j)|a,b,ab,j\rangle$ with $w\ge0$, gains
nothing either: postselecting the junk on $\langle+|$ gives weights $\sum_jw(a,b,j)>0$ on the
same support, contradicting Proposition 7 at three $T$.

## 5. What changes for S42086

- The Gap in `02-referee-S42260.md` is settled for products and balls (Proposition 7) and
  goes the other way for checks (Lemma 3): the Reading of S42260 is corrected accordingly.
- S42262 (Q CHECK) is weaker than S42086 and still gives S42084 (Proposition 5). Its window is
  wider: the counting floor drops from $0.018346$ to $0.014539$ in the exponent
  (Proposition 6), and a check-only circuit may use up to $0.82076K$ checks.
- A check is a 2-clause $\neg(\ell_1\wedge\ell_2)$ on affine literals, so circuits of S42262 with
  $m=0$ accept exactly the projections of solution sets of "XOR plus 2-SAT" systems.
  A 3-clause costs a product and a check, $6$ $T$. Whether such systems can cap the weight of a
  dense set of $x$ at $t_K$ with fewer than $0.82K$ clauses is open; the block constructions of
  `README.md` lose too much density (products of blocks $B(5,1)$, at weight $K/5$: $0.257$ bits
  per coordinate, against a budget below $0.023$).
