from django.urls import path,include
from rest_framework.routers import DefaultRouter
from couriers.views import ProfileViewSet,TransportViewSet


router = DefaultRouter()
router.register('Profile',ProfileViewSet)
router.register('Transport',TransportViewSet)

urlpatterns = [
    path("",include(router.urls))
]