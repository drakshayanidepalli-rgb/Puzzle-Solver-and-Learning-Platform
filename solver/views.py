import json
from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .algorithms import bfs,astar,solvable
@login_required
def solver(request):return render(request,'solver.html')
@login_required
def solve(request):
 if request.method!='POST':return JsonResponse({'error':'POST required'},status=405)
 try:d=json.loads(request.body);s=d['state'].replace('_','0');a=d.get('algorithm','astar')
 except:return JsonResponse({'error':'Invalid puzzle'},status=400)
 if len(s)!=9 or set(s)!=set('012345678') or not solvable(s):return JsonResponse({'error':'Enter a valid solvable puzzle using 0 for blank.'},status=400)
 p,n,ms=bfs(s) if a=='bfs' else astar(s);return JsonResponse({'moves':p,'nodes':n,'time_ms':round(ms,3),'algorithm':'BFS' if a=='bfs' else 'A*','heuristic':'None' if a=='bfs' else 'Manhattan Distance','initial':s})
def learn(request):return render(request,'learn.html')
