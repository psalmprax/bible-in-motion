import concurrent.futures,hashlib,json,pathlib,subprocess,urllib.parse,time
root=pathlib.Path(__file__).parent/'assets';root.mkdir(exist_ok=True)
models={'island_tree_01':'1k','island_tree_02':'1k','fern_02':'2k','rock_moss_set_01':'2k','pine_roots':'1k','moss_01':'1k','shrub_03':'1k','shrub_04':'1k','shrub_sorrel_01':'1k','grass_medium_02':'1k','island_tree_03':'1k','jacaranda_tree':'1k','rock_moss_set_02':'1k','tree_small_02':'1k'};hdri={'forest_slope':'2k','mossy_forest':'2k'};texture={'forest_floor':'2k','leafy_grass':'1k','forest_ground_04':'2k','brown_mud_rocks_01':'2k','ganges_river_pebbles':'2k'};records=[];tasks=[]
def fetch_json(id):
 p=root/(id+'.files.json');
 if not p.exists():subprocess.run(['curl','-fsSL','--max-time','30','https://api.polyhaven.com/files/'+id,'-o',str(p)],check=True)
 return json.loads(p.read_text())
def add(id,name,meta,level,kind):
 f=root/id/name;f.parent.mkdir(parents=True,exist_ok=True);tasks.append((f,meta,{'asset':id,'kind':kind,'level':level,'relative_path':str(f.relative_to(root)),'url':meta['url'],'expected_md5':meta['md5'],'expected_size':meta['size'],'license':'CC0','asset_page':'https://polyhaven.com/a/'+id,'official_api':'https://api.polyhaven.com/files/'+id}))
for id,level in models.items():
 d=fetch_json(id)['gltf'][level]['gltf'];add(id,id+'_'+level+'.gltf',d,level,'gltf');
 for name,m in d['include'].items():add(id,name,m,level,'gltf_dependency')
for id,level in hdri.items():
 d=fetch_json(id)['hdri'][level]['exr'];add(id,id+'_'+level+'.exr',d,level,'hdri')
for id,level in texture.items():
 d=fetch_json(id)
 for channel in ['diff','rough','disp','nor_gl']:
  # Poly Haven canonical key names differ across generations. Select official entry by lowercase exact channel.
  keys=[k for k in d if k.lower()==channel or (channel=='diff' and k.lower()=='diffuse') or (channel=='disp' and k.lower()=='displacement') or (channel=='rough' and k.lower()=='roughness')];key=keys[0];formats=d[key][level];m=formats.get('jpg') or formats.get('png') or formats.get('exr');name=urllib.parse.urlparse(m['url']).path.split('/')[-1];add(id,name,m,level,channel)
def download(x):
 f,m,r=x
 if not f.exists() or f.stat().st_size!=m['size'] or hashlib.md5(f.read_bytes()).hexdigest()!=m['md5']:
  subprocess.run(['curl','-fsSL','--retry','2','--max-time','150',m['url'],'-o',str(f)],check=True)
 b=f.read_bytes();assert len(b)==m['size'] and hashlib.md5(b).hexdigest()==m['md5'],str(f);r.update({'sha256':hashlib.sha256(b).hexdigest(),'verified':True});print('PASS',f.relative_to(root),len(b),flush=True);return r
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:records=list(ex.map(download,tasks))
(root/'MANIFEST.json').write_text(json.dumps({'source':'Official Poly Haven files API','license':'CC0','records':records},indent=2)+'\n');print('VERIFIED',len(records),sum(x['expected_size'] for x in records))
