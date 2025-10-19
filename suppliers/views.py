
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response

from .models import Supplier
from .serializers import SupplierSerializer

import traceback

# Create your views here.

@api_view(["GET"])
def get_all_suppliers (request):
    suppliers = Supplier.objects.all()
    serializer = SupplierSerializer(suppliers, many = True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
def get_suppliers_by_id (request, id_supplier):
    try:
        supplier = Supplier.objects.get(pk = id_supplier)
    except Supplier.DoesNotExist:
        return Response({'error': 'Supplier not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = SupplierSerializer(supplier)
    return Response(serializer.data, status=status.HTTP_200_OK)
    

@api_view(["POST"])
def create_supplier (request):
    serializer = SupplierSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_supplier (request, id_supplier):
    try:
        supplier = Supplier.objects.get(pk = id_supplier)
        serializer = SupplierSerializer(supplier, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Supplier.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    

@api_view(["DELETE"])
def delete_supplier (request, id_supplier):
    try:
        supplier = Supplier.objects.get(pk = id_supplier)
        serializer = SupplierSerializer(supplier)
        supplier.delete()
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Supplier.DoesNotExist:
        return Response({'error': 'Supplier not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
     
