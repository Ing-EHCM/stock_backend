from rest_framework.views import APIView

from rest_framework.response import Response

from dashboard.services import get_products_stats

# Create your views here.

class DashboardView (APIView):

    def get (self, request) :
        stats = get_products_stats()

        return Response (stats)


    
    