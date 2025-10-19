from django.urls import path, include

from rest_framework.routers import DefaultRouter

from dashboard.views import DashboardViewSet

router = DefaultRouter()
router.register(r'dashboard', DashboardViewSet)

urlpatterns = [
    path('', include(router.urls))
]