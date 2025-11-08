from django.db import models
# Create your models here.
class Register(models.Model):
    name = models.CharField(max_length=100, null=False,blank=False)
    email = models.EmailField(null=False, blank=False)
    password = models.CharField(max_length=100, null=True,blank=False)
    confirm_password = models.CharField(max_length=100, null=False,blank=False)

def __str__(self):
    return self.name


