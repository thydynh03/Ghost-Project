"""Import to register short R6 beats. Times in seconds. Prop ownership follows the wrist."""
from actions import KEYS, GAITS, sample, P, mix, contacts
from math import sin, pi
beats={}
def add(name,hit,poses):
    assert name not in GAITS and 0<hit<1
    KEYS[name]=[(0,P()),*poses]
    beats[name]=hit
add('promise',.48,[(.19,P(nod=12,lean=6,right=-35)),(.48,P(lean=-6,nod=-10,left=-120,right=-68,openL=17,face=0)),(.69,P(nod=8,left=-119,right=-69,face=0)),(1,P(left=-113,right=-71,face=0))])
add('read_bill',.55,[(.26,P(nod=16,tilt=-9,lean=7,face=8)),(.43,P(nod=16,lean=8,face=8)),(.55,P(.1,-14,6,-6,-9,0,-65,-82,22,24,21,-13,4)),(.8,P(lean=-7,nod=6,left=-38,right=-68,face=13)),(1,P(nod=5,right=-65,face=13))])
add('refund',.52,[(.22,P(nod=18,right=-54,face=8)),(.52,P(lean=10,roll=5,nod=-10,right=-99,left=23,face=1)),(.77,P(lean=7,nod=-5,right=-94,face=1)),(1,P(lean=-5,nod=10,right=-52,face=13))])
add('refuse',.46,[(.22,P(left=-95,right=-94,gaze=-14)),(.46,P(lean=-8,left=-116,right=-116,gaze=24,face=1)),(.69,P(left=-113,right=-111,gaze=-20,face=1)),(1,P(left=-89,right=-90,face=1))])
add('raise_sign',.41,[(.17,P(lean=9,nod=12,left=-33,right=-32)),(.41,P(lean=-5,nod=-11,left=-109,right=-109)),(.58,P(left=-88,right=-88,nod=8)),(1,P(left=-90,right=-90))])
add('stamp',.51,[(.29,P(lean=-5,left=-144,right=-80,nod=-9)),(.51,P(lean=10,left=-51,right=-76,nod=14)),(.61,P(lean=4,left=-68,right=-75,nod=6)),(1,P(left=-55,right=-75,nod=8))])
add('knowingly',.6,[(.23,P(tilt=-9,nod=-8,gaze=-13,face=0)),(.45,P(tilt=-8,nod=-9,gaze=-11,face=0)),(.6,P(nod=17,tilt=-4,face=0)),(1,P(tilt=6,nod=-5,face=0))])
add('shield',.33,[(.14,P(gaze=23,nod=-20,face=13)),(.33,P(lean=14,nod=22,left=-148,right=-133,openL=12,face=4)),(.61,P(lean=10,nod=16,left=-134,right=-121,face=4)),(1,P(lean=5,nod=-11,left=-118,right=-100,face=13))])
add('point_sky',.56,[(.21,P(gaze=19,nod=-12,face=13)),(.56,P(lean=-5,nod=-21,right=-144,openR=14,left=9,face=13)),(.72,P(lean=-3,nod=-17,right=-133,face=13)),(1,P(nod=-16,right=-130,face=13))])
add('pocket_check',.68,[(.25,P(roll=6,nod=24,gaze=18,right=-31,left=13)),(.45,P(roll=6,nod=24,gaze=18,right=-12)),(.68,P(roll=-6,nod=19,gaze=-21,left=-28,face=8)),(1,P(nod=-4,left=-45,right=-39,openL=31,openR=31,face=13))])
add('victory_leap',.5,[(.18,P(lean=15,left=41,right=32)),(.5,P(.96,-9,6,-8,-5,2,-149,-136,26,32,42,-38,0)),(.82,P(lean=14,nod=10,left=-46,right=-53,face=0)),(1,P(lean=-3,left=-21,right=-26,face=0))])
add('shutter_pull',.67,[(.31,P(lean=-7,nod=-19,left=-158,right=-156)),(.46,P(nod=-16,left=-151,right=-151)),(.67,P(lean=14,nod=14,left=-41,right=-42)),(1,P(lean=6,nod=7,left=-35,right=-34))])
def play(name,t):
    p=sample(name,t)
    if name=='victory_leap':
        u=max(0,min(1,(t-.18)/.64))
        p.height=3.84*u*(1-u)
    p.height=max(0,p.height)
    return p
def join(p,name,t,transition=.16):
    return mix(p,play(name,t),t/transition)
if __name__=='__main__':
    import json,dataclasses,math
    catalog={}
    for name in [*GAITS,*KEYS]:
        end=GAITS[name][0]*2 if name in GAITS else KEYS[name][-1][0]
        frames=[play(name,i/60) for i in range(round(end*60)+1)]
        assert all(0<=p.face<20 and p.height>=0 and all(map(math.isfinite,dataclasses.astuple(p))) for p in frames)
        catalog[name]=dict(duration=end,accent=beats.get(name),contacts=[.82] if name=='victory_leap' else contacts(name,end))
    print(json.dumps(catalog,indent=2))
