from django.urls import path, include
from rest_framework.routers import DefaultRouter

from stores.views import StoreViewSet


router = DefaultRouter()
router.register(r'stores', StoreViewSet)

urlpatterns = [
    path('', include(router.urls)),
    
]