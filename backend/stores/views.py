from stores.models import Product,Category,Stores
from stores.serializers import ProductSerializer,CategorySerializer,StoresSerializer
from rest_framework import viewsets

class ProductViewSet(viewsets.ModelViewSet):
    queryset  = Product.objects.all()
    serializer_class = ProductSerializer

    
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    
class StoresViewSet(viewsets.ModelViewSet):
    queryset = Stores.objects.all()
    serializer_class = StoresSerializer