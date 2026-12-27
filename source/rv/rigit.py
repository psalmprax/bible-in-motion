import sys
N=sys.argv[1];hook="\nfrom rigkit import rig\nrig(X,o,r,%r,yaw)\n"%N
def go(f,argv,sub=None):
    s=open(f).read()
    if sub:s=sub(s)
    sys.argv=argv;exec(compile(s,f,'exec'),{'__name__':'__main__'})
H=lambda s:s.replace("\nturn(X,yaw)\n",hook)
if N in('shep','eli','crew','carry'):go('ppl.py',['ppl.py',N],H)
elif N in('woman','king','soldier','angel','teacher','kneel'):go('ppl2.py',['ppl2.py',N],lambda s:H(s.replace("1 if len(sys.argv)<3 else int(sys.argv[2])","1")))
elif N in('jesus','moses','pharaoh','priest','paul','peter'):go('ppl3.py',['ppl3.py',N],lambda s:s.replace("\nexec(S)","\nS=S.replace('\\nturn(X,yaw)\\n',%r)\nexec(S)"%hook))
else:go('ppl4.py',['ppl4.py',N],lambda s:s.replace("\nexec(S)","\nS=S.replace('\\nturn(X,yaw)\\n',%r)\nexec(S)"%hook))
