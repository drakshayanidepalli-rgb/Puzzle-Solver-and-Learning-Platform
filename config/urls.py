from django.contrib import admin
from django.urls import path,include
from accounts.views import home
urlpatterns=[path('django-admin/',admin.site.urls),path('',home,name='home'),path('',include('accounts.urls')),path('',include('game.urls')),path('',include('solver.urls'))]
