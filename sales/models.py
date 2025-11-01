from django.db import models

from products.models import Product
from users.models import CustomerUser

# Create your models here.

class Sale (models.Model) :

    name = models.CharField(
        max_length= 200,
        verbose_name= "name of sale"
    )

    sale_date = models.DateTimeField(
        auto_now_add= True,
        verbose_name= "sale date"
    )

    quantity = models.PositiveIntegerField(
        verbose_name=" sale quantity"
    )

    created_at = models.DateTimeField(
        auto_now_add= True,
        verbose_name= "created date",
    )

    updated_at = models.DateTimeField(
        auto_now = True,
        verbose_name= "updated date",
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name= "product saled",
        related_name= "sale_product"
    )

    user = models.ForeignKey(
        CustomerUser,
        on_delete=models.CASCADE,
        verbose_name= "user sale",
        related_name= "sale_user"
    )

    class Meta : 
        verbose_name = "Sale"
        verbose_name_plural = "Sales"
        ordering = ['-created_at']

    def __str__ (self):
        return f'{self.name}'


    @property
    def selling_value (self) :
        return self.quantity * self.product.selling_price


    
