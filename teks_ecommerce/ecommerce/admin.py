from django.contrib import admin

# Register your models here.

from .models import Category,Product,Order,Transaction


admin.site.register(Category)

admin.site.register(Product)

admin.site.register(Order)

admin.site.register(Transaction)