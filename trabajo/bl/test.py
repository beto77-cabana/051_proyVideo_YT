import bpy,sys,time,os,math,json
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
p=os.path.abspath('../../kit/02_Esclusa/Esclusa.blend');bpy.ops.wm.open_mainfile(filepath=p);s=bpy.context.scene;s.cycles.samples=int(os.environ.get('SAMPLES',3));s.render.resolution_percentage=int(os.environ.get('RATIO',60));s.render.threads_mode='FIXED';s.render.threads=2;s.render.use_persistent_data=True;s.cycles.use_denoising=True;start=time.monotonic()
for i,c in enumerate([o for o in s.objects if o.type=='CAMERA']):print('c',i,c.name)
if '--b' in sys.argv:s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('B'))
loc=[]
for xyz in [(7.42,-2.33,.7),(7.42,-2.33,-.573),(5.42,-2.33,-.573)]+[(x,-2.32,z) for x in [4.45,2.21,0,-2.21,-4.45] for z in [-.573,.125]]:
 pt=world_to_camera_view(s,s.camera,Vector(xyz));loc.append([round(pt.x,6),round(1-pt.y,6)])
print('locals',loc);json.dump(loc,open('valve'+s.camera.name[:1]+'.json','w'))
for arg in sys.argv[1:]:
 if arg.startswith('--'):continue
 for i in ([int(arg)] if ':' not in arg else range(*[int(v)for v in arg.split(':')])):
  s.frame_set(i);name=os.environ.get('PREF','test')+s.camera.name[:1]+str(i).zfill(4)+'.png';s.render.filepath=os.path.abspath('png/'+name);bpy.ops.render.render(write_still=True);print('done',name,round(time.monotonic()-start,1),flush=True)
