from django.contrib import admin
from .models import Phone, Accessory, Profile,Product,Cart,CartItem
# Register your models here.

admin.site.register(Phone)
admin.site.register(Accessory)
admin.site.register(Profile)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)