from notifications.models import Push,Phone,Email,Sms
from notifications.serializers import PhoneSerializer,PushSerializer,SmsSerializer,EmailSerializer
from rest_framework import viewsets

class PushViewSet(viewsets.ModelViewSet):
    queryset = Push.objects.all()
    serializer_class = PushSerializer
    
class PhoneViewSet(viewsets.ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
    
class EmailViewSet(viewsets.ModelViewSet):
    queryset = Email.objects.all()
    serializer_class = EmailSerializer
    
class SmsViewSet(viewsets.ModelViewSet):
    queryset = Sms.objects.all()
    serializer_class = SmsSerializer

