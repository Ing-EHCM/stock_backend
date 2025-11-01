
from rest_framework import serializers

from .models import Supplier

class SupplierSerializer (serializers.ModelSerializer):

    on_the_way = serializers.ReadOnlyField()
    
    class Meta :
        model = Supplier
        fields = [
            'id', 'name', 'email', 'phone', 'takes_back_returns', 'address', 'logo', 'on_the_way'
        ]