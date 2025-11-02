




from suppliers.models import Supplier


def get_suppliers_stats():

    suppliers = Supplier.objects.all()

    number_of_suppliers = suppliers.count()

    data = {
        'suppliers' : {'title' : "Suppliers", "imageUrl" : "" , "quantity" : number_of_suppliers, 
                        'amount' : 0, 'critera' : 'Last 7 days', 'section' : ''},
                        
    }

    return data
