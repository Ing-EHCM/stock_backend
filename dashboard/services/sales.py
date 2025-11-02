from datetime import timedelta
from django.db.models import Sum, Q
from django.utils import timezone



from sales.models import Sale


today  = timezone.now().date()

 # Date il y a 7 jours 
seven_days_ago = today - timedelta(days=7)

def get_sales_stats() :
    sales = Sale.objects.all()
    # Ventes 7 derniers jours
    sales_last_7days = Sale.objects.filter(sale_date__gte = seven_days_ago)

    number_sales = sales_last_7days.count()
    quantity_sales = sales_last_7days.aggregate(quantity_sum = Sum('quantity'))['quantity_sum'] or 0
    revenue = 0
    cost = 0

    for sale in sales_last_7days:
        revenue += sale.selling_price * sale.quantity
        cost += sale.buying_price * sale.quantity

    profit = revenue - cost

    top3_selling_queryset = Sale.objects.all().order_by('-selling_value')[0:3]
    top3_selling = []
    for s in top3_selling_queryset:
        obj = {'name' : s.product.name, 'soldeQuantity' : s.product.quantity, 'remainingQuantity' :s.product.stock_quantity}
        top3_selling.append(obj)
    
    data = {
        'number_sales' : {'title' : "Sales", "imageUrl": "" ,"quantity" : number_sales, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : 'Sales'},

        'quantity_sales' : {'title' : "Sales", "imageUrl": "" ,"quantity" : quantity_sales, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : 'Sales'},

        'revenue' : {'title' : "", "imageUrl": "" , "quantity" : 0, 
                        'amount' : revenue, 'critera' : 'Last 7 days', 'section' : 'Revenue'},

        'cost' : {'title' : "", "imageUrl": "" , "quantity" : 0, 
                        'amount' : cost, 'critera' : 'Last 7 days', 'section' : 'Cost'},

        'profit' : {'title' : "", "imageUrl": "" , "quantity" : 0, 
                        'amount' :profit, 'critera' : 'Last 7 days', 'section' : 'Profit'},
        'top3_selling' : top3_selling
    }

    return data

