import numpy as np
beta,theta,eta=0.99,0.75,6.0
def solve(y,D0,phi,sigma=1.0,K=600,guess=None,omega=0.5,tol=1e-12,maxit=40000):
    lz=np.zeros(K) if guess is None else guess.copy()
    tail=(beta*theta)**K/(1-beta*theta)
    for it in range(maxit):
        z=np.exp(lz); x=np.empty(K); D=np.empty(K); xp=y; Dp=D0
        for s in range(K):
            x[s]=(theta*xp**(1-eta)+(1-theta)*z[s]**(1-eta))**(1/(1-eta))
            D[s]=(1-theta)*(z[s]/x[s])**(-eta)+theta*(x[s]/xp)**eta*Dp
            xp,Dp=x[s],D[s]
        a=D**phi*x**(eta-(1+phi)/sigma); b=x**(eta-1/sigma)
        A=np.empty(K);B=np.empty(K);ca=tail;cb=tail
        for s in range(K-1,-1,-1):
            ca=a[s]+beta*theta*ca; cb=b[s]+beta*theta*cb; A[s]=ca;B[s]=cb
        lnew=np.log(A/B); err=np.max(np.abs(lnew-lz)); lz=(1-omega)*lz+omega*lnew
        if not np.isfinite(err): return x,D,lz,np.inf,it
        if err<tol: break
    return x,D,lz,err,it
if __name__=="__main__":
  for sigma,phi in [(2,0.5),(2,0.6),(0.5,0.4),(0.5,0.45),(2,1.0),(0.5,1.0)]:
    cond=phi*(1+abs(1-1/sigma))
    for D0 in [1.0,3.0]:
      for y in [1e-4,1e-2,0.5,3.0,20.0]:
        x,D,lz,err,it=solve(y,D0,phi,sigma,omega=0.3)
        z=np.exp(lz); L=max(abs(np.log(D0/y)),abs(np.log(y)))
        inb=(np.abs(lz).max()<=L+1e-9)
        print(f"sig={sigma} phi={phi} cond={cond:.2f} D0={D0} y={y:g} err={err:.1e} |logz|max={np.abs(lz).max():.3g} L={L:.3g} inbox={inb} z0/y={z[0]/y:.3g} x0/y={x[0]/y:.4f} xend={x[-1]:.5f}")
