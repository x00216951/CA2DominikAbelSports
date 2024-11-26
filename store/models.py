from django.db import models
from teams.models import Team

class Product(models.Model):
    team = models.ForeignKey(Team, related_name='products', on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200)
    price = models.FloatField()
    image = models.ImageField(upload_to='store/', null=True, blank=True)


    def __str__(self):
        return self.name