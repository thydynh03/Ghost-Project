"""Blender 4.5, procedural rehearsal set, no linked assets."""
import sys, math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector
from plan import *
from actions import P, mix
from camera_presets import ease
out=Path(sys.argv[-2])
cfg=read(out/'plan.json')
fps=cfg['fps']
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
r=s.render
r.resolution_x=cfg['width']
r.resolution_y=cfg['height']
r.resolution_percentage=100
r.fps=fps
r.fps_base=1
r.use_motion_blur=False
r.filepath=str(out/'######')
r.image_settings.file_format='PNG'
r.image_settings.color_mode='RGB'
if fps==12:
    r.engine='BLENDER_WORKBENCH'
    s.display.shading.color_type='MATERIAL'
    s.display.shading.show_cavity=True
    s.display.render_aa='FXAA'
else:
    r.engine='BLENDER_EEVEE_NEXT'
    s.eevee.taa_render_samples=6
s.world=bpy.data.worlds.new('Twilight')
s.world.color=(.12,.19,.31)
bpy.ops.object.camera_add()
cam=s.camera=bpy.context.object
for pos,energy,color in [((-4,-5,8),950,(1,.78,.56)),((4,2,6),1050,(.45,.69,1))]:
    bpy.ops.object.light_add(type='AREA',location=pos)
    light=bpy.context.object
    light.data.energy=energy
    light.data.color=color
    light.data.size=5
    light.rotation_euler=(Vector((0,0,2))-light.location).to_track_quat('-Z','Y').to_euler()
ink='101426'
cream='fff1ce'
red='e52e39'
hair='382025'
gold='ffb836'
skin='edac77'
blue='16486b'
mats={}
def add(parent,pos,col=None):
    o=bpy.context.object
    o.parent=parent
    o.location=pos
    if col:
        if col not in mats:
            m=bpy.data.materials.new(col)
            m.diffuse_color=tuple((int(col[j:j+2],16)/255)**2.2 for j in (0,2,4))+(1,)
            mats[col]=m
        o.data.materials.append(mats[col])
    return o
def pivot(parent=None,pos=(0,0,0)):
    bpy.ops.object.empty_add()
    return add(parent,pos)
def box(parent,pos,size,col):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o=add(parent,pos,col)
    o.dimensions=size
    if min(size)>.09:
        mod=o.modifiers.new('Edges','BEVEL')
        mod.width=.045
        mod.segments=3
    return o
def dot(parent,pos,size,col):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1)
    o=add(parent,pos,col)
    o.scale=size
    return o
def label(parent,pos,value,size,col):
    bpy.ops.object.text_add()
    o=add(parent,pos,col)
    o.rotation_euler.x=math.pi/2
    o.data.body=value
    o.data.align_x='CENTER'
    o.data.align_y='CENTER'
    o.data.size=size
def key(o,path,value):
    setattr(o,path,value)
    o.keyframe_insert(data_path=path,frame=f)
