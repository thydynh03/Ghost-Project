"""Review 60 Hz JSON lines. Each line contains frame, optional planted ({foot: [x,y,z]}), grip_error, min_z, and visible_faces."""
import json,sys,math
def inspect(rows,tol=.045):
    issues=[];anchors={};prev=None
    for row in rows:
        f=row['frame']
        if prev!=None and f!=prev+1:issues.append((f,'gap'))
        prev=f
        if row.get('visible_faces',1)!=1:issues.append((f,'face'))
        if row.get('min_z',0)<-tol:issues.append((f,'floor'))
        if row.get('grip_error',0)>tol:issues.append((f,'wrist'))
        planted=row.get('planted',{})
        anchors={k:anchors.get(k,p) for k,p in planted.items()}
        for k,p in planted.items():
            if math.dist(p,anchors[k])>tol:issues.append((f,'slip '+k))
    if prev is None:raise ValueError('empty take')
    return issues
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig') as src:issues=inspect(map(json.loads,src))
    print(len(issues),issues[:20]);sys.exit(bool(issues))
