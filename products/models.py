from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    #название товара
    name = models.CharField(max_length=50)
    #цена товара
    price = models.IntegerField()
    #описание товара
    description = models.CharField(max_length=255)
    
class ShoppingCart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

class ProductQuantity(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    
    shopping_cart = models.ForeignKey(ShoppingCart, on_delete=models. CASCADE, related_name="products")


