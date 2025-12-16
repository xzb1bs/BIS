from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Profile, Haircut, HairAnalysis, Booking, Review

User = get_user_model()


class ProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = Profile
        fields = ['id', 'user', 'email', 'name', 'age', 'gender', 'location', 'avatar']
        read_only_fields = ['id', 'user']

    def create(self, validated_data):
        user = self.context['request'].user
        profile, created = Profile.objects.get_or_create(user=user, defaults=validated_data)
        if not created:
            for key, value in validated_data.items():
                setattr(profile, key, value)
            profile.save()
        return profile


class HaircutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Haircut
        fields = ['id', 'name', 'description', 'image', 'suitable_face_shapes', 'hair_type', 'created_at']
        read_only_fields = ['created_at']


class HairAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = HairAnalysis
        fields = ['id', 'user', 'image', 'face_shape', 'hair_type', 'created_at']
        read_only_fields = ['id', 'user', 'face_shape', 'hair_type', 'created_at']


class BookingSerializer(serializers.ModelSerializer):
    haircut_name = serializers.CharField(source='haircut.name', read_only=True)
    haircut_image = serializers.ImageField(source='haircut.image', read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'user', 'haircut', 'haircut_name', 'haircut_image', 'barber_name', 
                  'date', 'time', 'status', 'created_at']
        read_only_fields = ['id', 'user', 'status', 'created_at']


class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'user_name', 'user_email', 'haircut', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']

