# auto-S41810: triorthogonal completion of good codes

Agent D (parallel run of 2026-12-02). Card id block reserved: S42160 to S42199.

## Card

S41810 (goal): prove $c_T\ge 7/500$ for the exact stabilizer rank of $T^{\otimes n}$.
Best carded: $c_T>0.0134620017$ (S41816). S41817 caps RM(2,7) punctured glue below 0.0135
and compressed RM(2,8) below 0.013446.

## Why this card, and what is different from the Attempts

The three attempts on S41810 (round 66) all stay inside one code family (RM(2,7),
RM(2,8)) or change the magic seed (CCZ, CS, Ramond). None asks what the rate formula
S41807/S41813 gives for the best *unstructured* code, nor how much magic it costs to
make an arbitrary code usable. Observation (to be checked): in S41804 the only role of
the code's 8-divisibility / mod-2 triorthogonality is to make the leftover phase
$z\mapsto\omega^{|z|}$ on the parity word Clifford. An arbitrary code $H$ can be used if
extra $T$ gates on linear forms of the information bits cancel the non-Clifford part of
that phase. So the cost of a code is $2K+L+L'$ with $L'$ the T-count of the diagonal
$\omega^{-|G^Ta|}$ modulo Cliffords (a punctured-RM decoding distance, Amy-Mosca).
Equivalently: a triorthogonal code with zero-weight coordinates ($b_i=0$).

Method: (1) compute the random-code ceiling of the rate formula as a function of the
weights; (2) look for codes whose weighted enumerator is close to random and whose
triorthogonal completion is cheap (small extra columns), beyond RM(2,7).

## Log

- 2026-12-02 Random code with uniform weight $B$ in S41807 (cost $2B+1$, ignoring
  triorthogonality): best $c=0.0141446$ at $B=3$, $u\approx0.605$. Doubled random code
  (cost $2B+2$, always triorthogonal): best $0.012445$ at $B=4$. So 0.014 sits just
  under the unstructured ceiling at $B=3$; the gap from S41816 is the price of structure.
