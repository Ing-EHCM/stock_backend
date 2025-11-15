from django.utils import timezone
from django.db import models

from products.models import Product
from stores.models import Store
from suppliers.models import Supplier
from users.models import CustomerUser
from utils.validate import validate_date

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

    description = models.CharField(
        max_length=250,
        verbose_name= "order description"
    )

    quantity = models.PositiveIntegerField(
        verbose_name="Quantity of order",
        default= 1,
    )

    order_date = models.DateTimeField(
        verbose_name= "Order date"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name= "Created Date"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name= "Update Date"
    )

    expected_date = models.DateTimeField(
        verbose_name= "Expected date"
    )

    status = models.CharField(
        verbose_name="Status",
        max_length=20,
        choices= OrderStatus.choices,
        default=OrderStatus.ORDERED
    )

    order_value = models.PositiveIntegerField(
        blank=True,
        null=True,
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

    notify = models.BooleanField(
        blank=True,
        verbose_name= "Notify the date of delivery"
    )

    user = models.ForeignKey(
        CustomerUser,
        on_delete=models.PROTECT,
        verbose_name="User",
        related_name= 'user_order'
    )

    store = models.ForeignKey(
        Store,
        on_delete=models.PROTECT,
        verbose_name='Store',
        related_name='store_order'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        verbose_name='Product',
        related_name='product_order'
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        verbose_name='Supplier',
        related_name='supplier_order'
    )

    class Meta :
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ['-created_at']

    def __str__ (self):
        return f'{self.description}- Order {self.pk}'
    
    
    def can_be (self, action):
        if action not in self.FORBIDDEN_STATUSES:
            raise ValueError(f"Action inconnue : '{action}'")
        return self.status not in self.FORBIDDEN_STATUSES[action]
    
    def mark_as_received (self) :
        """
        Marque la commande comme reçue si elle a été livrée.
        Met à jour le stock du produit et la date de réception.
        """
        if self.status == OrderStatus.DELIVERED and not self.received:
            # Mise à jour du stock du produit
            self.product.quantity += self.quantity
            self.product.save()

             # Mise à jour de la commande
            self.received = True
            self.received_date = timezone.now()

             # Sauvegarde directe sans risque de boucle et limité uniquement aux champs indiqués
            super().save(update_fields=['received', 'received_date'])


    def save(self, *args, **kwargs) :

        """
        Sauvegarde de la commande avec validation des dates,
        calcul de order_value et vérification de la quantité.
        """
        
         # Vérification que la quantité est positive
        if self.quantity <=0:
            raise ValueError("Quantity must be positive")
        
        # Validation des dates pour s'assurer qu'elles sont 'aware'
        self.order_date = validate_date(self.order_date)
        self.expected_date = validate_date(self.expected_date)

        # Calcul automatique de order_value si non fourni
        if self.order_value is None:
            self.order_value = self.product.buying_price * self.quantity
        
        super().save(*args, **kwargs)
    
    
    

       

         


