

from products.models import Category


def get_categories_stats():

    categories = Category.objects
    number_of_categories = categories.count()
    
    data = {
        'categories' : {'title' : "Categories", "imageUrl" : "" , "quantity" : number_of_categories, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : ''}
    }
    
    return data