from django.db.models import Sum, Q
from django.utils import timezone
from datetime import timedelta

from orders.models import Order
from products.models import Product, Category
from sales.models import Sale
from suppliers.models import Supplier

today  = timezone.now().date()

 # Date il y a 7 jours 
seven_days_ago = today - timedelta(days=7)




