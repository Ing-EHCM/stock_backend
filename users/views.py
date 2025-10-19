from rest_framework import viewsets

from users.models import CustomerUser
from users.serializers import CustomerUserSerializer


class CustomerUserViewSet (viewsets.ModelViewSet):

    queryset = CustomerUser.objects.all()
    serializer_class = CustomerUserSerializer