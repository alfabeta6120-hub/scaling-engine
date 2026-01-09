from django.db import models
from stores.models import Stores
     
# Элемент заказа   
class OrderElement(models.Model):
    
    element = models.ForeignKey(Stores,on_delete=models.CASCADE)
    
    def __str__(self):
        return f'Элемент заказа: {str(self.element)}'
    
    

# Заказ
class Order(models.Model):

    order_element = models.ForeignKey(OrderElement,on_delete=models.CASCADE)
    
    def __str__(self):
        return f'Заказ: {str(self.order_element)}'
    



