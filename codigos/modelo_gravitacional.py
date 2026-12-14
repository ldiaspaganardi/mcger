import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import minimize_scalar, brentq
# G=c=1, surface energy density 4B=1; radiation-like fluid plus vacuum B.
# epsilon=3p+1, p_rad=p+B, epsilon_rad=3p_rad.
def star(pc, max_step=.008, tol=1e-9):
    r0=1e-6
    def rhs(r,y):
        m,p=y; e=3*p+1
        return [4*np.pi*r*r*e,-(e+p)*(m+4*np.pi*r**3*p)/(r*(r-2*m))]
    def surface(r,y): return y[1]
    surface.terminal=True; surface.direction=-1
    s=solve_ivp(rhs,(r0,3),[4*np.pi*r0**3*(3*pc+1)/3,pc],events=surface,dense_output=True,rtol=tol,atol=tol*.01,max_step=max_step)
    R=s.t_events[0][0]; M=s.y_events[0][0,0]; C=2*M/R
    return M,R,C,s
pcs=np.geomspace(.001,100,300)
seq=np.array([[p,*star(p)[:3]] for p in pcs])
res=minimize_scalar(lambda logp:-star(np.exp(logp))[0],bounds=(-3,3),method='bounded')
pcmax=np.exp(res.x)
print('maximum mass pc,M,R,C',pcmax,star(pcmax)[:3]); print('max C all sequence',seq[np.argmax(seq[:,3])]); print('max C up to mass peak',seq[seq[:,0]<=pcmax][-1])
for p in [.01,.1,.3,.6,1,pcmax]: print('seq',p,star(p)[:3])
# Ray trajectories through a deliberately transparent static object on the pre-maximum branch.
pc=.95*pcmax
M,R,C,s=star(pc)
print('ray model',pc,M,R,C,'R/M',R/M)
# Metric ds²=-A dt²+dr²/F+r²dOmega². A via hydrostatic first integral.
def metric(x):
    r=x*M
    if r>=R: return 1-2/x,1-2/x
    m,p=s.sol(max(r,1e-6)); A=(1-C)/np.sqrt(1+4*p); F=1-2*m/r
    return A,F
xs=np.geomspace(1e-4,200,10000)
# A/x² strictly decreasing? no extrema for this star
print('potential increases count',np.sum(np.diff([metric(x)[0]/x**2 for x in xs])>0))
print('max internal C',max(1-metric(x)[1] for x in np.linspace(.0001,R/M,500)))
def angle(b, bh=False):
    if bh and b<=np.sqrt(27):return None
    def met(x):return (1-2/x,1-2/x) if bh else metric(x)
    def q(x):return 1-b*b*met(x)[0]/x**2
    lo=3 if bh else 1e-4
    x0=brentq(q,lo, max(100,2*b))
    # integrate with x=x0+t² near the root and split at surface, then inverse radius to infinity
    xend=max(100,2*b,2*x0)
    def fun(t):
        x=x0+t*t; A,F=met(x)
        return 2*t*b*np.sqrt(A/F)/(x*x*np.sqrt(max(q(x),1e-30)))
    points=[] if bh or R/M<=x0 else [np.sqrt(R/M-x0)]
    val=quad(fun,0,np.sqrt(xend-x0),points=points,epsabs=1e-8,limit=300)[0]
    tail=quad(lambda u:b/np.sqrt(1-b*b*u*u*(1-2*u)),0,1/xend,epsabs=1e-10)[0]
    return np.degrees(2*(val+tail)-np.pi)
for b in [1,2,3,4,5,5.1,5.2,6,8,10]:print('ray',b,angle(b),angle(b,True))
print('surface b',R/M/np.sqrt(1-C))
print('refinement',star(pcmax,.002,1e-11)[:3])
