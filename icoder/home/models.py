from django.db import models
from datetime import datetime  

# Create your models here.

class Contact(models.Model):
    sno = models.AutoField(primary_key= True)
    name =models.CharField(max_length=50,default='')
    phone = models.CharField(max_length=14,default='')
    email =models.CharField(max_length=50,default='')
    content = models.TextField(max_length=500)
    date = models.DateTimeField(default=datetime.now(), blank=True)

    def __str__(self):
        return f'{self.name}'