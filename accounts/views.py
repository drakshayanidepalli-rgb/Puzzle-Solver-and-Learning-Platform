from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm
from .models import PlayerProfile
def home(request): return render(request,'home.html')
def register(request):
 f=RegisterForm(request.POST or None)
 if request.method=='POST' and f.is_valid():
  d=f.cleaned_data;u=User.objects.create_user(d['username'],d['email'],d['password']);PlayerProfile.objects.create(user=u,full_name=d['full_name']);login(request,u);messages.success(request,'Registration successful. You are logged in.');return redirect('dashboard')
 return render(request,'register.html',{'form':f})
def find_user(identifier):
 u=User.objects.filter(email__iexact=identifier.strip()).first();return u.username if u else identifier.strip()
def player_login(request):
 if request.user.is_authenticated:return redirect('admin_dashboard' if request.user.is_staff else 'dashboard')
 error=''
 if request.method=='POST':
  u=authenticate(request,username=find_user(request.POST.get('identifier','')),password=request.POST.get('password',''))
  if u and u.is_active and not u.is_staff: login(request,u);return redirect('dashboard')
  error='Invalid username/email or password.'
 return render(request,'login.html',{'error':error})
def admin_login(request):
 if request.user.is_authenticated and request.user.is_staff:return redirect('admin_dashboard')
 error=''
 if request.method=='POST':
  u=authenticate(request,username=find_user(request.POST.get('identifier','')),password=request.POST.get('password',''))
  if u and u.is_active and u.is_staff: login(request,u);return redirect('admin_dashboard')
  error='Invalid admin login. Use your createsuperuser credentials.'
 return render(request,'admin_login.html',{'error':error})
def logout_view(request): logout(request);return redirect('home')
@login_required
def profile(request):
 p=PlayerProfile.objects.get_or_create(user=request.user,defaults={'full_name':request.user.username})[0];return render(request,'profile.html',{'profile':p})
