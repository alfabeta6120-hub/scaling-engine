from django.db import models



class Sms(models.Model):
    sms = models.CharField(max_length=40)
    
    def __str__(self):
        return self.sms
    
class Email(models.Model):
    email = models.EmailField()
    
    def __str__(self):
        return self.email

class Phone(models.Model):
    phone = models.PositiveIntegerField()
    
    def __str__(self):
        return str({self.phone})
    
    
# уведомления
class Push(models.Model):
    
    title = models.CharField(max_length=40)
    sms = models.ForeignKey(Sms,on_delete=models.CASCADE)
    email = models.ForeignKey(Email,on_delete=models.CASCADE)
    phone = models.ForeignKey(Phone,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title

    
