from django.shortcuts import render

from rest_framework import viewsets

from reports.models import Reports
from reports.serializers import ReportsSerializer
# Create your views here.

class ReportsViewSet (viewsets.ModelViewSet):

    queryset = Reports.objects.all()
    serializer_class = ReportsSerializer