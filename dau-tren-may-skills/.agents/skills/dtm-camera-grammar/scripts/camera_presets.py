"""Local +Z up, front -Y. Anchor is actor foot origin. Lens mm, portrait AUTO 36 mm."""
from math import sin,cos,pi
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def lerp(a,b,u):return tuple(x+(y-x)*u for x,y in zip(a,b))
def orbit(t,face=(.025,-.617,3.9)):
    turn=ease((t-1.21)/1.24);down=ease((t-.56)/.95);push=ease((t-2.71)/.83)
    a=pi*turn;r=7.9-1.24*ease(t/1.42)-1.14*turn
    p=(r*sin(a),r*cos(a),4.1-3.45*down+.89*turn)
    q=(0,0,4.63-2.5*down+.85*turn+.41*ease((t-2.29)/.52))
    return lerp(p,(face[0],face[1]-1.17,face[2]+.285),push),lerp(q,face,push),34+5*turn+7*push
SHOTS=['hero','reveal','crash','whip','bullet','fpv','dolly_zoom','snorri']
def shot(name,u):
    v=ease(u)
    if name=='hero':return (1.9-v,-9+2*v,.58),(0,0,2.48),33
    if name=='reveal':return (-3+4*v,-8,3),(0,0,2.65),38
    if name=='crash':return (0,-6,3.84),(0,0,3.4+.38*ease((u-.4)/.14)),31+41*ease((u-.4)/.14)
    if name=='whip':return (0,-9,3.4),(-5+5*ease((u-.22)/.23),0,3.3),38
    if name=='bullet':
        a=2.2*(v-.5)
        return (11*sin(a),-11*cos(a),2.4),(0,0,3.05),41
    if name=='fpv':return (1.4*(1-v),-16+10*v,2.1+1.5*v),(0,0,3.26),30
    if name=='dolly_zoom':
        d=10-6*v
        return (0,-d-.6,3.85),(0,0,3.85),d*7.6
    if name=='snorri':return (0,-4.35,3.75),(0,0,3.43),30
    raise KeyError(name)
