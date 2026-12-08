import numpy as np, sys
beta,theta,eta=0.99,0.75,6.0
def solve(y,D0,phi,K=600,guess=None,omega=0.5,tol=1e-12,maxit=20000):
    w=(beta*theta)**np.arange(K)
    tail=(beta*theta)**K/(1-beta*theta)
    lz=np.zeros(K) if guess is None else guess.copy()
    for it in range(maxit):
        z=np.exp(lz)
        x=np.empty(K);D=np.empty(K);xp=y;Dp=D0
        for s in range(K):
            x[s]=(theta*xp**(1-eta)+(1-theta)*z[s]**(1-eta))**(1/(1-eta))
            D[s]=(1-theta)*(z[s]/x[s])**(-eta)+theta*(x[s]/xp)**eta*Dp
            xp,Dp=x[s],D[s]
        a=D**phi*x**(eta-1-phi); b=x**(eta-1)
        # forward sums with weights (beta*theta)^k from s
        A=np.empty(K);B=np.empty(K);ca=tail;cb=tail
        for s in range(K-1,-1,-1):
            ca=a[s]+beta*theta*ca; cb=b[s]+beta*theta*cb; A[s]=ca;B[s]=cb
        lnew=np.log(A/B)
        err=np.max(np.abs(lnew-lz)); lz=(1-omega)*lz+omega*lnew
        if err<tol: break
    return x,D,lz,err,it
if __name__=="__main__":
    for phi in [0.5,1.0]:
        print("phi",phi,"(Frisch",1/phi,")")
        for D0 in [1.0,2.0]:
            for y in [1e-3,1e-2,0.1,0.5,1.0,2.0,10.0]:
                sols=[]
                for g in [None, np.full(600,np.log(1/y)*0.5), np.full(600,np.log(1/y)*-0.5)]:
                    x,D,lz,err,it=solve(y,D0,phi,guess=g)
                    sols.append((x[0],x[-1],err))
                spread=max(abs(np.log(s[0])-np.log(sols[0][0])) for s in sols)
                print(f" D0={D0} y={y:g}: Pi_t={sols[0][0]/y:.5f} x_end={sols[0][1]:.6f} err={max(s[2] for s in sols):.1e} spread_across_guesses={spread:.1e}")
