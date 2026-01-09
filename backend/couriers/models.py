from django.db import models


class Profile(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    phone = models.CharField(max_length=40)
    
    def __str__(self):
        return f'Имя Курьера:{self.first_name}, Фамилия: {self.last_name}, Teлефон: {self.phone}'
    
    
    
    
class Transport(models.Model):
    # тип транспорта
    type_transport = models.CharField(max_length=15)
    number_transport = models.PositiveIntegerField()
    
    def __str__(self):
        return f'Тип транспорта: {self.type_transport}, Номер Транспорта: {self.number_transport}'
    
    
    