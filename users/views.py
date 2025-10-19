from django.shortcuts import render
from django.contrib.auth import authenticate

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


from .serializers import CustomerUserSerializer
from .models import CustomerUser 

# Create your views here.

@api_view (["GET"])
def get_all_users (request):
    if request.method == "GET":
        users = CustomerUser.objects.all()
        serializer = CustomerUserSerializer(users, many = True)
        return Response (serializer.data, status= status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view (["GET"])
def get_user_by_id (request, id):
    try:
        user = CustomerUser.objects.get(pk = id)
    except CustomerUser.DoesNotExist :
        return Response (status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        serializer = CustomerUserSerializer(user)
        return Response(serializer.data, status= status.HTTP_200_OK)

@api_view (["POST"])
def create_user (request):
    if request.method == "POST":
        serializer = CustomerUserSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view (["PUT"])
def update_user (request, id):
    try:
        user = CustomerUser.objects.get(pk = id)
    except CustomerUser.DoesNotExist :
        return Response (status=status.HTTP_404_NOT_FOUND)
    if request.method == "PUT":
        serializer = CustomerUserSerializer(user, request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view (["DELETE"])
def delete_user (request, id):
    try:
        user = CustomerUser.objects.get(pk = id)
    except CustomerUser.DoesNotExist :
        return Response (status=status.HTTP_404_NOT_FOUND)
    if request.method == "DELETE":
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
def login (resquest) :
    email = resquest.data.get('email')
    password = resquest.data.get('password')
    if not email or not password:
        return Response({'succes' : False, 'error': 'email and password required'}, status= status.HTTP_400_BAD_REQUEST)
    
    try:
        username = CustomerUser.objects.get(email=email)
        user = authenticate(username = username, password = password)
        if user is not None:
            print(user)
            return Response({'succes' : True, 'message': 'Authentification succes'}, status=status.HTTP_200_OK)
        else:
            return Response({'succes' : False, 'error': 'Password Invalid'}, status=status.HTTP_401_UNAUTHORIZED)

    except CustomerUser.DoesNotExist:
        return Response({'succes' : False, 'error': 'User does not exist'}, status=status.HTTP_404_NOT_FOUND)
    
    


