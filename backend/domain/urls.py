from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import HairMasterViewSet

router = DefaultRouter()
router.register(r"barbers", HairMasterViewSet, basename="barber")

urlpatterns = [
    path("", include(router.urls)),
]


