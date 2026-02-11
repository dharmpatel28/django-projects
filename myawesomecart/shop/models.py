from django.db import models
from datetime import datetime

# Create your models here.
class Products(models.Model):
    product_id = models.AutoField
    product_name = models.CharField(max_length=50)
    category =models.CharField(max_length=50,default='')
    subcategory =models.CharField(max_length=50,default='')
    price = models.IntegerField(default=0)
    desc = models.CharField(max_length=100)
    pub_date = models.DateField()
    image = models.ImageField(upload_to='shop/images', default='')

    def __str__(self):
        return f"{self.product_name}"
    
class Contacts(models.Model):
    product_id = models.AutoField(primary_key= True)
    firstname = models.CharField(max_length=50)
    lastname =models.CharField(max_length=50,default='')
    email =models.CharField(max_length=50,default='')
    phone = models.CharField(max_length=50,default='')
    desc = models.CharField(max_length=500)
    pub_date = models.DateField(default=datetime.now())

    def __str__(self):
        return f"{self.firstname}{self.lastname}"    
    
class Orders(models.Model):
    order_id = models.AutoField(primary_key=True)
    items_json=models.CharField(max_length=5000)
    amount=models.CharField(max_length=100)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    zip=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.order_id}{self.name}"

class Orderupdates(models.Model):
    update_id = models.AutoField(primary_key=True)
    order_id=models.IntegerField(default='') 
    update_desc=models.CharField(max_length=5000)       
    timestamp=models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.update_desc[0:8]}"