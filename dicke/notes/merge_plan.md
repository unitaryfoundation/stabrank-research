# Merge plan: Farrokh's Dicke draft (62 pages, 12 September 2026) and our outline (main.tex, 25 pages)

Private. Embargoed with the rest of `research/private_dicke/`. Written
2026-09-25 from the text extraction of the draft, the September 21 text of
the W-state paper (his [15]), `main.tex` at commit 0f8d29c, and NOTES.md
sections 1 to 7. The checks quoted below were run on the laptop in under
one CPU-minute total; the scripts are in `research/private_dicke/merge_checks/`
and are run with `uv run python <script>` from the repository root.

## 0. Summary

The draft has 107 theorem-like statements (theorems, propositions, lemmas,
corollaries, facts, and conjectures), 10 numbered problems, 22 remarks, and
3 definitions. Classification of the 107:

| class | count | members |
|---|---|---|
| full proof present, read, correct | 87 | listed in section 1 |
| proof present, rests on a computer-verified input | 2 | Lemma 3.9 (via display (1)), Theorem 3.13 (via Proposition 3.11) |
| proof present, displayed constants wrong, conclusion right | 2 | Theorem 4.7 (exponents 3.05 and 5.1 should be 2.54 and about 4.5), Proposition 4.17 (the bound 2/C(k+3,3) fails for k at least 4) |
| false as stated | 1 | Proposition 4.5 (all three clauses; counterexamples in our exact table) |
| proof has a gap | 2 | Proposition 5.23 (rigidity of tensor powers asserted), Proposition 5.26 (over-general use of [8], plus an unpublished computation) |
| sketch only | 2 | Proposition 5.29 (labeled a sketch; root-lattice step does not give the stated eigenvalue bound), Proposition 7.14 |
| computer-verified claim | 4 | Propositions 3.11, 3.12, 6.9, and the exhaustive step of Proposition 6.8 |
| statement by reference only | 1 | Fact 7.9 (stabilizer states are a 3-design) |
| heuristic or method-level statement, not a theorem | 3 | Propositions 7.31, 7.32, 7.33 |
| conjecture | 3 | Conjecture 1.1 (Mehraban and Tahmasbi), Conjecture 5.31, Conjecture 6.15 |

Beyond the 107, several unnumbered computer-verified claims carry weight:
display (1) (the span of the symmetric stabilizer states, verified for m at
most 6), Table 1 (S(m) upper bounds for m from 7 to 14), Remark 3.14 (two
rank-3 exclusions on seven qubits), Remark 5.27 (the value of Lambda+(3) and
the rigid three-dimensional subspace behind Proposition 5.26), and Remark
6.17 (chi(W3 x W3) = 3, chi(W3 x W4) = 4, chi(W4 x W4) = 4). None of these
has an artifact in the text; each names a script.

Conflicts with our results: one. Proposition 4.5 claims chi(D(n,k)) at most
2 whenever n is at most k+3 or k is at most 3, and at most 4 whenever n is
at most k+7. Our exact values refute the first two clauses (chi(D(6,2)) = 3
with k = 2; chi(D(7,4)) = chi(D(7,3)) = 3 with n = k+3), and the third clause
would give chi(D(7,2)) = chi(D(8,2)) = chi(D(8,3)) = 4, which nothing proves;
his own Remark 6.13 treats chi(D(7,2)) as open in {4, 5, 6}. The proof
misidentifies the residue class of k modulo 4 in {0, ..., n}. The correct
statement is our Corollary `cor:span`. Everything else that overlaps agrees:
the six exact values, chi(D(7,2)) at least 4, chi(D(8,3)) at least chi(D(7,2)),
chi(D(8,4)) = 3, slice monotonicity, the structure of symmetric stabilizer
states, and every fidelity in his Section 5.7 table.

Recommendation: merge, but not everything. Merge his Sections 3, 4, and 6
with our outline into one paper of about 40 pages on the stabilizer rank of
Dicke states (exact values, structure, spanning number, linear lower bound,
tiles, fidelity). Move his Sections 5 and 7 (approximate rank as a capture
problem, straightening, barriers) to a separate paper; they are about the
method rather than about Dicke states, they carry every gap and every
unverified computation found, and they would triple the length. Estimated
work for the merged paper: 10 to 14 agent-days, of which 6 to 8 on our side,
plus the D(7,2) pod job already planned.

Two of our planned theorems must be withdrawn as targets because his results
show they are equivalent to refuting the fidelity-rank or magic-state
conjectures (section 5 below).

## 1. Inventory of his numbered statements

Codes: P = full proof present, read, and correct; P/R = proof present and
correct but resting on a cited result (named); C = computer-verified claim;
H = conjecture or heuristic; N = no proof or sketch only; X = wrong or
gapped. "Artifact" says whether the computation is reproducible from the
text.

### Section 1 and 2

| statement | content | class | notes |
|---|---|---|---|
| Conjecture 1.1 | fidelity-rank conjecture delta_r at least c/r | H | Mehraban and Tahmasbi [19]. Section titles 5.3, 5.4, and 5.7 call it "Conjecture H"; the body never defines Conjecture H. Leftover name, must be unified. |
| Lemma 2.1 | projection-separation | P/R | Verbatim Lemma 3.5 of the September 21 W paper; he cites it as [15, Lemma 3.4]. |

### Section 3 (spanning number)

