# 04: proof of S42131 (corrected replacement for S41081)

Agent C, 2026-12-02, PR 47. S42131 is S41081 word for word except the last sentence of
clause (c), which read "Thus [[S40689]] alone does not bound average coordinate support in
[[S40800]] / [[S40803]]". It now reads "Thus the consecutive-gap law of [[S40689]] alone does
not bound average coordinate support in [[S40800]] / [[S40803]]".

Why. The profile of clause (c) is checked only against the consecutive-gap law (the
"in particular" part of S40689), not against its main inequality $|\mathrm{fat}|\ge E'(w,w-d)$.
The fresh referee `02-referee-S41081.md` found that, inside the step-$s$ ladder, the main
inequality would need about $K\ge E'$ at $d\approx\sqrt{32K\log_2(2a)}$, which can fail (for
example if $E_\infty(d)\ge d^2/(10\log_2(2d))$, which is open). So only the narrower sentence is
proved.

Proof. Clauses (a), (b) and the computations of (c) are proved in
`attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.4
(Proposition 1.6), as corrected by `attacks/round62-dicke-beyond-32-25/18-referee-14.md`,
Section 2.6 (the bridge term $d_{(q+1)}=D^*+1$). The new last sentence is exactly what those
computations give: a profile that meets every inequality of the consecutive-gap law and still
puts $K-q-1$ of the $K$ terms at dimension $a-1$, together with a 1-dimensional subspace
$V=\mathrm{span}\{1^a\}$ of coordinate support $|C(V)|=a\ge a-1$. So no bound on average coordinate
support follows from the consecutive-gap law alone.

Not claimed: whether S40689 in full (with its main inequality) bounds average coordinate
support. The referee notes a possible repair of the stronger sentence, a step-1 ladder
($d_{(j)}=j-1$ for $j\le D^*+2$, then $a-1$), under which every admissible shell contains an
occupied dimension; that is not carded here.
