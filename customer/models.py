from django.db import models

# Create your models here.

# Create your models here.
class cust_register(models.Model):
    name  = models.CharField()
    email = models.CharField()
    password = models.CharField()
    phone = models.CharField()
    city = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)

class cust_login(models.Model):
    email = models.CharField()
    password = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)