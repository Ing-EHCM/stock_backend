from datetime import timedelta
from django.db.models import Sum, Q
from django.utils import timezone



from products.models import Product
from sales.models import Sale


today  = timezone.now().date()

 # Date il y a 7 jours 
seven_days_ago = today - timedelta(days=7)

def get_sales_stats() :

    # Toutes les ventes 
    sales_all = Sale.objects

    # Ventes 7 derniers jours
    sales_last_7days = Sale.objects.filter(sale_date__gte = seven_days_ago)

    # Période par défaut 
    sales = sales_all

    # Nombre de ventes sur la période
    total_sales = sales.count()

    # Nombre total d'unités vendues
    quantity_sales = sales.aggregate(total = Sum('quantity'))['total'] or 0
    
    revenue = 0
    cost = 0

    # Calcul du revenu et du coût des ventes
    for sale in sales.all():
        revenue += (sale.selling_price or 0) * (sale.quantity or 0)
        cost += (sale.buying_price or 0) * (sale.quantity or 0)

    # Calcul du profit des ventes
    profit = revenue - cost

    # Top produits vendus 
    top_selling_queryset = (
            sales
            .values(
                'product_id',
                'product__name',
                'product__selling_price'
            )
            .annotate(
                total_value = Sum("selling_value"),
                total_quantity = Sum('quantity')
            )
            .order_by('-total_value')
        )
    
    product_ids = [p["product_id"] for p in top_selling_queryset]
    products = Product.objects.in_bulk(product_ids)

    top_selling = []

    for p in top_selling_queryset:
        product = products[p["product_id"]]
        top_selling.append({
            'name' : p['product__name'],
            'sold' : p['total_quantity'],
            'remain' : product.stock_quantity,
            'price' : p['product__selling_price'],
            'total_value' : p['total_value']
        })
    

    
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

