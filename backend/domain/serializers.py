from rest_framework import serializers

from .models import HairMaster, Salon


class SalonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salon
        fields = ["salon_id", "name", "address", "contact_info", "rating_avg"]


class HairMasterSerializer(serializers.ModelSerializer):
    salon = SalonSerializer(read_only=True)

    class Meta:
        model = HairMaster
        fields = ["master_id", "name", "specialization", "experience_years", "salon"]


