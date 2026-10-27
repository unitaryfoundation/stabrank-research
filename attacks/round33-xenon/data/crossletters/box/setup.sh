#!/bin/bash
# One-time setup on the Brev box: uv, a venv with numpy/scipy/sympy, and the
# mirrored repository layout (experiments/crossletters, verify_challenge,
# research/constructions/common.py) unpacked from ~/bundle.tgz.
set -e
cd ~
if [ ! -x "$HOME/.local/bin/uv" ]; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi
export PATH="$HOME/.local/bin:$PATH"
mkdir -p ~/stabrank
cd ~/stabrank
tar xzf ~/bundle.tgz
if [ ! -d .venv ]; then
  uv venv --python 3.12 .venv
fi
uv pip install --python .venv/bin/python numpy scipy sympy
.venv/bin/python -c "import numpy, scipy, sympy; from scipy.optimize import milp; print('box ok', numpy.__version__, scipy.__version__, sympy.__version__)"
nproc
