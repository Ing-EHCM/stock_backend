from rest_framework.permissions import AllowAny

from rest_framework import viewsets

from users.models import CustomerUser
from users.serializers import CustomerUserSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate, get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
from django.db.models import Q

class CustomerUserViewSet (viewsets.ModelViewSet):

    queryset = CustomerUser.objects.all()
    serializer_class = CustomerUserSerializer


CustomerUser = get_user_model()

class LoginView (APIView):

    permission_classes = [AllowAny]

    def post (self, request) :

        identifier = request.data.get('identifier')
        password = request.data.get('password')

        if not identifier or not password :
            return Response ({
                'details' : "l'identifiant et le mot de passe sont requis"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Vérifier si l'identifiant est un username ou un email
        try: 
            user = CustomerUser.objects.get(Q(username=identifier) | Q(email=identifier))

        except CustomerUser.DoesNotExist:
            return Response(
                {"detail": "Aucun utilisateur trouvé avec cet identifiant."},
                status=status.HTTP_401_UNAUTHORIZED
            ) 

        print(f"Authenticating username={user.username} with password={password}")

        # Authentification via le username
        #user = authenticate(username = user.username, password = password)

        if user.check_password(password): #if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response ({
                'refresh' : str(refresh),
                'access' : str(refresh.access_token),
                'username' : user.username,
                'email' : user.email,
                'id' : user.pk
                }, 
                status=status.HTTP_200_OK)

        return Response ({'message' : 'identifiant incorrect'}, status=status.HTTP_401_UNAUTHORIZED)
                
class RegisterView (APIView):
    permission_classes = [AllowAny] 

    def post(self, request):
        serializer = CustomerUserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)  # lève automatiquement une 400 si invalide
        user = serializer.save()

        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name
        }, status=status.HTTP_201_CREATED)
                
            