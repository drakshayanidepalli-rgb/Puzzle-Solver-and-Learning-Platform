import json
from functools import wraps
from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum,Max
from .models import GameLevel,GameResult
def player(view):
 @wraps(view)
 @login_required
 def w(r,*a,**k): return redirect('admin_dashboard') if r.user.is_staff else view(r,*a,**k)
 return w
def admin_only(view):
 @wraps(view)
 @login_required
 def w(r,*a,**k): return view(r,*a,**k) if r.user.is_staff else redirect('dashboard')
 return w
@player
def dashboard(r):
 q=GameResult.objects.filter(player=r.user);done=q.filter(completed=True).values_list('level_id',flat=True);nums=list(GameLevel.objects.filter(id__in=done).values_list('level_number',flat=True));current=next((n for n in range(1,5) if n not in nums),5)
 return render(r,'dashboard.html',{'completed':len(nums),'score':q.aggregate(v=Sum('score'))['v'] or 0,'best':q.aggregate(v=Max('score'))['v'] or 0,'games':q.count(),'current':current})
@player
def levels(r):
 ls=GameLevel.objects.filter(is_active=True).order_by('level_number');done=set(GameResult.objects.filter(player=r.user,completed=True).values_list('level_id',flat=True));out=[];prev=True
 for l in ls: out.append((l,l.id in done,prev));prev=l.id in done
 return render(r,'levels.html',{'levels':out})
@player
def game_page(r,level_id):
 l=get_object_or_404(GameLevel,id=level_id,is_active=True);prev=GameLevel.objects.filter(level_number__lt=l.level_number,is_active=True).order_by('-level_number').first()
 if prev and not GameResult.objects.filter(player=r.user,level=prev,completed=True).exists(): messages.warning(r,'Complete the previous level first.');return redirect('levels')
 return render(r,'game.html',{'level':l})
@player
def complete(r,level_id):
 if r.method!='POST':return JsonResponse({'error':'POST required'},status=405)
 l=get_object_or_404(GameLevel,id=level_id,is_active=True)
 try:d=json.loads(r.body)
 except:return JsonResponse({'error':'Invalid request'},status=400)
 if d.get('completed') is not True:return JsonResponse({'error':'Puzzle not completed'},status=400)
 m=max(0,int(d.get('moves',0)));t=max(0,int(d.get('time_taken',0)));base={'Easy':1000,'Easy-Medium':1100,'Medium':1200,'Hard':1400}.get(l.difficulty,1000);s=max(100,base+max(0,300-m*10)+max(0,300-t*2));GameResult.objects.create(player=r.user,level=l,moves=m,time_taken=t,score=s);return JsonResponse({'ok':True,'score':s,'moves':m,'time':t})
@player
def progress(r):
 ls=GameLevel.objects.filter(is_active=True);done=set(GameResult.objects.filter(player=r.user,completed=True).values_list('level_id',flat=True));q=GameResult.objects.filter(player=r.user);return render(r,'progress.html',{'levels':ls,'done':done,'score':q.aggregate(v=Sum('score'))['v'] or 0,'moves':q.aggregate(v=Sum('moves'))['v'] or 0,'time':q.aggregate(v=Sum('time_taken'))['v'] or 0,'games':q.count()})
@player
def history(r):return render(r,'history.html',{'results':GameResult.objects.filter(player=r.user).select_related('level').order_by('-played_at')})
@admin_only
def admin_dashboard(r):
 q=GameResult.objects.all();return render(r,'admin_dashboard.html',{'players':User.objects.filter(is_staff=False).count(),'games':q.count(),'completed':q.filter(completed=True).count(),'score':q.aggregate(v=Sum('score'))['v'] or 0})
@admin_only
def admin_players(r):return render(r,'admin_players.html',{'players':User.objects.filter(is_staff=False).order_by('-date_joined')})
@admin_only
def admin_results(r):return render(r,'admin_results.html',{'results':GameResult.objects.select_related('player','level').order_by('-played_at')})
@admin_only
def admin_levels(r):return render(r,'admin_levels.html',{'levels':GameLevel.objects.all().order_by('level_number')})
@admin_only
def toggle(r,level_id):
 l=get_object_or_404(GameLevel,id=level_id);l.is_active=not l.is_active;l.save();return redirect('admin_levels')