def actor(girl,face,npc=False):
    root=pivot()
    suit='15978a' if npc else '96475f' if girl else blue
    box(root,(0,0,2.25),(1.58,.87,1.58),suit)
    box(root,(0,-.45,2.24),(.09,.06,1.46),cream)
    box(root,(0,0,2.98),(1.74,1,.26),red if girl else ink)
    head=pivot(root,(0,0,3.85))
    box(head,(0,0,0),(1.64,1.26,1.52),skin)
    box(head,(0,0,.67),(1.73,1.35,.39),'ffe2a7' if girl else hair)
    # Mouth curvature, eyelid height, brow slope, pupil offset and open jaw.
    curve,eye,slope,dx,jaw=[
        (.12,.14,.28,.04,0),(-.03,.11,-.33,.08,0),(-.11,.06,-.41,0,.04),
        (0,.23,0,0,.09),(-.06,.22,-.38,0,.19),(0,.05,-.5,0,.25),
        (.03,.11,.15,-.08,.04),(-.07,.13,.25,.08,.06),(.09,.05,-.23,0,0),
        (.08,.11,-.3,.07,0),(.13,.03,0,0,0),(-.15,.18,-.52,0,.06),
        (.04,.15,0,0,0),(-.02,.2,.12,-.04,.035),(-.04,.16,-.32,0,.035),
        (-.08,.04,.21,-.06,0),(0,.08,0,0,0),(.15,.09,.38,.06,0),
        (-.03,.13,.55,0,0),(0,.09,.42,0,.06)][face]
    arms=[];legs=[]
    for sign in (-1,1):
        if girl:
            dot(head,(sign*.86,.04,-.31),(.32,.48,1.07),'ffe2a7')
            box(head,(sign*.92,-.38,.24),(.36,.23,.2),'ad64ca')
        else:
            for z in (.32,.4):box(head,(sign*.827,0,z),(.02,1,.035),cream)
        x=sign*.34
        dot(head,(x,-.64,.04),(.19,.026,eye),cream)
        dot(head,(x+dx,-.67,.04),(.093,.023,eye*.89),ink)
        dot(head,(x+dx-.03,-.697,.04+eye*.38),(.027,.012,.022),cream)
        box(head,(x,-.657,.34),(.34,.035,.056),ink).rotation_euler.y=-sign*slope
        arm=pivot(root,(sign*1.13,0,2.89));arms.append(arm)
        box(arm,(0,0,-.52),(.64,.82,1.35),suit)
        box(arm,(0,0,-1.39),(.6,.74,.51),skin)
        leg=pivot(root,(sign*.4,0,1.51));legs.append(leg)
        box(leg,(0,0,-.61),(.75,.79,1.29),ink)
        box(leg,(0,-.08,-1.36),(.76,.96,.30),cream)
    if jaw:dot(head,(0,-.658,-.33),(.17,.025,jaw),ink)
    else:
        for i in range(-12,13):
            dot(head,(i*.019,-.65,-.36+curve*(i/12)**2),(.027,.018,.024),ink)
    return root,head,arms,legs

def move(rig,p,x,y,yaw=0):
    root,head,arms,legs=rig
    def rot(o,*v):key(o,'rotation_euler',tuple(map(math.radians,v)))
    rot(root,p.lean,p.roll,yaw)
    rot(head,p.nod,p.tilt,p.gaze)
    corners=[]
    for i,(a,l,angle,spread,stride) in enumerate(zip(arms,legs,[p.left,p.right],[p.openL,p.openR],[p.hipL,p.hipR])):
        rot(a,angle,(1-2*i)*spread,0)
        rot(l,stride,0,0)
        for xx in (-.38,.38):
            for yy in (-.56,.4):
                v=l.location+l.rotation_euler.to_matrix()@Vector((xx,yy,-1.51))
                corners.append((root.rotation_euler.to_matrix()@v).z)
    correction=root.rotation_euler.to_matrix()@Vector((0,0,1.6))
    key(root,'location',(x-correction.x,y-correction.y,p.height-min(corners)+.003))

def stage(bg):
    night=bg=='night'
    box(None,(0,0,-.1),(80,80,.2),'202d49' if night else '757d8f')
    if bg=='studio':return
    if bg=='room':
        box(None,(0,5,4),(32,.3,12),'644344')
        box(None,(2,4.7,3),(4,.16,4),'173456')
        for x in (0,2,4):box(None,(x,4.54,3),(.19,.2,4),cream)
        box(None,(-3,3,1),(3,1.6,2),hair)
        return
    for j in range(-3,4):
        x=j*4.2
        box(None,(x,7,4),(4.1,3,9),'17233d' if night else ('a65545' if j%2 else '477275'))
        for k in range(-1,2):
            for z in (2,6):
                box(None,(x+1.23*k,5.45,z),(.93,.08,2.3),gold if (k+j)%3 else ink)
        for k in range(-3,4):
            box(None,(x+k*.58,5,3.75),(.57,1.6,.44),red if k%2 else cream)
    label(None,(0,5.32,4.49),'20:00' if night else 'K E O   •   1 7',.7,cream)

