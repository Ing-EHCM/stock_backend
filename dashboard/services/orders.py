from django.utils import timezone
from datetime import timedelta

from django.db.models import Q, Sum


from orders.models import Order



def get_orders_stats() :
    
    today  = timezone.now().date()

    # Date il y a 7 jours 
    seven_days_ago = today - timedelta(days=7)

    orders_all = Order.objects.all()

    orders_last_7_days = Order.objects.filter(order_date__gte = seven_days_ago)

    orders = orders_last_7_days

    # Nombre de Commandes sur les 7 derniers jours 
    number_of_purchases_last_7days = orders_last_7_days.count()

    # Coût des commandes des 7 dernières années 
    cost = 0
    for order in orders_last_7_days:
        cost += order.order_value

    # Commandes en retard
    number_order_delayed = Order.objects.filter(
        Q(status = 'delayed') & Q(expected_date__lt =  today)
        ).count()

    amount_order_delayed = Order.objects.filter(
        Q(status = 'delayed') & Q(expected_date__lt =  today)
        ).aggregate(order_value_sum = Sum('order_value'))['order_value_sum'] or 0
    
    # Commandes retournées
    number_order_returned = Order.objects.filter(Q(status = 'returned')).count()
    
    amount_order_returned = Order.objects.filter(Q(status = 'returned')).aggregate(order_value_sum = Sum('order_value'))['order_value_sum'] or 0

    # Commandes totales en cours(non encore reçu, ou retournée)
    quantity_tobereceived = Order.objects.filter(
        ~Q(status = 'delivered') & ~Q(status = 'returned')).aggregate(quantity_sum = Sum('quantity'))['quantity_sum'] or 0
    
    amount_tobereceived = Order.objects.filter(
        ~Q(status = 'delivered') & ~Q(status = 'returned')).aggregate(order_value_sum = Sum('order_value'))['order_value_sum'] or 0
    
    # Commandes totales annulées
    quantity_cancelled = Order.objects.filter(
        Q(status = 'cancelled')).aggregate(quantity_sum = Sum('quantity'))['quantity_sum'] or 0
    
    amount_cancelled = Order.objects.filter(
        Q(status = 'cancelled')).aggregate(order_value_sum = Sum('order_value'))['order_value_sum'] or 0
    
    # Achats (7 derniers jours)
    
    data = {
         'purchases' : {'title' : "", "imageUrl" : "" , "quantity" : number_of_purchases_last_7days, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : 'Purchases'},

         'cost' : {'title' : "", "imageUrl" : "" , "quantity" : 0, 
                        'amount' : cost, 'critera' : 'Last 7 days', 'section' : 'Cost'},

         'purchases_delayed' : {'title' : "Purchases", "imageUrl" : "" , "quantity" : number_order_delayed, 
                        'amount' : amount_order_delayed, 'critera' : 'Last 7 days', 'section' : 'Delayed'},

         'purchases_returned' : {'title' : "Purchases", "imageUrl" : "" , "quantity" : number_order_returned, 
                        'amount' : amount_order_returned, 'critera' : 'Last 7 days', 'section' : 'Delayed'},

         'purchases_tobe_reveived' : {'title' : "Purchases", "imageUrl" : "" , "quantity" : quantity_tobereceived, 
                        'amount' : amount_tobereceived, 'critera' : 'Last 7 days', 'section' : 'To be received'},

         'purchases_cancelled' : {'title' : "Purchases", "imageUrl" : "" , "quantity" : quantity_cancelled, 
                        'amount' : amount_cancelled, 'critera' : 'Last 7 days', 'section' : 'To be received'},

    }

    return data
