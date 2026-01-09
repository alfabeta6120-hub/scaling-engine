from django.urls import path,include
from rest_framework.routers import DefaultRouter
from orders.views import OrderViewSet,OrderElementViewSet

router = DefaultRouter()
router.register("Order",OrderViewSet)
router.register("OrderElement",OrderElementViewSet)

urlpatterns = [
    path("",include(router.urls))
]