from django.db import models


class Users(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, null=True, blank=True)
    email = models.CharField(max_length=100, unique=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = 'users'
        managed = False


class HairAnalysis(models.Model):
    analysis_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id', related_name='hair_analyses')
    hair_type = models.CharField(max_length=50, null=True, blank=True)
    hair_color = models.CharField(max_length=50, null=True, blank=True)
    face_shape = models.CharField(max_length=50, null=True, blank=True)
    analysis_date = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'hair_analysis'
        managed = False


class HaircutRecommendation(models.Model):
    recommendation_id = models.AutoField(primary_key=True)
    analysis = models.ForeignKey(HairAnalysis, on_delete=models.CASCADE, db_column='analysis_id', related_name='recommendations')
    haircut_name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    style_type = models.CharField(max_length=50, null=True, blank=True)
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'haircut_recommendation'
        managed = False


class ARMask(models.Model):
    mask_id = models.AutoField(primary_key=True)
    haircut_name = models.CharField(max_length=100)
    mask_url = models.CharField(max_length=255)
    platform = models.CharField(max_length=50)

    class Meta:
        db_table = 'ar_mask'
        managed = False


class Salon(models.Model):
    salon_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    contact_info = models.CharField(max_length=100)
    rating_avg = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'salon'
        managed = False


class HairMaster(models.Model):
    master_id = models.AutoField(primary_key=True)
    salon = models.ForeignKey(Salon, on_delete=models.CASCADE, db_column='salon_id', related_name='masters')
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience_years = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'hair_master'
        managed = False


class Booking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id', related_name='bookings')
    master = models.ForeignKey(HairMaster, on_delete=models.CASCADE, db_column='master_id', related_name='bookings')
    booking_date = models.DateField()
    status = models.CharField(max_length=50)

    class Meta:
        db_table = 'booking'
        managed = False


class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id', related_name='reviews')
    master = models.ForeignKey(HairMaster, on_delete=models.CASCADE, db_column='master_id', related_name='reviews')
    rating = models.IntegerField()
    comment = models.TextField(null=True, blank=True)
    review_date = models.DateField()

    class Meta:
        db_table = 'review'
        managed = False


