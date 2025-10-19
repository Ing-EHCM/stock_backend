from django.shortcuts import render

from rest_framework import viewsets

from dashboard.models import Dashboard
from dashboard.serializers import DashboardSerializer

# Create your views here.

class DashboardViewSet (viewsets.ModelViewSet):
    queryset = Dashboard.objects.all()
    serializer_class = DashboardSerializer
