from django.db import models





class human(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()



# Create your models here.
