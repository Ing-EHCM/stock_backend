from rest_framework.serializers import Serializer
from rest_framework import serializers

from .models import CustomerUser


class CustomerUserSerializer(serializers.ModelSerializer):

    class Meta :
        model = CustomerUser
        fields = '__all__'