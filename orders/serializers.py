
from django.urls import path, include


from rest_framework import serializers

from orders.models import Order
from products.models import Product
from products.serializers import ProductSerializer
from stores.models import Store
from stores.serializers import StoreSerializer

from users.models import CustomerUser
from users.serializers import CustomerUserSerializer

from suppliers.serializers import SupplierSerializer
from suppliers.models import Supplier

class OrderSerializer (serializers.ModelSerializer):

    user = CustomerUserSerializer (read_only = True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset = CustomerUser.objects.all(),
        source = 'user',
        write_only = True
    )

    store = StoreSerializer (read_only = True)
    store_id = serializers.PrimaryKeyRelatedField(
        queryset = Store.objects.all(),
        source = 'store',
        write_only = True
    )

    product = ProductSerializer (read_only = True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset = Product.objects.all(),
        source = 'product',
        write_only = True
    )

    supplier = SupplierSerializer (read_only = True)
    supplier_id = serializers.PrimaryKeyRelatedField(
        queryset = Supplier.objects.all(),
        source = 'supplier',
        write_only = True
    )

    class Meta :
        model = Order
        fields = [
                'id', 'quantity', 'order_date', 'created_at', 'update_at', 'expected_date', 
                'status', 'order_value', 'received', 'received_date', 
                'user', 'user_id', 'store', 'store_id', 'product', 'product_id', 
                'supplier', 'supplier_id'
        ]