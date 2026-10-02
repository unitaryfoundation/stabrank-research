"""random projection of an rs problem to dimension dp (true dependences are preserved; candidates must be verified in full dimension)."""
import sys, numpy as np
fi, fo, dp = sys.argv[1], sys.argv[2], int(sys.argv[3])
with open(fi, 'rb') as f:
    N, d = np.fromfile(f, np.int32, 2); A = np.fromfile(f, np.complex128, N * d).reshape(N, d); psi = np.fromfile(f, np.complex128, d)
rng = np.random.default_rng(2026); M = (rng.normal(size=(d, dp)) + 1j * rng.normal(size=(d, dp))) / np.sqrt(dp)
with open(fo, 'wb') as f:
    np.array([N, dp], np.int32).tofile(f); (A @ M).astype(np.complex128).tofile(f); (psi @ M).astype(np.complex128).tofile(f)
print(N, d, '->', dp)
