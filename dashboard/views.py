from rest_framework.permissions import IsAuthenticated

from django.db.models import Sum

from orders.models import Order
from products.models import Product
from sales.models import Sale

from rest_framework.views import APIView
from rest_framework import generics, renderers

from django.db.models.functions import TruncDay, TruncHour, TruncMonth, TruncWeek, TruncYear

from rest_framework.response import Response

from dashboard.services import categories, products, orders, suppliers, sales
# Create your views here.

class CategoriesStatsView (APIView):

    def get (self, request) :
        categories_stats = categories.get_categories_stats()
        return Response (categories_stats)
    
class ProductsStatsView (APIView):

    def get (self, request, *args, **kwargs) :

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


class SaleYearView (generics.GenericAPIView) :
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request) :
        sales = (
            Sale.objects
            .annotate(year = TruncYear('sale_date'))
            .values('year').annotate(total = Sum('selling_value'))
            .order_by('year')
        )

        data = [
            {
                'year' : s['year'].year if s['year'] else None,
                'total_sales' : float(s['total']) if s['total'] else 0.00
            }
                for s in sales

        ]
            
        return Response(data)

class SaleMonthView(generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]
    
    def get (self, request):
        sales = (
            Sale.objects
            .annotate(month = TruncMonth('sale_date'))
            .values('month')
            .annotate(total = Sum('selling_value')).order_by('month')
        )

        data = [
            {
                'month' : s['month'].strftime('%B %Y') if s['month'] else  None,
                'total_sales' : float(s['total']) if s['total'] else  0.00
            }
            for s in sales
        ]

        return Response(data)
    
class SaleWeekView(generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]
    
    def get (self, request):
        sales = (
            Sale.objects
            .annotate(week = TruncWeek('sale_date'))
            .values('week')
            .annotate(total = Sum('selling_value')).order_by('week')
        )

        data = [
            {
                'week' : s['week'].strftime('%d/%m/%Y') if s['week'] else  None,
                'total_sales' : float(s['total']) if s['total'] else  0.00
            }
            for s in sales
        ]

        return Response(data)
    
class SaleDayView(generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request):
        sales = (
            Sale.objects
            .annotate(day = TruncDay('sale_date'))
            .values('day')
            .annotate(total = Sum('selling_value'))
            .order_by('day')
        )

        data = [
            {
                'day' : s['day'].strftime('%d/%m/%Y') if s['day'] else None,
                'total_sales' : float(s['total']) if s['total'] else 0.00 
            }
            for s in sales
        ]
        return Response(data)

class SaleHourView(generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request):
        sales = (
            Sale.objects
            .annotate(hour = TruncHour('sale_date'))
            .values('hour')
            .annotate(total = Sum('selling_value'))
            .order_by('hour')
        )

        data = [
            {
                'hour' : s['hour'].strftime('%d/%m/%Y %H:%M') if s['hour'] else None,
                'total_sales' : float(s['total']) if s['total'] else 0.00 
            }
            for s in sales
        ]
        return Response(data)

## Statistiques sur les commandes 

class OrderByYearView (generics.DestroyAPIView) :
    #Désactivation des renderers par défaut de django
    renderer_classes = [renderers.JSONRenderer]
    def get (self, request):
        orders = (
                  Order.objects
                  .annotate(year = TruncYear('order_date'))
                  .values('year')
                  .annotate(total= Sum('order_value'))
                  .order_by('year')
        )

        data = [
            {
                'year' : o['year'].year if o['year'] else None,
                'total_orders' : float(o['total']) if o['total'] else 0.00,

            }
            for o in orders
        ]

        return Response(data)

class OrderByMonthView(generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]
    
    def get (self, request):
        orders = (
            Order.objects
            .annotate(month = TruncMonth('order_date'))
            .values('month')
            .annotate(total = Sum('order_value')).order_by('month')
        )

        data = [
            {
                'month' : s['month'].strftime('%B %Y') if s['month'] else  None,
                'total_orders' : float(s['total']) if s['total'] else  0.00
            }
            for s in orders
        ]

        return Response(data)
    
class OrderByWeekView(generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]
    
    def get (self, request):
        orders = (
            Order.objects
            .annotate(week = TruncWeek('order_date'))
            .values('week')
            .annotate(total = Sum('order_value')).order_by('week')
        )

        data = [
            {
                'week' : o['week'].strftime('%d/%m/%Y') if o['week'] else  None,
                'total_orders' : float(o['total']) if o['total'] else  0.00
            }
            for o in orders
        ]

        return Response(data)
    
    
class OrderByDayView (generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request):
        orders = (
            Order.objects
            .annotate(day = TruncDay('order_date'))
            .values('day')
            .annotate(total = Sum('order_value'))
            .order_by('day')
        )

        data = [
            {
                'day' : o['day'].strftime('%d/%m/%Y') if o['day'] else None,
                'total_orders' : float(o['total']) if o['total'] else 0.00 
            }
            for o in orders
        ]
        return Response(data)

class OrderByHourView (generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request):
        orders = (
            Order.objects
            .annotate(hour = TruncHour('order_date'))
            .values('hour')
            .annotate(total = Sum('order_value'))
            .order_by('hour')
        )

        data = [
            {
                'hour' : o['hour'].strftime('%d/%m/%Y %H:%M') if o['hour'] else None,
                'total_orders' : float(o['total']) if o['total'] else 0.00 
            }
            for o in orders
        ]
        return Response(data)

class OrderSummaryByMonthView (generics.GenericAPIView):
    # Désactivation des renderer 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request, *args, **kwargs):
        
        filtered = request.query_params.get("filtered")
        
        orders =  Order.objects

        if filtered == 'ordered':
            orders = orders.filter(status = 'ordered')
        elif filtered == 'delivered':
            orders = orders.filter(status = 'delivered')

        filtered_orders = (
            orders
            .annotate(month = TruncMonth('order_date'))
            .values('month')
            .annotate(total = Sum('order_value'))
            .order_by('month')
        )

        data = [
            {
                'month' : o['month'].strftime('%B %Y') if o['month'] else  None,
                'total_orders' : float(o['total']) if o['total'] else  0.00
            }
            for o in filtered_orders
        ]

        return Response(data)

        




    
    