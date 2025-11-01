from rest_framework import viewsets, status
from rest_framework.response import Response
from orders.models import Order
from orders.serializers import OrderSerializer
# Create your views here.

class OrderViewSet (viewsets.ModelViewSet):
    
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
