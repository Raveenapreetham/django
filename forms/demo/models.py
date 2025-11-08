from django.db import models


# Create your models here.
class user(models.Model):
    username = models.CharField(max_length=100, null=False,blank=False)
    #age=models.IntegerField(null=False,blank=False)
    password = models.IntegerField(null=False, blank=False)
    #email = models.EmailField(max_length=100, null=False, blank=False)
    last_login = models.DateTimeField(auto_now=True)

def __str__(self):
    return self.username