# Referee report: S46944 (Clifford isotypic multiplicity barrier for the fat-point frame)

Referee: independent agent, 2026-12-07. Proof checked: `01-agent-frame.md`, section 3, Proposition 3.6 and the paragraph after it. Background: S43540.

## Summary

The statement is a counting consequence of the order of the Clifford group, and every step checks. The scalar subgroup is $\mu_8$. The fixed-central-character sum of squared dimensions equals $|G|/|Z_0|$ exactly. The two inequalities are strict for the reason the proof gives. Also $\log_2D_k\ge k(n-\log_2k)$, and the asymptotic lower bound holds for any $C>1$, so a fortiori for $C>2$. The statement claims only lower bounds, all of them proved. The remarks below concern unproved but standard facts in the proof and loose wording in the Description and in the agent file, not the Statement.

## Item-by-item checks

**(1) Scalars in $\mathcal C_n$.** $\mathcal C_n$ is finite (standard). $(HS)^3=e^{i\pi/4}I$ on one qubit, and tensoring with $I$ gives $\omega I_N\in\mathcal C_n$, $\omega=e^{i\pi/4}$, for every $n\ge1$. Conversely, every entry of $H$, $S$ and CNOT lies in $\mathbb Q(\zeta_8)$ because $1/\sqrt2=(\omega+\bar\omega)/2$, so every element of $\mathcal C_n$ has entries in $\mathbb Q(\zeta_8)$. A scalar $\lambda I$ in a finite group has $\lambda$ a root of unity, and the roots of unity in $\mathbb Q(\zeta_8)$ are $\mu_8$. Hence $Z_0=\mathcal C_n\cap U(1)I=\langle\omega I\rangle$, of order exactly 8. It is also the whole centre: $X=HS^2H$ and $Z=S^2$ lie in $\mathcal C_n$, the Paulis span $M_N(\mathbb C)$, so a central element is scalar. The proof asserts $Z_0=\langle\omega I\rangle$ without this argument; it is standard (remark (a)).

**(2) Order.** $\mathcal C_n/Z_0$ is the full projective Clifford group, which is $\mathbb F_2^{2n}$ extended by $\mathrm{Sp}(2n,2)$, so its order is $4^n|\mathrm{Sp}(2n,2)|=4^n\cdot2^{n^2}\prod_{j=1}^n(4^j-1)=2^{n^2+2n}\prod_j(4^j-1)$. Check at $n=1$: $|\langle H,S\rangle|=192=8\cdot24$, and the formula gives $2^3\cdot3=24$. Since $\prod_j(4^j-1)<\prod_j4^j=2^{n^2+n}$, the order is $<2^{2n^2+3n}$, strictly. Correct.

**(3) Fixed central character.** Let $\chi$ be a character of the central subgroup $Z_0$. In $\mathbb C[G]$, $e_\chi=|Z_0|^{-1}\sum_{z}\overline{\chi(z)}z$ is a central idempotent. $\mathbb C[G]e_\chi\cong\mathrm{Ind}_{Z_0}^G\chi$ has dimension $|G|/|Z_0|$. By Schur, each irreducible $\tau$ restricts to $Z_0$ as $d_\tau$ copies of one character $\chi_\tau$, so $\mathbb C[G]e_\chi=\bigoplus_{\chi_\tau=\chi}\tau^{\oplus d_\tau}$ and $\sum_{\chi_\tau=\chi}d_\tau^2=|G|/|Z_0|$, with equality. $\omega I$ acts on $\mathrm{Sym}^k$ by $\omega^k$, so every $\tau$ occurring there has $\chi_\tau(\omega)=\omega^k$. The sum over the $\tau$ that occur is therefore $\le|G|/|Z_0|$, as the card's sketch writes it. Correct.

**(4) Multiplicity bound.** Over the $\tau$ that occur ($m_\tau\ge1$): $D_k=\sum m_\tau d_\tau\le(\max m_\tau)\sum d_\tau\le(\max m_\tau)\sum d_\tau^2\le(\max m_\tau)|G/Z_0|<(\max m_\tau)2^{2n^2+3n}$. The step $d_\tau\le d_\tau^2$ uses only $d_\tau\ge1$. The last inequality is strict because $\max m_\tau\ge1>0$ and the order bound in (2) is strict. Hence $\max m_\tau>D_k2^{-2n^2-3n}$. Correct.

