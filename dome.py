import numpy as np, trimesh, manifold3d as m3d
IN=25.4
R=3.5/2*IN                 # dome outer radius
REC_D=(3.375+0.02)*IN      # pocket that the PCB drops into
REC_H=3.4                  # PCB 1.6 + LED 1.6 + 0.2 clearance
LED=0.188*IN+0.4           # channel inlet (LED + clearance)
WALL=1.6                   # min wall between windows on the dome surface
THMAX=70.0                 # polar angle of outer ring windows
rings=[(1,0.0),(8,0.478),(12,0.814),(16,1.183),(24,1.54)]
rmax=1.54

def man(tm): return m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(tm.vertices,np.float32),tri_verts=np.asarray(tm.faces,np.uint32)))

# LED list and surface target directions
L=[]
for n,r in rings:
    t=np.radians(THMAX*r/rmax)
    for i in range(n):
        ph=2*np.pi*i/n; L.append((n,r,t,ph))
N=np.array([[np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)] for _,_,t,p in L])
ang=np.arccos(np.clip(N@N.T,-1,1)); np.fill_diagonal(ang,9)
rad=(R*ang.min(1))/2-WALL/2        # window radius on dome surface
chans=[]; info={}
for k,(n,r,t,ph) in enumerate(L):
    er=np.array([np.cos(ph),np.sin(ph),0]); et=np.array([-np.sin(ph),np.cos(ph),0])
    p0=np.array([0,0,REC_H])+er*r*IN
    base=[p0+a*er*LED/2+b*et*LED/2+dz*np.array([0,0,1]) for a in(-1,1) for b in(-1,1) for dz in(-0.3,0.6)]
    n_=N[k]; u=np.cross(n_,[0.3,0.5,0.8]); u/=np.linalg.norm(u); v=np.cross(n_,u)
    top=[n_*(R+1.5)+rad[k]*(np.cos(q)*u+np.sin(q)*v) for q in np.linspace(0,2*np.pi,48,endpoint=False)]
    chans.append(trimesh.convex.convex_hull(np.array(base+top)))
    info[n]=(n,r,round(np.degrees(t),1),round(2*rad[k],2))
info=info.values()
for x in info: print("ring n=%d r=%.3fin theta=%.1fdeg window dia %.2f mm"%x)

# check channels don't merge (need >= ~1mm walls)
ms=[man(c) for c in chans]
bad=0
for i in range(len(ms)):
    for j in range(i+1,len(ms)):
        d=chans[i].bounds; e=chans[j].bounds
        if np.any(d[1]+1<e[0]) or np.any(e[1]+1<d[0]): continue
        if (ms[i]^ms[j]).volume()>1e-6: bad+=1
print("overlapping channel pairs:",bad)
from scipy.spatial import cKDTree
pts=[c.sample(6000) for c in chans]; mind=1e9
for i in range(len(chans)):
    for j in range(i+1,len(chans)):
        if np.linalg.norm(chans[i].centroid-chans[j].centroid)>25: continue
        d=cKDTree(pts[j]).query(pts[i])[0].min(); mind=min(mind,d)
print("min wall between channels ~%.2f mm"%mind)

sph=m3d.Manifold.sphere(R,192)
dome=sph^m3d.Manifold.cube([3*R,3*R,R+1]).translate([-1.5*R,-1.5*R,0])
dome=dome-m3d.Manifold.cylinder(REC_H,REC_D/2,REC_D/2,256).translate([0,0,-0.01])
dome=dome-m3d.Manifold.cube([2.0,1.5,REC_H+1.5]).translate([R-1.2,-0.75,-0.5])   # 0-degree index notch on rim
for c in ms: dome=dome-c
mesh=dome.to_mesh()
tm=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
print("watertight",tm.is_watertight,"vol cm3",round(tm.volume/1000,1),"bounds",tm.bounds.round(2))
tm.export("LED_dome_61.stl")