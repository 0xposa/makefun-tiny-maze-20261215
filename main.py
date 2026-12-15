import os;f=os.listdir('/input')[0]
a=open('/input/'+f).read().split()
o='';i=1
while a[i:]:
 r,w=map(int,a[i:i+2]);i+=2;w+=1
 g='#'*w+'#'.join(a[i:i+r])+'#'*w;i+=r
 s,e=map(g.find,'SE');q=v={s};d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[:-2]+'out','w').write(o)
