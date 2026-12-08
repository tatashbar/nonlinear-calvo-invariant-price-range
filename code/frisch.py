import numpy as np
from unl import solve, beta, theta
for phi in [2.0,3.0,5.0,10.0]:
    k0=((1-beta)*(1-theta)**phi)**(1/(1+phi))
    for D0 in [1.0,3.0]:
        for y in [1e-4,1e-2,0.5,1.0,3.0,20.0]:
            m=D0/y; Alo=min(y,k0); Bhi=max(m,1/Alo)**phi
            res=[]
            for g in [None, np.full(600,np.log(1/y)*0.5), np.full(600,-np.log(1/y)*0.5)]:
                for om in [0.5,0.2,0.05]:
                    x,D,lz,err,it=solve(y,D0,phi,guess=g,omega=om,maxit=40000)
                    if err<1e-10: break
                res.append((x,D,lz,err))
            x,D,lz,err=res[0]; z=np.exp(lz)
            spread=max(np.max(np.abs(r[2]-lz)) for r in res)
            ok = z.min()>=Alo*(1-1e-9) and z.max()<=Bhi*(1+1e-9)
            print(f"phi={phi:g} D0={D0:g} y={y:g}: err={max(r[3] for r in res):.0e} spread={spread:.0e} zmin={z.min():.3g}>=Alo={Alo:.3g} zmax={z.max():.3g}<=Bhi={Bhi:.3g} in_bounds={ok} x_end={x[-1]:.6f} Delta_end={D[-1]:.6f}")
