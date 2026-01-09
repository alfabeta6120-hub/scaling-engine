from django.urls import path,include
from rest_framework.routers import DefaultRouter
from notifications.views import PushViewSet,PhoneViewSet,SmsViewSet,EmailViewSet

router = DefaultRouter()
router.register('Push',PushViewSet)
router.register('Phone',PhoneViewSet)
router.register('Sms',SmsViewSet)
router.register('email',EmailViewSet)

urlpatterns = [
    path("",include(router.urls))
]