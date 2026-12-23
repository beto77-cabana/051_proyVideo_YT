"""Un escalón de agua · escena didáctica original para Blender 4.5 LTS.
Ejecutar en un archivo NUEVO: restaura la escena. No intenta simular hidráulica.
Con Blender: blender --background --factory-startup --python crear_esclusa.py -- destino.blend
O: python crear_esclusa.py destino.blend (si se tiene el módulo bpy instalado).
Las cotas de esta maqueta NO son metros. No reproduce una instalación concreta.
"""
import bpy, os, sys, math, random
from mathutils import Vector
from math import radians,cos,sin,pi
from pathlib import Path
# -------------- mandos del ejemplo -------------------------------------------
FPS=30; BAJO=1.02; ALTO=2.52; INICIO=36; FIN=193; DURACION=240
MUESTRAS=16; RATIO=100; S=27  # muestras de Cycles, % de 1920x1080, semilla
# ---------------------------------------------------------------------------
assert 0<BAJO<ALTO<2.83 and 1<INICIO<FIN<DURACION
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.name='Un escalón de agua · Corte'; sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=MUESTRAS;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.use_adaptive_sampling=True
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=RATIO;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath='//fotogramas/esclusa_';sc.render.fps=FPS;sc.frame_start=1;sc.frame_end=DURACION;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25
sc.world=bpy.data.worlds.new('Relleno de cielo');sc.world.color=(.10,.15,.24);sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.11,.17,.26,1);sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.61
rng=random.Random(S);CS={}
def use(name):
 global coll
 if name not in CS:
  c=CS[name]=bpy.data.collections.new(name);sc.collection.children.link(c)
 coll=CS[name]
def add(o,parent=None):
 if coll not in list(o.users_collection):coll.objects.link(o)
 for c in list(o.users_collection):
  if c!=coll:c.objects.unlink(o)
 o.parent=parent;return o
