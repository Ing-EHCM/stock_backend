from django.db.models import Q, Sum, Count

from products.models import Product


def get_products_stats() :

    products = Product.objects
    
    total_products = products.count()

    # Sommes de toutes les quantités de produits
    quantity_in_hand = products.aggregate(quantity_sum = Sum('quantity'))['quantity_sum'] or 0
    
    # Nombre de product en rupture 
    outStockCount = products.filter(Q(status = 'Out_Stock')).count()
    
    # Nombre de product en Low stock
    lowStockCount = products.filter(Q(status = 'Low_Stock')).count()


    # Low Quantity Stock

    Low_quantity_products = products.filter(Q(status = 'Low_Stock'))
    lists = []

    for p in Low_quantity_products:
        obj = {'nom' : p.name , 'remain' : p.stock_quantity, 'category' : p.category.name, 'image' : ''}
        lists.append(obj)

    list_products = Product.objects.all()
        
    # Remaining Stock
    product_all = products.all()

    data = {
        'total_products' : total_products,
        'quantity_in_hand' :quantity_in_hand,
        'lowStockCount' : lowStockCount,
        'outStockCount' : outStockCount,
        'Low_quantity_stocks' : lists,
    }

    return data

