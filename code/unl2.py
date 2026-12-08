import numpy as np
from unl import solve, beta
rng=np.random.default_rng(0)
for theta_note in [0]:
  for phi in [0.5,1.0]:
    for D0 in [1.0,1.3,3.0]:
        ys=np.exp(np.linspace(np.log(1e-4),np.log(20),60))
        Pi=[];S=[];maxspread=0
        for y in ys:
            x,D,lz,err,it=solve(y,D0,phi)
            Pi.append(x[0]/y)
            S.append(np.sum(beta**np.arange(len(x))*x)/y + beta**len(x)/(1-beta)/y)
            for _ in range(2):
                g=lz+rng.normal(0,2,len(lz))
                x2,_,_,e2,_=solve(y,D0,phi,guess=g)
                maxspread=max(maxspread,abs(np.log(x2[0]/x[0])))
        Pi=np.array(Pi); dif=np.diff(Pi)
        print(f"phi={phi} D0={D0}: Pi_t(y) nonincreasing in y: {np.all(dif<=1e-12)} (max increase {dif.max():.1e}); "
              f"range {Pi.min():.4f}..{Pi.max():.5f}; max spread over random guesses {maxspread:.1e}; "
              f"PV/P_t at y=1e-4,1e-2,1: {S[0]:.3g}, {S[np.argmin(abs(ys-1e-2))]:.3g}, {S[np.argmin(abs(ys-1))]:.3g}")
