from django.urls import path, include

from rest_framework.routers import DefaultRouter

from users.views import CustomerUserViewSet

from .views import LoginView, RegisterView

router  = DefaultRouter()
router.register(r'users', CustomerUserViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('login/',LoginView.as_view(), name = 'api_login'),
    path('register/',RegisterView.as_view(), name = 'api_register'),
]