from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    tags = models.JSONField(default=list)
    image = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title
