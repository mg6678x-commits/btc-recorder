"""Live tennis model that learns from the score: each player's level TODAY is unknown before the match and gets clearer with every game."""
import numpy as np
from functools import lru_cache
K=81;G=np.linspace(-.28,.28,K)                       # today's gap: (serve points won by A) - (by B)
def game(p):return p**4*(15-4*p-10*p*p/(1-2*p*(1-p)))
def tie(pa,pb,to=7):                                  # A serves first
  W={}
  def srv(n):return ((n+1)//2)%2==0
  P=np.zeros((to+1,to+1,K));pp=pa*(1-pb);qq=(1-pa)*pb;deuce=pp/(pp+qq)
  for i in range(to,-1,-1):
    for j in range(to,-1,-1):
      if i>=to-1 and j>=to-1:P[i,j]=deuce if i==j else P[i,j]
      if i==to and j<to-1:P[i,j]=1
      elif j==to and i<to-1:P[i,j]=0
      elif i==to-1 and j==to-1:P[i,j]=deuce
      elif i<to and j<to:
        p=pa if srv(i+j) else 1-pb;P[i,j]=p*(P[i+1,j] if not(i+1==to and j==to-1) else deuce)+(1-p)*(P[i,j+1] if not(j+1==to and i==to-1) else deuce)
  return P[0,0]
class Model:
  def __init__(s,base,sig,last_tb10=False):
    s.base,s.sig=base,sig;pa=np.clip(base+G/2,.02,.98);pb=np.clip(base-G/2,.02,.98);s.ha,s.hb=game(pa),game(pb);s.tA=tie(pa,pb);s.tB=1-tie(pb,pa)     # A wins tiebreak when A / B serves first
    s.V={};s.F={}
    for first in(0,1):s._set(first)
    s.S=(s.V[0][0,0]+s.V[1][0,0])/2;s.M={(2,0):np.ones(K),(2,1):np.ones(K),(0,2):np.zeros(K),(1,2):np.zeros(K)};s.M[1,1]=s.S;s.M[1,0]=s.S+(1-s.S)*s.M[1,1];s.M[0,1]=s.S*s.M[1,1];s.M[0,0]=s.S*s.M[1,0]+(1-s.S)*s.M[0,1]
    mu=np.linspace(-.22,.22,177);s.mu=mu;s.pr=np.exp(-.5*((G[None]-mu[:,None])/sig)**2);s.pr/=s.pr.sum(1,keepdims=True);s.pm=s.pr@s.M[0,0]
  def _set(s,first):
    V=np.zeros((8,8,K));F=np.zeros((8,8,K));end=lambda a,b:(max(a,b)==6 and abs(a-b)>=2) or max(a,b)==7
    for a in range(7,-1,-1):
      for b in range(7,-1,-1):
        if end(a,b):V[a,b]=a>b;continue
        if a==7 or b==7:continue
        if a==6 and b==6:V[a,b]=s.tA if first==0 else s.tB;continue
        srvA=((a+b)%2==0)==(first==0);p=s.ha if srvA else 1-s.hb;V[a,b]=p*V[a+1,b]+(1-p)*V[a,b+1]
    F[0,0]=1
    for n in range(0,13):
      for a in range(0,7):
        b=n-a
        if b<0 or b>6 or end(a,b):continue
        if a==6 and b==6:t=s.tA if first==0 else s.tB;F[7,6]+=F[6,6]*t;F[6,7]+=F[6,6]*(1-t);continue
        srvA=((a+b)%2==0)==(first==0);p=s.ha if srvA else 1-s.hb;F[a+1,b]+=F[a,b]*p;F[a,b+1]+=F[a,b]*(1-p)
    s.V[first],s.F[first]=V,F
  def prior(s,p):
    i=np.interp(p,s.pm,np.arange(len(s.mu)));j=int(min(i,len(s.mu)-2));w=i-j;return s.pr[j]*(1-w)+s.pr[j+1]*w
  def like(s,a,b):return (s.F[0][a,b]+s.F[1][a,b])/2
  def post(s,p,sets,cur=(0,0)):
    w=s.prior(p).copy()
    for a,b in sets:w=w*s.like(a,b)
    if cur!=(0,0):w=w*s.like(*cur)
    return w/w.sum()
  def chance(s,p,sets,cur=(0,0),server=None):
    """A's chance to win the match. sets = finished sets, cur = games in this set, server 0/1 if known."""
    w=s.post(p,sets,cur);sa=sum(a>b for a,b in sets);sb=len(sets)-sa
    if sa==2 or sb==2:return float(sa==2)
    n=sum(cur);f=(0,1) if server is None else ((server if n%2==0 else 1-server),)
    v=sum(s.V[i][cur] for i in f)/len(f);return float((w*(v*s.M[sa+1,sb]+(1-v)*s.M[sa,sb+1])).sum())
  def set_chance(s,p,sets,cur=(0,0),server=None):
    w=s.post(p,sets,cur);n=sum(cur);f=(0,1) if server is None else ((server if n%2==0 else 1-server),);return float((w*sum(s.V[i][cur] for i in f)/len(f)).sum())
