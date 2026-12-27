import re
def cut(t):   # the opening words of a passage, ended at a natural break
    t=re.sub(r'^\s*[“"«‘]+','',t);w=t.split(' ')
    for i in range(3,min(9,len(w))):
        if re.search(r'[,;:.!?،؛।]$',w[i]):return re.sub(r'[,;:.،؛।]+$','',' '.join(w[:i+1]))
    s=' '.join(w[:7]);return re.sub(r'[,;:.،؛।]+$','',s)+('…' if len(w)>7 else '')
