"""Electricity Discovery | hypothetical SI inputs. No device data or network required.
Run python simulate.py. Values are predictions. See Methods.md for boundary conditions.
"""
import json, csv, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar, differential_evolution
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P = Path(__file__).resolve().parent
TA=296.
common = dict(cf=12.,cb=108.,g=2.,h=.03,k=.55,s=.05,r=2.,load=2.)
def thermal(t,amp=5.,offset=0.,**kw):
    """Return mean electrical µW, peak AC mV, DC mV for a resistive load."""
    a=common|kw
    cf,cb,g,h,k,s,r,load=[a[i] for i in common]
    ke=k+s*s*TA/(r+load)
    def gain(w):
        z=1j*w
        return g*(h+z*cb)/((g+z*cf+ke)*(h+z*cb+ke)-ke**2)
    v=1000*s*load/(r+load)
    ac=v*amp*abs(gain(2*np.pi/t))
    dc=v*offset*abs(gain(0))
    return (ac*ac/2+dc*dc)/load,ac,dc

def gated(t,h,amp=5.,offset=0.,threshold=30.,eta=.35,idle=10.,start=500.):
    """Screen only. Matched shunt dissipates power below threshold. One restart per half-cycle."""
    _,ac,dc=thermal(t,h=h,amp=amp,offset=offset)
    v=ac*np.cos(np.arange(8192)*2*np.pi/8192)+dc
    return account(v,t,threshold,eta,idle,start)

def account(v,t,threshold=30.,eta=.35,idle=10.,start=500.):
    good=np.abs(v)>=threshold
    transitions=np.count_nonzero(good & ~np.roll(good,1))
    return np.mean(v*v*good)/2*eta-idle-start*transitions/t

def pulses(duty,h,N=18000,t=900.):
    """Unipolar +10 K pulse relative to ambient. Periodic linear steady state."""
    cf,cb,g,_,k,s,r,L=common.values()
    z=2j*np.pi*np.fft.rfftfreq(N,t/N)
    ke=k+s*s*TA/(r+L)
    transfer=g*(h+z*cb)/((g+z*cf+ke)*(h+z*cb+ke)-ke**2)
    x=10.*(np.arange(N)<round(duty*N))
    v=1000*s*L/(r+L)*np.fft.irfft(np.fft.rfft(x)*transfer,n=N)
    return account(v,t)

def audit(t=900.,h=.03,amp=5.):
    """Absolute-temperature Peltier and half Joule flows, independent nonlinear check."""
    cf,cb,g,_,k,s,r,L=common.values()
    def flows(u,x):
        f,b=x
        d=f-b
        i=s*d/(r+L)
        q1=k*d+s*f*i-i*i*r/2
        q2=k*d+s*b*i+i*i*r/2
        ts=TA+amp*np.sin(2*np.pi*u/t)
        return g*(ts-f),h*(TA-b),q1,q2,i*i*L,ts
    def rhs(u,x):
        src,air,q1,q2,_,_=flows(u,x)
        return [(src-q1)/cf,(q2+air)/cb]
    times=np.linspace(10*t,11*t,4001)
    sol=solve_ivp(rhs,[0,11*t],[TA,TA],method='DOP853',rtol=1e-11,atol=1e-11,
                  max_step=t/160,t_eval=times)
    assert sol.success
    src,air,q1,q2,load,ts=flows(times,sol.y)
    avg=lambda v: np.trapezoid(v,x=times)/t
    storage=np.dot([cf,cb],sol.y[:,-1]-sol.y[:,0])/t
    residual=avg(src+air-load)-storage
    heat=avg(np.maximum(src,0)+np.maximum(air,0))
    ex=avg(src*(1-TA/ts))
    predicted=thermal(t,h=h,amp=amp)[0]
    assert abs(residual)<1e-8 and avg(load)<ex and abs(avg(load)*1e6/predicted-1)<.002
    return dict(period_s=t,h=h,AC_source_signed_W=avg(src),air_signed_W=avg(air),
                positive_boundary_heat_W=heat,load_uW=avg(load)*1e6,linear_uW=predicted,
                storage_W=storage,balance_error_W=residual,exergy_in_W=ex,
                load_over_positive_heat=avg(load)/heat,load_over_exergy=avg(load)/ex)