| statement | content | class | notes |
|---|---|---|---|
| Prop 3.3 | S(a+b) at most S(a)S(b); chi(D(n,k)) at most S(m)^{n/m} for m dividing n | P | Correct. |
| Thm 3.4 | S(U) = max over U of chi, attained generically | P | Correct and elementary (a vector space over an infinite field is not a finite union of proper subspaces). For U = Sym_m it is Lovitz and Steffan [18, Prop 5.3], which he says. |
| Cor 3.5 | S(m) = max over Sym_m of chi | P | |
| Thm 3.6 | chi(phi_z^{tensor m}) = S(m) for all but finitely many z, and for every z transcendental over Q(i) | P/R | Correct; the transcendence half is the argument of [18, Thm 4.1]. He attributes the statement to [18, Fact 5.1]. |
| Cor 3.7 | chi(T^m) at most S(m); (i) magic-state conjecture implies chi(D(2m,m)) exponential; (ii) chi(D(2m,m)) at least chi(T^m)/(m+1); (iii) S(m) = Omega~(m^2) | P/R | (ii) is the useful new step: every D(m,k) is a restriction of D(2m,m). (iii) imports [19]. This corollary changes our plan (section 5). |
| Lemma 3.9 | S(6) at least 8 | P, input C | Argument: seven states spanning a seven-dimensional space containing Sym_6 are themselves symmetric, and the symmetric stabilizer states span only six dimensions. The input, display (1), is footnoted as computer-verified for m at most 6 (scripts/dtop_sym_span.py). Our Lemma `lem:structure` proves (1) for every m at least 3 by hand. Checked: `merge_checks/checks.py` enumerates all symmetric six-qubit vectors with entries in {0, 1, i, -1, -i} and finds exactly 18 stabilizer states, supports {0}, {6}, {0,6}, even, odd, all, spanning a six-dimensional subspace of Sym_6. |
| Prop 3.10 | S(6) = 8 via u_A + u_B = 2(D(6,1) - D(6,5)) | P | Checked numerically: both terms are stabilizer states, the identity holds, and the six symmetric basis states plus u_A and u_B have rank 8 and contain Sym_6. |
| Prop 3.11 | S(13) at most 54, hence c_sym at most 0.44268 | C | Certificate is a list of 54 vectors in C^{8192} from a (5,5,3) block-symmetric dictionary, exact Gaussian elimination claimed. The list is not in the text; script named. This is the headline upper bound of the draft and must be re-verified exactly by us from the vector list before it goes in a joint paper. |
| Prop 3.12 | S(10) at most 24, S(12) at most 45 | C | The stated verification for m = 12 is least squares with residual 5.9e-13, that is, floating point, and mentions "63 vectors" for a 45-term certificate. This contradicts the Table 1 caption ("exact rational arithmetic for m at most 13"). Needs an exact re-check. |
| Thm 3.13 | chi(D(n,k)) at most 54^{n/13} = 2^{0.44269 n} for all k; chi(phi^{tensor m}) at most 54 * 2^{0.44269 m} for every single-qubit phi | P given 3.11 | Statement in Section 1.1 says "n divisible by 10", the body says 13. The constant log2(54)/13 = 0.44268 checks. Improves the exponent 1/2 of Qassim, Pashayan, and Gosset and of Lovitz and Steffan, which he says. |
| Cor 3.16 | rigidity: a generic element of a stabilizer-spanned d-space has chi = d and every optimal decomposition spans the space; generic radius-2 ball state has chi = C(n,2)+n+1 | P | |

### Section 4 (fixed layers)

| statement | content | class | notes |
|---|---|---|---|
| Thm 4.1 | chi(D(n,k)) at least ceil((n-k+1)/2), also for nonzero weights | P/R | One line: restrict k-1 coordinates to 1, get W_{n-k+1}, apply the W theorem. Reproduces the lower bound of every exact cell in our Table 1 without computation (see section 2). |
| Lemma 4.2 | link and deletion do not increase chi | P | Our Lemma `lem:slice` item 1 in hypergraph language. |
| Cor 4.3 | chi(D(n,k)) at least max(chi(D(n-1,k-1)), chi(D(n-1,k))); chi(D(8,3)) at least chi(D(7,2)) | P | Identical to our Corollary `cor:pascal` (Lean-checked on our side). The sentence after it, "chi(D(8,3)) = 4 would force chi(D(7,2)) = 4, which by Theorem 6.2 would improve the record for c* to 2/21", is stale: 2/21 = 0.0952 exceeds the record 3/32 = 0.09375, as his own Remark 6.13 says. |
| Lemma 4.4 | the indicator of a residue class modulo 4 has chi at most 2 | P | Our Proposition `prop:sym`, same two states. |
| Prop 4.5 | chi at most 2 whenever n at most k+3 or k at most 3; chi at most 4 whenever n at most k+7 | X | False. The proof asserts that {c in {0,...,n} : c = k mod 4} = {k} when n is at most k+3, which fails for k at least 4 (D(7,4) has class {0,4}; chi(D(7,4)) = chi(D(7,3)) = 3). The clause "k at most 3" fails at D(6,2) (chi = 3) and at D(7,2), D(8,2), D(8,3) (chi at least 4). The clause "at most 4 whenever n at most k+7" would give chi(D(7,2)) = chi(D(8,2)) = chi(D(8,3)) = 4; its proof needs chi(D(n,k+4)) at most 2, which for D(7,2) is chi(W_7) = 4 and for D(8,2) is chi(D(8,2)) itself. The paragraph after it ("this accounts for every exact small value known") is right about the six values it lists, because for those cells k is alone in its class or the leftover weight is n. The correct statement is our Corollary `cor:span`: chi(D(n,k)) at most 2 if and only if k is alone in its residue class modulo 4 within {0, ..., n}, and at most 3 when the other members of the class are endpoints. |
| Lemma 4.6 | F(flat) = rho(L)/N with rho the best affine subspace count | P | |
| Thm 4.7 | F(D(n,k)) = rho(Lambda_k)/C(n,k); 2^{3.05k} at most rho_k at most 2^{5.1k}; rho_1 = 9/4, rho_2 = 225/32 | P, constants wrong | The parity-subcube lower bound max_m C(m,k)^2 2^{1-m} has exponent 2.543k + o(k), attained at m about 3.41k, not 3.05k (`merge_checks/asym.py`; his own Remark 4.11 uses 2.54). The upper bound max_d 2^{-d}(2^k sum_{j at most k} C(d,j))^2 has exponent about 4.5k, not 5.1k. The claim that the parity subcube is optimal for k at least 3 and n at most 8 is computer-verified (scripts/r22_fidelity.py); our independent enumeration of all affine subspaces for n at most 8 (`merge_checks/fidelity.py`) confirms it and every fidelity below. |
| Prop 4.8 | rho_1 = 9/4, F(W_n) = 9/(4n) | P | Agrees with [15]. |
| Prop 4.9 | rho_2 = 225/32 for n at least 6, maximizers the even subcubes of a 6-set | P | Correct; the bipartite/non-bipartite dimension count is right. Checked exactly at n = 6, 7, 8. |
| Cor 4.10 | Conjecture 1.1 implies chi(D(n,k)) = Omega_k(n^k); a proof of o(n^k) refutes it | P | Changes our plan (section 5). |
| Lemma 4.13 | top-layer matching lemma chi at least (nu_k - 1)/(k+1) on the radius-k ball | P | Read in full; the case split on the X-part and the vertex-cover count are right. |
| Thm 4.14 | number of top-layer points at most c_k chi^k | P/R | Induction on k; base case is the weighted W theorem of [15]. |
| Cor 4.15 | F at least lambda/(c_k chi^k) on the radius-k ball | P | A polynomial fidelity-rank theorem on a class containing every fixed layer. Genuinely new. |
| Prop 4.17 | c*_k = lim chi(D(n,k))/C(n,k) exists; c*_k at most 2/C(k+3,3) and at most 2^{-1.47k} | P/R, one bound wrong | Existence via Steiner systems (Keevash) is fine. The bound 2/C(k+3,3) uses Proposition 4.5 and fails for k at least 4 (chi(D(7,3)) = 3 gives 3/35, not 2/35). Remark 4.22 repeats the wrong 2/35. Conclusions unaffected. |
| Prop 4.18 | c*_k = 1/sup eff_k(H) over finite k-uniform hypergraphs | P/R | Needs near-perfect H-packings of the complete k-graph for arbitrary fixed H; he cites Rodl [24], the standard citation is Pippenger and Spencer or Frankl and Rodl. |
| Lemma 4.19 | a flat inside Lambda_k has dimension at most k, with equality only for boxes | P | Neat and correct. |
| Prop 4.20 | efficiency is supermultiplicative across layers | P | |
| Thm 4.21 | c*_1 = 1/2, c*_2 at most 3/16, c*_3 at most 1/12 (36-edge tile), c*_4 at most 9/256, c*_5 at most 1/64, c*_6 at most 27/4096; chi(D(8,4)) = 3 | P | The 36-edge identity (2) checked numerically: three stabilizer states, support exactly the 35 triples of [7] plus {1,2,8}. chi(D(8,4)) = 3 agrees with our table. |
| Thm 4.23 | chi at least the Q(i)-rank of the amplitude vector | P/R | Standard; he attributes it to [3, App. C] and [18, Thm 4.1]. |
| Cor 4.24 | generic weights on a layer have chi = C(n,k); explicit integer weights | P | Hadamard-bound argument is right. |
| Prop 4.26 | sfc(D(n,k)) = O(k^2 log n) | P/R | Cover-free families [13]. |

