"""Numerical check of the transport lemma on saved decompositions.
J: V_3 -> C^2_code (x) C^2_log, J(Enc_X a + Enc_Y b) = |0> a + |1> M^{-1} b  (round 16, step 4).  For a decomposition of the
target in S_1^a x S_3^b (grid form), apply J to the FIRST S_3 block, strip the code qubit (the logical part of each term is a
stabilizer state), and check  span{logical parts} >= C^2_{l} (x) G,  G = target of the remaining blocks.
usage: transport_check.py hits.npz blocks"""
import sys, itertools, numpy as np, lib
f = np.load(sys.argv[1]); blocks = [int(b) for b in sys.argv[2].split(',')]; lib.ENC['I'] = np.eye(2, dtype=complex)
PATS = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks]))
Sp = np.array([[1, 1j], [1, -1j]]); Hp = np.array([[1, 1], [1, -1]]); M = Sp @ Hp / 2          # = (1+i)/2 (I - iX); round 16 writes 1/4 S'H' (typo), the Rep_Z relation needs 1/2
Jm = np.block([[np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), np.linalg.inv(M)]]) @ np.linalg.inv(np.hstack([lib.ENC['X'], lib.ENC['Y']]))
# sanity: J Enc_Z phi = |+> (x) (sqrt2/4) H' phi
chk = Jm @ lib.ENC['Z']; ref = np.kron(np.array([[1], [1]]) / np.sqrt(2), np.sqrt(2) / 4 * Hp)
print('J Enc_Z check:', np.abs(chk - ref).max())
j0 = blocks.index(3); shape = [4 if b == 3 else 2 for b in blocks]
terms = []
for p, phi in zip(f['pat'].tolist(), f['phi']):
    P = PATS[int(p)]; g = (lib.enc(P) @ phi).reshape(shape)
    g = np.moveaxis(np.tensordot(Jm, g, axes=([1], [j0])), 0, j0)            # block j0 -> (4 = code x log)
    g = g.reshape(shape[:j0] + [2, 2] + shape[j0 + 1:])
    code = np.moveaxis(g, j0, 0).reshape(2, -1); nz = np.argmax(np.linalg.norm(code, axis=1))
    # the code part must be one of |0>,|1>,|+>: logical part = contraction with the right bra
    cvec = np.linalg.svd(code)[0][:, 0]; lg = np.linalg.svd(code)[2][0]
    assert np.linalg.svd(code, compute_uv=False)[1] < 1e-9, 'code and logical not in product'
    terms.append(lg)
A = np.array(terms).T
rest_shape = shape[:j0] + [2] + shape[j0 + 1:]
W = np.indices(rest_shape).sum(0) - np.indices(rest_shape)[j0]
G = lib.w8 ** W
for jj in (0, 1):
    v = ((np.indices(rest_shape)[j0] == jj) * G).ravel()
    c = np.linalg.lstsq(A, v, rcond=None)[0]; print(f'|{jj}>_l (x) G in span of the {A.shape[1]} logical parts: residual {np.linalg.norm(A @ c - v) / np.linalg.norm(v):.2e}')
