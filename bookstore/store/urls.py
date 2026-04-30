from django.urls import path
from store.views import *

urlpatterns = [
   
    # Change '' to 'register/'
    path('register/',register, name='register'), 
    
    path('login/', user_login, name='login'),
    path('welcome/', welcome, name='welcome'),
    path('books/', books, name='books'),
    path('cart/', cart, name='cart'),
    path('add/<int:id>/', add_to_cart, name='add_to_cart'),
    path('increase/<int:id>/',increase, name='increase'),
    path('decrease/<int:id>/', decrease, name='decrease'),
    path('remove/<int:id>/', remove, name='remove'),
    path('order/', place_order, name='place_order'),
    path('orders/',orders, name='orders'),
    path('logout/',user_logout, name='logout'),
    path('order/<int:id>/',order_detail, name='order_detail'),
]
