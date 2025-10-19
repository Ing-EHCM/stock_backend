
from rest_framework import serializers

from suppliers.models import Supplier
from suppliers.serializers import SupplierSerializer

from .models import Product, Category


class CategorySerializer (serializers.ModelSerializer):

    class Meta :
        model = Category
        fields = '__all__'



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

    class Meta :
        model = Product
        fields = [
                    'id', 'name', 'buying_price', 'selling_price', 
                    'quantity', 'threshold', 'expiry_date', 'created_at',
                    'updated_at', 'status', 'category', 'category_id','supplier', 'supplier_id'
                ]