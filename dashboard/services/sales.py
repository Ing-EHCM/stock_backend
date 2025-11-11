from datetime import timedelta
from django.db.models import Sum, Q
from django.utils import timezone



from sales.models import Sale


today  = timezone.now().date()

 # Date il y a 7 jours 
seven_days_ago = today - timedelta(days=7)

def get_sales_stats() :

    # Toutes les ventes 
    sales_all = Sale.objects.all()

    # Ventes 7 derniers jours
    sales_last_7days = Sale.objects.filter(sale_date__gte = seven_days_ago)

    # Période par défaut 
    sales = sales_last_7days

    total_sales = sales.count()

    quantity_sales = sales.aggregate(quantity_sum = Sum('quantity'))['quantity_sum'] or 0
    
    revenue = 0
    cost = 0

    for sale in sales:
        revenue += sale.selling_price * sale.quantity
        cost += sale.buying_price * sale.quantity

    profit = revenue - cost

    top_selling_queryset = sales.all().order_by('-selling_value')
    top_selling = []

    for s in top_selling_queryset:
        obj = {'name' : s.product.name, 'sold' : s.product.quantity, 'remain' :s.product.stock_quantity, 'price' : s.selling_price}
        top_selling.append(obj)
    
    data = {
        'sales' : {
                'total_sales' : total_sales, 
                'units' : quantity_sales, 
                'revenue' : revenue, 
                'cost' : cost, 
                'profit' : profit
            },

        'top_selling' : top_selling,
    }

    return data

