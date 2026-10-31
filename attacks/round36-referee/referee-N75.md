# Referee batch N75 (round 36)

Date 2026-10-30. Verdicts were reached without reading any History section, referee file or author report outside the cards' own pointers. `attacks/round23-capture/46-referee-41.md` was read because it is a proof pointer of S0049.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0007 | Correct | yes | Hand check of QPG's identity: the three-term sum has amplitudes $2^{-5/2}i^{w/2}$ at $w=0,2,4,6$, zero at odd $w$; all three terms are stabilizer states. |
| S0016 | Correct | yes | Coefficients lie in $\mathbb Q(\omega)$; $\omega\mapsto-\omega$ fixes the $\mathbb Q(i)$ basis, so both parities lie in the span; $\Pi_{+Z^{\otimes n}}$ then kills the nonzero odd part. Every step rechecked. |
| S0017 | Correct | yes | $n=7$ of S0016 with $\chi(\mathrm{cat}_7)\ge6$ from S0012, which is in `uses`. S0018 with S0011 gives the same bound independently. |
| S0032 | Correct | yes | Affine independence of the $e_i$ and Cauchy-Schwarz give $(d+1)^22^{-d}/n$, maximal at $d=2$; the uniform state on $\{e_1,e_2,e_3,e_1+e_2+e_3\}$ attains it. |
| S0042 | Overclaimed | unknown | The proof fixes $k$ and gives $\tilde\Omega(m^\beta/k^\beta)$; the card drops both, so growing $k$ is unproved. "T-count" is only $\epsilon$-approximate. For fixed $k$ everything holds. |
| S0049 | Minor | yes, at $T=C_k\log n$ | Thm 5.3 and Thm 4.1 prove both clauses, rederived in full. The sealed text leaves $T$, Anc and $P_j$ unbound; the one-line repair is in Notes. |
| S0068 | Correct | yes | All clauses rechecked: Lemma 4.1 and the Thm 4.2 induction; Thm 2.2 circle and bit cases with the gadget upper bound; Thm 3.2 by RM duality; the gadget takes exactly $2^t-1$ values. |
| S0126 | Correct | yes | Subtracting at $x,x'$ gives $\varpi^e(t(x)-t(x'))=g_j(s_j(x)-s_j(x'))$, with differences of valuation $2,1,0$. A unit $g_j$ with $e\ge3$ is impossible, which is the refinement clause. |

## 2. Clauses that stand

**S0042.**
- $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$ for all $n,k,\epsilon$, ancilla-free, where $\tau_\epsilon$ is the $\epsilon$-approximate T-count of the pointer.
- For every $k$, every $0<\delta'<1$ and every $m\ge\tau_{\delta'/2}(D^n_k)$: $\chi(T^{\otimes m})\ge\chi_{\delta'/2}(T^{\otimes m})\ge\chi_{\delta'}(D^n_k)$.
- For fixed $k$ (or $k$ polylogarithmic in $n$) the sealed implication holds. In general the conclusion is $\tilde\Omega(m^\beta/k^\beta)$.
- So the wired reduction S0046 to S0023 ($k=5$) stands.

## 3. `uses` corrections

- S0007, S0016, S0017, S0032, S0042, S0068, S0126: none.
- S0049: none. S0047 is invoked only by the anchored clause (Thm 4.1), not by Thm 5.3; keep it.

## 4. Notes

**S0007.** $K_6$ has sign $(-1)^{\binom w2}=+,-,+,-$ at $w=0,2,4,6$, so $E_6+iK_6$ has weight $1+i$ at $w\equiv0$ and $1-i$ at $w\equiv2\pmod4$. With $c=2^{-3}e^{3i\pi/4}$: $c(1+i)=-2^{-5/2}$ and $c(1-i)=i2^{-5/2}$. Adding $2^{-3/2}$ at $w=0$ and $-i2^{-3/2}$ at $w=6$ gives $2^{-5/2}(1,i,-1,-i)$. $E_6$ is uniform on the even code, $K_6$ a quadratic phase on it, and the third term a GHZ state with a phase.

**S0016.** Take a minimal decomposition, so the terms are independent, with entries in $\mu_4\cup\{0\}$. Cramer puts the coefficients in $\mathbb Q(\omega)$. Applying $\sigma$ gives $\sum_x(-\omega)^{|x|}\lvert x\rangle$ in $W$, so both parity parts lie in $W$. Pauli projections send stabilizer states to stabilizer states or $0$, and $\dim\Pi_+W\le\dim W-1$. The bound holds already for $n\ge1$. The whole proof is README line 39; the route file named in Evidence no longer exists.

**S0017.** The step is one line. The Description's extra claims ($\chi(\mathrm{cat}_9)\ge7$) need S0018, not S0016; they are not sealed.

**S0032.** Pointer: `writeup/wstate/main.tex`, Prop FW. For $d=n$ the bound is $n2^{-n}$, below the $d=n-1$ term. The $n=3$ value $3/4$ is attained by the plane above. Phases are absorbed by Cauchy-Schwarz.

**S0042.** Chain checked: triangle inequality, ancilla contraction, Bartschi-Eidenbenz plus Ross-Selinger, and gate teleportation. Teleportation with an approximant needs averaging: the branches $\Phi_x$ form an instrument, $\sum_x\Phi_x^\dagger\Phi_x=I$, so some branch has error at most $\delta$. That holds. At $k=n/2$ the proof gives $m^{\beta/2}$ where the card says $m^\beta$. No counterexample is possible without an upper bound on $\chi(T^{\otimes m})$. Read as exact unitary synthesis the first clause fails ($1/\sqrt3\notin\mathbb Q(\omega)$, so $W_3$ has no exact Clifford+T preparation), so it must be read as approximate. Repair: "Fix $k$. $\tau_\epsilon(D^n_k)=\tilde O(kn)$. If $\chi_{n^{-C}}(D^n_k)=\Omega(n^\beta)$ then $\chi(T^{\otimes m})=\tilde\Omega(m^\beta/k^\beta)$ with $m=\tilde\Theta(kn)$", which is the pointer's Cor beta2.

**S0049.** Repair: "$T=C_k\log n$, $C_k$ large, so that $T+1\ge2k+2\lceil\log_2(5M^2S)\rceil+4$; cells, $P_j$, components as in 46 §3-§4". The threshold matters: the class grows with $T$, and at $T=n$ it is every family. The proof gives $(1-\delta^2)N/(30D_{k+1}(T))$ for such $T$, and smaller $T$ gives a subclass. A reader who takes $T$ as free should count this as Overclaimed, with the same repair. Route 41 is not in the repository, so I rebuilt its inputs: rooting bounds (a)-(d) and propagation $\kappa\le2M+2$, kernel web with $|E|\le5M^2S$, $|e_i|\le M\lVert f\rVert/\sqrt S$, Gauss-sum divisibility, and the sparse and rooted terms. Lemmas 5.1 and 5.2 and all five steps of Thm 5.3 check; $(4+\sqrt2)^2<30$. In Lemma 5.1 "embeds" is really a surjection onto $\pi_U(A)$ from the image in $\prod_uA_u$; the inequality is unaffected. The anchored clause is Thm 4.1 with Lemma 2.2 and needs $T\ge k+\lceil\log_2(5M^2S)\rceil$, with $U$ the union of the low flats; Anc lies in $J$.

**S0068.** The translation rule $Q(y+e)-Q(y)=Q(e)+2\beta(y,e)$ was derived from the integer form, and $c_j=\pm1$ follows. The class count in Lemma 4.1 restricts to $K$ correctly. In Thm 4.2 the $p-1$ admissibility conditions are linear because the off-diagonal terms cancel over $\mathbb F_2$. Thm 2.2: distinct circles meet in at most two points; the bit case uses $\deg\le2<h$. Thm 3.2: $2k\le h-1$ and dual distance $2^{k+1}$; if $k\ge2p$ the first alternative applies. The upper bound $E(4)\le4$ is the gadget squared. S0039's phases match the route's $\kappa i^Q$ up to scalar.

**S0126.** $R=\mathbb Z[i]_{(\varpi)}$ from S0100, $v(2)=2$, $v(1\pm i)=1$. If $t(x)=t(x')$ then $g_j=0$, which is consistent. The refinement clause is the contrapositive: agreement of all $s_l$, $l\ne j$, at $x,x'$ forces $s_j(x)=s_j(x')$.

## 5. Flags outside the batch

- S0012: its pointer `attacks/round13-pairs/README.md` never states $\chi(\mathrm{cat}_7)=6$ (it has $\nu(T^{\otimes6})\in[5,6]$, $\nu(T^{\otimes7})=6$). The proof is `writeup/tclass/note.tex` Thm cat7; add that pointer.
- `attacks/round23-capture/`: route 41 is pruned though 02 Thm 5.3 cites its Lemmas 3.2, 4.2-4.4 and Thms 3.1, 3.3; the definitions of Anc, $P_j$ and rooted components survive only through 46. Same for cards citing 41.
- S0016 Evidence cites "the corresponding route file"; `09-galois.md` and `16-verify-A.md` are gone. Update the text.
- `writeup/dicke/main.tex`, proof of Prop transfer: "non-increasing in $m$" should be "non-decreasing". Harmless.
