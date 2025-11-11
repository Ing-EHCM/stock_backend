from django.db import models

# Create your models here.

class Store (models.Model):

    branch = models.CharField(
        max_length= 50,
        verbose_name='Branch'
    )

    name = models.CharField(
        max_length= 50,
        verbose_name='Name'
    )

    address = models.CharField(
        max_length= 200,
        verbose_name='Address'
    )

    phone = models.PositiveBigIntegerField(
        default=777777777,
        verbose_name='Phone'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created date',
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Update date',
    )


    class Meta :
        verbose_name = 'Store'
        verbose_name_plural = 'Stores'
        ordering = ['-created_at']

    def __str__ (self):
        return self.name
