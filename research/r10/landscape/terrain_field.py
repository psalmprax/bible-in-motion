"""Deterministic world-metre terrain and shore field, independent of Blender.
Procedural geomorphology, not a hydrodynamic solver.
"""
import math
def smoothstep(a,b,x):
    t=min(1.,max(0.,(x-a)/(b-a)))
    return t*t*(3.-2.*t)
def center(y): return -.42+1.12*math.sin((y+1.1)*.34)+.18*math.sin(y*.75)
def width(y): return 1.40+.25*math.sin(.31*y+1.)+.15*math.cos(.85*y)
def roughness(x,y):
    # Deterministic combination of rotated, octave-separated fields, in metres.
    return (.115*math.sin(.82*x+.62*y)+.060*math.sin(1.64*x-1.11*y)
            +.033*math.sin(3.21*x+2.35*y)+.014*math.sin(7.7*x-4.9*y)
            +.008*math.sin(13.13*x+11.7*y))
def water_level(y,x=None):
    k=0. if x is None else x-center(y)
    shift=.23*math.sin(4.2*k)+.09*math.sin(10.2*k)
    # Broken cascade: a primary ledge and a shallower transition upstream.
    primary=smoothstep(5.72+shift,6.52+shift,y)
    upper=smoothstep(8.15-.13*math.cos(k*5.7),8.80-.13*math.cos(k*5.7),y)
    return .055+.55*primary+.14*upper+.012*max(y-9,0)
def bank(x,y):
    d=abs(x-center(y))-width(y)
    q=smoothstep(-.55,.98,d)
    # Banks merge into hummocks instead of simple hard walls.
    h=-.50+(.94+roughness(x,y))*q
    h+=.026*math.sin(x*5.2+y*2.7)*(1.-q)
    h+=max(0,d-1.6)*.052+max(0,y-18)*.025
    return h+water_level(y,x)-.055
def cover_field(x,y):
    # Continuous texture blending, wet rocks transition to damp earth and vegetation.
    z=bank(x,y)-water_level(y,x)
    d=abs(x-center(y))-width(y)
    wet=1.-smoothstep(-.08,.30,z)
    clump=.5+.24*math.sin(2.1*x+1.3*y)+.15*math.sin(3.9*y-2.7*x)+.07*math.sin(7*x+y*5)
    veg=smoothstep(-.10,.66,d)*smoothstep(.15,.80,clump)*(1.-wet*.85)
    pebble=1.-smoothstep(-.09,.12,z)
    return (min(1.,max(0.,wet)), min(1.,max(0.,veg)), min(1.,max(0.,pebble)))
def foam_field(x,y,t):
    # Advected breakup across cascade and decaying downstream trails.
    k=x-center(y)
    shift=.23*math.sin(4.2*k)+.09*math.sin(10.2*k)
    crest=math.exp(-((y-6.12-shift)/.31)**2)
    plunge=math.exp(-((y-5.67)/.33)**2)
    tail=math.exp(-((y-5.05)/.64)**2)
    ridges=(.50+.32*math.sin(15*k+5*math.sin(4*k)+4.2*t)+.18*math.sin(31*k+14*y+9*t))
    adv=.5+.5*math.sin(k*17+(y+t*.72)*12+1.8*math.sin(k*6))
    return min(.92,max(0.,(.70*crest+.51*plunge+.18*tail)*ridges*(.6+.4*adv)))
