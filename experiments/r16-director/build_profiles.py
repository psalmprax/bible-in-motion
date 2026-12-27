"""Conservative, manually image-reviewed normalized matte anchors and effects.
Geometry is 2.5D authored, not inferred metric depth; no uniform water/fire guess.
"""
import json,pathlib
R=pathlib.Path(__file__).parents[1];web=R/'repo/real-view';j=json.load(open(web/'moments.json'));plates={}
for id,m in j['plates'].items():plates[id]={'ground':m['foot'],'horizon':m['hy'],'light':m['ld'],'tone':m['lt'],'foreground':[],'water':[],'fire':[]}
for r in json.load(open(R/'env-batch-b/provenance.json'))['plate_records']:
 x=plates[r['id']];x.update(ground=r['ground'],horizon=r['horizon'],light=('l' if 'left' in r['light'] else 'r' if 'right' in r['light'] else 'b'))
# Actual image-reviewed natural backdrop anchor positions. Ground is the
# central standing zone, not the distant horizon; occlusion masks stay at edges.
N={
 'garden_day':(.82,.43,'r'),'garden_eve':(.82,.40,'l'),'heaven_day':(.81,.48,'l'),
 'mount_day':(.81,.42,'r'),'mount_eve':(.81,.44,'l'),'pasture_dawn':(.81,.43,'l'),
 'pasture_day':(.81,.43,'r'),'river_day':(.84,.40,'r'),'shore_day':(.85,.35,'r'),'shore_eve':(.85,.36,'l')}
for k,(g,h,l)in N.items():plates[k].update(ground=g,horizon=h,light=l)
# Fire sources visually present on generated camp plates (small distant campfire).
for id in ['camp_eve','camp_night']:plates[id]['fire']=[[.80,.53,.095]]
# Foreground mattes only on visible edge vegetation/rocks; central actor area protected.
L=[[0,.71],[.07,.75],[.14,.86],[.18,1],[0,1]];Rr=[[.86,1],[.89,.88],[.94,.76],[1,.73],[1,1]]
for id in ['garden_day','garden_eve','pasture_dawn','pasture_day','field_day','field_eve','field_night']:
 plates[id]['foreground']=[L,Rr]
for id in ['mount_day','mount_eve','shore_eve']:
 plates[id]['foreground']=[[[0,.83],[.07,.85],[.12,.92],[.17,1],[0,1]],[[.86,1],[.92,.88],[1,.83],[1,1]]]
plates['river_day']['water']=[[[.05,.48],[.96,.47],[.95,.62],[.06,.61]]]
plates['shore_day']['water']=[[[.18,.38],[.99,.37],[.99,.58],[.18,.57]]]
plates['shore_eve']['water']=[[[.14,.40],[.99,.39],[.99,.60],[.14,.59]]]
# Symbolic sky cloud setting intentionally has no contact-shadow foreground matte.
plates['heaven_day']['environment']='vision'
# Built-environment set anchors from the actual architecture art batch.
for row in json.load(open(R/'architecture-r16/architecture-plates.json'))['records']:
 x=plates[row['id']];x.update(ground=row['actor_ground_anchor'],horizon=row['estimated_horizon'],light=('l' if 'left' in row['lighting'] else 'r' if 'right' in row['lighting'] else 'b'))
# Visible lamp/candle positions, not the original plate coordinates (which differ).
plates['palace_night']['fire']=[[.14,.20,.11],[.30,.35,.08],[.38,.44,.07],[.86,.20,.11],[.70,.35,.08],[.62,.44,.07]]
plates['prison_night']['fire']=[[.15,.28,.16]]
plates['room_night']['fire']=[[.88,.37,.12]]
plates['street_night']['fire']=[[.12,.39,.11],[.31,.45,.07],[.70,.43,.08],[.83,.42,.10]]
plates['temple_day']['fire']=[[.27,.53,.075],[.77,.53,.075]]
plates['temple_night']['fire']=[[.27,.53,.115],[.77,.53,.115]]
for id in ['palace_day','palace_night','temple_day','temple_night']:
 plates[id]['foreground']=[[[0,.03],[.06,.03],[.10,.66],[.03,.82],[0,.83]],[[.95,.03],[1,.03],[1,.82],[.97,.80],[.91,.66]]]
# Actual foreground wall/stone at the lateral borders of the gateway, street and ruins.
for id in ['gate_day','ruins_eve','street_day','street_eve','street_night','prison_night']:
 plates[id]['foreground']=[[[0,.56],[.045,.56],[.085,.76],[.04,.85],[0,.85]],[[.955,.56],[1,.56],[1,.85],[.96,.85],[.915,.76]]]

# Full bespoke plates: actual local effects clipped to clear visible water and flame positions.
b={k:{'water':[],'fire':[],'foreground':[]} for k in ['noah','bush','redsea','jericho','david','furnace','den','jonah','birth','calm','walk','cross','tomb']}
b['noah']['water']=[[[0,.69],[1,.69],[1,1],[0,1]]]
b['bush']['fire']=[[.76,.39,.30]]
b['redsea']['water']=[[[0,.02],[.26,.13],[.20,.32],[0,.35]],[[.74,.06],[1,.02],[1,.41],[.84,.32]]]
b['furnace']['fire']=[[.10,.65,.22],[.90,.65,.22],[.50,.90,.22]]
b['jonah']['water']=[[[.25,.78],[.99,.69],[1,1],[.25,1]]]
b['birth']['fire']=[[.12,.24,.14]] # actual oil lamp at upper-left of reviewed birth matte
b['calm']['water']=[[[.89,.74],[1,.68],[1,1],[.70,1]],[[.79,.44],[1,.43],[1,.60],[.88,.59]]]
b['walk']['water']=[[[0,.80],[1,.80],[1,1],[0,1]]]
(web/'cinema-r16/plate-profiles.json').write_text(json.dumps({'schema':1,'coordinate_system':'normalized plate space, visually authored 2D approximate anchors','plates':plates,'bespoke':b},indent=2));print('wrote 34 composite profiles and 13 bespoke effect maps')
