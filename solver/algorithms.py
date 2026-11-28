from collections import deque
import heapq,time
GOAL='123456780';D={'U':-3,'D':3,'L':-1,'R':1}
def neigh(s):
 z=s.index('0');r,c=divmod(z,3)
 for m in 'UDLR':
  if m=='U' and r==0 or m=='D' and r==2 or m=='L' and c==0 or m=='R' and c==2:continue
  n=z+D[m];a=list(s);a[z],a[n]=a[n],a[z];yield m,''.join(a)
def solvable(s):
 a=[int(x) for x in s if x!='0'];return sum(a[i]>a[j] for i in range(8) for j in range(i+1,8))%2==0
def h(s):
 return sum(abs(i//3-GOAL.index(x)//3)+abs(i%3-GOAL.index(x)%3) for i,x in enumerate(s) if x!='0')
def path(p,s):
 out=[]
 while p[s][0] is not None:q,m=p[s];out.append(m);s=q
 return out[::-1]
def bfs(start):
 t=time.perf_counter();q=deque([start]);p={start:(None,None)};nodes=0
 while q:
  s=q.popleft();nodes+=1
  if s==GOAL:break
  for m,n in neigh(s):
   if n not in p:p[n]=(s,m);q.append(n)
 return path(p,GOAL),nodes,(time.perf_counter()-t)*1000
def astar(start):
 t=time.perf_counter();q=[(h(start),0,start)];p={start:(None,None)};g={start:0};nodes=0
 while q:
  f,c,s=heapq.heappop(q);nodes+=1
  if s==GOAL:break
  for m,n in neigh(s):
   nc=c+1
   if nc<g.get(n,999999):g[n]=nc;p[n]=(s,m);heapq.heappush(q,(nc+h(n),nc,n))
 return path(p,GOAL),nodes,(time.perf_counter()-t)*1000
