from django.db import models

from stores.models import Store
from suppliers.models import Supplier

# Create your models here.


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique= True,
        verbose_name="Category"
    )

    class Meta :
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['-id']
    
    def __str__ (self):
        return self.name


class Product(models.Model):

    name = models.CharField(
        unique=True,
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

    unit = models.CharField(
        max_length=10,
        verbose_name= "unit of product"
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

    image_name = models.CharField(
        max_length=50,
        verbose_name='Image name'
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
        on_delete=models.PROTECT,
        related_name='product_category'
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        related_name='product_supplier'
    )

    class Meta :
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['-created_at']
    
    def __str__ (self) :
        return self.name
    
    @property
    def stock_quantity (self):
        # entries = self.movement_product.filter(movement_type = "ENTRY").aggregate(models.Sum('quantity'))['quantity__sum'] or 0 # type: ignore
        # releases = self.movement_product.filter(movement_type = "RELEASE").aggregate(models.Sum('quantity'))['quantity__sum'] or 0 # type: ignore
        # return entries - releases
        return self.quantity
    
    @property 
    def product_status (self) :
        if self.quantity > 0 and self.quantity >= self.threshold:
            return 'In_Stock'
        elif self.quantity > 0 and self.quantity < self.threshold:
            return 'Low_Stock'
        else :
            return 'Out_Stock'


    def save(self, *args, **kwargs):
        self.status = self.product_status
        super().save(*args, **kwargs)


class StockMovement(models.Model):

    description = models.CharField(
        max_length=250,
        verbose_name= "description"
    )

    quantity = models.PositiveIntegerField(
        verbose_name= "Quantity",
    )

    TYPE_CHOICES = [
        ('RELEASE', 'release'),
        ('ENTRY', 'entry'),
    ]

    movement_type = models.CharField(
        max_length=10,
        choices= TYPE_CHOICES,
        verbose_name= "Movement Type"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name= "Created date"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name= "Updated date"
    )

    product = models.ForeignKey(
        Product,
        on_delete= models.PROTECT,
        verbose_name= "Product",
        related_name= "movement_product"
    )

    store = models.ForeignKey(
        Store,
        on_delete= models.PROTECT,
        verbose_name= "Store "
    )

    class Meta :
        verbose_name = "Stock Movement"
        verbose_name_plural = "Stock Movements"
        ordering = ['-created_at']

    def __str__ (self):
        return f'{self.movement_type} - {self.product.name}'
    
    
    def save(self, *args, **kwargs) :

        """
            Enregistre un mouvement de stock.
            Si entrée de stock, on ajoute,
            Si sortie de stock, on retire 
        """

        # On vérifie s'il s'agit d'un modification
        if self.pk:
            old = StockMovement.objects.get(pk = self.pk)

            # On commence d'abord par corriger les précédents enregistrements
            if self.movement_type == 'ENTRY':
                self.product.quantity -= old.quantity
            elif self.movement_type== 'RELEASE':
                self.product.quantity += old.quantity

        # On enregistre les données données 
        if self.movement_type == 'ENTRY':
            self.product.quantity += self.quantity
        elif self.movement_type== 'RELEASE':
            if self.product.quantity < self.quantity:
                raise ValueError(f"Cannot release {self.quantity} items. Only {self.product.quantity} available.")
            self.product.quantity -= self.quantity

        # Enregistrement du produit 
        self.product.save()

        # Enregistrement du mouvement 
        super().save(*args, **kwargs)


    
    
