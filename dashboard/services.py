

from products.models import Product, Category
from suppliers.models import Supplier


def get_products_stats() :

    categories = Category.objects.all()
    products = Product.objects.all()
    
    number_of_categories = categories.count()
    number_of_products = products.count()
    
    number_product_out_of_stock = products.filter(status = 'Out_Stock').count()

    data = {
        'number_of_categories' : number_of_categories,
        'number_of_products' : number_of_products,
        'number_product_out_of_stock' : number_product_out_of_stock,
    }

    return data


def get_suppliers_stats():

    suppliers = Supplier.objects.all()

    number_of_suppliers = suppliers.count()

    data = {
        'number_of_suppliers' : number_of_suppliers
    }

    return data

def get_orders_stats() :

    data = {
        'number_of_suppliers' : 0
    }

    return data

