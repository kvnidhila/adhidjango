from django.db import models

# Create your models here.
from django.db import models
# Create your models here.
class Sbook(models.Model):
    name=models.CharField(max_length=20)
    author=models.CharField(max_length=20)
    price=models.IntegerField()
