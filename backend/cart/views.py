from cart.models import Basket
from cart.serializers import BasketSerializer
from rest_framework import viewsets

class BasketViewSet(viewsets.ModelViewSet):
    queryset = Basket.objects.all()
    serializer_class = BasketSerializer
    
    