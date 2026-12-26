import bpy as b, math, sys, os, json
from math import sin,cos,pi
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
preview='--preview-cpu' in args
out=root/('preview' if preview else 'gpu')
out.mkdir(exist_ok=True)
def gpu():
 p=b.context.preferences.addons['cycles'].preferences
 for api in ('OPTIX','CUDA'):
  try:
   p.compute_device_type=api
   p.refresh_devices()
   for d in p.devices:d.use=d.type==api
   if any(d.use for d in p.devices):break
  except:pass
 else:raise RuntimeError('No OptiX/CUDA GPU. CPU fallback disabled.')
 print('Rendering on',api,[d.name for d in p.devices if d.use])
def color(h):return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,)
def finish(h,r=0):
 o=b.context.object
 if r:
  m=o.modifiers.new('Round','BEVEL');m.width=r;m.segments=5
  o.modifiers.new('Normals','WEIGHTED_NORMAL')
 mat=b.data.materials.get(h)
 if not mat:
  mat=b.data.materials.new(h);mat.diffuse_color=color(h);mat.use_nodes=True
  bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=color(h);bs.inputs['Roughness'].default_value=.38
 o.data.materials.append(mat)
 return o
def cube(x,y,z,a,d,c,h,r=.05):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object;o.dimensions=(a,d,c);b.ops.object.transform_apply(location=False,rotation=False,scale=True);return finish(h,r)
def ball(x,y,z,a,d,c,h):
 b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,location=(x,y,z));o=finish(h);o.scale=(a,d,c)
 for f in o.data.polygons:f.use_smooth=True
 return o
def tube(x,y,z,r,h,col,top=None,bev=.025):
 b.ops.mesh.primitive_cone_add(vertices=96,radius1=r,radius2=r if top is None else top,depth=h,location=(x,y,z));return finish(col,bev)
def ring(x,y,z,r,t,h):
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=72,minor_segments=20,location=(x,y,z));o=finish(h)
 for f in o.data.polygons:f.use_smooth=True
 return o
red='E74535';green='52A543';teal='058C8C';blue='327BC4';white='FFF8E8';wood='BB6336';light='E8A15C';dark='213849';yellow='FFC136';pink='F47D96'
def model(i):
 if i in (19,50):
  a=i==19
  o=ball(0,0,.81,.88,.88,.83,red if a else 'FF8C0D')
  if a:
   for v in o.data.vertices:
    z=v.co.z;v.co.x*=1+.14*z;v.co.y*=1+.14*z;v.co.z-=.23*max(z,0)**15
  tube(0,0,1.68,.052,.56 if a else .23,'6F3820').rotation_euler.y=.22
  l=ball(.39,0,1.86,.45,.205,.064,green);l.rotation_euler=(.3,-.48,.1)
 if i in (13,56):
  tube(0,0,.075,1.06,.15,white,1.14,.065)
  ring(0,0,.15,.97,.023,teal)
  h=teal if i==13 else 'E85E44'
  tube(0,0,.60,.48,.89,h,.72,.061)
  ring(0,0,1.033,.68,.049,h)
  tube(0,0,1.055,.639,.018,'462317' if i==13 else 'F5BAA0',bev=.006)
  ring(.73,0,.67,.324,.084,h).rotation_euler.x=pi/2
  if i==13:
   for x,y in [(.91,-.76),(1.19,-.46)]:
    ball(x,y,.086,.165,.108,.086,'6D3624')
    ball(x,y,.167,.112,.015,.007,'35180F')
 if i==15:
  tube(0,0,.77,.625,1.54,white,bev=.1)
  tube(0,0,1.65,.62,.44,white,.337,.06)
  tube(0,0,2,.335,.39,white)
  tube(0,0,2.25,.39,.2,blue)
  tube(0,0,.86,.63,.74,blue)
  ball(.24,-.58,.87,.185,.053,.23,white).rotation_euler.z=.4
 if i==16:
  o=ball(0,0,.49,1.31,.76,.675,'CC6825')
  for v in o.data.vertices:v.co.z=max(-.72,v.co.z)
  for x in (-.7,-.24,.24,.7):
   stripe=ball(x,0,1.15-.21*x*x,.082,.48,.045,'FFE2A1');stripe.rotation_euler=(0,.42*x,-.39)
 if i==17:
  o=cube(0,0,.5,2,1.4,1,'FFB812',.065)
  for v in o.data.vertices:
   if v.co.x<0:v.co.y*=.18
  for x,y,r in [(.5,.2,.24),(-.39,0,.14),(.32,-.23,.12),(.8,-.4,.09)]:
   ball(x,y,1,r,r,.012,'CF7412')
  for y,z,r in [(-.31,.64,.19),(.17,.33,.2),(.35,.8,.09)]:ball(1,y,z,.012,r,r,'CF7412')
 if i==18:
  tube(0,0,.09,1,.18,teal,1.12,.07)
  for x,y,h in [(-.43,.05,'D88B54'),(.36,.15,white)]:
   o=ball(x,y,.81,.465,.465,.66,h)
   for v in o.data.vertices:v.co.x*=1-.15*v.co.z;v.co.y*=1-.15*v.co.z
 if i==20:
  cube(0,0,.8,2,1.75,1.6,'FFE1A8')
  b.ops.mesh.primitive_cone_add(vertices=4,radius1=1.39,radius2=1.39,depth=1.74,location=(0,0,1.5),rotation=(pi/2,0,0))
  o=finish('FFE1A8');o.scale.y=.57
  for s in (-1,1):
   cube(s*.57,0,1.91,1.53,2.12,.16,red).rotation_euler.y=s*.634
   cube(.47*s,-.9,.95,.46,.085,.51,white)
   cube(.47*s,-.955,.95,.36,.045,.41,'4595AF')
   cube(.47*s,-.983,.95,.036,.03,.43,white)
  cube(0,-.927,.48,.46,.15,.96,teal);ball(.145,-1.02,.47,.045,.04,.045,yellow)
  cube(.71,.42,2.18,.32,.32,.75,wood)
  cube(1,0,.91,.08,.75,.66,white);cube(1.05,0,.91,.04,.63,.54,'4595AF')
 if i in (23,24,25):
  a,d,z={23:(1.25,.76,1.4),24:(.72,.68,1.08),25:(1.05,1.55,.47)}[i]
  for x in (-a+.15,a-.15):
   for y in (-d+.15,d-.15):cube(x,y,z/2,.165,.165,z,wood)
  cube(0,0,z,a*2,d*2,.21,light if i!=24 else teal,.082)
  if i==24:
   for x in (-.56,.56):cube(x,.55,1.75,.165,.17,1.4,wood)
   for k in (1.76,2.26):cube(0,.52,k,1.45,.21,.37,teal,.09)
  if i==25:
   cube(0,1.48,1.01,2.1,.19,1.35,wood,.09)
   cube(0,0,.76,2,2.9,.41,white,.17)
   cube(0,-.54,.916,2.08,1.92,.34,blue,.15)
   cube(0,.25,1.06,2.11,.34,.18,'69CCD2',.08)
   for x in (-.47,.47):cube(x,.95,1.086,.86,.686,.251,white,.121)
 if i==52:
  tube(0,0,.07,1.16,.14,teal,bev=.055)
  for j,h in enumerate([light,pink,white,light,white]):tube(0,0,.25+j*.21,.98,.226,h,bev=.042)
  for j in range(10):
   t=j*pi/5;ball(.77*cos(t),.77*sin(t),1.23,.141,.141,.132,red)
  tube(0,0,1.53,.07,.75,teal);ball(0,0,2.06,.089,.089,.156,'FF8A00')
 if i==53:
  tube(0,0,.79,.035,1.58,'DB8D36',.58)
  for j in range(7):ring(0,0,.39+j*.185,.15+j*.064,.021,'FFB856')
  ball(0,0,1.93,.74,.74,.66,pink)
  for j in range(10):
   t=j*pi/5;ball(.55*cos(t),.55*sin(t),1.62,.165,.165,.16,pink)
  ball(0,0,2.58,.187,.187,.182,red)
 if i==79:
  tube(0,0,.083,.51,.166,dark);tube(0,0,.51,.104,.96,dark)
  cube(0,0,2.05,.92,.59,2.36,dark,.15)
  for j,h in enumerate([green,yellow,red]):
   ring(0,-.313,1.35+.7*j,.297,.044,'101E2A').rotation_euler.x=pi/2
   ball(0,-.32,1.35+.7*j,.27,.12,.27,h)
 if i==111:
  for z in (.105,.65):cube(0,0,z,1.89,2.44,.13,teal)
  cube(0,0,.377,1.76,2.31,.46,white)
  cube(-.89,0,.377,.18,2.44,.664,teal)
  cube(.31,-.85,.18,.22,1.16,.032,red)
  for y in (.78,.65):cube(0,y,.718,1.84,.045,.014,yellow)
  cube(0,0,.725,.96,.46,.025,white)
