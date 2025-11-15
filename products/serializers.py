
from datetime import timedelta
from rest_framework import serializers
from django.utils import timezone

from stores.models import Store
from stores.serializers import StoreSerializer
from suppliers.models import Supplier
from suppliers.serializers import SupplierSerializer
from utils.validate import validate_date

from .models import Product, Category, StockMovement


class CategorySerializer(serializers.ModelSerializer):

    class Meta :
        model = Category
        fields = ['id', 'name']


class ProductSerializer(serializers.ModelSerializer):

    supplier = SupplierSerializer (read_only = True)
    supplier_id = serializers.PrimaryKeyRelatedField(
        queryset = Supplier.objects.all(),
        source = 'supplier',
        write_only = True
    )

    category = CategorySerializer(read_only = True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset = Category.objects.all(),
        source = 'category',
        write_only = True
    )

    stock_quantity = serializers.ReadOnlyField()

    class Meta :
        model = Product
        fields = [
                    'id', 'name', 'buying_price', 'selling_price', 'stock_quantity',
                    'quantity','unit', 'threshold', 'expiry_date', 'created_at', 'image_name',
                    'updated_at', 'status', 'category', 'category_id','supplier', 'supplier_id'
                ]

    # Validation du prix d'achat
    def validate_buying_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Buying price must be positive")
        return value
    
    # Validation du prix de vente 
    def validate_selling_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Selling price must be positive")
        return value
    
    # Validation de la quantité 
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be positive")
        return value
    
    # Validation de la quantité minimale (seuil) 
    def validate_threshold(self, value):
        if value <= 0:
            raise serializers.ValidationError("Threshold must be positive")
        return value
    
    # Validation de la date d'expiration
    def validate_expiry_date(self, value):
        return validate_date(value)
    
    # Validation globale
    def validate (self, data) :
        expiry_date = data.get('expiry_date')

        if expiry_date and expiry_date <= (timezone.now() + timedelta(days=30)):
            raise serializers.ValidationError({"expiry_date": "Expiry date must be at least 30 days from now."})
        return data
    


class StockMovementSerializer(serializers.ModelSerializer):
    
    product = ProductSerializer (read_only = True) 
    product_id = serializers.PrimaryKeyRelatedField(
        queryset = Product.objects.all(),
        source = 'product',
        write_only = True
    )

    store = StoreSerializer (read_only = True) 
    store_id = serializers.PrimaryKeyRelatedField(
        queryset = Store.objects.all(),
        source = 'store',
        write_only = True
    )

    class Meta :
        model = StockMovement
        fields = ['id','quantity', 'movement_type', 'created_at', 'updated_at',
                  'product', 'product_id', 'store', 'store_id'
                   ]
    

    # Validation de la quantité 
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("quantity must be positive")
        return value
    
    # Validation globale du mouvement pour éviter stock négatif
    def validate(self, data) :
        product = data.get('product')
        quantity = data.get('quantity')
        movement_type = data.get('movement_type')

        if movement_type == 'RELEASE':
            if product.stock_quantity < quantity:
                raise serializers.ValidationError({
                    "quantity": f"Cannot remove {quantity} items from stock. Only {product.stock_quantity} available."
            })

        return data