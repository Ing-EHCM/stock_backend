from django.urls import path, include

from rest_framework.routers import DefaultRouter

from users.views import CustomerUserViewSet

router  = DefaultRouter()
router.register(r'users', CustomerUserViewSet)

urlpatterns = [
    path('', include(router.urls)),
]