"""TOV anisotropico efetivo, sem rotacao. EOS termica 3D fotons+pares.
Anisotropia prescrita, nao derivada de Maxwell. G=c=1."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.special import expit
import csv
from pathlib import Path

def eos(t):
    g=2*np.pi**4/15*t**4
    def f(y,k):
        E=1+t*y; s=np.sqrt(max(E*E-1,0))
        return t*(s**3 if k else E*E*s)*expit(-E/t)
    return g+4*quad(f,0,80,args=(0,))[0],g/3+4/3*quad(f,0,80,args=(1,))[0]
e,p=np.array([eos(t) for t in np.geomspace(1e-5,100,350)]).T
inv=PchipInterpolator(np.log(p),np.log(e))
def eps(p):
    x=np.log(max(p,1e-100))
    return np.exp(inv(x)) if inv.x[0]<x<inv.x[-1] else 3*p

def run(t,A,bfrac,rmax=60,tol=2e-8):
    ec,pc=eos(t); b=bfrac*pc/ec; r0=1e-5
    def state(r,y):
        m,pr=y; C=2*m/r
        p0=max((pr+b)/max(1-A*C,1e-8),1e-30)
        return C,eps(p0*ec)/ec+b,(1+A*C/2)*p0-b
    def rhs(r,y):
        m,pr=y; C,rho,pt=state(r,y)
        return [4*np.pi*r*r*rho,-(rho+pr)*(m+4*np.pi*r**3*pr)/(r*r*max(1-C,1e-9))+2*(pt-pr)/r]
    def surface(r,y): return y[1]
    surface.terminal=True; surface.direction=-1
    def horizon(r,y): return .999-2*y[0]/r
    horizon.terminal=True; horizon.direction=-1
    s=solve_ivp(rhs,(r0,rmax),[4*np.pi/3*(1+b)*r0**3,pc/ec-b],events=[surface,horizon],rtol=tol,atol=tol*1e-4,dense_output=True,max_step=.25)
    rs=np.geomspace(r0,s.t[-1],1000); ms,ps=s.sol(rs); Cs=2*ms/rs
    _,rho,pt=np.array([state(r,y) for r,y in zip(rs,zip(ms,ps))]).T
    status='surface' if len(s.t_events[0]) else 'near_horizon' if len(s.t_events[1]) else 'extended' if s.success else 'failed'
    return dict(theta=t,A=A,Bfrac=bfrac,status=status,R=s.t[-1],M=ms[-1],C_end=Cs[-1],Cmax=max(Cs),pr_end=ps[-1],min_pt_rho=min(pt/rho),max_trace_rho=max((ps+2*pt)/rho),max_abs_p_rho=max(max(abs(ps)/rho),max(abs(pt)/rho)))
if __name__=='__main__':
    rows=[run(t,A,b) for t in [.05,.2,.5,1.,3.] for A in [0,.25,.5,.75,.9,.99] for b in [0,.01,.05,.1,.25,.5,.75,.9]]
    out=Path(__file__).resolve().parent.parent/'resultados'/'mcger_rodada_anisotropia.csv'
    with out.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print('N',len(rows),'statuses',{s:sum(r['status']==s for r in rows) for s in sorted(set(r['status'] for r in rows))})
    for name,rr in [('no_B',[r for r in rows if r['Bfrac']==0]),('B_positive',[r for r in rows if r['Bfrac']>0]),('isotropic_B',[r for r in rows if r['Bfrac']>0 and r['A']==0])]:
        best=max(rr,key=lambda r:r['Cmax' if name=='no_B' else 'C_end']);print(name,'best',best)
        print('finite',sum(r['status']=='surface' for r in rr),'photon sphere',sum(r['status']=='surface' and r['C_end']>2/3 for r in rr),'C>=.85',sum(r['status']=='surface' and r['C_end']>=.85 for r in rr))
        print('max trace',max(r['max_trace_rho'] for r in rr),'max abs stress',max(r['max_abs_p_rho'] for r in rr))
        print('refined',run(best['theta'],best['A'],best['Bfrac'],120 if name=='no_B' else 60,2e-10))
