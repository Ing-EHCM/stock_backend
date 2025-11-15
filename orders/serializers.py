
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
from utils.validate import validate_date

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
                'id', 'quantity', 'order_date', 'created_at', 'updated_at', 'expected_date', 
                'status', 'order_value', 'received', 'received_date', 'notify',
                'user', 'user_id', 'store', 'store_id', 'product', 'product_id', 
                'supplier', 'supplier_id'
        ]
    
    # Validation de la date de commande
    def validate_order_date(self,value):
        # Si la date reçue est naïve → on la rend aware
        return validate_date(value)
    
    # --- Validation de la date de livraison ---
    def validate_expected_date(self,value):
        # Si la date reçue est naïve → on la rend aware
        return validate_date(value)
    
    # --- Validation de la quantity ---
    def validate_quantity (self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be positive")
        return value
    
    # --- Validation globale ---
    def validate(self, data):
        expected_date = data.get('expected_date')
        order_date = data.get('order_date')
        # Si la date de livraison prévue est inférieure à la date de commande
        if expected_date and order_date and (expected_date < order_date):
            raise serializers.ValidationError("Expected date cannot be before order date.")
        return data