for start,n,row in timeline(cfg['rows'],fps):
    before=set(s.objects)
    stage(row['bg'])
    rig=actor(row['actor']=='Red',row['face'])
    if row['npc']!='none':extra=actor(False,12,True)
    if row['prop']=='ledger':
        book=pivot()
        box(book,(0,0,0),(1.6,.24,1.23),hair)
        box(book,(0,-.13,0),(1.45,.04,1.1),cream)
        label(book,(0,-.18,.18),'NOAH',.29,ink)
        label(book,(0,-.18,-.22),'2 VIÊN',.26,red)
    if row['prop']=='candy':
        dot(rig[2][1],(0,-.51,-1.55),(.33,.22,.23),red)
        for j in (-1,1):box(rig[2][1],(.4*j,-.51,-1.55),(.19,.17,.29),cream)
    if row['fx']=='scan':beam=box(None,(0,-1,5),(2.4,.03,.035),'ff263a')
    camera=row['camera']
    if camera=='reveal':box(None,(-1.5,-4,3),(1.83,.4,6),blue)
    if camera=='whip':label(None,(-5,0,3),'!',2,red)
    if camera=='fpv':
        for j in [-1,1]:box(None,(j*2.4,-9,3),(.32,.33,6),gold)
    s.timeline_markers.new(row['name'],frame=start)
    for obj in set(s.objects)-before:
        for f,val in [(start-1,True),(start,False),(start+n,True)]:
            for path in ('hide_render','hide_viewport'):key(obj,path,val)
    name=row['action']
    for j in range(n):
        f=start+j;t=j/fps;u=j/(n-1)
        beat=.5+.5*(2*u-1)**5 if camera=='bullet' else t
        pose=P() if name=='idle' else play(name,beat)
        y=-3*t if camera=='snorri' else 0
        move(rig,pose,0,y)
        if row['npc']!='none':
            k=row['npc'];p=P() if k=='idle' else play(k,max(0,t-.22))
            move(extra,p,(-5+10*u if k in ('walk','panic') else 3),3,90 if k in ('walk','panic') else -25)
        if row['prop']=='ledger':
            hands=[arm.location+arm.rotation_euler.to_matrix()@Vector((0,0,-1.43)) for arm in rig[2]]
            key(book,'rotation_euler',(0,0,-.32*(1-ease(t/.5))))
            key(book,'location',rig[0].location+rig[0].rotation_euler.to_matrix()@((hands[0]+hands[1])*.5)+Vector((0,-.52,-.38)))
        if row['fx']=='scan':key(beam,'location',(0,-1.03,5-5*ease(u)))
        center=rig[0].location+rig[0].rotation_euler.to_matrix()@rig[1].location
        if camera=='orbit':eye,aim,mm=orbit(u*3.5,center+Vector((0,-.69,.04)))
        elif camera=='snorri':eye,aim,mm=center+Vector((0,-4.35,0)),center+Vector((0,0,-.35)),30
        elif camera=='wide':eye,aim,mm=(1,-10,3.2),(0,0,2.52),34
        elif camera=='medium':eye,aim,mm=(0,-7.4,3.3),(0,0,3.12),36
        elif camera=='push':eye,aim,mm=(0,-7+3*ease(u),3.85),center,43
        elif camera=='overhead':eye,aim,mm=(0,-1-6*u,11-7*u),(0,0,3.3),32
        else:eye,aim,mm=shot(camera,u)
        key(cam,'location',eye)
        key(cam,'rotation_euler',(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler())
        key(cam.data,'lens',mm*(.84 if r.resolution_x>r.resolution_y else 1))
s.frame_start=1;s.frame_end=f;s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True)
s.frame_start=int(sys.argv[-1])
bpy.ops.render.render(animation=True)
