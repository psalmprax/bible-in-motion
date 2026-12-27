import bpy,os,sys,shutil,importlib
def boot():
    d=os.path.join(bpy.utils.user_resource('EXTENSIONS',path='user_default',create=True),'mpfb')
    if not os.path.isdir(d):shutil.copytree('mpfb2/src/mpfb',d)
    bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
    g=lambda m,k:getattr(importlib.import_module('bl_ext.user_default.mpfb.'+m),k)
    return g('services.humanservice','HumanService'),g('services.targetservice','TargetService'),g('entities.objectproperties','HumanObjectProperties')
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    H,T,P=boot();b=H.create_human(mask_helpers=False)
    for k,v in dict(gender=1.,age=.52,muscle=.62,weight=.45,height=.62,proportions=.8,african=.3,asian=.15,caucasian=.55).items():P.set_value(k,v,entity_reference=b)
    T.reapply_macro_details(b);rig=H.add_builtin_rig(b,'default')
    print('verts',len(b.data.vertices),'dims',tuple(b.dimensions));print('groups',[g.name for g in b.vertex_groups if 'helper' in g.name.lower() or g.name[0].isupper()][:60]);print('bones',[x.name for x in rig.data.bones][:170]);print([m.type for m in b.modifiers])
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('human.blend'))
