import numpy as np, subprocess, re, sys
SP=__file__.rsplit('/',1)[0]
S=np.load(SP+'/S3.npy')
w9=np.exp(2j*np.pi/9); v=np.array([1,w9,w9**2])/np.sqrt(3); T=np.kron(np.kron(v,v),v)
out=subprocess.run([sys.executable,SP+'/rank5.py','0','8000'],capture_output=True,text=True).stdout
sols=set()
for line in out.splitlines():
    m=re.match(r'i (\d+) group \[(.*)\] rank',line)
    if m:
        g=[int(x) for x in m.group(2).split(',')]
        if len(g)>=4: sols.add(tuple(sorted([int(m.group(1))]+g)))
print(len(sols),'distinct 5-tuples')
for s in sorted(sols)[:5]:
    A=S[list(s)].T; c,*_=np.linalg.lstsq(A,T,rcond=None)
    print(s,'rank',np.linalg.matrix_rank(A),'residual',np.linalg.norm(A@c-T),'|c|',np.round(abs(c),4))
np.save(SP+'/rank5_tuples.npy',np.array(sorted(sols)))
