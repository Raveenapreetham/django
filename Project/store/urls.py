from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home_page,name='Home_page'),
    path('home/',views.Home_page,name='Home_page'),
    path('register/',views.Register_page,name='Register_page'),
    path('login/',views.Login_page,name='Login_page'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('cart/',views.Cart_page,name='Cart_page'),
    path('addcart/',views.Addcart,name='Addcart'),
    path('mobile/',views.mobile,name='mobile'),
    path('laptop/',views.laptop,name='laptop'),
    path('nuts/',views.nuts,name='nuts'),
    path('saree/',views.saree,name='saree'),
    path('shirts/',views.shirts,name='shirts'),
    path('skincare/',views.skincare,name='skincare'),
    path('toys/',views.toys,name='toys'),
    path('watches/',views.watches,name='watches'),
    path('kurtis/',views.kurtis,name='kurtis'),
    path('bags/',views.bags,name='bags'),
    path('fruits/',views.fruits,name='fruits'),
    path('helmet/',views.helmet,name='helmet'),
    path('cart/update_quantity/<int:item_id>/', views.update_cart_quantity, name='update_cart_quantity'),
    path('cart/removecart/<int:id>/',views.Remove_cart,name='Remove_cart'),
    path('account/',views.account_page,name='account_page'),
    path('about/',views.About,name='About'),
    path('contact/',views.Contact,name='Contact'),
    path('feedback/',views.Feedback_page,name='feedback'),
    path('buynow/', views.Buy_now, name='Buy_now'),
    path('placeorder/', views.Place_order, name="Place_order")
    ]