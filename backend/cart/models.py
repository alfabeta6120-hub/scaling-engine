from django.db import models
from orders.models import Order


# корзина заказов
class Basket(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    
    def __str__(self):
        return f'Корзина заказов: {str(self.order)}'
    
    
   