from django.utils import timezone
from datetime import timedelta

from django.db import models

from suppliers.models import Supplier

def get_suppliers_stats():

    today  = timezone.now().date()

    # Date il y a 7 jours 
    seven_days_ago = today - timedelta(days=7)

    suppliers_all = Supplier.objects.all()

    new_suppliers_last_7_days = Supplier.objects.filter(created_at__gte = seven_days_ago)

    

    suppliers = suppliers_all

    total_suppliers = suppliers.count()
    on_the_way_total = sum(s.on_the_way['on_the_way_quantity'] for s in suppliers)
    on_the_way_cost = sum(s.on_the_way['on_the_way_cost'] for s in suppliers)

    data = {
        'total_suppliers' : total_suppliers,
        'new_suppliers' : suppliers.count(),
        'on_the_way_total' : on_the_way_total,
        'on_the_way_cost' : on_the_way_cost,
    }

    return data
