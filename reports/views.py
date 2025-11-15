import calendar
from django.db.models import F, Sum, Q
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework import renderers

from rest_framework import generics

from django.db.models.functions import TruncDay, TruncHour, TruncMonth, TruncWeek, TruncYear

from orders.models import Order
from reports.models import Reports
from reports.serializers import ReportsSerializer
from utils.evolution import evolutionValue

from .services.reports_service import best_selling_category, best_selling_product
from sales.models import Sale

from dateutil.relativedelta import relativedelta
from datetime import date, datetime, time, timedelta

from utils.period_data import get_period_ranges


class ReportsOverviewView (generics.GenericAPIView):
    
    # Desactivation des renderers par défaut
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request, *args, **kwargs):
        
        period_data = get_period_ranges(request)

        if isinstance(period_data, Response):
            return
        
        kpis_current = (
            Sale.objects
            .filter(
                Q(sale_date__gt = period_data['start_current_dt']) 
                & Q(sale_date__lt = period_data['end_current_dt'])
            )
            .aggregate(
                    total_revenue_current =Sum(F('selling_value')),
                    total_cost_current = Sum(F('buying_price') * F('quantity'))
            )
        )

        total_profit_current = (kpis_current['total_revenue_current'] or 0) - (kpis_current['total_cost_current'] or 0)

        kpis_previous = (
            Sale.objects
            .filter(
                Q(sale_date__gt = period_data['start_previous_dt']) 
                & Q(sale_date__lt = period_data['end_previous_dt'])
            )
            .aggregate(
                    total_revenue_previous =Sum(F('selling_value')),
                    total_cost_previous = Sum(F('buying_price') * F('quantity'))
            )
        )

        total_profit_previous = (kpis_previous['total_revenue_previous'] or 0) - (kpis_previous['total_cost_previous'] or 0)
        
        diff_absolute_profit = total_profit_current - total_profit_previous
        relative_absolute_profit = diff_absolute_profit * 100/(total_profit_previous) if total_profit_previous >0 else None

        kpis_orders = (
            Order.objects
            .filter(Q(status = 'received'))
            .aggregate(
                net_purchase_value = Sum(F('order_value'))
            )
        )
        
        data =  {
                    'type' : period_data['type'],
                    'year' : period_data['year'],

                    'revenue_current' : float(kpis_current['total_revenue_current'] or 0),
                    'cost_current' : float(kpis_current['total_cost_current'] or 0),
                    'profit_current' : float(total_profit_current or 0),

                    'revenue_previous' : float(kpis_previous['total_revenue_previous'] or 0),
                    'cost_previous' : float(kpis_previous['total_cost_previous'] or 0),
                    'profit_previous' : float(total_profit_previous or 0),

                    'diff_absolute_profit' : float(diff_absolute_profit or 0),
                    'relative_absolute_profit' : float(relative_absolute_profit) if relative_absolute_profit is not None else None,
                    'net_purchase_value' : float(kpis_orders['net_purchase_value']) if kpis_orders['net_purchase_value'] is not None else 0.00,

                }
        
        if period_data['type'] =='month':
            data['month'] = period_data['month']
            data['month_name'] =calendar.month_name[period_data['month']]

        return Response(data)
    

class BestSellingCategoryView (generics.GenericAPIView):
    # Desactivation des renderers par défaut
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request, *args, **kwargs):
        
        period_data = get_period_ranges(request)

        if isinstance(period_data, Response):
            return
        
        current_list = best_selling_category(period_data['start_current_dt'], period_data['end_current_dt'])
        previous_list = best_selling_category(period_data['start_previous_dt'], period_data['end_previous_dt'])
        
        # Transformer en dictionnaire pour un accès rapide par nom de catégorie

        current = {c['category'] : c['total'] for c in current_list}
        previous = {c['category'] : c['total'] for c in previous_list}

        all_categories = set(current.keys()) | set(previous.keys())

        data = []

        for cat in all_categories:
            total_current = current.get(cat, 0)
            total_previous = previous.get(cat, 0)
            diff = evolutionValue(total_previous,total_current )
            diff_absolute = diff['diff_absolute']
            diff_relative = diff['diff_relative']

            data.append({
                'category' : cat,
                'total_current' : total_current,
                'total_previous' : total_previous,
                'diff_absolute' : diff_absolute,
                'diff_relative' : diff_relative,

            })

        return Response (data)
    

class BestSellingProductView(generics.GenericAPIView):
    
    # Désactivation des renderers par défaut 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request, *args, **kwargs) :

        period_data = get_period_ranges(request)

        if isinstance(period_data, Response):
            return
        
        current_list = best_selling_product(period_data['start_current_dt'], period_data['end_current_dt'])
        previous_list = best_selling_product(period_data['start_previous_dt'], period_data['end_previous_dt'])
        
        # Transformer en dictionnaire pour un accès rapide par nom de catégorie
        current_dict = {p['product_id'] : p for p in current_list}
        previous_dict = {p['product_id'] : p for p in previous_list}

        all_products_ids = set(current_dict.keys()) | set(previous_dict.keys())

        data = []

        for pid in all_products_ids:
            current = current_dict.get(pid, {})
            previous = previous_dict.get(pid, {})

            total_current = float(current.get('total_sale', 0))
            total_previous = float(previous.get('total_sale', 0))

            diff = evolutionValue(total_previous,total_current )
            diff_absolute = diff['diff_absolute']
            diff_relative = diff['diff_relative']

            data.append({
                'product_name': current.get('product_name') or previous.get('product_name'),
                'product_id': pid,
                'product_category': current.get('product_category') or previous.get('product_category'),
                'remain_quantity': current.get('remain_quantity') or previous.get('remain_quantity'),
                'total_sale':total_current,
                'total_previous':total_previous,
                'diff_absolute':diff_absolute,
                'diff_relative' : diff_relative
            })

        return Response(data)

class ProfitCostRevenueView(generics.GenericAPIView):
    # Désactivation des renderers par défaut 
    renderer_classes = [renderers.JSONRenderer]

    def get (self, request, *args, **kwargs):

        # Récupérer l'année depuis les query params (optionnel)
        year = request.query_params.get('year', None)

        sales = Sale.objects.all()
        
        if year :
            sales = sales.filter(sale_date__year = int(year))

        revenue_sale = (
                    sales
                    .annotate(mois = TruncMonth('sale_date')) # Groupage par mois
                    .values('mois')
                    .annotate(total = Sum('selling_value'))  # Somme des ventes du mois 
                    .order_by('mois')
                )
        
        cost_sale = (
                    sales
                    .annotate(mois = TruncMonth('sale_date')) # Groupage par mois
                    .values('mois')
                    .annotate(total = Sum(F('quantity') * F('buying_price')))  # Somme des ventes du mois 
                    .order_by('mois')
                )

        # Convertir en dictionnaires {mois: total}
        revenue_dict = {r['mois'].month : r['total']    for r in revenue_sale}
        cost_dict = {c['mois'].month : c['total']       for c in cost_sale}

        # Générer les 12 mois (même ceux sans ventes)
        months = list(range(1, 13))

        data = [
            {
                'month' : calendar.month_name[m],
                'revenue' : revenue_dict.get(m,0),
                'cost' : cost_dict.get(m,0),
                'profit': revenue_dict.get(m,0) - cost_dict.get(m,0)
            }
            for m in months
        ]

        return Response(data)