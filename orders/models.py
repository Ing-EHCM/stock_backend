from django.utils import timezone
from django.db import models

from products.models import Product
from stores.models import Store
from suppliers.models import Supplier
from users.models import CustomerUser

# Create your models here.

class OrderStatus (models.TextChoices) : 
    ORDERED = 'ordered', 'Ordered'
    CONFIRMED = 'confirmed', 'Confirmed'
    DELIVERED = 'delivered', 'Delivered'
    RETURNED = 'returned', 'Returned'
    RECEIVED = 'received', 'Received'
    DELAYED = 'delayed', 'Delayed'



class Order (models.Model) :

    FORBIDDEN_STATUSES = {
    'confirm': {OrderStatus.DELIVERED, OrderStatus.RETURNED, OrderStatus.CONFIRMED, OrderStatus.RECEIVED, OrderStatus.DELAYED},
    'deliver': {OrderStatus.DELIVERED, OrderStatus.RETURNED, OrderStatus.ORDERED, OrderStatus.RECEIVED, OrderStatus.DELAYED},
    'return':  {OrderStatus.RETURNED, OrderStatus.ORDERED, OrderStatus.CONFIRMED, OrderStatus.RECEIVED, OrderStatus.DELAYED},
    'receive': {OrderStatus.RETURNED, OrderStatus.ORDERED, OrderStatus.CONFIRMED, OrderStatus.RECEIVED},
    'delete':  {OrderStatus.RECEIVED, OrderStatus.DELIVERED, OrderStatus.DELAYED},
    'edit':    {OrderStatus.RETURNED, OrderStatus.CONFIRMED, OrderStatus.RECEIVED, OrderStatus.DELAYED},
    }


    quantity = models.PositiveIntegerField(
        verbose_name="Quantity of order",
        default= 100,
    )

    order_date = models.DateTimeField(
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
        choices= OrderStatus.choices,
        default=OrderStatus.ORDERED
    )

    order_value = models.PositiveIntegerField(
        verbose_name="Order value",
    )

    received = models.BooleanField(
        default=False
    )

    received_date = models.DateTimeField(
        null= True,
        blank= True,
        verbose_name="Received date"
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

    class Meta :
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ['-created_at']

    def __str__ (self):
        return self.order_date
    
    def can_be (self, action):
        if action not in self.FORBIDDEN_STATUSES:
            raise ValueError(f"Action inconnue : '{action}'")
        return self.status not in self.FORBIDDEN_STATUSES[action]
    
    def mark_as_received (self) :
        if self.status == "delivered" and not self.received:
            self.product.quantity += self.quantity
            self.product.save()
            self.received = True
            self.received_date = timezone.now()
            self.save()
        else:
            return
    
    
    

       

         


