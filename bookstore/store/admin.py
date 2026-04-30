from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import *

admin.site.register(Book)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)