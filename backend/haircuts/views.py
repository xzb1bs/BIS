from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import IsAuthenticated, BasePermission, SAFE_METHODS
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .models import Profile, Haircut, HairAnalysis, Booking, Review
from .serializers import (
    ProfileSerializer, HaircutSerializer, HairAnalysisSerializer,
    BookingSerializer, ReviewSerializer
)
from domain.models import Users as DomainUser

User = get_user_model()


class IsStaffOrReadOnly(BasePermission):
    """Allow read for any authenticated user, write only for staff."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return bool(request.user and request.user.is_staff)


class ProfileViewSet(viewsets.ModelViewSet):
    """Profile API - GET and PUT"""
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Profile.objects.filter(user=self.request.user)

    def _ensure_profile_filled(self, profile: Profile) -> Profile:
        """
        Try to prefill profile fields from legacy domain.Users table
        and from auth user object so that user sees their data
        without having to edit the profile manually.
        """
        changed = False
        # Prefill from domain.Users by email
        try:
            domain_user = DomainUser.objects.filter(email=profile.user.email).first()
        except Exception:
            domain_user = None

        if not profile.name and getattr(profile.user, "name", None):
            profile.name = profile.user.name
            changed = True

        if domain_user:
            if not profile.gender and domain_user.gender:
                profile.gender = domain_user.gender
                changed = True
            if profile.age is None and domain_user.age is not None:
                profile.age = domain_user.age
                changed = True
            if not profile.location and domain_user.location:
                profile.location = domain_user.location
                changed = True

        if changed:
            profile.save(update_fields=["name", "age", "gender", "location"])
        return profile

    def get_object(self):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return self._ensure_profile_filled(profile)

    def list(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        profile = self._ensure_profile_filled(profile)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        profile, created = Profile.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class HaircutViewSet(viewsets.ModelViewSet):
    """Haircut catalog API"""
    serializer_class = HaircutSerializer
    permission_classes = [IsStaffOrReadOnly]

    def get_queryset(self):
        qs = Haircut.objects.all()
        search = self.request.query_params.get('search')
        if search:
            from django.db.models import Q
            qs = qs.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search) |
                Q(hair_type__icontains=search) |
                Q(suitable_face_shapes__icontains=search)
            )
        return qs.order_by('-created_at')


class HairAnalysisViewSet(viewsets.ModelViewSet):
    """Photo upload and analysis API"""
    serializer_class = HairAnalysisSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return HairAnalysis.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Simple mock analysis - in real app, use AI/ML here
        image = serializer.validated_data['image']
        # Mock face shape and hair type detection
        face_shape = 'oval'  # Mock: would use AI to detect
        hair_type = 'straight'  # Mock: would use AI to detect
        
        serializer.save(
            user=self.request.user,
            face_shape=face_shape,
            hair_type=hair_type
        )

    @action(detail=False, methods=['post'], url_path='upload')
    def upload(self, request):
        """Upload photo for analysis - POST /api/analysis/upload/"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], url_path='result')
    def result(self, request):
        """Get latest analysis result - GET /api/analysis/result/"""
        latest_analysis = self.get_queryset().order_by('-created_at').first()
        if not latest_analysis:
            return Response({'detail': 'No analysis found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(latest_analysis)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recommendations(request):
    """Get AI recommendations based on latest analysis"""
    latest_analysis = HairAnalysis.objects.filter(user=request.user).order_by('-created_at').first()
    
    if not latest_analysis:
        return Response({
            'detail': 'No analysis found. Please upload a photo first.'
        }, status=status.HTTP_404_NOT_FOUND)
    
    face_shape = latest_analysis.face_shape
    hair_type = latest_analysis.hair_type
    
    # Simple recommendation logic
    suitable_haircuts = Haircut.objects.filter(
        suitable_face_shapes__icontains=face_shape,
        hair_type__icontains=hair_type
    )[:5]
    
    # If not enough matches, get any haircuts
    if suitable_haircuts.count() < 3:
        suitable_haircuts = Haircut.objects.all()[:5]
    
    serializer = HaircutSerializer(suitable_haircuts, many=True)
    return Response({
        'analysis': {
            'face_shape': face_shape,
            'hair_type': hair_type
        },
        'recommendations': serializer.data
    })


class BookingViewSet(viewsets.ModelViewSet):
    """Booking system API"""
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, status='pending')

    @action(detail=False, methods=['get'])
    def my(self, request):
        """Get user's bookings"""
        bookings = self.get_queryset().order_by('-date', '-time')
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)


class ReviewViewSet(viewsets.ModelViewSet):
    """Reviews and ratings API"""
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        haircut_id = self.request.query_params.get('haircut_id')
        if haircut_id:
            return Review.objects.filter(haircut_id=haircut_id)
        return Review.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'], url_path='haircut/(?P<haircut_id>[0-9]+)')
    def haircut_reviews(self, request, haircut_id=None):
        """Get reviews for a specific haircut - GET /api/reviews/haircut/{id}/"""
        reviews = Review.objects.filter(haircut_id=haircut_id)
        serializer = self.get_serializer(reviews, many=True)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    """Return current authenticated user info for frontend (role-based UI)."""
    user = request.user
    return Response({
        'id': user.id,
        'email': user.email,
        'name': getattr(user, 'name', ''),
        'is_staff': user.is_staff,
        'is_superuser': user.is_superuser,
    })

