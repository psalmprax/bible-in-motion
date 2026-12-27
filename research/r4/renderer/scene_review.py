"""Generate scene-specific visual engineering triage from exact manifest and renders.
Not a perceptual AI or an invented per-scene human quality score.
"""
import json,csv,pathlib,collections,argparse
p=argparse.ArgumentParser();p.add_argument('--root',required=True);p.add_argument('--evidence',required=True);p.add_argument('--output',required=True);a=p.parse_args()
root=pathlib.Path(a.root);out=pathlib.Path(a.output);out.mkdir(parents=True,exist_ok=True)
j=json.load(open(root/'real-view/moments.json'));renders=json.load(open(a.evidence));meta={f'{s[0]}-{s[1]}-{s[2]}':s for s in j['shots']};counts=collections.Counter(s[4]for s in j['shots']);pairs=collections.Counter((s[3],s[4])for s in j['shots'])
bespoke={
'noah':('ocean','Physical hull/weather, moving water contact, reflections and cinematic depth'),
'redsea':('fluid-crowd','Volumetric water, scale, wet seabed, individual human blocking'),
'bush':('fire-acting','Firelight contact, clear focal character and response'),
'jericho':('destruction-crowd','Rubble gravity, coherent dust and crowd reaction'),
'david':('character-action','Physical interaction, character-specific acting, action continuity'),
'furnace':('fire-acting','Volumetric fire, motivated illumination, clear faces'),
'den':('animal-acting','Believable lion movement, occlusion and eye-lines'),
'jonah':('underwater','Underwater scale, turbidity, buoyancy and coherent creature animation'),
'birth':('character-intimate','Human likeness, expressive faces, cloth and warmth'),
'calm':('ocean','Storm-to-calm narrative transition, boat rigging and water interaction'),
'walk':('ocean-character','Body balance, surface contact, reflections and water reaction'),
'cross':('character-intimate','Respectful story-specific performance and scene staging'),
'tomb':('character-intimate','Stone texture, nuanced reaction, depth and motivated light')}
rows=[]
for r in renders:
 k=r['id']; flags=[]
 if k in bespoke:
  family,need=bespoke[k];priority='P0';actor='bespoke';place=k; fps='24 baked states; 5 states/s';close=''; pair=''
 else:
  s=meta[k];place,actor=s[3:5];h=j['hd'][actor];fi=h[13];fps=fi['fps'];close=bool(h[4]);pair=pairs[(place,actor)]
  family='close-dialogue' if close else 'full-body/group'
  if actor.startswith('say'):family='generic-speech';flags.append('generic repeated speech gestures')
  if actor in ('davidrun','cainstrike','falldown','abraise','baaldance','strip','runembrace','noahrainbow','liondens'):family='narrative-action';flags.append('requires physically grounded story action')
  if counts[actor]>=10:flags.append(f'actor clip reused {counts[actor]} times')
  if pair>=3:flags.append(f'actor/location repeated {pair} times')
  if fi['fps']<12:flags.append('source under 12 fps')
  if h[2]=='P':flags.append('ping-pong timing; requires actor performance review')
  if fi.get('mo'):flags.append('approximate text-driven mouth overlays')
  if close:flags.append('face/eye-line and shot framing')
  else:flags.append('feet, floor plane, shadows and occlusion')
  priority='P0' if family in ('narrative-action','generic-speech') or fi['fps']<12 or r.get('dark_fraction',0)>.35 else 'P1'
  need='Replace repeated generic animation with scene-specific action, camera and environment; true 3D shared lighting and shadows'
 if r.get('dark_fraction',0)>.35:flags.append('over 35% very dark pixels; inspect lighting')
 rows.append(dict(scene=k,reference=r.get('ref'),category=family,priority=priority,actor=actor,location=place,source_fps=fps,close=close,actor_plate_repetitions=pair,frame_mean_luma=r.get('mean_luma'),very_dark_fraction=r.get('dark_fraction'),review_flags='; '.join(flags),redesign_criterion=need))
with open(out/'scene-review.csv','w',newline='')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
s={'entries':len(rows),'categories':collections.Counter(r['category']for r in rows),'priorities':collections.Counter(r['priority']for r in rows),'top_ten_actor_clip_usage':counts.most_common(10),'generic_say_clips':sum(r['category']=='generic-speech'for r in rows),'distinct_cinematic_books':len({s[0]for s in j['shots']}),'no_bespoke_or_composite_shot_books':sorted(set(j['books'])-{s[0]for s in j['shots']}),'close_composite':sum(bool(j['hd'][s[4]][4])for s in j['shots']),'actor_plate_pairs':len(pairs)}
(out/'scene-review-summary.json').write_text(json.dumps(s,indent=2));print(json.dumps(s,indent=2))
