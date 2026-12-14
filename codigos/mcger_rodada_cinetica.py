"""Camadas de fotons Einstein-Vlasov, esfericas, sem colisoes, G=c=1.
Anisotropia calculada dos momentos de f(E,L), sem B nem parede.
Referencia: Andreasson, Fajman, Thaller, DOI 10.1007/s00023-016-0531-4.
"""
import numpy as np, csv
from scipy.integrate import solve_ivp
from scipy.special import beta
from numpy.polynomial.legendre import leggauss
from pathlib import Path

def run(alpha,k,l,tol=2e-8,nq=48):
    z,w=leggauss(nq); z=(z+1)/2; w=w/2
    def moments(x,y):
        pmax=np.exp(y); pmin=1/x; d=pmax-pmin
        if d<=0: return 0.,0.
        p=pmin+d*z; a2=np.maximum(0,1-(pmin/p)**2)
        v=p**3*(np.maximum(0,1-p/pmax))**k*(x*p)**(2*l)*a2**(l+.5)
        v*=w*d*beta(.5,l+1)/2
        return np.sum(v),np.sum(v*a2)/(2*l+3)
    def rhs(x,q):
        m,y=q; rho,pr=moments(x,y); C=2*m/x
        return [alpha*x*x*rho,-(m+alpha*x**3*pr)/(x*x*max(1-C,1e-12))]
    def edge(x,q): return q[1]+np.log(x)
    edge.terminal=True; edge.direction=-1
    def horizon(x,q): return .999-2*q[0]/x
    horizon.terminal=True; horizon.direction=-1
    s=solve_ivp(rhs,(1+1e-8,100),[0.,0.],rtol=tol,atol=tol*1e-3,events=[edge,horizon],dense_output=True,max_step=.05)
    R=s.t[-1]; M,y=s.y[:,-1]; C=2*M/R
    xs=np.linspace(1+1e-8,R,1500); ms,ys=s.sol(xs)
    stress=np.array([moments(x,y) for x,y in zip(xs,ys)]); mask=stress[:,0]>1e-30
    rat=stress[mask,1]/stress[mask,0]
    # After first vacuum edge the occupied inner component is matched to Schwarzschild.
    # For R<3M the exterior null potential barrier separates inner/outer phase-space branches.
    status='shell' if len(s.t_events[0]) else 'horizon_stop' if len(s.t_events[1]) else 'extended' if s.success else 'failed'
    return dict(alpha=alpha,k=k,l=l,status=status,R=R,M=M,C_surface=C,C_max=max(2*ms/xs),thickness_fraction=(R-1)/R,pr_rho_max=max(rat),pt_rho_max=max((1-rat)/2),barrier=bool(R<3*M),escape_flux=27/4*C*C*(1-C) if C>2/3 else 1.,redshift_factor=np.sqrt(max(0,1-C)))

if __name__=='__main__':
    rows=[run(a,k,l) for a in np.geomspace(1e-1,1e10,23) for k in [0,1,2] for l in [0,1]]
    out=Path(__file__).resolve().parent.parent/'resultados'/'mcger_rodada_cinetica.csv'
    with out.open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
    good=[r for r in rows if r['status']=='shell' and r['barrier']]
    print('total',len(rows),'statuses',{s:sum(r['status']==s for r in rows) for s in sorted({r['status'] for r in rows})})
    print('shell with exterior barrier',len(good),'C>=.85',sum(r['C_surface']>=.85 for r in good))
    best=max(good,key=lambda r:r['C_surface']);print('best',best)
    print('refined',run(best['alpha'],best['k'],best['l'],2e-10,96))
    print('minimum surface compactness',min(r['C_surface'] for r in good))
    print('maximum radial pressure / density',max(r['pr_rho_max'] for r in good))
    print('No net angular momentum, no stability, no collisions, no magnetic fields; escape flux hypothetical surface, not actual shell luminosity.')
