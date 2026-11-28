from django.urls import path
from . import views
urlpatterns=[path('player/register/',views.register,name='register'),path('player/login/',views.player_login,name='player_login'),path('admin-login/',views.admin_login,name='admin_login'),path('logout/',views.logout_view,name='logout'),path('profile/',views.profile,name='profile')]
