
from django.contrib import admin
from django.urls import path
from .views import homepage,phones, accessuares,contact,login_user,register,cart,profile,product_details,logout_user,add_product_to_cart,delete_cart_item,increase_cart_product_quality
from . import views
urlpatterns = [
    path('', homepage, name='main'),
    path('phones/', phones, name='phones'),
    path('accessuares/', accessuares, name='accessuares'),
    path('contact/', contact, name='contact'),
    path('login/', login_user, name='login'),
    path('logout_user/', logout_user, name='logout_user'),
    path('register/', register, name='register'),
    path('cart/', cart, name='cart'),
    path('profile/', profile, name='profile'),
    path('product/', product_details, name='details'),
    path('delete_item/<int:item_id>', delete_cart_item, name='delete_item'),
    path('add_product_to_cart/<int:product_id>', add_product_to_cart, name='add_product_to_cart'),
    path('increase_cart_product_quality/<int:id>/',increase_cart_product_quality,name="increase_cart_product_quality"),
    path('decrease_cart_product_quality/<int:id>/',views.decrease_cart_product_quality,name="decrease_cart_product_quality"),
    path('change_address/',views.change_address,name="change_address"),
    path('add_product/',views.add_product,name='add_product'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]
