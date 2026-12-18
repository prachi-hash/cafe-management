from django.db import models


class CafeItem(models.Model):
    CATEGORY_CHOICES = [
        ('veg', 'Veg'),
        ('non_veg', 'Non-Veg'),
    ]

    name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES,
        default='veg',
    )
    description = models.CharField(max_length=255, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name