def rgb(col):
 col=col.strip('#');return [((int(col[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4)]+[1.]
def mat(name,col,metal=0,rough=.41,glow=0):
 a=bpy.data.materials.new(name);a.use_nodes=True;a.diffuse_color=rgb(col);p=a.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb(col);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if glow:p.inputs['Emission Color'].default_value=rgb(col);p.inputs['Emission Strength'].default_value=glow
 return a
stone=mat('Hormigón','7b909c');stlt=mat('Canto de hormigón','a9b9bc');black=mat('Neopreno','0d1829');plate=mat('Acero naval','284259',.5);bolt=mat('Aluminio','b5cbd2',.7);rail=mat('Señalización','ff9f31',.24,.38,.13);hull=mat('Obra muerta · petróleo','0d3047',.25);scarlet=mat('Franja de casco','bc402b');ice=mat('Obra viva · pintura','e3edf0');glass=mat('Cristales','0d3756',.37,.16);warm=mat('Puente encendido','ffb84a',.1,.36,2.2);pipe=mat('Aducción · visible en corte','eb811b',.15,.35,.45);water=mat('Agua · convención gráfica','07aaca',.14,.25);foam=mat('Línea de agua','51e7ff',.05,.19,.6)
tree=water.node_tree;n=tree.nodes; coord=n.new('ShaderNodeTexCoord');coord.location=(-800,50);sep=n.new('ShaderNodeSeparateXYZ');sep.location=(-585,90);grad=n.new('ShaderNodeValToRGB');grad.location=(-390,100);grad.color_ramp.elements[0].color=rgb('0a3556');grad.color_ramp.elements[1].color=rgb('25bad8');grad.color_ramp.elements.new(.75).color=rgb('047ea3');tree.links.new(coord.outputs['Generated'],sep.inputs[0]);tree.links.new(sep.outputs['Z'],grad.inputs[0]);p=n.get('Principled BSDF');tree.links.new(grad.outputs[0],p.inputs['Base Color']);tree.links.new(grad.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.27
containers=[mat('Contenedor '+str(i),co,.1,.38) for i,co in enumerate(['D6532C','e5ab36','169599','2a628a','a5bab8','b13c32','0a535e'])]
def root(title,xyz=(0,0,0)):
 o=bpy.data.objects.new(title,None);o.location=xyz;o.empty_display_type='PLAIN_AXES';o.empty_display_size=.25;return add(o)
def finish(o,m,bevel,par):
 add(o,par)
 if m:o.data.materials.append(m)
 if bevel:
  mod=o.modifiers.new('Bisel de reflejo','BEVEL');mod.width=bevel;mod.segments=2;mod.harden_normals=True
 return o
def mesh(name,verts,faces,m,bevel=.02,par=None):
 d=bpy.data.meshes.new(name+' · malla');d.from_pydata(verts,[],faces);d.update();o=bpy.data.objects.new(name,d);return finish(o,m,bevel,par)
def box(name,loc,size,m,bevel=.02,par=None):
 x,y,z=[s/2 for s in size];o=mesh(name,[(-x,-y,-z),(-x,-y,z),(-x,y,-z),(-x,y,z),(x,-y,-z),(x,-y,z),(x,y,-z),(x,y,z)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)],m,min(bevel,*[i*.38 for i in size]),par);o.location=loc;return o
def rod(name,a,b,r,m,par=None,N=12):
 vect=Vector(b)-Vector(a);l=vect.length;V=[(r*cos(2*pi*i/N),r*sin(2*pi*i/N),z)for z in (-.5*l,.5*l)for i in range(N)];F=[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)];o=mesh(name,V,F,m,min(.009,r*.22),par);o.location=(Vector(a)+Vector(b))*.5;o.rotation_euler=vect.to_track_quat('Z','Y').to_euler();return o
def key(o,k,path):o.keyframe_insert(data_path=path,frame=k)
def lift(o):
 for t,v in [(1,BAJO),(INICIO,BAJO),(FIN,ALTO),(DURACION,ALTO)]:o.location.z=v; key(o,t,'location')
 for c in o.animation_data.action.fcurves:
  for pt in c.keyframe_points:pt.interpolation='BEZIER';pt.handle_left_type='AUTO_CLAMPED';pt.handle_right_type='AUTO_CLAMPED'
 return o
use('01   TERRAPLÉN   ·   corte abierto')
box('Losa',(0,.10,-.49),(17.6,4.35,1.0),stone,.095);box('Cimiento',(0,.1,-1.015),(17.23,4.12,.12),plate,.045)
box('Paramento trasero',(0,1.87,1.464),(17.6,.53,3),stone,.035);box('Coronación',(0,1.87,3.002),(17.65,.57,.1),stlt)
for i in range(22):
 x=-8.4+i*.8;box('Junta',(x,1.595,1.51),(.018,.022,2.97),plate,.004)
 if i%2==1:box('Defensa',(x,1.56,2.10),(.102,.095,1.73),plate,.01)
 if i%2==0:rod('Bita',(x,1.74,3.04),(x,1.74,3.18),.075,black);rod('Bita · cabeza',(x,1.74,3.17),(x,1.74,3.21),.095,rail)
for i in range(27):
 x=-8.6+i*.66; rod('Poste',(x,2.01,3.05),(x,2.01,3.285),.012,rail)
for z in [3.18,3.28]:rod('Guardacuerpo',(-8.62,2.01,z),(8.62,2.01,z),.014,rail)
for a in [-1,1]:
 x=a*6.1
 box('Pilar de compuerta',(x,-1.804,1.53),(.82,.49,3.15),stone,.04);box('Remate',(x,-1.804,3.145),(.87,.52,.12),stlt)
 box('Compuerta · sección cerrada',(x,0,1.45),(.28,3.24,2.9),plate)
 for s in [-1,1]:
  for j in range(10):box('Nervio',(x+s*.15,-1.5+j/3,1.45),(.05,.05,2.9),bolt,.005)
  for j in range(3):box('Travesaño',(x+s*.17,0,.22+j*1.25),(.05,3.25,.09),plate,.005)
 box('Paso',(x,0,2.95),(.43,3.3,.13),stlt)
 for j in range(8):rod('Poste de paso',(x,-1.48+j*.43,3.01),(x,-1.48+j*.43,3.25),.014,rail)
 rod('Pasamanos',(x,-1.52,3.25),(x,1.57,3.25),.018,rail)
 # Aparato en coronación
 box('Caja de accionamiento',(x,-1.82,3.315),(.6,.35,.22),plate);box('Baliza',(x,-1.82,3.465),(.45,.24,.07),rail)
 for j in range(16):box('Regla de nivel',(x,-2.055,.31+j*.164),(.34 if j%5==0 else .15,.025,.027),ice,.003)
use('02   CÁMARA   ·   agua animada')
for x,h,name in [(-7.535,BAJO,'Nivel inferior'),(7.535,ALTO,'Nivel superior')]:
 box(name,(x,0,h/2),(2.53,3.15,h),water,.015);box('Cota fija',(x,-1.575,h-.013),(2.53,.024,.033),foam)
vol=box('02 · VOLUMEN  |  base fija',(0,0,BAJO/2),(11.84,3.14,1),water,.01)
for t,val in [(1,BAJO),(INICIO,BAJO),(FIN,ALTO),(DURACION,ALTO)]:
 vol.location.z=val/2;vol.scale.z=val;key(vol,t,'location');key(vol,t,'scale')
for c in vol.animation_data.action.fcurves:
 for pt in c.keyframe_points:pt.interpolation='BEZIER';pt.handle_left_type='AUTO_CLAMPED';pt.handle_right_type='AUTO_CLAMPED'
surf=lift(root('02 · SUPERFICIE  |  cota compartida'));box('Cota variable',(0,-1.572,-.011),(11.84,.024,.039),foam,.008,surf)
for i in range(54):
 x=rng.uniform(-5.5,5.5);y=rng.choice([-1,1])*rng.uniform(1.05,1.52);box('Rizo',(x,y,.003),(rng.uniform(.08,.54),.016,.009),foam,.001,surf)
use('03   CONDUCTOS   ·   diagrama frontal')
# Red simbólica en una única sección. Son ramales representativos; no el número real de salidas.
for ra,m,y in [(.164,plate,-2.055),(.09,pipe,-2.175)]:
 rod('Galería longitudinal',(-4.52,y,-.573),(7.5,y,-.573),ra,m)
 for x in [-4.45,-2.21,0,2.21,4.45,7.42]:rod('Ramificación',(x,y,-.57),(x,y,.12 if x<6 else .71),ra,m)
for x in [-4.45,-2.21,0,2.21,4.45]:box('Rejilla',(x,-2.124,.115),(.49,.295,.065),bolt,.012)
rod('Válvula',(5.42,-2.13,-.573),(5.42,-2.305,-.573),.27,plate);rod('Válvula · testigo',(5.42,-2.305,-.573),(5.42,-2.33,-.573),.215,rail)
valve=box('VÁLVULA | gira al llenar',(5.42,-2.35,-.573),(.32,.041,.062),black)
for f,r in [(1,90),(25,90),(INICIO,0),(FIN-8,0),(FIN+3,90),(DURACION,90)]:valve.rotation_euler[1]=radians(r);key(valve,f,'rotation_euler')
use('04   BUQUE   ·   editar el control vacío')
ship=lift(root('04 · BUQUE | raíz flotante'));ship['ayuda']='El origen coincide con el agua. Mantener z del buque = escala Z del volumen.'
xy=[(-4.64,-.73),(-4.20,-.91),(3.62,-.91),(4.16,-.77),(4.69,-.36),(4.98,0),(4.69,.36),(4.16,.77),(3.62,.91),(-4.2,.91),(-4.64,.73)]
def shell(name,z0,z1,u,v,m):
 n=len(xy);verts=[(x*k,y*k,z) for z,k in ((z0,u),(z1,v)) for x,y in xy];faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];mesh(name,verts,faces,m,.016,ship)
shell('Obra viva',-.58,.12,.90,.98,scarlet);shell('Franja roja',.12,.22,.98,.987,scarlet);shell('Casco azul',.22,.69,.987,1,hull);shell('Regala',.69,.724,1,1,ice);shell('Cubierta',.724,.757,.99,.99,plate)
for i in range(24):box('Imbornal',(-4.08+i*.33,-.91,.587),(.126,.018,.062),black,.01,ship)
for i in range(5):
 x=-3.65; box('Superestructura',(x,0,.835+i*.23),(1-i*.04,1.31-i*.04,.21),ice,.012,ship)
 for j in range(4):box('Ventana',(x-.305+.201*j,-.664+.02*i,.866+i*.23),(.09,.023,.076),warm if (i+j)%5==0 else glass,.003,ship)
box('Puente',(x+.05,0,2.065),(.94,1.72,.36),ice,.035,ship)
for j in range(4):box('Cristal lateral',(x-.232+j*.19,-.868,2.105),(.153,.023,.164),glass,.006,ship)
for j in range(8):box('Cristal frontal',(x+.527,-.712+j*.20,2.105),(.023,.156,.17),glass if j%3 else warm,.006,ship)
box('Techo',(x+.05,0,2.262),(1.035,1.8,.058),plate,.01,ship);rod('Mástil',(x,0,2.29),(x,0,2.96),.04,ice,ship);box('Radar',(x,0,2.784),(.073,.82,.07),ice,.008,ship);box('Antena',(x+.24,0,2.39),(.25,.46,.18),bolt,.02,ship)
box('Chimenea',(-4.34,0,1.26),(.35,.55,1.12),scarlet,.025,ship);box('Escape',(-4.34,0,1.83),(.35,.55,.23),black,.02,ship)
for ix in range(8):
 for iy in range(4):
  count=rng.choices([2,3,4],[1,9,4])[0];xx=-2.56+ix*.879;yy=-.628+iy*.417
  for iz in range(count):
   zz=.927+iz*.338;cl=rng.choice(containers);box('Contenedor',(xx,yy,zz),(.846,.395,.316),cl,.015,ship)
   if iy==0:
    for z in range(7):box('Nervadura',(xx-.356+z*.115,yy-.198,zz),(.015,.015,.245),cl,.003,ship)
   if ix==7:
    for z in [-.075,.075]:box('Cierre',(xx+.425,yy+z,zz),(.011,.018,.278),bolt,.002,ship)
rod('Palo de proa',(4.37,0,.751),(4.37,0,1.41),.035,ice,ship);box('Tope de proa',(4.37,0,1.425),(.12,.25,.043),warm,.008,ship)
for x in [-4.52,3.98,4.15]:
 for y in [-.48,.48]:rod('Bolardo interior',(x,y,.747),(x,y,.92),.053,black,ship)
use('05   CÁMARAS Y LUZ')
def face(o,pt):o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(name,xyz,aim,scale):
 camera=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,camera);add(o);o.location=xyz;face(o,aim);camera.type='ORTHO';camera.ortho_scale=scale;camera.lens=66;return o
