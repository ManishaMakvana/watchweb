from django.db import models

# Create your models here.

class watchhome(models.Model):
    wname = models.CharField()
    wprice = models.CharField()
    wdescription = models.CharField()
    images = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.wname
