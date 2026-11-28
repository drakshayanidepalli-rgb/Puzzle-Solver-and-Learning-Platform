from django.urls import path
from . import views
urlpatterns=[path('solver/',views.solver,name='solver'),path('api/solve/',views.solve,name='solve'),path('learn/',views.learn,name='learn')]
