from django.contrib import admin
from .models import Product, ProductQuantity, ShoppingCart

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    pass

@admin.register(ProductQuantity)
class ProductQuantityAdmin(admin.ModelAdmin):
    pass

@admin.register(ShoppingCart)
class ShoppingCartAdmin(admin.ModelAdmin):
    pass


