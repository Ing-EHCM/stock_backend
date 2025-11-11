

from products.models import Category


def get_categories_stats():

    categories = Category.objects

    number_of_categories = categories.count()
    
    data = {
        'total_categories' : number_of_categories, 
    }
    
    return data