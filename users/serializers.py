from rest_framework.serializers import Serializer
from rest_framework import serializers

from .models import CustomerUser


class CustomerUserSerializer(serializers.ModelSerializer):

    class Meta :
        model = CustomerUser
        fields = ['id', 'username', 'email', 'password', 'first_name', 'last_name']
        extra_kwargs = {'password': {'write_only': True}}

    
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = CustomerUser(**validated_data)
        user.set_password(password)  # Hachage automatique
        user.save()
        return user