### Section 5 (approximate rank)

| statement | content | class | notes |
|---|---|---|---|
| Thm 5.1 | chi_delta = min{M : cap_M at least 1 - delta^2} | P | Trivial and correct. |
| Prop 5.2 | cap_M at most M F / lambda_min^+(G); lambda_min at least 1 iff G = I | P | |
| Prop 5.4 | Gershgorin substitute; cap_M at most F Xi(M) | P/R | The ceiling "cannot give better than F^{-0.792}" rests on Xi(r) at least (r/2)^{1.263}, cited as [15, Remark 6.4(ii)]. There is no Remark 6.4 in the September 21 W paper. Dangling. |
| Lemma 5.5 | coverage count | P | |
| Thm 5.6 | sum 2^{d_l/2} at least (1 - delta^2) C(n,k)/sqrt(rho_k) | P | Trivial consequence of 5.5 and Lemma 4.6. |
| Cor 5.7 | approximants with bounded affine dimension have rank Omega_k(n^k) | P | |
| Cor 5.8 | a short approximant of D(n,2) needs terms of affine dimension Omega(log n) | P | |
| Thm 5.9 | disjoint-support approximants of a flat target have M at least (1 - delta^2)/F | P | Correct, but overstated. Disjoint supports make the terms orthonormal, and then cap_M = sum of the overlaps at most M F is Proposition 5.2's orthonormal case; Theorem 5.1 gives the bound for every target, flat or not. The half-page proof and the discussion of where flatness is used are unnecessary. Corollary 5.12 then quotes a worse constant for the orthonormal class than 5.9 proves for its subclass. |
| Cor 5.10 | the same for Dicke layers | P | |
| Thm 5.11 | r at least lambda_min(G) xi(psi); robust form with ((1-delta)/(1+delta))^2/F | P/R | Uses xi at least 1/F [1]. Read in full, correct. |
| Cor 5.12 | Gershgorin and component-size-2 hypotheses | P | |
| Thm 5.13 | weighted-multiplicity criterion | P | |
| Cor 5.14 | | P | |
| Prop 5.15 | path basis has lambda_min = Theta(d^{-2}) | P | The rank-2 perturbation claim is argued numerically ("lambda_min(1 - cos) tends to 1/4"); acceptable. |
| Prop 5.16 | chains straighten to stars | P | The displayed sign computation is garbled in the text ("(-1)?") but the claim is right. |
| Prop 5.17 | no short chains | P | |
| Thm 5.19 | straightened master inequality | P | |
| Cor 5.21 | | P | |
| Thm 5.22 | det G at least 2^{-sum d_l}, lambda_min at least e^{-1} 2^{-sum d_l} | P | Correct and short (Gram matrix is D M D with M Gaussian-integer Hermitian positive definite). The best small result of the section. |
| Prop 5.23 | Lambda+(r) at most 2^{beta_0} r^{-beta_0}, beta_0 = 0.6293; converse with polynomial Lambda+ | X, repairable | The three-qubit example V* = span(000, +++) is rigid, correct. The step "a tensor power of rigid subspaces is rigid, because a stabilizer state of a tensor product that lies in V*^{tensor m} factorises" is asserted. It is true here because the two stabilizer rays of V* are not orthogonal (a stabilizer state of Schmidt rank 2^k across a cut has 2^k orthogonal stabilizer states in each factor's span), but that argument is not given. The monotonicity construction is right. |
| Cor 5.25 | polynomial Lambda+ gives chi_delta(D(n,k)) = Omega(n^{k/(1+beta)}) and a magic-state bound via 7.38 | P | |
| Prop 5.26 | beta* at least 1.0458 from a rigid 3-space with lambda_min = 0.31699 | X and C | Two problems. The rigid three-dimensional subspace is never written down (Remark 5.27 says it was found "twice by structurally different methods"); the value (3 - sqrt 3)/4 is plausible as the least eigenvalue of I + 2^{-3/2} A for a 3-cycle of gain e^{3 pi i/4}, but no states are given. And the proof says "by [8] a stabilizer state lying in a tensor product V1 x V2 of stabilizer-spanned subspaces factorises", which is false as stated (the Bell state lies in C^2 x C^2). It holds when no two stabilizer rays of V1 are orthogonal, which is what is needed, but it must be said. |
| Prop 5.29 | top-scale Gram matrices have lambda_min = Omega(r^{-2}) | N | Labeled a sketch. The realified lattice is a root lattice, fine; the eigenvalue bound "by the explicit spectra of A_n and D_n" applies to Cartan matrices, and a basis of roots need not be a set of simple roots. Not a proof. |
| Prop 5.30 | cap_M(D(n,2)) = (32/31) M F for 6M at most n, M even | P | Checked numerically at n = 12, M = 2: ratio 1.03226 = 32/31. Also his F(D(12,2)) = 225/(32 * 66) checks. |
| Conj 5.31 | cap_M at most C M F for flat non-negative targets | H | |

### Section 6 (second layer)

| statement | content | class | notes |
|---|---|---|---|
| Thm 6.2 | c* = lim chi(D(n,2))/n^2 = inf chi(G)/(2 E(G)) | P/R | Rodl nibble or designs. |
| Fact 6.3 | eff(G) at most v(G); eff above 5 needs 7 vertices | P, one gap | The one-line justification (chi at least ceil(Delta/2)) gives eff at most 6 for a 6-vertex graph with 12 edges; the conclusion needs Theorem 6.7. Problem 8.2 says "at least 6 vertices", Remark 6.13 says 7. |
| Prop 6.4 | flats in Lambda_2 have at most 4 points | P | Case of Lemma 4.19. |
| Lemma 6.5 | affine hull dimension of a graph: v-2 bipartite, v-1 otherwise, per component | P | Proof is a sketch ("a direct computation") but the statement is right: the edge vectors of a connected graph span the even-weight subspace, and the base point lies in the span of the differences exactly when the graph has an odd cycle. |
| Lemma 6.6 | radical of full dimension forces a single flat | P | |
| Thm 6.7 | a rank-2 graph tile with common support has at most 10 edges, equality only for K5 | P | The reduction of a common-support rank-2 tile to a level set of an F2-quadratic form is asserted in one sentence; it is true (a Z4-quadratic function on a flat taking three of the four values has an affine level set, which forces rank 1) and should be written out. The case analysis is right. |
| Prop 6.8 | the same without the common-support hypothesis | P and C | The dimension bound dim A_i at most 3 is right but terse. The final cases |B| in {1,2} are excluded by an enumeration of 3-flats on at most 8 vertices (scripts/r26_tiles.py, counts 7665, 1260, 630 given). Artifact: script named, no data. |
| Prop 6.9 | a rank-2 3-uniform tile on at most 9 vertices has at most 20 edges | C | Honest about the range. Script named. |
| Thm 6.11 | the 16-edge tile K6 plus a pendant edge has chi at most 3, so c* at most 3/32 | P | Identity checked numerically: three stabilizer states, support exactly the 16 edges. Cheap Lean witness module. |
| Prop 6.12 | merge family, bonus at most 3 times the junk | P | Reed-Muller minimum weight argument is right. |
| Prop 6.14 | chi(D(n,2)) at least chi(W_A x W_B); chi(D(2m,2)) at most 2 chi(D(m,2)) + chi(W_m x W_m) | P | |
| Conj 6.15 | eff(G) at most 16/3 for every graph, c* = 3/32 | H | Stated with low confidence. |
| Prop 6.16 | c**/4 at most c* at most c**/2 | P | |
| Prop 6.18 | joint invariance is logarithmic | P | F2 uncertainty principle; correct. |

Remark 6.17 states chi(W3 x W3) = 3, chi(W3 x W4) = 4, chi(W4 x W4) = 4 as
computer-verified (four scripts named, no artifact). The upper bound
chi(W3 x W3) at most 3 is the identity W3 x W3 = (u x u + v x v)/2 - delta_111
x delta_111 with u, v the two symmetric terms of W3; checked numerically.
The lower bounds cite "gamma(a,b) at least floor((a-1)/2) + floor((b-1)/2) + 1
[15]", which is not in the September 21 W paper. Problem 8.2 asks "is
chi(W4 x W4) = 3?", contradicting Remark 6.17.

### Section 7 (barriers)

| statement | content | class | notes |
|---|---|---|---|
| Thm 7.1 | efficiency principle: loss(Pi) at most chi(psi) - chi(Pi psi) | P | Trivial and correct; the count of merged rays is the only content. |
| Prop 7.2 | coordinate deletion loses terms without kills | P | |
| Cor 7.3 | a universal loss fraction forces exponential rank | P | |
| Thm 7.5 | exponent formula alpha = ln(1-eta)/ln(1-epsilon) | P | A recursion analysis dressed as a theorem; correct under its definitions. |
| Prop 7.6 | a t-dimensional subspace has at most C(t+1,2) weight-2 vectors; X-type codes cannot beat linear on D(n,2) | P | |
| Lemma 7.7, 7.8 | contractions preserve stabilizer states; potentials are capped by chi | P | |
| Fact 7.9 | stabilizer states are a 3-design | R | Kueng and Gross, Webb. |
| Lemma 7.10 | no unit vector is orthogonal to more than half of all stabilizer states | P | Cauchy-Schwarz on the 2-design moments. |
| Thm 7.11, Cor 7.12 | fibre counting proves at most 2 max chi(<lambda| psi) | P | |
| Prop 7.14 | moving-frame recursion outputs at most n+1 | N | Sketch; plausible. |
| Thm 7.15 | the F2 shadow is capped at n/2 at every layer | P | Vandermonde count is right; he also checked it numerically. |
| Thm 7.17 | description-length barrier | P | Probabilistic argument; the uniformity of the pushed-forward Lagrangian conditional on L meeting M trivially needs one more sentence. |
| Cor 7.18, Lemma 7.19, Thm 7.20 | Omega(nr) bits needed; greedy mechanism; eta* = Theta(epsilon n/r) | P | |
| Thm 7.21, 7.22 | robust efficiency principle; nu = 1 forces loss 0 | P | |
| Prop 7.23, 7.24, Cor 7.25 | norm exponents: k/2 for affine restrictions, Theta(n) for deletions, dichotomy in the number of non-Z generators | P | Direct computations, checked. |
| Prop 7.26 | moments of the stabilizer ensemble up to order n/2 are vacuous | P/R | |
| Prop 7.27 | local invariants cannot see magic | P | One line. |
| Prop 7.28 | linear relaxation is exact on the low-rank locus | P | |
| Thm 7.29 | no form of degree at most 2r vanishes on Sigma_r | P | Read in full; the induction on the support size and the choice beta_{a_u} = 2 isolate c_alpha correctly. The sharpness claim "exactly 2r+1" is asserted without proof. |
| Lemma 7.30 | fidelity is monotone under deterministic stabilizer protocols | P | |
| Prop 7.31 | the counting method proves at most O~(1/F) | H | Uses "Haar-typical" fidelity and polylog slack; method-level, not a theorem. |
| Prop 7.32 | the chain (H1)-(H4) does not apply to Dicke states | N | A statement about a proof technique; not a mathematical proposition. |
| Prop 7.33 | tightness barrier | H | Same. |
| Prop 7.35 | transfer principle chi_delta(T^m) at least chi_{delta+epsilon}(psi) for m at least tau_epsilon(psi) | P/R | Gate teleportation [19, Lemma 3.6], [9]; ancillas free by 7.1. Correct. |
| Prop 7.36 | tau_epsilon(D(n,k)) = O~(kn) | P/R | Bartschi and Eidenbenz plus Ross and Selinger. |
| Cor 7.37, 7.38 | a polynomially robust Dicke lower bound transfers to the exact rank of T^m; beta above 2 at any fixed k beats the record | P | The most interesting consequence in Sections 5 to 7. |

Section 8 (Problems 8.1 to 8.8) is a list of open questions. Problem 8.1
quotes "chi(W_m x W_m) at least 2 floor((m-1)/2) + 1 [15]" and Problem 8.7
restates "[15, Problem 8.3]"; neither exists in the September 21 W paper,
whose only problems are 8.1 (approximate rank at constant delta) and 8.2
(determine chi(D(n,2))). Section 5.2 also attributes a three-qubit state with
F = 5/12 and chi = 2 to [15]; it is not there. He is citing a different
version of his own paper. All [15] citations must be reconciled against the
version that will be public.

## 2. Cross-check against our results

Exact values. His discussion after Proposition 4.5 lists chi(D(4,2)) =
chi(D(5,2)) = 2, chi(D(6,2)) = 3, chi(D(6,3)) = 2, chi(D(7,3)) = 3,
chi(D(8,4)) = 3, and Remark 6.13 gives chi(D(7,2)) in {4, 5, 6} with the
lower bound from "an exhaustive exclusion of rank 3 over the lifted
dictionary of six-qubit stabilizer states, run twice independently". All
agree with Theorem `thm:table`. His lower bounds for the six exact cells come
from Theorem 4.1 alone, with no computation:

| cell | his Theorem 4.1 | our lower bound | our upper bound |
|---|---|---|---|
| (4,2), (5,2), (6,3) | 2 | 2 | 2 |
| (6,2), (7,3), (8,4) | 3 | 3 | 3 |
| (7,2) | 3 | 4 (Theorem `thm:d72lower`) | 6 |
| (8,2) | 4 | 4 | 7 |
| (8,3) | 3 | 4 | 6 |
| (9,4) | 3 | 4 | none |

So for every cell where our table is exact, our slice-and-lift computations
are no longer the proof of the lower bound; they remain the proof of
uniqueness of the minimal decomposition (D(5,2), D(6,2), D(7,3), D(8,4)) and
of chi(D(7,2)) at least 4 with its three consequences. This changes how the
merged paper presents our Section `sec:exact`: uniqueness and the (7,2)
exclusion are the results, the values are corollaries of Theorem 4.1 and
the sieve.

The chi(D(8,2)) question in the brief. The draft never states a value or
bound for chi(D(8,2)) explicitly; a search of the text finds D(8,3) and
D(8,4) only. The only statement bearing on it is Proposition 4.5's third
clause, which as written asserts chi(D(8,2)) at most 4 (n = 8 at most k+7 =
9), and likewise chi(D(7,2)) at most 4 and chi(D(8,3)) at most 4. None of
these is proved: for D(8,2) the sieve leaves D(8,6) = X^8 D(8,2) and the
argument is circular, for D(7,2) it leaves W_7 of rank 4, and for D(8,3) it
leaves X^8 W_8 of rank 4. Our bounds 4 at most chi(D(8,2)) at most 7 stand;
his Theorem 4.1 independently gives the 4. If his clause were true it would
settle all three open cells at 4 and give eff(K7) = 21/4; nothing in the
draft supports it, and it must be deleted.

Structure lemma. His display (1) and its footnote are our Lemma
`lem:structure` and Corollary `cor:span`: the symmetric stabilizer states
are functions of the weight modulo 4 corrected at the two endpoints, and
their span has dimension min(m+1, 6). He verifies it by computer for m at
most 6 and uses it only at m = 6; our lemma proves it for every m at least 3
with the 18-vector list. Agreement, and our proof fills his footnote.
Independently, `merge_checks/checks.py` reproduces the 18 states and the
dimension 6 at m = 6 by exhaustion over weight functions.

Slice monotonicity. His Lemma 4.2 and Corollary 4.3 are our Corollary
`cor:pascal`, which is Lean-checked (`stabRankP_dickeVec_ge_max`). Agreement.

Upper-bound constructions. His Lemma 4.4 is our Proposition `prop:sym` with
the same two states (parity indicator and its S^n image). His chi(D(7,2)) at
most 6 is the sieve plus chi(W_7) = 4; ours is the slice witness with 3 + 3
terms. Both are 6. Our block identity (Proposition `prop:block`) and the
resulting chi(D(8,2)) at most 7 have no counterpart in his draft.

Uniqueness. Not addressed in his draft. No conflict.

Extent. He has only the general xi at least 1/F. Combining his Lemma 4.6
with our Proposition `prop:extent`: F(D(6,3)) = 5/8, so xi(D(6,3)) at least
8/5, and our rank-2 decomposition attains 8/5. This proves xi(D(6,3)) = 8/5
without citing de Silva, Yin, and Strelchuk, and shows xi = 1/F for D(6,3)
as for the W states. For D(6,2), 1/F = 32/15 = 2.13 is below xi = 12/5, so
the identity fails there. Worth one proposition in the merged paper.

Fidelity. Every value in his Section 5.7 table (F(W_4) = 9/16, F(W_5) =
9/20, F(D(5,2)) = 5/8, F(D(6,2)) = 15/32, F(D(6,3)) = 5/8, F(D(7,3)) =
35/64, F(D(8,4)) = 35/64) and rho_2 = 225/32 at n = 6, 7, 8 agree with our
exact enumeration of all affine subspaces of F_2^n for n at most 8
(`merge_checks/fidelity.py`, 7 seconds). Additional values from that run:
F(D(7,2)) = 75/224, F(D(8,2)) = 225/896, F(D(8,3)) = 7/16.

Growth statements. Our introduction says "no lower bound above 2 is known for
any infinite family of Dicke states with k at least 2" and "the span bound
O(2^{n/2}) is the only general upper bound". Both sentences are now false:
his Theorem 4.1 gives ceil((n-k+1)/2) and his Theorem 3.13 gives
2^{0.44269n}. Our gamma_k and gamma_* are bounded by 0.44269, and by his
Corollary 3.7, gamma_* = 0 would refute the exponential magic-state
conjecture.

Heuristics. His Remark 4.22 reports a certified search finding no rank-4
decomposition of D(8,3), stalling at a fixed residual from independent
restarts. Our annealer at rank 4 for D(7,2) stalls at 1/sqrt(10) from three
seeds. Both heuristics point the same way (chi(D(7,2)) at least 5); neither
is evidence.

Internal inconsistencies in his draft, all to be fixed before merging: the
"Conjecture H" section titles; Theorem 3.13 with n divisible by 10 in the
introduction and 13 in the body; the Table 1 caption ("exact") against the
Proposition 3.12 certificate description (least squares, "63 vectors"); the
2/21 sentence after Corollary 4.3 against Remark 6.13; Problem 8.2's "is
chi(W4 x W4) = 3" against Remark 6.17's chi(W4 x W4) = 4; "at least 6
vertices" in Problem 8.2 against 7 in Fact 6.3; the wrong constants 3.05,
5.1, 2/35; and the [15] citations that do not resolve.

## 3. What each side adds

His draft adds, and ours lacks:

1. The spanning-number framework: S(U) equals the generic rank in U, with
   an elementary proof; S(6) = 8; S(13) at most 54 (pending exact
   verification), hence chi(D(n,k)) at most 2^{0.44269n} uniformly in k and
   chi(phi^{tensor m}) at most 54 * 2^{0.44269m} for every single-qubit phi.
   The second statement improves Lovitz and Steffan's exponent 1/2 for
   generic single-qubit states and is publishable on its own if the
   certificate holds.
2. The equivalence chain of Corollary 3.7: exponential rank for the middle
   Dicke layer follows from the magic-state conjecture, and a subexponential
   construction for D(2m,m) would refute it.
3. The linear lower bound chi(D(n,k)) at least ceil((n-k+1)/2) at every
   layer, from the W theorem in one line.
4. Exact fidelities of every layer: F(D(n,k)) = rho(Lambda_k)/C(n,k), rho_1 =
   9/4, rho_2 = 225/32, rho_k = 2^{Theta(k)}, and the consequence that the
   fidelity-rank conjecture on layer k is the statement chi(D(n,k)) =
   Theta(n^k).
5. The polynomial fidelity-rank theorem on the top layer of the radius-k ball
   (Lemma 4.13, Theorem 4.14, Corollary 4.15).
6. The tiling reformulation: c* = lim chi(D(n,2))/n^2 = inf over finite
   graphs of chi(G)/(2|E(G)|); rank-1 and rank-2 tiles classified; the
   16-edge tile giving c* at most 3/32; the hypergraph version at every
   layer with c*_3 at most 1/12; the reduction to chi(W_m x W_m) with the
   sandwich c**/4 at most c* at most c**/2.
7. The transfer principle (Section 7.9): a lower bound on chi_delta(D(n,k))
   at polynomially small delta gives a lower bound on the exact rank of
   T^{tensor m} with m = O~(kn); beta above 2 at any fixed k would beat the
   record.
8. A large amount of negative information about the projection method
   (Section 7) and a capture-problem formulation of approximate rank
   (Section 5), of which the reusable pieces are Theorem 5.1, Theorem 5.22,
   Theorem 7.1 with Theorem 7.5, and Theorem 7.15.

Ours adds, and his lacks:

1. The exact table to n = 8 with every witness a Lean theorem and every
   exclusion an exact integer computation with a stored record.
2. The structure lemma for permutation-symmetric stabilizer states, proved
   for every n at least 3, with the explicit 18-vector list; his footnote
   needs it at m = 6.
3. The correct form of the sieve criterion (Corollary `cor:span`), which
   replaces his Proposition 4.5.
4. Uniqueness of the minimal decompositions of D(5,2), D(6,2), D(7,3), and
   D(8,4), and the complete lists for W_5 and W_6 with their structure (all
   real, none symmetric at W_6).
5. chi(D(7,2)) at least 4 by a small documented computation (the lift of the
   unique D(6,2) decomposition), with the consequences at (8,2), (8,3),
   (9,4); his version is an exhaustive six-qubit search with no artifact.
6. The block identity and chi(D(8,2)) at most 7.
7. xi(D(6,3)) = 8/5 attained by the rank-2 decomposition, which with his
   Lemma 4.6 becomes xi(D(6,3)) = 1/F(D(6,3)).
8. The literature table and the comparison with the LIMDD heuristic table.
9. The exclusion pipeline for rank 4 at D(7,2) (NOTES.md sections 5 to 7),
   which is the computation that would settle the first open cell.

## 4. Recommendation

Merge the mathematics of his Sections 3, 4, and 6 with our outline into one
paper. Do not merge Sections 5 and 7 into it. Reasons: they are about the
projection method and about approximate rank for arbitrary targets, not
about Dicke states; they contain every gap found (5.23, 5.26, 5.29, 7.14)
and the one unpublished computation the text leans on (Remark 5.27); they
are written in a register (repeated "honest accounting", self-referential
disclaimers) that would need a full rewrite; and they would make a 90-page
paper out of two 40-page ones. Farrokh should keep Sections 5 and 7 as a
separate paper, on which we can be acknowledged or, if we contribute the
verification of its computations, co-authors. The merged Dicke paper takes
from them only what it needs: Theorem 5.1 with the orthonormal-class bound
(one proposition), Theorem 5.22 (one proposition, since it answers a question
our outline raised about conditioning), Theorem 7.1 with Theorem 7.5 (one
proposition, as the reason the linear lower bound is what the method gives),
and the transfer principle Propositions 7.35 to 7.38 (one short section, as
the motivation for the fixed-layer questions).

### Proposed section structure

1. Introduction. Dicke states, stabilizer rank, what was known (our
   literature paragraph, corrected: the linear lower bound and the exponent
   0.44269 are now in this paper), the results in the order below, and the
   relation to the W paper. One paragraph on the three kinds of certificate.
2. Preliminaries. Stabilizer states as functions on F_2^n (his Section 2
   and our notation section merged; one notation, one canonical form,
   Weyl operators, projections and restrictions, slices).
3. Permutation-symmetric stabilizer states. Our Lemma `lem:structure` with
   the 18-vector list, our Corollary `cor:span` (replacing his Proposition
   4.5), our Proposition `prop:sym` (his Lemma 4.4), the block identity.
4. Lower bounds. His Theorem 4.1 (linear bound at every layer), Lemma 4.2
   and Corollary 4.3 (link, deletion, slice monotonicity, with our Lean
   theorem in the library section), our Lemma `lem:nonstab`, and the
   rationality bound Theorem 4.23 with Corollary 4.24 as a remark.
5. The spanning number. Definition, Proposition 3.3, Theorem 3.4 and
   Corollary 3.5 (stated as a proposition with attribution to Lovitz and
   Steffan for U = Sym_m), Theorem 3.6, Corollary 3.7, S(6) = 8 (his
   Proposition 3.10 with our Lemma as the lower-bound input), S(13) at most
   54 and Theorem 3.13 (after exact re-verification), Remarks 3.8 and 3.14
   condensed to one remark.
6. Exact values for at most eight qubits. Our Theorem `thm:table` and Table
   1 (lower-bound column now citing Theorem 4.1 for every cell but (7,2),
   (8,3), (9,4)), the slice-and-lift lemma and the symmetry reduction, the
   exact computations recast as uniqueness results plus the (7,2) exclusion,
   the LIMDD comparison, the extent proposition with xi(D(6,3)) = 1/F.
7. Fidelity. His Lemma 4.6, Theorem 4.7 (with the corrected constants 2.54
   and about 4.5), Propositions 4.8 and 4.9, Corollary 4.10, Remark 4.11,
   and the small-values table of his Section 5.7 (our enumeration as the
   verification). Then Section 4.4 (matching lemma, top-layer count,
   polynomial fidelity-rank on the radius-k ball) as a subsection.
8. Tiles and the layer constants. His Proposition 4.17, 4.18, Lemma 4.19,
   Proposition 4.20, Theorem 4.21 (k at least 3), then Section 6 in full
   (Theorem 6.2 to Proposition 6.18), with Proposition 6.8's exhaustive step,
   Proposition 6.9, and Remark 6.17 moved to computer-verified statements
   with artifacts in the library section. Conjecture 6.15 stays a conjecture.
9. Approximate rank and limits of the method (short). Theorem 5.1 and the
   orthonormal-class bound (his Theorem 5.9 in its correct generality),
   Theorem 5.22, Theorem 7.1 with Theorem 7.5 and Proposition 7.6 as the
   explanation of why every exact bound sits at n/2, and the transfer
   principle (Propositions 7.35 to 7.38) as the motivation for a robust
   fixed-layer bound.
10. Open problems. His Problems 8.1 to 8.6 and 8.8 merged with our open
    cells; Problem 8.7 goes to the barriers paper.
11. The stabrank library (verification section). One result-to-artifact
    table covering our exclusions and Lean witnesses, his spanning-set
    certificates, his tile identities (as new Lean witness modules), the
    fidelity enumeration, and the chi(W_a x W_b) values.
Appendix A. Explicit decompositions (ours plus his three identities), each
    ending with one line naming the Lean module.
Appendix B. Proofs deferred from Sections 7 and 8 if the main text needs
    trimming (Theorem 4.7's upper bound, Theorem 6.7's case analysis).

### Which of his statements survive as what

Survive as theorems or propositions: 3.3, 3.4, 3.5, 3.6, 3.7, 3.10, 3.16,
4.1, 4.2, 4.3, 4.4, 4.6, 4.7 (constants fixed), 4.8, 4.9, 4.10, 4.13, 4.14,
4.15, 4.17 (numerical clause fixed), 4.18, 4.19, 4.20, 4.21, 4.23, 4.24,
5.1, 5.9 (as the orthonormal-class bound), 5.22, 6.2, 6.4, 6.5, 6.6, 6.7,
6.8, 6.11, 6.12, 6.14, 6.16, 6.18, 7.1, 7.5, 7.6, 7.35, 7.36, 7.37, 7.38.

Survive conditionally on exact re-verification: 3.11, 3.12, 3.13, 6.9, the
Remark 6.17 values, Remark 3.14.

Become remarks: 3.8, 3.14 (after verification), 4.11, 4.12, 4.22, 4.25, 4.26,
5.30, 6.3, 6.13.

Stay conjectures or problems: 1.1, 6.15, 8.1 to 8.6, 8.8.

Removed from the merged paper (wrong, or replaced by ours): 4.5 (replaced by
Corollary `cor:span`), the 2/C(k+3,3) clause of 4.17, the 2/21 sentence
after 4.3.

Go to the separate barriers paper: 5.2, 5.4 to 5.8, 5.10 to 5.21, 5.23,
5.25, 5.26, 5.29, 5.31, 5.32, 7.2, 7.3, 7.7 to 7.34, 7.39, 8.7. Of these,
5.23 and 5.26 need their proofs redone (state and prove the non-orthogonality
hypothesis under which rigid subspaces tensorize; publish the rigid 3-space),
5.29 needs a proof or demotion to a conjecture, and 7.14 needs a proof.

### Division of labor

Farrokh: supply the certificate data (the 54 vectors for S(13), the 24 and
45 for S(10) and S(12), the m = 7 to 14 spanning sets of Table 1, the
witnesses for chi(W3 x W3) = 3 and chi(W3 x W4) = 4, the search records for
chi(W4 x W4) = 4 and Proposition 6.9, the 3-flat enumeration of Proposition
6.8, the rank-3 exclusions of Remark 3.14); fix Proposition 4.5, 4.17, 4.7,
the [15] citations, and the internal inconsistencies listed in section 2;
write Sections 5, 7, and 8 of the merged paper from his text; decide the
fate of his Sections 5 and 7 as a separate paper.

Us: Sections 1 to 4, 6, 9, 11 and Appendix A; exact re-verification of every
certificate he supplies (Gaussian elimination over Q(i) in our exact
machinery, stored records); Lean witness modules for his three identities
(Proposition 3.10 as eight spanning identities for the seven Dicke layers of
Sym_6, Theorem 6.11, Theorem 4.21's 36-edge tile), which are of the shape our
generator already handles; the fidelity enumeration as a library stage; the
D(7,2) rank-4 exclusion on the pod; the style pass on our material described
below.

Joint: introduction, open problems, the final read.

### Required style pass on our material

The author's instruction: the merged paper follows the register of Farrokh's
draft and of the qutrit paper (arXiv:2605.28586), not the outline's current
habit. No Lean module names, artifact paths, hashes, or timings anywhere in
the main text, theorem statements, or table cells. The verification story
lives in one library section with a result-to-artifact table, plus a single
closing line per appendix proof naming the Lean module. Concretely, in
`main.tex`: the `\lean{...}` and `\path{...}` references inside the proofs of
Lemma `lem:nonstab`, Lemma `lem:slice`, Corollary `cor:pascal`, and every
proposition of Section `sec:exact` move to Table `tab:status`; the "Lean" and
"time" columns of Table `tab:values` are dropped and Table `tab:computations`
loses its time column (or moves to the library section); the SHA-256 prefixes
in Propositions `prop:w5list`, `prop:d62`, `prop:chain`, `prop:wchain` move to
the artifact table; the stage names (`dict5`, `rank2`, `dchain`, ...) leave
the proofs, which describe the computation in prose. About one agent-day.
His sections were judged above on the mathematics only, not on the absence
of such references.

### Claims that must be verified or removed before both names go on

1. S(13) at most 54 (Proposition 3.11): exact re-verification from the
   vector list. Without it, Theorem 3.13 and every exponent in the paper
   that depends on 0.44269 (Proposition 4.17's 2^{-1.47k}, Problem 8.5)
   revert to the Lovitz and Steffan exponent 1/2.
2. S(10) at most 24 and S(12) at most 45 (Proposition 3.12) and the other
   Table 1 entries: exact re-verification, since the stated check was
   floating point.
3. Display (1) for general m: replace the computer-verified footnote by our
   Lemma `lem:structure`.
4. Proposition 4.5: delete; replace by Corollary `cor:span`.
5. Theorem 4.7's constants and Proposition 4.17's 2/C(k+3,3) clause: fix.
6. Remark 6.17's values chi(W3 x W3) = 3, chi(W3 x W4) = 4, chi(W4 x W4) = 4:
   either the cited lower bound from [15] is supplied in a version of the W
   paper that will be public, or the searches are re-run in our exact
   machinery with stored records. The rank-2 exclusion for W3 x W3 on six
   qubits needs the six-qubit dictionary (3.15e8 states), which we do not
   have built; it is hours of single-process time, not minutes.
7. Proposition 6.8's exhaustive step and Proposition 6.9: artifacts.
8. Remark 3.14's two rank-3 exclusions on seven qubits: artifact, or demote to
   a remark that states them as unverified.
9. Every [15] citation: reconcile with the public version of the W paper
   (Lemma numbering, the gamma(a,b) bound, Remark 6.4(ii), Problems 8.1 and
   8.3, the three-qubit example).
10. The internal inconsistencies of section 2 (Conjecture H, 10 versus 13,
    2/21, W4 x W4, 6 versus 7 vertices).
11. If any of Sections 5 and 7 stays: Propositions 5.23 and 5.26 repaired,
    the rigid 3-space published, Proposition 5.29 proved or demoted.

### Effort

Verification of his certificates once the data arrive: 2 to 3 agent-days
(exact solves are minutes; the W_a x W_b searches are the uncertain item).
Fixing his Sections 3, 4, 6 as listed: 1 agent-day on his side. Merging the
text into the structure above and writing the new connecting material: 4 to
6 agent-days, split about evenly. Lean modules for his three identities:
0.5 agent-day. Style pass on our material: 1 agent-day. Fidelity stage and
library table: 0.5 agent-day. Total 10 to 14 agent-days for a complete
first draft, not counting the D(7,2) pod job (about 57 CPU-hours, four hours
of wall time) and not counting the separate barriers paper.

## 5. Changes to the four-week plan

1. Planned Theorem `thm:middle` (chi(D(2m,m)) = 2^{o(m)}, gamma_* = 0) is
   withdrawn as a target. By his Corollary 3.7(ii), chi(D(2m,m)) at least
   chi(T^{tensor m})/(m+1), so gamma_* = 0 would give chi(T^{tensor m}) =
   2^{o(m)}, refuting the exponential magic-state conjecture. The week-4
   construction attempt is dropped. The statement becomes the pair of bounds
   ceil((m+1)/2) at most chi(D(2m,m)) at most 54^{2m/13} together with the
   equivalence, and the small values 1, 2, 2, 3 for m at most 4.
2. Planned Theorem `thm:k2` (an explicit f(n) with chi(D(n,2)) = f(n)) is
   withdrawn as a target. His Corollary 4.10 with F(D(n,2)) = Theta(n^{-2})
   says an O(n) construction would refute the fidelity-rank conjecture, and
   his Theorem 6.2 puts the truth at c* n^2 + o(n^2) with c* at most 3/32,
   conjecturally equal. The week-4 O(n)-construction attempt is dropped. The
   lower-bound half of that plan (a bound growing with n by
   projection-separation) is done by his Theorem 4.1, and his Theorem 7.20
   says the method cannot give more than linear. The statement becomes
   ceil((n-1)/2) at most chi(D(n,2)) at most (3/32)n^2 + o(n^2), and the
   finite tile problem.
3. Planned Theorem `thm:d72` (chi(D(7,2)) = 5) stays. The rank-4 exclusion
   settles chi(D(7,2)) at least 5, hence chi(D(8,3)) at least 5 by Corollary
   4.3 and M_2(4) below 21 in his notation; it also refutes Proposition 4.5's
   third clause independently of the proof error. In his framework a rank-5
   decomposition of K7 has efficiency 4.2 and a rank-4 one 5.25, both below
   16/3, so the value has no asymptotic consequence either way; it matters
   for the table and for the second-difference pattern of Remark 4.22.
   Budget unchanged (about 57 CPU-hours). The rank-5 witness search is
   unchanged.
4. Planned Proposition `prop:d8` stays: the lower bounds come with item 3;
   the upper bound chi(D(8,2)) at most 6 remains a structured search. His
   draft has nothing on D(8,2).
5. New cheap items. (a) Exact re-verification of his spanning-set
   certificates as they arrive, a library stage. (b) Lean witness modules for
   Theorem 6.11, the 36-edge tile, and the eight-state spanning of Sym_6.
   (c) The fidelity enumeration for n at most 8 as a library stage (7 seconds).
   (d) The extent identity xi(D(6,3)) = 1/F(D(6,3)) = 8/5 as a proposition.
   (e) Rewrite Table 1's lower-bound column to cite Theorem 4.1 where it
   suffices.
6. Not within reach and not planned: S(7) exactly (dim Sym_7 = 8, his upper
   bound 13; a lower bound above 9 needs seven-qubit exclusions over 8.1e10
   states); chi(W3 x W3) at least 3 by our own rank-2 exclusion (needs the
   six-qubit dictionary; hours, not minutes).
7. His fidelity results give no usable lower bound for us: Corollary 4.15's
   F at least 1/(c_k chi^k) is the direction that bounds chi below by
   F^{-1/k}, which at k = 2 and n = 7 gives chi(D(7,2)) at least
   (224/75)^{1/2}/c_2^{1/2}, below 2. The transfer principle needs a robust
   bound we do not have.

## 6. Checks run

All in `research/private_dicke/merge_checks/`, `uv run python <script>` from
the repository root, single process at nice 19, about one CPU-minute total.

- `checks.py`: exhaustive enumeration of symmetric six-qubit stabilizer
  states (18 found, span of dimension 6, supports as in Lemma
  `lem:structure`; the structural test and a Pauli-count test agree);
  Proposition 3.10's identity and the spanning of Sym_6 by eight states;
  Theorem 6.11's identity and its three terms; Theorem 4.21's 36-edge
  identity and its three terms; the identity W3 x W3 = (u x u + v x v)/2 -
  delta_111 x delta_111; the two-qubit example showing Lambda+(2) at most
  1/2; the counterexample D(7,4) to Proposition 4.5's first clause.
- `fidelity.py`: rho(Lambda_k) exactly for n at most 8 and 1 at most k at
  most n/2 by enumerating every linear subspace of F_2^n in reduced row
  echelon form and bucketing the layer by coset. Reproduces every value in
  his Section 5.7 table, rho_2 = 225/32 at n = 6, 7, 8, F(W_n) = 9/(4n), and
  gives F(D(7,2)) = 75/224, F(D(8,2)) = 225/896, F(D(8,3)) = 7/16.
- `asym.py`: the exponent of max_m C(m,k)^2 2^{1-m} tends to 2.543 (argmax
  m about 3.41k) and of his upper-bound expression to about 4.5, against
  the displayed 3.05 and 5.1; the constant log2(54)/13; Remark 4.11's 0.228
  at alpha = 0.146 from the correct 2.54; Theorem 4.1 against our table; and
  Proposition 5.30 at n = 12, M = 2 (ratio 32/31 reproduced).

Not checked, for want of data: every entry of his Table 1 for m at least 7,
Proposition 6.9, Proposition 6.8's enumeration, Remark 3.14, Remark 5.27,
Remark 6.17's lower bounds.