cam0=cam('A · Corte de la cámara',(10,-32,14),(0,0,1.65),21.45);cam1=cam('B · Proa y cubierta',(18,-23,15),(0,0,1.88),14.9);cam2=cam('C · Perfil ortogonal',(0,-35,2.25),(0,0,1.95),20.5);sc.camera=cam0
for loc,sz,pw,col in [((-5,-6,11),7,1800,(1,.8,.63)),((5,5,8),5,2450,(.49,.79,1)),((7,-10,7),6,1170,(.67,.83,1)),((-10,5,3.5),4,1550,(1,.52,.28))]:
 dat=bpy.data.lights.new('Ventana','AREA');dat.energy=pw;dat.color=col;dat.shape='DISK';dat.size=sz;lt=bpy.data.objects.new('Luz de estudio',dat);add(lt);lt.location=loc;face(lt,(0,0,1.0))
for fr,lab in [(1,'Cerrada'),(25,'Abrir válvula'),(INICIO,'Inicia llenado'),(FIN,'Igualar cotas'),(DURACION,'Fin del corte')]:sc.timeline_markers.new(lab,frame=fr)
sc['lectura']='Diagrama conceptual. Las compuertas no se abren durante el llenado. Maqueta sin escala, no simulación.'
sc['version']='1.0 · Escena de demostración';sc.frame_set(1)
for a in bpy.context.screen.areas if bpy.context.screen else []:
 if a.type=='VIEW_3D':
  a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.shading.color_type='MATERIAL';a.spaces.active.overlay.show_overlays=False
note=bpy.data.texts.new('LEER · Una cámara');note.write('El barco y la superficie varían entre B y A por keyframes. F1–240 (8 s, 30 fps). Renderizar secuencia PNG RGBA. Para cambiar cotas, editar el generador. El colector frontal es un símbolo; no proyecto constructivo. La elevación de la maqueta es UN peldaño. Ver la guía de proyecto.')
arg=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else (sys.argv[1:] if not bpy.app.binary_path else [])
out=str(Path(arg[0] if arg else 'Esclusa.blend').resolve());bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=out);print('Listo:',out,len(sc.objects),'objetos')
