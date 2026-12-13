import os
def f(t):
 a=iter(t.split()[1:]);o=[]
 for r in map(int,a):
  c=int(next(a))+1;G='#'.join(next(a)for _ in' '*r)+'#'*c;q=[G.find('S')];d=[-1]*len(G);d[q[0]]=0
  for x in q:
   for y in x+1,x-1,x+c,x-c:
    if d[y]<0 and'#'!=G[y]:d[y]=d[x]+1;q+=y,
  o+=str(d[G.find('E')]),
 return'\n'.join(o)
l=os.listdir('/input')if os.path.isdir('/input')else[]
for n in l:open('/output/'+n[:-3]+'.out','w').write(f(open('/input/'+n).read())+'\n')
if not l:print(f(open(0).read()))
