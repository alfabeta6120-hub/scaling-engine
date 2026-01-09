from stores.models import Product,Category,Stores
from rest_framework import serializers

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category 
        fields = '__all__'
    
class StoresSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stores 
        fields = '__all__'