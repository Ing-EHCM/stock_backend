from django.shortcuts import render

from rest_framework import viewsets

from stores.models import Store
from stores.serializers import StoreSerializer
# Create your views here.

class StoreViewSet (viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer