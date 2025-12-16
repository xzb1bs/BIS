from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Profile(models.Model):
    """User profile extending User model"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    name = models.CharField(max_length=150, blank=True)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=200, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} - Profile"


class Haircut(models.Model):
    """Haircut catalog model"""
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='haircuts/')
    suitable_face_shapes = models.CharField(max_length=500, help_text="Comma-separated face shapes")
    hair_type = models.CharField(max_length=100, help_text="e.g., straight, curly, wavy")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class HairAnalysis(models.Model):
    """Photo upload and AI analysis results"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hair_analyses')
    image = models.ImageField(upload_to='analysis/')
    face_shape = models.CharField(max_length=50, blank=True)
    hair_type = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.user.email} - {self.created_at}"


class Booking(models.Model):
    """Booking system model"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    haircut = models.ForeignKey(Haircut, on_delete=models.CASCADE, related_name='bookings')
    barber_name = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.haircut.name} - {self.date}"


class Review(models.Model):
    """Reviews and ratings for haircuts"""
    RATING_CHOICES = [(i, i) for i in range(1, 6)]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    haircut = models.ForeignKey(Haircut, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'haircut']

    def __str__(self):
        return f"{self.user.email} - {self.haircut.name} - {self.rating} stars"

