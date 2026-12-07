# Referee report: S46821

Referee: independent agent, 2026-12-07. Proof: `attacks/auto-S43021-rank-three-fidelity/01-agent-triples.md`, Sections 0 and 2.1.

## Summary

The card claims: far sums $f_D=\sqrt{1-q}\,g\otimes|0^D\rangle+\sqrt q\,h\otimes|{+}^D\rangle$ have rank at most
$\chi(g)+\chi(h)$ and $F(f_D)\le(\max(\sqrt{(1-q)F(g)},\sqrt{qF(h)})+2^{-D/2})^2/(1-2^{-D/2})$; hence
$1/\mu_{k+l}\ge1/\mu_k+1/\mu_l$, $\mu_3\le3/11$, and explicit rank-3 vectors on 13 and 14 qubits with
$F<0.3357$ and $F<0.3163$. Every step checks. The argument is short and elementary.

Caveat on what I read: my tools could not list `ledger/cards/` (no Glob, no shell allowed), and the
card is not yet in the generated `INDEX.md` or `dossiers/`. I could not open the card file itself.
I checked the statement against the candidate text for S46821 in Section 4 of the proof file
(lines 359-364). The coordinator must confirm the card's `## Statement` says the same thing (see
Required fixes).

## Checks

**Fact (P).** $\Pi=I_A\otimes|\beta\rangle\langle\beta|=I_A\otimes2^{-m}\sum_{g\in S_\beta}g$. So $\|\phi_\beta\|^2=\langle\phi|\Pi|\phi\rangle=2^{-m}\sum_g\langle\phi|g|\phi\rangle$.
Each term is $\pm1$ when $g$ is, up to sign, in the stabilizer group of $\phi$, and $0$ otherwise. On the
subgroup $H$ of such $g$ the map $g\mapsto\langle\phi|g|\phi\rangle$ is multiplicative ($\phi$ is an eigenvector of each
$g\in H$), so it is a character, and the sum is $|H|$ or $0$. Here $|H|=2^{\dim(L(\phi)\cap(0_A\oplus L(\beta)))}$. This gives
$\nu^2=2^{-e}$ with $e$ as stated. $\Pi\phi$ is a post-measurement stabilizer state lying in $\mathcal H_A\otimes\beta$, so it equals
$\phi'\otimes\beta$ with $\phi'$ a stabilizer state on $A$. Correct; $\nu$ may carry a phase, which is harmless. The one-qubit
check is right. (P0): $\ge$ is trivial (take $\phi\otimes|0^m\rangle$) and $\le$ follows from (P). Correct.

**Lemma I.** $L(\phi)\cap Z_B$ and $L(\phi)\cap X_B$ are subspaces of $L(\phi)$ made of Paulis supported on $B$. They meet
only in $0$, and their sum lies in $L(\phi)$, so it is isotropic. It sits inside the $2D$-dimensional
nondegenerate space of Paulis on $B$, so it has dimension at most $D$. So $e_0+e_+=2D-\dim(\cdot)-\dim(\cdot)\ge D$.
Correct, and it holds even when a $\nu$ vanishes. The Bell example ($e_0=e_+=1$, $D=2$) shows the bound is tight.

**Overlap bound (Proposition U).** $\langle\phi|g\otimes0^D\rangle=\langle\phi_0|g\rangle$ with $\phi_0=(I\otimes\langle0^D|)\phi=\nu_0\phi_0'$. So
$|\langle\phi_0|g\rangle|\le\nu_0\sqrt{F(g)}$, and likewise for $h$, which gives $|\langle\phi|f_D\rangle|\le a\nu_0+b\nu_+$ with $a,b\in[0,1]$. If one $\nu$
vanishes, the other is at most $1$ and the bound is $\max(a,b)$. Otherwise put $E=e_0+e_+\ge D$, with $e_0\in[0,E]$
an integer. $e\mapsto a2^{-e/2}+b2^{-(E-e)/2}$ is a sum of convex functions, so its maximum is at an endpoint:
$a+b2^{-E/2}\le\max(a,b)+2^{-D/2}$ (using $b\le1$, $E\ge D$), and symmetrically. Correct. A sharper bound,
$\max(a,b)(1+2^{-D/2})$, also follows but is not needed.

**Norm.** $\|f_D\|^2=1+2\sqrt{q(1-q)}\,\mathrm{Re}\langle g|h\rangle\,2^{-D/2}$, since $\langle0^D|{+}^D\rangle=2^{-D/2}$. As $2\sqrt{q(1-q)}\le1$
and $|\langle g|h\rangle|\le1$, this is at least $1-2^{-D/2}$, which is positive for $D\ge1$. Correct.

**Rank.** $g=\sum c_is_i$ gives $g\otimes|0^D\rangle=\sum c_i(s_i\otimes|0^D\rangle)$, and likewise for $h$. Correct.

