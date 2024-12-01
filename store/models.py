from django.db import models
from teams.models import Team
from django.urls import reverse
import uuid

class Product(models.Model):
    id = models.UUIDField(primary_key=True,
                          default=uuid.uuid4,
                          editable=False)
    team = models.ForeignKey(Team, related_name='products', on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200)
    price = models.FloatField()
    image = models.ImageField(upload_to='store/', null=True, blank=True)
    description = models.TextField(blank = True)
    stock = models.IntegerField(null=True, blank=True)
    available = models.BooleanField(default=True)


    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('store:product_detail', args=[self.id])
