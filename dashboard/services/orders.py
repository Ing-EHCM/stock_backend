from django.utils import timezone
from datetime import timedelta

from django.db.models import Q, Sum


from orders.models import Order



def get_orders_stats() :
    
    today  = timezone.now().date()

    # Date il y a 7 jours 
    seven_days_ago = today - timedelta(days=7)

    orders_all = Order.objects

    orders_last_7_days = Order.objects.filter(order_date__gte = seven_days_ago)

    orders = orders_all

    # Nombre de Commandes sur la période
    total_orders = orders.count()

    # Coût des commandes sur la période
    cost = 0
    for order in orders.all():
        cost += (order.order_value or 0)

    # # Commandes en retard
    # number_order_delayed = orders.filter(
    #     Q(status = 'delayed') & Q(expected_date__lt =  today)
    #     ).count()

    # amount_order_delayed = orders.filter(
    #     Q(status = 'delayed') & Q(expected_date__lt =  today)
    #     ).aggregate(order_value_sum = Sum('order_value'))['order_value_sum'] or 0
    
    # Commandes retournées
    returned_cost = orders.filter(Q(status = 'returned')).aggregate(total = Sum('order_value'))['total'] or 0
    total_returned = orders.filter(Q(status = 'returned')).count()

    # Commandes totales en cours(non encore reçu, ou retournée)
    to_be_received = (orders.filter(
            ~Q(status = 'received') & 
            ~Q(status = 'returned'))
            .aggregate(total = Sum('quantity'))['total'] or 0
        )
    
    # Commandes totales annulées
    cancelled = orders.filter(
        Q(status = 'cancelled')).aggregate(total = Sum('quantity'))['total'] or 0
    
    # Commandes passées récemment 
    ordered = orders.filter(Q(status = 'ordered')).count()

    # Commandes passées récemment 
    received = orders.filter(Q(received = True)).count()
    
    # Achats (7 derniers jours)
    
    data = {
         'purchases' : {
                'total_orders' : total_orders, 
                'received': received, 
                'ordered': ordered, 
                'cost': cost, 
                'cancelled' :cancelled, 
                'total_returned' : total_returned,
                'returned_cost' : returned_cost 
         },
         'to_be_received' : to_be_received
    }

    return data
