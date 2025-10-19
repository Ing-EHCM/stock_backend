from django.db import models

from products.models import Product
from stores.models import Store
from suppliers.models import Supplier
from users.models import CustomerUser

# Create your models here.

class Order (models.Model) :

    quantity = models.PositiveIntegerField(
        verbose_name="Quantity of order",
        default= 100,
    )

    order_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name= "Order date"
    )

    created_at = models.DateTimeField(
        auto_now=True,
        verbose_name= "Created Date"
    )
    update_at = models.DateTimeField(
        auto_now=True,
        verbose_name= "Update Date"
    )

    expected_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name= "Expected date"
    )

    status = models.CharField(
        verbose_name="Status",
        max_length=20,
        default='Confirmed'
    )

    order_value = models.PositiveIntegerField(
        verbose_name="Order value",
    )

    received = models.BooleanField(
        default=False
    )

    received_date = models.DateTimeField(
        auto_now_add=True
    )

    user = models.ForeignKey(
        CustomerUser,
        on_delete=models.CASCADE,
        verbose_name="User",
        related_name= 'user_order'
    )

    store = models.ForeignKey(
        Store,
        on_delete=models.CASCADE,
        verbose_name='Store',
        related_name='store_order'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='Product',
        related_name='product_order'
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        verbose_name='Supplier',
        related_name='supplier_order'
    )

