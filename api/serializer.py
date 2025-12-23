from rest_framework import serializers
from .models import JourneyProfile

class JourneyProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = JourneyProfile
        fields = ['id', 'full_name', 'destination_country', 'intended_start_date', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']