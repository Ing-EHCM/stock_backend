from rest_framework.views import APIView

from rest_framework.response import Response

from dashboard.services import categories, products, orders, suppliers, sales
# Create your views here.

class CategoriesStatsView (APIView):

    def get (self, request) :
        categories_stats = categories.get_categories_stats()
        return Response (categories_stats)
    
class ProductsStatsView (APIView):

    def get (self, request) :
        products_stats = products.get_products_stats()
        return Response (products_stats)
    

class SuppliersStatsView (APIView):

    def get (self, request) :
        suppliers_stats = suppliers.get_suppliers_stats()
        return Response (suppliers_stats)
    

class OrdersStatsView (APIView):

    def get (self, request) :
        orders_stats = orders.get_orders_stats()
        return Response (orders_stats)
    
class SalesStatsView (APIView):

    def get (self, request) :
        sales_stats = sales.get_sales_stats()
        return Response (sales_stats)
    




    
    