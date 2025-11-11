from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action
from orders.models import Order
from orders.serializers import OrderSerializer

# Create your views here.

class OrderViewSet (viewsets.ModelViewSet):
    
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=['post'], url_path='receive')
    def mark_as_received(self, request, *args, **kwargs):
        order = self.get_object()

        if order.status == "delivered" and not order.received:
            order.mark_as_received()
            return Response(
                {'message': 'Article marqué comme reçu avec succès'},
                status=status.HTTP_200_OK
            )
        
        return Response(
            {'error': 'Impossible de marquer comme reçu'},
            status=status.HTTP_400_BAD_REQUEST
        )
