from django.db import models

class Sport(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='sports_images/')

    def __str__(self):
        return self.name
