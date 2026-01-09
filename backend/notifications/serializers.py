
from notifications.models import Sms,Phone,Push,Email
from rest_framework import serializers

class SmsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sms
        fields = '__all__'


class PhoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Phone
        fields = '__all__'
    
class EmailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Email
        fields = '__all__'
        
class PushSerializer(serializers.ModelSerializer):
    class Meta:
        model = Push
        fields = '__all__'