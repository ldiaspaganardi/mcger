"""MCGER: teste de geodesicas e sensibilidade angular em metrica estatica fixa.
Nao evolui Einstein-Vlasov, nem calcula taxa fisica de colisoes.
G=c=1. Reconstroi os momentos da rodada cinetica.
"""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.optimize import brentq
from scipy.special import beta
from numpy.polynomial.legendre import leggauss
ROOT=Path(__file__).resolve().parent.parent

def run(a,k,l,tol=2e-9,nq=64):
    z,w=leggauss(nq); z=(z+1)/2; w=w/2
    def moments(x,y):
        pmax=np.exp(y); pmin=1/x; d=pmax-pmin
        if d<=0:return 0.,0.
        p=pmin+d*z; a2=np.maximum(0,1-(pmin/p)**2)
        v=p**3*np.maximum(0,1-p/pmax)**k*(x*p)**(2*l)*a2**(l+.5)*w*d*beta(.5,l+1)/2
        return np.sum(v),np.sum(v*a2)/(2*l+3)
    def rhs(x,q):
        m,y=q; rho,pr=moments(x,y)
        return [a*x*x*rho,-(m+a*x**3*pr)/(x*x*(1-2*m/x))]
    def edge(x,q):return q[1]+np.log(x)
    edge.terminal=True;edge.direction=-1
    s=solve_ivp(rhs,(1+1e-8,100),[0.,0.],rtol=tol,atol=tol*1e-3,events=edge,dense_output=True,max_step=.05)
    if not s.success or not len(s.t_events[0]):raise RuntimeError((a,k,l,s.message))
    R=s.t[-1]; M,yR=s.y[:,-1]; C=2*M/R
    if R>=3*M:raise ValueError('no external barrier')
    def dg(r):return 1/r+rhs(r,s.sol(r))[1]
    rr=np.linspace(1+1e-8,R,2001); mm,yy=s.sol(rr)
    ds=np.array([dg(r) for r in rr]); roots=[brentq(dg,lo,hi,xtol=1e-13) for lo,hi,dl,dh in zip(rr[:-1],rr[1:],ds[:-1],ds[1:]) if dl>0 and dh<0]
    A=(1-C)*np.exp(2*(yR-yy)); U=A/rr**2; Umax=1/(27*M*M); UR=(1-C)/R**2
    # Angle measured from either radial direction; both cones ultimately escape
    # in regular transparent metric. No subsequent collisions or absorption.
    ratio=np.clip(U/Umax,0,1); escape_iso=1-np.sqrt(1-ratio)
    rho=np.array([moments(r,y)[0] for r,y in zip(rr,yy)])
    # Killing energy at infinity on t=constant slice, for local fixed-energy isotropization
    weights=rho*rr**2*np.sqrt(A/(1-2*mm/rr))
    mean=simpson(weights*escape_iso,x=rr)/simpson(weights,x=rr)
    rmin=roots[0] if roots else np.nan
    if roots:
        y=s.sol(rmin)[1]; Umin=(1-C)*np.exp(2*(yR-y))/rmin**2
    else:Umin=np.nan
    return dict(alpha=a,k=k,l=l,C=C,thickness=(R-1)/R,stable_test_rings=len(roots),rmin_over_R=rmin/R,Umin_over_Umax=Umin/Umax,edge_over_barrier=UR/Umax,min_energy_kick_fixed_L_pct=100*(np.sqrt(Umax/UR)-1),circular_energy_kick_fixed_L_pct=100*(np.sqrt(Umax/Umin)-1),isotropized_energy_escape_pct=100*mean)

if __name__=='__main__':
    with (ROOT/'resultados/mcger_rodada_cinetica.csv').open() as f:
        orig=[r for r in csv.DictReader(f) if r['status']=='shell' and r['barrier']=='True']
    # Representative: least compact, most compact and nearest C=.8,.85,.88 in each family.
    cases={}
    for k in range(3):
      for l in range(2):
        group=[r for r in orig if int(r['k'])==k and int(r['l'])==l]
        for target in [0,.8,.85,.88,1]:
          r=min(group,key=lambda r:abs(float(r['C_surface'])-target));cases[(float(r['alpha']),k,l)]=r
    rows=[run(*p) for p in cases]
    with (ROOT/'resultados/mcger_rodada_confinamento.csv').open('w',newline='') as f:
      wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
    print('Casos selecionados',len(rows),'com minimo de potencial',sum(r['stable_test_rings']>0 for r in rows))
    for key in ['C','min_energy_kick_fixed_L_pct','circular_energy_kick_fixed_L_pct','isotropized_energy_escape_pct']:
      print(key,'min',min(r[key] for r in rows),'max',max(r[key] for r in rows))
    for t in [.85,.88,1]:
      r=min(rows,key=lambda r:abs(r['C']-t));print('representativo',r)
    best=max(rows,key=lambda r:r['C']); print('refinamento',run(best['alpha'],best['k'],best['l'],tol=2e-11,nq=128))
    print('Metrica congelada: estabilidade de geodesica nao e estabilidade coletiva. Isotropizacao instantanea hipotetica, sem taxa de colisao.')
