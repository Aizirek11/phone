from django.db import models


class Polls(models.Model):
    brand = models.CharField(max_length=100)
    battery = models.IntegerField()
    date = models.DateField()
    color = models.CharField(max_length=100)
    memory = models.CharField(max_length=100)






    def __str__(self):
        return self.brand

# Create your models here.
