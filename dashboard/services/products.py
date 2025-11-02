from django.db.models import Q, Sum, Count

from products.models import Product


def get_products_stats() :

    products = Product.objects.all()
    
    number_of_products = products.count()

    # Sommes de toutes les quantités de produits
    quantity_in_hand = Product.objects.aggregate(quantity_sum = Sum('quantity'))['quantity_sum'] or 0
        
    
    # Nombre de product en rupture 
    outStockCount = Product.objects.filter(Q(status = 'Out_Stock')).count()
    
    # Nombre de product en Low stock
    lowStockCount = Product.objects.filter(Q(status = 'Low_Stock')).count()
    
    data = {
        
        
        'number_products' : {'title' : "Products", "imageUrl" : "" , "quantity" : number_of_products, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : ''},

        'quantity_in_hand' : {'title' : "Products", "imageUrl" : "" , "quantity" : quantity_in_hand, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : 'quantity in hand'},

        'lowStockCount' : {'title' : "Products", "imageUrl" : "" , "quantity" : lowStockCount, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : 'Low Stock'},

        'lowStockCount' : {'title' : "Products", "imageUrl" : "" , "quantity" : outStockCount, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : 'Not in Stock'},
                        
    }

    return data

