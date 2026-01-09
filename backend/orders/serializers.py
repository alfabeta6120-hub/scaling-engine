from orders.models import OrderElement,Order
from rest_framework import serializers

class OrderElementSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderElement
        fields = '__all__'
    
    
class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'