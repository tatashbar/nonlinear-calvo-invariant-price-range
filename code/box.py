import numpy as np
from unl import solve
for phi in [0.5,1.0,2.0]:
  for D0 in [1.0,3.0]:
    for y in [1e-4,1e-2,0.5,1.0,3.0,20.0]:
      x,D,lz,err,it=solve(y,D0,phi,omega=0.3 if phi>1 else 0.5,maxit=40000)
      z=np.exp(lz); m=D0/y
      lo,hi=(m**(-phi*phi),m**phi) if m>=1 else (m**phi,m**(-phi*phi))
      inbox=(z.min()>=lo*(1-1e-9)) and (z.max()<=hi*(1+1e-9))
      print(f"phi={phi} D0={D0} y={y:g} err={err:.1e} zmin={z.min():.3g} zmax={z.max():.3g} box=[{lo:.3g},{hi:.3g}] in={inbox} z0/y={z[0]/y:.3g} z3/y={z[3]/y:.3g} x0/y={x[0]/y:.4f} xend={x[-1]:.5f}")