**Recursion $1/\mu_{k+l}\ge1/\mu_k+1/\mu_l$.** Fix $\epsilon>0$. Take unit $g$ ($\chi\le k$, $n_1$ qubits) and $h$ ($\chi\le l$, $n_2$
qubits) with $F(g)\le\mu_k+\epsilon$ and $F(h)\le\mu_l+\epsilon$. Padding with $|0\rangle$ to $n=\max(n_1,n_2)$ keeps the rank bound
(append $|0\rangle$ to each term) and keeps $F$ by (P0). $F(g),F(h)>0$, since some computational basis state
has nonzero overlap, so $q=F(g)/(F(g)+F(h))\in(0,1)$. Then $a^2=(1-q)F(g)=F(g)F(h)/(F(g)+F(h))=qF(h)=b^2$.
Each $f_D$ is nonzero with $\chi\le k+l$ on $n+D$ qubits, so $\mu_{k+l}\le F(f_D)\le(a+2^{-D/2})^2/(1-2^{-D/2})$ for every $D$.
Letting $D\to\infty$ gives $\mu_{k+l}\le a^2$, that is $1/\mu_{k+l}\ge1/F(g)+1/F(h)\ge1/(\mu_k+\epsilon)+1/(\mu_l+\epsilon)$. Then
let $\epsilon\to0$. This handles the infimum correctly. The proof says "near-minimisers" and leaves out the
$\epsilon$; that is fine, but see Optional fixes. If some $\mu_k$ were $0$ (not known to be false for $k\ge4$),
the same argument gives $\mu_{k+l}\le\min(F(g),F(h))\to0$, so the inequality holds with the convention
$1/0=\infty$. The card should state that convention or restrict to the case $\mu_k,\mu_l>0$.

**$\mu_3\le3/11$.** $\mu_1=1$ (rank-1 vectors are multiples of stabilizer states) and $\mu_2\le3/8$ ([[S43190]], attained),
so $1/\mu_3\ge1+8/3=11/3$. Correct.

**Part 3 (the explicit numbers).** $w=|0^4\rangle-|{+}^4\rangle$ has $\|w\|^2=2-2\cdot\frac14=\frac32$, and
$|\langle0^4|w\rangle|^2/\|w\|^2=(\frac34)^2/\frac32=\frac38$, so $F(w/\|w\|)\ge3/8$. [[S43190]] gives $\ge3/8$, and its equality clause names
exactly this vector. So $F=3/8$. With $h=|0^4\rangle$ ($F=1$) and $q=3/11$: $a=\sqrt{\frac8{11}\cdot\frac38}=\sqrt{3/11}=b$.
The three terms $|0^{4+D}\rangle$, $|{+}^40^D\rangle$, $|0^4{+}^D\rangle$ are stabilizer states, so $\chi(f_D)\le3$, on $4+D$ qubits.
- $D=9$: $\sqrt{3/11}=0.5222330$, $2^{-4.5}=0.0441942$, sum $0.5664272$, square $0.3208397$, denominator $0.9558058$,
  ratio $0.335674<0.3357$. Confirmed. The margin is about $3\times10^{-5}$: the stated bound holds but is tight.
- $D=10$: $2^{-5}=0.03125$, sum $0.5534830$, square $0.3063434$, divided by $0.96875$ gives $0.316225<0.3163$. Confirmed.

I also checked the in-list consistency remark (not part of the card). The limiting Gram block $\begin{pmatrix}1&1/4\\1/4&1\end{pmatrix}$
has inverse $\frac{16}{15}\begin{pmatrix}1&-1/4\\-1/4&1\end{pmatrix}$, whose maximum over the $\pm1$ cube is $\frac{16}{15}\cdot\frac52=\frac83$; plus $1$ gives $\frac{11}3$.

## Problems

None in the mathematics. The only issue is procedural: I could not read the card file (see Summary).

## Required fixes

1. Before setting `refereed`, the coordinator must confirm that the card's `## Statement` matches the
   candidate text checked here (proof file, Section 4, S46821). That text says: $0<q<1$; $D\ge1$; $g,h$ unit vectors
   on the same $n$; $\mu_k$ defined as the infimum over all $n$; the three conclusions. If the statement
   says more than this (for example $\mu_3=3/11$, or $F(f_D)\to3/11$ as a proved limit: the matching
   lower bound is S46822, not this card), that part is not proved here.
2. State the convention $1/0=\infty$ for the recursion, or note that it is applied only where $\mu_k,\mu_l>0$
   ($k,l\le3$ by [[S43190]] and [[S46502]]). As written, $1/\mu_k$ is undefined if some $\mu_k=0$.

## Optional fixes

- In the recursion, write out the $\epsilon$-near-minimisers and the two limits ($D\to\infty$, then $\epsilon\to0$).
  Also note $F>0$ for every nonzero vector, so that $q\in(0,1)$.
- In (P), say that $\nu$ is taken $\ge0$, with the phase absorbed into $\phi'$.
- The overlap bound can be stated as $\max(a,b)(1+2^{-D/2})$, which is slightly sharper.
- The $D=9$ figure $0.3357$ has a margin of only $3\times10^{-5}$ ($0.335674$). Quoting $0.33568$ would be safer.
- Uses: (P0) cites Lemma 1.3 of the S43190 proof file, which is fine. Fact (F1)/(P) relies on standard
  Gottesman-Knill, which needs no card. S44620 is used in Section 0 but not in Proposition U, so it is
  correctly left out of `uses`.

## Novelty

The construction is elementary: two far-apart blocks in superposition, with the isotropy bound
$e_0+e_+\ge D$ controlling cross witnesses. It is the fidelity analogue of the familiar fact that
nearly orthogonal pieces add their $1/F$ (dual to the additivity of extent on far pieces). I know of no
published statement of $\mu_3\le3/11$ or of superadditivity of $1/\mu_k$ in the rank. Its value is as an
adversary for S43021: it shows the 5-qubit search floor $0.349$ is not the rank-three floor. It does not
bear on the degree $C$, since far sums give degree $1$, below the product bound $\log_2(8/3)$ of [[S43191]].
Low technical novelty, but correct and useful as a sharpness example for S46822.

## Verdict

The mathematics of Lemma I, Proposition U, the recursion and the explicit numbers is correct, and
the candidate statement is proved. The verdict is conditional on Required fix 1: the card text must
match that candidate statement.

Verdict: Correct
