# Fundos de ondas organicas que se repetem sem emenda: faixas deformadas por ruido periodico -> contorno -> SVG.
# uso: python3 fonte/ondas.py   (precisa de numpy, scipy e scikit-image)
import numpy as np,os
from skimage import measure
from scipy.ndimage import gaussian_filter,gaussian_filter1d
N=400;D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img','ondas')
def ruido(seed,k):
    r=np.random.default_rng(seed);y,x=np.mgrid[0:N,0:N]/N*2*np.pi;f=np.zeros((N,N))
    for a in range(-k,k+1):
        for b in range(-k,k+1):
            q=a*a+b*b
            if q==0 or q>k*k+.1:continue
            f+=r.normal()/q**.8*np.cos(a*x+b*y+r.uniform(0,6.283))
    return (f-f.mean())/f.std()
def onda(nome,cor,seed,k,fx,fy,amp,lim,T=1000,pasta=None):
    y,x=np.mgrid[0:N,0:N]/N*2*np.pi
    z=np.cos(fx*x+fy*y+amp*ruido(seed,k));z=gaussian_filter(z,5,mode='wrap')
    P=60;g=np.pad(z,P,mode='wrap');g=np.pad(g,1,constant_values=-9);d=''
    for c in measure.find_contours(g,lim):
        if len(c)<70:continue
        c=c[:-1];L=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[c,c[:1]],axis=0).T))];n=max(8,int(L[-1]/11))
        t=np.linspace(0,L[-1],n*4,endpoint=False);cc=np.r_[c,c[:1]];p=np.c_[np.interp(t,L,cc[:,0]),np.interp(t,L,cc[:,1])]
        p=gaussian_filter1d(p,3,axis=0,mode='wrap')[::4];p=(p-1-P)*T/N;m=(p+np.roll(p,-1,0))/2
        d+=f'M{m[-1][1]:.0f} {m[-1][0]:.0f}'+''.join(f'Q{p[i][1]:.0f} {p[i][0]:.0f} {m[i][1]:.0f} {m[i][0]:.0f}' for i in range(len(p)))+'z'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {T} {T}" width="{T}" height="{T}"><path fill="{cor}" fill-rule="evenodd" d="{d}"/></svg>'
    q=pasta or D;os.makedirs(q,exist_ok=True);open(os.path.join(q,nome+'.svg'),'w').write(s);print(nome,len(s))
if __name__=='__main__':
    F={'a': (3, 2, 1, 1, 2.6, 0), 'b': (11, 2, 1, 1, 3.6, 0), 'c': (21, 2, 2, 1, 2.8, 0.1), 'd': (53, 2, 1, -1, 3.8, 0), 'e': (52, 2, 1, 1, 3.2, 0)}
    for n,cor,k in [('laranja', '#FF9A45', 'c'), ('terracota', '#D26125', 'c'), ('ambar', '#E67F0A', 'c'), ('cta', '#D9B8FF', 'a'), ('cafe', '#7E4A2D', 'b'), ('noite', '#38211A', 'd'), ('fecho', '#4B2A1B', 'd'), ('creme', '#FFECC2', 'e'), ('roxo', '#4F2578', 'a')]:onda(n,cor,*F[k])
    q=os.path.join(D,'terracota.svg');t=open(q).read();open(q,'w').write(t.replace('fill="#D26125"','fill="#D26125" fill-opacity=".4"'))
