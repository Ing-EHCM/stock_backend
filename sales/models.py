from django.db import models

from products.models import Product
from users.models import CustomerUser
from utils.validate import validate_date

# Create your models here.

class Sale (models.Model) :

    name = models.CharField(
        max_length= 200,
        verbose_name= "name of sale"
    )

    sale_date = models.DateTimeField(
        verbose_name= "sale date"
    )

    quantity = models.PositiveIntegerField(
        verbose_name=" sale quantity"
    )

    buying_price = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Buying Price"
    )

    selling_price = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Selling Price"
    )

    selling_value = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Selling value"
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
        on_delete=models.PROTECT,
        verbose_name= "product saled",
        related_name= "sale_product"
    )

    user = models.ForeignKey(
        CustomerUser,
        on_delete=models.PROTECT,
        verbose_name= "user sale",
        related_name= "sale_user"
    )

    class Meta : 
        verbose_name = "Sale"
        verbose_name_plural = "Sales"
        ordering = ['-created_at']

    def __str__ (self):
        return f'{self.name}'


    def save(self, *args, **kwargs):

        # Validation de la date
        self.sale_date = validate_date(self.sale_date)

        if self.buying_price is None:
            self.buying_price = self.product.buying_price

        if self.selling_price is None:
            self.selling_price = self.product.selling_price

        if self.selling_value is None:
            self.selling_value = self.quantity * self.product.selling_price
        
        # ✅ Mise à jour du stock
        if self.product.quantity < self.quantity:
            raise ValueError("Quantité insuffisante en stock")
        
        self.product.quantity -= self.quantity
        self.product.save()
            
        super().save(*args, **kwargs)


    
