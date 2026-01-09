from django.db import models
from notifications.models import Push



class Product(models.Model):
    title = models.CharField(max_length=20)
    size = models.CharField(max_length=15)
    price = models.PositiveIntegerField()
    
    def __str__(self):
        return self.title
    
    
    
# тип продукта
class Category(models.Model):
    category_product = models.CharField(max_length=40)
    product = models.ManyToManyField(Product,blank=True)
    
    def __str__(self):
        return f'Категория продукта: {self.category_product}'
   




class Stores(models.Model):
    title = models.CharField(max_length=20)
    category = models.ManyToManyField(Category,blank=True)
    notification = models.ForeignKey(Push,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title
