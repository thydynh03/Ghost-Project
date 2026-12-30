"""Town of Rules • R6. Units seconds, degrees, Blender units. Negative local Y is forward."""
from math import sin,cos,pi
from dataclasses import dataclass,fields
@dataclass
class Pose:
    height:float=0
    lean:float=0
    roll:float=0
    nod:float=0
    tilt:float=0
    gaze:float=0
    left:float=-6
    right:float=-6
    openL:float=2
    openR:float=2
    hipL:float=0
    hipR:float=0
    face:int=12
P=Pose
def mix(a,b,u):
    u=max(0,min(1,u));u=u*u*(3-2*u)
    return P(**{f.name:(getattr(a,f.name)+(getattr(b,f.name)-getattr(a,f.name))*u if f.name!='face' else (a.face if u<.45 else b.face)) for f in fields(P)})
def track(t,points):
    for (a,x),(b,y) in zip(points,points[1:]):
        if t<=b:return mix(x,y,(t-a)/(b-a))
    return points[-1][1]
def gait(t,period,angle,arms,lift,lean,face):
    u=2*pi*t/period
    leg=angle*cos(u)
    return P(lift*sin(u)**2,lean,2.7*cos(u),-lean*.7+2*sin(2*u),-2*cos(u),3*sin(u),-10-arms*cos(u-.21),-10+arms*cos(u-.21),8,8,leg,-leg,face)
GAITS={'walk':(.84,22,24,.035,3,12),'run':(.52,39,54,.16,12,18),'panic':(.44,46,73,.21,17,4),'skip':(.66,33,58,.34,6,0)}
KEYS={
'jump':[(0,P()),(.13,P(-.08,14,0,6,0,0,32,32,7,7,-10,10,18)),(.23,P(0,-4,0,-10,0,0,-86,-86,22,22,6,-6,0)),(.51,P(.94,-8,-5,0,6,0,-154,-142,25,28,-39,40,0)),(.79,P(0,6,0,0,0,0,-45,-38,27,27,4,-4,10)),(.87,P(-.06,16,0,8,0,0,16,20,10,10,-9,9,10)),(1.1,P(face=10))],
'brake':[(0,P(.08,11,0,0,0,0,36,-65,8,8,-31,26,4)),(.15,P(.02,-19,6,7,-8,0,-89,-95,20,32,-30,14,3)),(.36,P(0,9,-3,12,3,0,-31,-26,9,10,0,0,3)),(.65,P(face=13))],
'startle':[(0,P()),(.085,P(0,7,0,4,0,0,0,0,0,0,0,0,13)),(.22,P(.27,-12,5,-9,-8,0,-96,-113,23,34,23,-16,3)),(.37,P(0,8,0,6,0,0,-49,-58,12,12,0,0,4)),(.68,P(nod=-5,face=14))],
'double_take':[(0,P(gaze=-25)),(.14,P(gaze=17,face=1)),(.31,P(gaze=-10,face=1)),(.45,P(0,-6,5,-8,-9,38,-30,-24,7,12,0,0,3)),(.87,P(tilt=-10,gaze=30,face=3))],
'laugh':[(0,P(face=0)),(.2,P(0,15,5,7,-9,0,-70,-50,4,7,0,0,17)),(.38,P(.03,1,0,-10,5,0,-46,-31,6,9,0,0,17)),(.55,P(0,16,-3,3,0,0,-61,-38,6,6,0,0,17)),(.91,P(face=0))],
'shy':[(0,P(face=8)),(.3,P(0,3,-3,15,-12,-23,-12,-153,3,17,0,0,9)),(.65,P(0,3,-3,15,-8,-30,-12,-140,3,16,0,0,9)),(1,P(tilt=4,face=8))],
'stomp':[(0,P(face=18)),(.22,P(.1,-4,3,0,0,0,-55,18,10,11,-35,0,19)),(.35,P(0,8,0,9,0,0,4,-34,8,6,0,0,19)),(.7,P(face=19))],
'flinch':[(0,P()),(.16,P(0,-9,-6,17,8,-21,-110,-98,8,9,12,-14,15)),(.63,P(0,-5,1,8,-5,14,-68,-82,3,6,0,0,14))],
'cheer':[(0,P()),(.19,P(0,5,0,10,0,0,10,10,19,19,0,0,18)),(.43,P(.48,-5,5,-10,-4,0,-151,-152,15,22,-17,32,0)),(.68,P(0,4,0,0,4,0,-128,-147,18,27,0,0,0)),(1,P(face=10))],
'trip':[(0,P()),(.24,P(.02,18,8,5,0,0,-85,47,22,26,-18,24,4)),(.43,P(.03,-14,-5,4,0,0,20,-115,26,23,20,-32,6)),(.72,P(0,12,4,9,8,0,-87,-94,14,14,0,0,7)),(1.14,P(face=8))],
'fall':[(0,P()),(.18,P(.1,-12,4,0,0,0,-67,-48,20,20,-34,20,3)),(.46,P(0,-86,0,4,0,0,-29,-34,14,14,-17,-22,6)),(.61,P(0,-78,0,8,0,0,-10,-9,5,7,0,0,7)),(.86,P(0,-90,0,4,0,0,0,0,4,4,0,0,7))],
'wave':[(0,P()),(.26,P(right=-138,openR=16,tilt=7,face=0)),(.45,P(right=-155,openR=33,face=0)),(.62,P(right=-133,openR=14,face=0)),(.95,P(face=0))],
'offer':[(0,P()),(.29,P(nod=14,right=-67,tilt=-4,face=0)),(.54,P(lean=5,right=-93,tilt=7,face=17)),(1,P(lean=5,right=-93,tilt=7,face=17))]}
def sample(name,t):
    if name in GAITS:return gait(t,*GAITS[name])
    p=track(t,KEYS[name])
    if name in ('jump','cheer'):
        a,b,h=(.23,.79,.94) if name=='jump' else (.19,.68,.48)
        if a<=t<=b:
            u=(t-a)/(b-a);p.height=4*h*u*(1-u)
    return p
def contacts(name,duration):
    if name in GAITS:
        step=GAITS[name][0]/2
        return [i*step for i in range(1,int(duration/step)+1)]
    return {'jump':[.79],'cheer':[.68],'stomp':[.35],'fall':[.46],'brake':[.15]}.get(name,[])
