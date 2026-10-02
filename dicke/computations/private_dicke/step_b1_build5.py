"""Build and cache the 5-qubit stabilizer dictionary (2423520 states)."""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

t = time.time()
D = dl.load_dictionary(5)
print(D.shape, f"{time.time() - t:.0f}s")
