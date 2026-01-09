from django.urls import path,include
from rest_framework.routers import DefaultRouter
from core.views import CustomerViewSet


router = DefaultRouter()
router.register('Customer',CustomerViewSet)

urlpatterns = [
    path("",include(router.urls))
]