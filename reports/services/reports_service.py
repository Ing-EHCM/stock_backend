from django.db.models import Q, Sum

from sales.models import Sale

def best_selling_category (start, end):
    """
    Retourne les ventes totales par catégorie entre start_date et end_date
    sous forme de liste de dictionnaires :
    [{'category': nom_catégorie, 'total_sale': total}]
    """
    best_selling_category = (
                Sale.objects
                .filter(
                    Q(sale_date__gte = start) 
                    & Q (sale_date__lte = end)
                )
                .values('product__category__name')
                .annotate(total = Sum('selling_value'))
                .order_by('product__category__name')
    )

    data = [
        {
                'category' : b['product__category__name'],
                'total' : b['total']
        }
            for b in best_selling_category
    ]

    return data


def best_selling_product(start, end):

    best_selling_product = (
            Sale.objects
            .filter(
                Q(sale_date__gte = start) 
                & Q (sale_date__lte = end)
            )
            .values('product__name','product__id' , 'product__category__name','product__quantity')
            .annotate(total_sale = Sum('selling_value'))
        )

    data =  [
        {
            'product_name': b['product__name'],
            'product_id': b['product__id'],
            'product_category': b['product__category__name'],
            'remain_quantity': b['product__quantity'],
            'total_sale' : b['total_sale']
        }

        for b in best_selling_product
    ]

    return data
