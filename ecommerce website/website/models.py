from django.db import models

# Create your models here.

class User(models.Model):
    username = models.CharField(max_length=200,null=False,blank=False)
    password = models.CharField(max_length=255)
    description=models.TextField()
    image=models.ImageField(upload_to='products/',blank=True,null=True)
    # last_login = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.username
