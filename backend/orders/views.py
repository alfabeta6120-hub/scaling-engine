from orders.models import OrderElement,Order
from orders.serializers import OrderElementSerializer,OrderSerializer
from rest_framework import viewsets


class OrderElementViewSet(viewsets.ModelViewSet):
    queryset = OrderElement.objects.all()
    serializer_class = OrderElementSerializer
    

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
