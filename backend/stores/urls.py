from django.urls import path,include
from rest_framework.routers import DefaultRouter
from stores.views import ProductViewSet,CategoryViewSet,StoresViewSet


router = DefaultRouter()
router.register('Prouct',ProductViewSet)
router.register('Category',CategoryViewSet)
router.register('Stores',StoresViewSet)


urlpatterns = [
    path("",include(router.urls))
    
]