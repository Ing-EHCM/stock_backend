from django.db import models

from suppliers.models import Supplier

# Create your models here.


class Category (models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Category"
    )

    class Meta :
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['-id']
    
    def __str__ (self):
        return self.name



class Product (models.Model):

    name = models.CharField(
        max_length=50,
        verbose_name='Name'
    )

    buying_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Buying Price"
    )

    selling_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Selling Price"
    )


    quantity = models.PositiveIntegerField(
        verbose_name="Quantity"
    )

    threshold = models.PositiveIntegerField(
        verbose_name="Threshold"
    )

    expiry_date = models.DateTimeField(
        verbose_name="Expiration Date"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created Date"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Last Updated Date"
    )

    STATUS_CHOICES = [
        ('In_Stock', 'In Stock'),
        ('Out_Stock', 'Out of Stock'),
        ('Low_Stock', 'Low Stock'),
    ]

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='Low_Stock'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='product_category'
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name='product'
    )

    class Meta :
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['-created_at']
    
    def __str__ (self) :
        return self.name
    
