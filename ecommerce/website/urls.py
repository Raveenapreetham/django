from django.urls import path
from . import views

urlpatterns = [

    path('home/', views.home,name='home'),
    path('register/', views.Register_page,name='Register_page'),
    path('login/', views.Login_page,name='Login_page'),
    path('logout/', views.Logout_page,name='Logout_page'),
    path('dashboard/', views.dashboard,name='dashboard'),
    path('shirts/', views.Shirts,name='Shirts'),
    path('mobile/', views.Mobile,name='Mobile'),
    path('kurtis/', views.Kurtis,name='Kurtis'),
    path('saree/', views.Saree,name='Saree'),
    path('bags/', views.Bags,name='Bags'),
    path('add/',views.AddToCart, name='AddToCart'),
    path('cart/',views.Cart, name='Cart'),
    path('cart/removecart/<int:id>/',views.Remove_cart,name='Remove_cart'),
    path('profile/',views.Profile, name='Profile'),
    #path('shirts/mobile/kurtis/saree/bags/category/', views.Category,name='Category'),
   # path('feedback/', views.Feedback,name='Feedback'),
    path('contact/',views.Contact,name='Contact'),
    path("buynow/", views.Buy_now, name="buy_now"),
    path("placeorder/", views.Place_order, name="place_order"),





]

