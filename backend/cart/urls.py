from django.urls import path,include
from rest_framework.routers import DefaultRouter
from cart.views import BasketViewSet

router = DefaultRouter()
router.register('Basket',BasketViewSet)

urlpatterns = [
    path("",include(router.urls))
]