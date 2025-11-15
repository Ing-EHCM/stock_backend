
from django.utils import timezone
from rest_framework import serializers

from products.models import Product
from products.serializers import ProductSerializer
from sales.models import Sale
from users.models import CustomerUser
from users.serializers import CustomerUserSerializer
from utils.validate import validate_date 


class SaleSerializer (serializers.ModelSerializer):

    product = ProductSerializer (read_only = True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset = Product.objects.all(),
        source = 'product',
        write_only = True
    )

    user = CustomerUserSerializer (read_only = True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset = CustomerUser.objects.all(),
        source = 'user',
        write_only = True
    )


    def validate_sale_date(self, value):
        # Si la date reçue est naïve → on la rend aware
        return validate_date(value)

    
    class Meta :

        model = Sale
        fields = [
                    'id', 'name', 'sale_date','selling_value', 'quantity','created_at',
                    'updated_at','product', 'product_id', 'user', 'user_id'
                ]
    
