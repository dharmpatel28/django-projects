from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now

# Create your models here.


class Post(models.Model):
    sno = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    content = models.TextField()
    slug = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    image = models.ImageField(upload_to='blog/images', default='')
    views = models.IntegerField(default=0)
    date = models.DateTimeField(default=now)

    def __str__(self):
        return f"{self.title} by {self.author}"


class Userresponse(models.Model):
    sno = models.AutoField(primary_key=True)
    comment=models.TextField()
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    post=models.ForeignKey(Post, on_delete=models.CASCADE)
    parent=models.ForeignKey('self',on_delete=models.CASCADE, null=True)
    date= models.DateTimeField(default=now)

    def __str__(self):
        return f"{self.comment} by {self.user}"