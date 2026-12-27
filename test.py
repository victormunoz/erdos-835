from itertools import combinations,product
from pysat.solvers import Solver
from math import comb
X=frozenset(range(10))
def subs(x,n):return map(frozenset,combinations(sorted(x),n))
v={}
for a in subs(X,5):
 if a not in v:
    v[a]=len(v)//2+1; v[X-a]=-v[a]
s=Solver(name='cadical195')
for A in subs(X,4):
 b=[v[A|{i}] for i in sorted(X-A)]
 for w in product([-1,1],repeat=6):
    if sum(w)%3:s.add_clause([i*j for i,j in zip(w,b)])
 if A==set(range(4)):
    for i in b:s.add_clause([i])
print(s.solve(),flush=True)
if s.get_model():
 sol=[a for a in v if v[a] in s.get_model()]
 for t in range(5):print(t,sorted(set(sum(A<=b for b in sol) for A in subs(X,t))))
 print([sorted(a) for a in subs(X,4) if sum(a<=b for b in sol)==6])
