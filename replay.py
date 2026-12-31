"""Offline replay for H01. Only Python 3.10+ and NumPy needed.
Input is ONE full repeating, evenly sampled period with endpoint EXCLUDED.
Three CSV columns: time_s,source_C,air_C. Temperatures are external boundaries,
not module faces. See --help and Methods.md. No hardware connection.
"""
import argparse
import csv
from pathlib import Path
import json
import numpy as np

def response(source, air, dt, H, G=2., Cf=12., Cb=108., K0=.55,
             S=.05, Ri=2., RL=2., threshold=30., eta=.35,
             idle=10., restart=500.):
    source,air=np.array(source,dtype=float),np.array(air,dtype=float)
    pars=np.asarray([dt,H,G,Cf,Cb,K0,S,Ri,RL,threshold,eta,idle,restart])
    if (not np.all(np.isfinite(pars)) or min(pars[:9])<=0 or
        min(pars[9:])<0 or eta>1 or source.shape!=air.shape or
        source.ndim!=1 or len(air)<16 or not np.all(np.isfinite([source,air]))):
        raise ValueError("Check lengths, finite values, positive thermal parameters and efficiency.")
    n=len(air)
    period=n*dt
    z=2j*np.pi*np.fft.rfftfreq(n,dt)
    x=G+z*Cf
    y=H+z*Cb
    k=K0+S*S*296/(Ri+RL)
    # A two-input linear system with constant loaded conductance near 296 K.
    d=(G*y*np.fft.rfft(source-22.85)-H*x*np.fft.rfft(air-22.85))/(x*y+k*(x+y))
    v=np.fft.irfft(d,n=n)*1000*S*RL/(Ri+RL)
    power=v*v/RL
    good=np.abs(v)>=threshold
    starts=int(np.count_nonzero(good&~np.roll(good,1)))
    raw=float(np.mean(power))
    net=float(np.mean(power*good)*eta-idle-restart*starts/period)
    return dict(raw_uW=raw,rms_mV=float(np.sqrt(np.mean(v*v))),screen_net_uW=net,
                screen_J_per_cycle=net*period*1e-6,threshold_entries=starts,
                estimated_on_fraction=float(np.mean(good)))

def read_log(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        cols=['time_s','source_C','air_C']
        if rows.fieldnames!=cols:
            raise ValueError('Required header: '+','.join(cols))
        data=np.array([[float(row[c]) for c in cols] for row in rows])
    if len(data)<16 or not np.isfinite(data).all():
        raise ValueError('Supply at least 16 finite samples.')
    ts,source,air=data.T
    dt=float(np.median(np.diff(ts)))
    if dt<=0 or not np.allclose(np.diff(ts),dt,rtol=1e-5,atol=1e-8):
        raise ValueError('Use evenly spaced times in seconds with no missing or duplicate samples.')
    return source,air,dt

def verify():
    t=np.arange(18000)*.05
    air=np.full_like(t,22.85)
    wave=air+5*np.sin(2*np.pi*t/900)
    assert abs(response(wave,air,.05,.03)['raw_uW']-1320.450283)<.001
    assert abs(response(wave,air,.05,.35)['raw_uW']-1055.967449)<.001
    assert response(air,air,.05,.35)['raw_uW']<1e-12
    assert response(wave,wave,.05,2.,Cf=60.,Cb=60.)['raw_uW']<1e-12
    assert abs(response(air+10*(t<450),air,.05,.35)['screen_net_uW']-1033.232)<.1
    assert abs(response(air+5,air,.05,.35)['raw_uW']-
               response(air,air+5,.05,.35)['raw_uW'])<1e-8

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('log',nargs='?',help='Path to a CSV file')
    p.add_argument('--self-test',action='store_true')
    for name,v,unit in [('sleeve',.03,'rear W/K'),('exposed',.35,'rear W/K'),('G',2.,'source W/K'),
                        ('Cf',12.,'front J/K'),('Cb',108.,'rear J/K'),('K0',.55,'open W/K'),
                        ('S',.05,'V/K'),('Ri',2.,'internal ohms'),('RL',2.,'load ohms'),
                        ('threshold',30.,'mV'),('eta',.35,'fraction'),('idle',10.,'µW'),('restart',500.,'µJ')]:
        p.add_argument('--'+name,type=float,default=v,help=f'{unit}, default {v}')
    a=vars(p.parse_args())
    if a.pop('self_test'):
        verify()
        print('Self-test passed: two sine loads, equilibrium, common-mode cancellation, pulse, DC reversal.')
    path=a.pop('log')
    if not path: return
    s,b,dt=read_log(path)
    hs=a.pop('sleeve')
    he=a.pop('exposed')
    x=response(s,b,dt,hs,**a)
    y=response(s,b,dt,he,**a)
    out=dict(boundary='Periodic small-signal prediction only. Count process changes separately.',
             period_s=dt*len(s),dt_s=dt,mean_source_minus_air_K=float(np.mean(s-b)),
             sleeve_W_K=hs,exposed_W_K=he,inputs=a,sleeve=x,exposed=y,
             screen_delta_J_per_cycle=x['screen_J_per_cycle']-y['screen_J_per_cycle'])
    if np.max(np.abs(np.r_[s,b]-22.85))>10 or dt>1:
        out['warning']='Outside illustrative temperature or sampling range. Check linearity and convergence.'
    print(json.dumps(out,indent=2,allow_nan=False))
if __name__=='__main__':main()
