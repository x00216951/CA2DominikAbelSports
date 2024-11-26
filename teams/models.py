from django.db import models
from shop.models import Sport

# Create your models here.
class Team(models.Model):
    sport = models.ForeignKey(Sport, related_name='teams', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='teams/')

    def __str__(self):
        return self.name