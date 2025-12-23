from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import JourneyProfile
from .serializer import JourneyProfileSerializer

class JourneyProfileViewSet(viewsets.ModelViewSet):
    queryset = JourneyProfile.objects.all()
    serializer_class = JourneyProfileSerializer