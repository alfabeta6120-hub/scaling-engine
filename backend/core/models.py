from django.db import models
from couriers.models import Profile,Transport
from notifications.models import  Push
from stores.models import  Stores
from cart.models import Basket


# Клиент
class Customer(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    stores = models.ForeignKey(Stores,on_delete=models.CASCADE)
    notification = models.ForeignKey(Push,on_delete=models.SET_NULL,blank=True,null=True)
    basket = models.ForeignKey(Basket,on_delete=models.CASCADE)
    
    def __str__(self):
        return f'Имя: {self.first_name}, Фамилия: {self.last_name}'
  

# Менеджер
class Manager(models.Model): 
    post = models.CharField(max_length=40)
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE)
    notification = models.ForeignKey(Push,on_delete=models.SET_NULL,blank=True,null=True)
    
    def __str__(self):
        return f'Должность: {self.post}, Клиент: {str(self.customer)},'

    
# Курьер  
class Courier(models.Model):
    profile = models.ForeignKey(Profile,on_delete=models.CASCADE)
    transport = models.ForeignKey(Transport,on_delete=models.CASCADE)
    
    notification = models.ForeignKey(Push,on_delete=models.SET_NULL,blank=True,null=True)
    dilivery_manager = models.ForeignKey(Manager,on_delete=models.CASCADE,related_name='dilivery_manager')
    
    def __str__(self):
        return f'Профиль: {self.profile}, Трарсспорт: {self.transport}, Уведомление:{self.notification}, Менеджер доставки: {self.dilivery_manager}'
    
    