def coils(c,accuracy=.95,E=.1,R=100.,eta=.6,base=3.,extra=4.):
    # balanced positive and negative correlation windows with RMS E per pickup
    p=1e6*E**2/(4*R)
    return [p*eta-base,p*(1+(2*accuracy-1)*c)*eta-base-extra,2*p*eta-2*base,2*p]
def beam(f,f0,ze=.01,m=.010,acc=1.,zm=.01):
    # acceleration RMS, not peak. Return microwatts dissipated by electrical damping.
    w=2*np.pi*f
    w0=2*np.pi*f0
    v2=(w*acc)**2/((w0*w0-w*w)**2+(2*(zm+ze)*w0*w)**2)
    return 1e6*2*m*ze*w0*v2
def split(f,ratio=.5):
    return ratio*beam(f,40)+(1-ratio)*beam(f,50)
def make():
    cross=brentq(lambda t:thermal(t)[0]-thermal(t,h=.35)[0],900,4000)
    bias=brentq(lambda b:thermal(900,offset=b)[0]-thermal(900,h=.35,offset=b)[0],0,20)
    aroll=brentq(lambda a:gated(900,.03,amp=a)-100,.1,15)
    leak=brentq(lambda h:thermal(900,h=h)[0]-thermal(900,h=.03)[0],.6,10)
    proof=[audit(t,h) for t in (900.,3600.) for h in (.03,.35)]
    # Statistical exercise only, independent uniform perturbations, paired fixtures
    rng=np.random.default_rng(241)
    rand=lambda a,b:rng.uniform(a,b,20000)
    cf=rand(9,18)
    a=dict(cf=cf,cb=120-cf,g=rand(1,4),k=rand(.35,.85),s=rand(.04,.06),r=rand(1.5,3))
    hi=rand(.2,.65)
    lo=rand(.015,.08)
    def sweep(offset):
        on=thermal(900,h=lo,offset=offset,**a)[0]
        off=thermal(900,h=hi,offset=offset,**a)[0]
        ratio=on/off
        return dict(p05_p50_p95=np.percentile(ratio,[5,50,95]).tolist(),
                    fraction_gain_10pct=np.mean(ratio>=1.1),fraction_gain=np.mean(ratio>1))
    def opt(kind):
        return differential_evolution(lambda z:-kind(beam(np.array([40.,50.]),z[0],z[1])),
                   [(30,60),(.001,.2)],seed=24,tol=1e-10,polish=True)
    worst=opt(np.min)
    mean=opt(np.mean)
    wf,wz=worst.x
    mf,mz=mean.x
    r=minimize_scalar(lambda r:-np.min(split(np.array([40.,50.]),r)),bounds=(0,1),method='bounded')
    stats=dict(crossover_s=cross,bias_K=bias,leak_W_K=leak,amplitude_for_100uW_K=aroll,
               net_900_uW=[gated(900,h) for h in (.03,.35)],audit=proof,
               sweep_zero=sweep(0),sweep_bias_3K=sweep(3),correlation_crossover=4/(15*.9),
               coil_high=coils(.8),beam_single_min=[wf,wz,-worst.fun],beam_single_mean=[mf,mz,-mean.fun],
               beam_split_min=[r.x,-r.fun],beam_split_mean=np.mean(split(np.array([40.,50.]),r.x)),
               versions=dict(python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__))
    mats={}
    def add(key,head,rows):
        rows=[[float(round(float(x),8)) for x in row] for row in rows]
        assert np.all(np.isfinite(rows)) and np.all(np.diff(np.array(rows)[:,0])>0)
        with (P/(key+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
            csv.writer(f).writerows([head]+rows)
        mats[key]=dict(fields=head,rows=rows)
    add('period',['Period (s)','Sleeved','Exposed','Light sink','Equal split','Ideal fixed rear'],
        [[t,thermal(t)[0],thermal(t,h=.35)[0],thermal(t,h=.35,cb=12)[0],thermal(t,cf=60,cb=60)[0],
          (25*5*2/abs(2+.735+12j*2*np.pi/t))**2/4] for t in range(30,3630,30)])
    add('offset',['Mean bias (K)','Sleeved','Exposed'],
        [[b,*[thermal(900,h=h,offset=b)[0] for h in (.03,.35)]] for b in np.linspace(0,8,81)])
    add('amplitude',['Peak swing (K)','Sleeved net','Exposed net','Target'],
        [[b,gated(900,.03,b),gated(900,.35,b),100.] for b in np.linspace(0,8,81)])
    add('leak',['Rear leak (W/K)','Loaded power','Sleeved baseline'],
        [[b,thermal(900,h=b)[0],thermal(900)[0]] for b in np.linspace(0,4,101)])
    add('duty',['Time hot (%)','Sleeved net','Exposed net'],
        [[i,pulses(i/100,.03),pulses(i/100,.35)] for i in range(0,101)])
    assert max(abs(pulses(d,h)-pulses(d,h,N=36000)) for d in (.2,.5,.8) for h in (.03,.35)) < 1.
    stats['optimal_load_ohm']=[minimize_scalar(lambda L:-thermal(900,h=h,load=L)[0],
                                   bounds=(.1,10),method='bounded').x for h in (.03,.35)]
    add('tubes',['Radius ratio','Tube pressure ratio','Volume ratio','Ionic resistance ratio'],
        [[a,1/a**2,a**4,1] for a in np.linspace(1,1.8,81)])
    add('coils',['|Correlation|','Fixed net','Switched net','Separate net','Ideal raw ceiling'],
        [[c,*coils(c)] for c in np.linspace(0,1,101)])
    add('beams',['Excitation (Hz)','Split pair','Best single floor','Best single mean'],
        [[f,split(f,r.x),beam(f,wf,wz),beam(f,mf,mz)] for f in np.linspace(36,54,181)])
    add('salinity',['Hydraulic debit (W/m²)','Net','Gross','Break-even'],
        [[p,.35-p,.35,0.] for p in np.linspace(0,.5,101)])
    for t in [30,900,3600]:
        assert thermal(t,amp=0)[0]==0 and thermal(t)[0]>thermal(t,cf=60,cb=60)[0]
        assert abs(thermal(t,amp=10)[0]/thermal(t)[0]-4)<1e-12
    assert np.isclose(coils(stats['correlation_crossover'])[0],coils(stats['correlation_crossover'])[1])
    assert np.isclose(thermal(cross)[0],thermal(cross,h=.35)[0]) and -r.fun>-worst.fun
    assert stats['beam_split_mean'] < -mean.fun
    (P/'results.json').write_text(json.dumps(dict(stats=stats,charts=mats),indent=1,allow_nan=False),encoding='utf8')
    print(json.dumps(stats,indent=2))
    fig,ax=plt.subplots(2,2,figsize=(12,7.4),layout='constrained')
    for axis,key,ttl in zip(ax.flat,['period','offset','coils','beams'],
            ['01    Thermal time scale','02    Loss of advantage with bias','03    Coil phase selection','04    Vibration at two speeds']):
        d=mats[key]
        m=np.array(d['rows'])
        for i,c in enumerate(['#007767','#ce582c','#355a9d','#9268ad','#818a8f'][:m.shape[1]-1]):
            axis.plot(m[:,0],m[:,i+1],label=d['fields'][i+1],color=c,lw=2,ls=['-','--','-.',':','--'][i])
        if key in ('period','offset','coils'):
            axis.axvline(dict(period=cross,offset=bias,coils=stats['correlation_crossover'])[key],ls=':',color='#333')
        axis.set(xlabel=d['fields'][0],ylabel='Power (µW)')
        axis.set_title(ttl,loc='left',weight='bold',pad=10)
        axis.spines[['right','top']].set_visible(False)
        axis.grid(axis='y',alpha=.18)
        axis.legend(fontsize=8,framealpha=.9,ncol=2)
    fig.suptitle('Predicted output   /   Illustrative inputs, no bench data',fontsize=15,weight='bold')
    fig.savefig(P/'predictions.png',dpi=160)
if __name__=='__main__': make()
