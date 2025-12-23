from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JourneyProfileViewSet

router = DefaultRouter()
router.register(r'journey-profiles', JourneyProfileViewSet, basename='journey-profile')

urlpatterns = [
    path('', include(router.urls)),
]