def aim(o,target):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for card in json.loads((root/'manifest.json').read_text(encoding='utf8')):
 i=card['id']
 if "--cups" in args and i not in (13,56):continue
 b.ops.wm.read_factory_settings(use_empty=True)
 if not preview:gpu()
 b.context.preferences.filepaths.save_version=0;s=b.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU' if preview else 'GPU'
 s.cycles.samples=32 if preview else 72;s.cycles.use_denoising=not preview;s.cycles.max_bounces=4
 s.render.resolution_x=s.render.resolution_y=480 if preview else 1024;s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.world=b.data.worlds.new('Studio');s.world.color=(.5,.53,.58)
 model(i);b.context.view_layer.update()
 points=[o.matrix_world@Vector(v) for o in s.objects for v in o.bound_box]
 target=Vector((0,0,max(p.z for p in points)*.48))
 b.ops.object.camera_add(location=target+Vector((3.7,-8,5 if i!=111 else 9)));cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';aim(cam,target);b.context.view_layer.update()
 verts=[cam.matrix_world.inverted()@o.matrix_world@v.co for o in s.objects if o.type=='MESH' for v in o.data.vertices]
 ranges=[(min(p[j] for p in verts),max(p[j] for p in verts)) for j in (0,1)]
 cam.data.ortho_scale=max(z-a for a,z in ranges)*1.31
 cam.location+=cam.rotation_euler.to_matrix()@Vector([sum(x)*.5 for x in ranges]+[0])
 b.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.005));finish('D8EFE9')
 for loc,power,size in [((-3,-4,6),545,4),((4,1,5),315,3),((0,4,4),200,3)]:
  b.ops.object.light_add(type='AREA',location=loc);l=b.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;aim(l,target)
 filename=str(out/card['slug'])
 s.render.filepath="//"+card["slug"]+".png"
 if '--blend' in args:b.ops.wm.save_as_mainfile(filepath=filename+'.blend',compress=True)
 s.render.filepath=filename+'.png';b.ops.render.render(write_still=True)
