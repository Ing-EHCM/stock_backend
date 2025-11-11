from django.db import models


# Create your models here.

class Supplier(models.Model):

    name = models.CharField(
        max_length=100,
        verbose_name= 'Supplier'
    )

    email = models.EmailField(
        max_length=255,
        null=True,
        blank= True,
        verbose_name='Email Adress'
    )

    phone = models.PositiveBigIntegerField(
        verbose_name= 'Phone'
    )

    takes_back_returns = models.BooleanField(
        verbose_name= 'takes_back_returns',
        default=True
    )

    address = models.CharField(
        max_length=255,
        null= True,
        blank= True,
        verbose_name= 'Address'
    )

    logo = models.CharField(
        max_length=255,
        null= True,
        blank= True,
        verbose_name= 'Logo'
    )

    created_at = models.DateTimeField(
        auto_now_add= True,
        verbose_name= "Created date"
    )

    updated_at = models.DateTimeField(
        auto_now_add= True,
        verbose_name= "Created date"
    )

     

    @property
    def on_the_way (self):
        on_the_way_quantity = self.supplier_order.filter(status = 'confirmed').aggregate(models.Sum('quantity'))['quantity__sum'] or 0 # type: ignore
        on_the_way_cost = self.supplier_order.filter(status = 'confirmed').aggregate(models.Sum('order_value'))['order_value__sum'] or 0 # type: ignore
        return {'on_the_way_quantity' : on_the_way_quantity , 'on_the_way_cost' : on_the_way_cost}

    class Meta :
        verbose_name = "Supplier"
        verbose_name_plural = "Suppliers"
        ordering = ['-id']

    def __str__ (self):
        return self.name