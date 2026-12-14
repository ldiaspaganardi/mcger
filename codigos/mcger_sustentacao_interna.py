"""MCGER: exact spherical thin-shell radial diagnostic and magnetic scale.
No global rotation, no GRMHD, no field topology solution. SI for B, G=c=1 for shell.
Interior Minkowski, exterior Schwarzschild. Shell mass m=4*pi*R^2*sigma,
F=M/m+m/(2R), dotR^2=F^2-1. At equilibrium F=1 and F'=0.
Surface equation of state local slope eta=dp/dsigma; eta<=1 for causal barotropic fluid.
D^2 F = -(12 eta s^3+4 eta s^2+3 s^3-s^2-s-1)/(4 s^2), s=sqrt(1-C).
Radial stability iff D^2 F<0, timescale R/c. This is not nonradial stability.
Magnetic isotropic flux-frozen compression: B~R^-2, uB~R^-4, pB=uB/3.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.constants import G,c,mu_0
from scipy.integrate import solve_ivp
MS=1.98847e30

def crit(C):
 s=np.sqrt(1-C)
 return (-3*s**3+s*s+s+1)/(4*s*s*(3*s+1))
def D2(C,eta):
 s=np.sqrt(1-C)
 return -(12*eta*s**3+4*eta*s*s+3*s**3-s*s-s-1)/(4*s*s)
print('A: causal limit, C=2GM/(Rc^2)')
limit=brentq(lambda C:crit(C)-1,.5,.95)
print('max marginal compactness eta=1',limit)
for C in [.541467,2/3,.80,.84,.85136802,.87095913,8/9,.95]:
 s=np.sqrt(1-C); w=(1-s)/(4*s)
 print(f'C={C:.9f} p/sigma={w:.6f} eta_crit={crit(C):.6f} D2_eta1={D2(C,1):.6f}')
Cs=np.linspace(.50,.95,901); etas=np.linspace(0,1,1001)
vals=D2(Cs[:,None],etas[None,:]); stable=vals<0
print('grid points',vals.size,'radially stable',stable.sum())
for lo,hi in [(2/3,limit),(.85,.95)]:
 mask=(Cs>=lo)&(Cs<=hi)
 print('interval',lo,hi,'grid count',vals[mask].size,'stable',stable[mask].sum())
print('B: isotropic frozen magnetic field, pressure and gravitational energy included')
for f in [0,.1,.5,.9,1]:
 print('magnetic fraction',f,'p_total/u_total',(1-f)/3+f/3,'dlog(u)/dlog(R)',-4)
print('C: rms field scale at C=8/9, using Euclidean mean energy density (order of magnitude only)')
for name,Ms in [('10 Msun',10),('Sgr A*',4.3e6),('M87*',6.5e9)]:
 M=Ms*MS; R=2*G*M/((8/9)*c*c); u=M*c*c/(4*np.pi*R**3/3)
 print(name,'R m',R,'B equipartition in gauss uB=u/2',np.sqrt(mu_0*u)*1e4,'R/c s',R/c)
print('D: linear perturbations for most rigid causal shell and photon shell; x(0)=0.001, xprime(0)=0')
for C,eta in [(0.8,1),(.85136802,1),(8/9,.5),(8/9,1)]:
 k=D2(C,eta); sol=solve_ivp(lambda t,z:[z[1],k*z[0]],(0,3),[.001,0],t_eval=[0,1,2,3],rtol=1e-10,atol=1e-12)
 print(C,eta,k,sol.y[0])
print('Limitations: no field generation, no nonradial perturbations, no coupled rotating geometry or radiation transport.')
