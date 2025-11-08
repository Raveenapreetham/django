from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
   # path('add_info/', views.get_user_info, name='get_user_info'),
    #path('data/', views.get_all_data_from_db, name='get_all_data'),
    #path('update/<int:id>/', views.update_user_data, name='update_user'),
   # path('delete/<int:id>/', views.delete_user_data, name='delete_user'),
    path('login/',views.login, name='login'),
    path('hello/',views.hello, name='hello')
]
