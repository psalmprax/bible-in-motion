"""Audit R10 sampled terrain-contact receipt. No closed-volume collision assertion."""
import math
def verify_support(r):
    try:
        a0=r['sampled_rock_support'];rows=a0['rows']
        total=sum(n for k,n in r['instance_counts'].items() if k.startswith('rock_moss'))
        if not total==a0['count']==len(rows)>0:raise ValueError('rock count mismatch')
        for x in rows:
            g,d,f=map(x.get,('initial_min_gap_m','lowering_m','final_min_gap_m'))
            if not all(math.isfinite(v) for v in (g,d,f)) or x['sampled_vertices']<=0:raise ValueError('invalid support sample')
            if d<0 or abs((g-d)-f)>=1e-5 or f>-.021:raise ValueError('unsupported rock or inconsistent correction')
        if abs(max(x['final_min_gap_m'] for x in rows)-a0['max_final_gap_m'])>=1e-8:raise ValueError('aggregate gap mismatch')
        if abs(max(x['lowering_m'] for x in rows)-a0['max_lowering_m'])>=1e-8:raise ValueError('aggregate lowering mismatch')
    except (KeyError,TypeError,AttributeError) as e:
        raise ValueError('missing or malformed support data') from e
    return {'status':'PASS_SAMPLED_TERRAIN_SUPPORT','post_transform_recomputed':bool(a0.get('post_transform_recomputed')),
            'rocks_checked':len(rows),'sampled_lowest_vertices':sum(x['sampled_vertices'] for x in rows),
            'max_final_gap_m':a0['max_final_gap_m'],'max_lowering_m':a0['max_lowering_m'],'rocks_repositioned':sum(x['lowering_m']>0 for x in rows),
            'limitations':'Transform-time sampled low vertex heights against the analytic terrain height function; deterministic downward correction. Not an exact closed mesh collision/structural stability proof.'}
