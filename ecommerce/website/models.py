from django.db import models

# Create your models here.


class Register(models.Model):
    username = models.CharField(max_length=200,blank=False, null=False)
    email = models.EmailField(max_length=255)
    password=models.CharField(max_length=50,blank=False, null=False)

    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username

class Product(models.Model):
    category=models.CharField(max_length=50,blank=False,null=False)
    name=models.CharField(max_length=50,blank=False,null=False)
    image=models.ImageField(upload_to='product/')
    price=models.IntegerField(blank=False,null=False)
    add_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