**(5) Commutant.** $U\mapsto U^{\otimes k}|_{\mathrm{Sym}^k}$ is a homomorphism, so $\mathrm{Sym}^k$ is a $\mathcal C_n$-module. Over $\mathbb C$, $\mathrm{End}_G(\bigoplus\tau^{\oplus m_\tau})\cong\bigoplus_\tau M_{m_\tau}(\mathbb C)$ (Schur, $\tau$ pairwise inequivalent), of dimension $\sum m_\tau^2$. Cauchy-Schwarz gives $D_k^2=(\sum m_\tau d_\tau)^2\le\sum m_\tau^2\sum d_\tau^2<\sum m_\tau^2\cdot2^{2n^2+3n}$, strict for the same reason. Correct.

**(6) Size of $D_k$.** $D_k=\binom{N+k-1}k=\frac{N(N+1)\cdots(N+k-1)}{k!}\ge N^k/k!\ge(N/k)^k$, since $k!\le k^k$. So $\log_2D_k\ge k(n-\log_2k)$ for all $k\ge1$; a negative right side is harmless. Correct.

**(7) Asymptotics.** Take $k=\lceil n^C\rceil$, so $\log_2k=C\log_2n+o(1)$. Then $\log_2D_k\ge n^C(n-C\log_2n-o(1))=n^{C+1}(1-o(1))$. So $\log_2\max m_\tau>n^{C+1}(1-o(1))-2n^2-3n=n^{C+1}(1-o(1))$ (this needs only $C>1$), and $\log_2\sum m_\tau^2>2n^{C+1}(1-o(1))-2n^2-3n\ge n^{C+1}(1-o(1))$. The claimed "at least $2^{n^{C+1}(1-o(1))}$" holds, with $o(1)$ depending on $C$. Correct.

**(8) Does the statement claim more than is proved?** No. The Statement has two strict inequalities and a lower bound at $k=\lceil n^C\rceil$, all proved above. The title's "Schur's lemma reduces the fat-point frame only to matrices of size ..." means the largest Schur block $X_\tau$ is $m_\tau\times m_\tau$ with $\max m_\tau$ that large. That follows from the first inequality together with the commutation of $\Sigma_{k,d}$ with $\mathcal C_n$ (Section 1 of the agent file; $U^{\otimes k}\Pi_sU^{\dagger\otimes k}=\Pi_{Us}$, and $\mathcal C_n$ permutes the stabilizer rays). It is an interpretation, not an extra mathematical claim.

## Issues

All minor; none affects the Statement.

(a) The proof asserts $Z_0=\langle e^{i\pi/4}I\rangle$ and $|\mathcal C_n/Z_0|=4^n|\mathrm{Sp}(2n,2)|$ without argument or citation. Both are standard; item (1) gives a short proof of the first. Only $|Z_0|\ge8$ and the projective order are used, and a larger $Z_0$ would only improve the bound.

(b) The order of magnitude is understated, not overstated. $\dim\mathrm{End}$ is in fact $2^{2n^{C+1}(1\pm o(1))}$, using $\sum m_\tau^2\le D_k^2\le2^{2k(n+1)}$. The card says "at least $2^{n^{C+1}(1-o(1))}$", which is true. The agent file's list item 7 says "both are $2^{n^{C+1}(1-o(1))}$". Read as an equality, that is wrong for the commutant, but the card does not repeat it.

(c) The Description says "once $k$ exceeds about $3n$ the blocks $X_\tau$ have exponential size". Only the largest block is shown to be large, and the bound $k(n-\log_2k)-2n^2-3n>0$ already becomes positive for $k\ge(2+\epsilon)n$ with $n$ large. This is wording in the Description, not in the Statement.

(d) The proof's final line uses $D_k\ge N^k/k!\ge(N/k)^k$; the middle step is $k!\le k^k$, which is fine but not stated.

Verdict: Correct with minor remarks
