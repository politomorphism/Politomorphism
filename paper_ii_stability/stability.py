"""Numerical checks and figures for Paper II. Run with Python 3.11."""
from pathlib import Path
from itertools import product
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent

def update(y, coefficients):
    L, H, R = y
    a, b, c = coefficients
    return y + np.array([
        a[0]+a[1]*L+a[2]*L*H+a[3]*L*R,
        b[0]+b[1]*H+(b[2]*R+b[3]*L)*(1-H),
        c[0]+c[1]*R+(c[2]*(1-L)+c[3]*H)*(1-R)])

def jacobian(y, coefficients):
    L, H, R = y
    a, b, c = coefficients
    return np.array([[1+a[1]+a[2]*H+a[3]*R,a[2]*L,a[3]*L],
                     [b[3]*(1-H),1+b[1]-b[2]*R-b[3]*L,b[2]*(1-H)],
                     [-c[2]*(1-R),c[3]*(1-R),1+c[1]-c[2]*(1-L)-c[3]*H]])

def transform(coefficients):
    a,b,c = coefficients
    u = np.array([-a[0]-a[1],b[0]+b[3],c[0]])
    v = np.array([a[0],-b[0]-b[1],-c[0]-c[1]])
    W = np.array([[0,-a[2],-a[3]],[-b[3],0,b[2]],[c[2],c[3],0]])
    return u,v,W

def reflect(y):
    return np.array([1-y[0],y[1],y[2]])

def symmetric(k,u=0.,v=.2):
    return np.array([[v,-u-v,-k/2,-k/2],[u+k/2,-u-v-k/2,k/2,-k/2],
                     [u,-u-v,k/2,k/2]])

def equilibrium(k,u=0.,v=.2):
    if k==0:
        return u/(u+v)
    d = k-u-v
    return (d+np.sqrt(d*d+4*k*u))/(2*k)

def radius(matrix):
    return float(max(abs(np.linalg.eigvals(matrix))))

def trajectory(k,u=0.,start=.05,steps=80):
    z = np.full(3,start)
    values = [start]
    for _ in range(steps):
        z = reflect(update(reflect(z),symmetric(k,u)))
        values.append(z[0])
    return np.array(values)

def verify():
    rng = np.random.default_rng(20261209)
    corners = np.array(list(product([0.,1.],repeat=3)))
    errors = []
    valid = 0
    for _ in range(1000):
        coefficients = rng.uniform(-.45,.45,(3,4))
        coefficients[:,1] -= .35
        u,v,W = transform(coefficients)
        lo = u+np.minimum(W,0).sum(axis=1)
        hi = u+np.maximum(W,0).sum(axis=1)
        condition = np.all((v>=0)&(v<=1)&(lo>=0)&(hi<=1))
        images = np.array([update(y,coefficients) for y in corners])
        assert condition == np.all((images>=0)&(images<=1))
        valid += int(condition)
        y = rng.random(3)
        x = reflect(y)
        np.testing.assert_allclose(reflect(update(y,coefficients)),
            u+(1-u-v)*x+(1-x)*(W@x),atol=1e-12)
        numeric = np.column_stack([(update(y+h,coefficients)-update(y-h,coefficients))/2e-6
                                   for h in np.eye(3)*1e-6])
        errors.append(float(np.max(abs(numeric-jacobian(y,coefficients)))))
    assert max(errors)<1e-8 and 0<valid<1000
    rows=[]
    for k in (.10,.20,.21,.30,.60):
        for u in (0.,.01):
            q=equilibrium(k,u)
            y=reflect(np.full(3,q))
            np.testing.assert_allclose(update(y,symmetric(k,u)),y,atol=1e-12)
            rows.append(dict(k=k,u=u,q=q,rho=radius(jacobian(y,symmetric(k,u))),
                             step80=float(trajectory(k,u)[-1])))
    summary=dict(seed=20261209,valid=valid,max_error=max(errors),cases=rows)
    (folder/'results.json').write_text(json.dumps(summary,indent=2))
    print(summary)

def figure():
    fig,axes=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
    grid=np.linspace(0,.7,701)
    for u,color in [(0.,'#134e64'),(.01,'#b34c26')]:
        axes[0].plot(grid,[equilibrium(k,u) for k in grid],label=f'u = {u:g}',color=color,lw=2.4)
    axes[0].set(xlabel='Total feedback k',ylabel='Equilibrium pressure',title='A   Long-run response')
    axes[0].axvline(.2,ls=':',color='#63717a')
    for k,color in [(.10,'#426780'),(.20,'#9b6824'),(.30,'#007967'),(.60,'#a2373e')]:
        axes[1].plot(trajectory(k),label=f'k = {k:.2f}',lw=2.2,color=color)
    axes[1].set(xlabel='Update step',ylabel='Pressure from a 0.05 start',title='B   Paths with zero background input')
    for ax in axes:
        ax.set_ylim(-.012,.81)
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',alpha=.2)
        ax.legend(frameon=False,fontsize=9,loc='upper left' if ax is axes[0] else 'center right')
    fig.savefig(folder/'figure.png',dpi=220)

if __name__=='__main__':
    verify()
    figure()
