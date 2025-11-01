
from rest_framework import serializers

from stores.models import Store
from stores.serializers import StoreSerializer
from suppliers.models import Supplier
from suppliers.serializers import SupplierSerializer

from .models import Product, Category, StockMovement


class CategorySerializer (serializers.ModelSerializer):

    class Meta :
        model = Category
        fields = ['id', 'name']


class ProductSerializer (serializers.ModelSerializer):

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
                    'quantity','unit', 'threshold', 'expiry_date', 'created_at',
                    'updated_at', 'status', 'category', 'category_id','supplier', 'supplier_id'
                ]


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