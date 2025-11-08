from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='home'),
    path('login/', views.login, name='login'),
    path('hello/', views.hello, name='hello'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('home/', views.home, name='home'),

]