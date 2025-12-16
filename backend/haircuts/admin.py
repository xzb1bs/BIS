from django.contrib import admin
from .models import Profile, Haircut, HairAnalysis, Booking, Review


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'age', 'gender', 'location']
    search_fields = ['user__email', 'name']


@admin.register(Haircut)
class HaircutAdmin(admin.ModelAdmin):
    list_display = ['name', 'hair_type', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['hair_type', 'created_at']


@admin.register(HairAnalysis)
class HairAnalysisAdmin(admin.ModelAdmin):
    list_display = ['user', 'face_shape', 'hair_type', 'created_at']
    search_fields = ['user__email']
    list_filter = ['face_shape', 'hair_type', 'created_at']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user', 'haircut', 'barber_name', 'date', 'time', 'status']
    search_fields = ['user__email', 'barber_name']
    list_filter = ['status', 'date']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'haircut', 'rating', 'created_at']
    search_fields = ['user__email', 'haircut__name']
    list_filter = ['rating', 'created_at']

