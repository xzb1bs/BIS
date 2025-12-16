from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProfileViewSet, HaircutViewSet, HairAnalysisViewSet,
    BookingViewSet, ReviewViewSet, recommendations
)

router = DefaultRouter()
router.register(r'profile', ProfileViewSet, basename='profile')
router.register(r'haircuts', HaircutViewSet, basename='haircut')
router.register(r'analysis', HairAnalysisViewSet, basename='analysis')
router.register(r'bookings', BookingViewSet, basename='booking')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
    path('recommendations/', recommendations, name='recommendations'),
]

