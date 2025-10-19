
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response

from .models import Product, Category
from .serializers import CategorySerializer, ProductSerializer

# Create your views here.

@api_view(["GET"])
def get_all_product (request):
    if request.method == "GET":
        products = Product.objects.all()
        serializer = ProductSerializer(products, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def get_product_by_id (request, id_product):
    if request.method == "GET":
        try:
            product = Product.objects.get(pk = id_product)
        except Product.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def create_product (request):
    if request.method == "POST":
        serializer = ProductSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_product (request, id_product):
    if request.method == "PUT":
        try:
            product = Product.objects.get(pk = id_product)
        except Product.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
        serializer = ProductSerializer(product, request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)
    

@api_view(["DELETE"])
def delete_product (request, id_product):
    if request.method == "DELETE":
        try:
            product = Product.objects.get(pk = id_product)
        except Product.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        serializer = ProductSerializer(product)
        product.delete()
        return Response(serializer.data, status=status.HTTP_204_NO_CONTENT)
    return Response(status=status.HTTP_400_BAD_REQUEST)
     

#Views for the product category

@api_view(["GET"])
def get_all_product_category (request):
    if request.method == "GET":
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def get_product_category_by_id (request, id_category):
    if request.method == "GET":
        try:
            category = Category.objects.get(pk = id_category)
        except Category.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        serializer = CategorySerializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def create_product_category (request):
    if request.method == "POST":
        serializer = CategorySerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_product_category (request, id_category):
    if request.method == "PUT":
        try:
            product = Category.objects.get(pk = id_category)
        except Category.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
        serializer = CategorySerializer(product, request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)
    

@api_view(["DELETE"])
def delete_product_category (request, id_category):
    if request.method == "DELETE":
        try:
            category = Category.objects.get(pk = id_category)
        except Category.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        serializer = CategorySerializer(category)
        category.delete()
        return Response(serializer.data, status=status.HTTP_204_NO_CONTENT)
    return Response(status=status.HTTP_400_BAD_REQUEST)
     
