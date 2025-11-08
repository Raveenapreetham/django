from django.db import models

# Create your models here.

class reg(models.Model):
    name = models.CharField(max_length=50, null=False, blank=False)
    email_id = models.EmailField(max_length=50, null=False, blank=False)
    age = models.IntegerField(null=False, blank=False)
    gender = models.CharField(null=False, blank=False)
    password = models.CharField(max_length=100, null=False, blank=False)
    confirm_password = models.CharField(max_length=100, null=False, blank=False)
def __str__(self):
    return self.name

class details(models.Model):
    name = models.CharField(max_length=50, null=False, blank=False)
    email_id = models.EmailField(max_length=50,null=False, blank=False)
    result = models.CharField(null=False, blank=False)
def __str__(self):
    return self.email.id

class student_marks(models.Model):
    name = models.CharField(max_length=50, null=False, blank=False)
    tamil = models.IntegerField(null=False, blank=False)
    english = models.IntegerField(null=False, blank=False)
    maths = models.IntegerField(null=False, blank=False)
    science = models.IntegerField(null=False, blank=False)
    social = models.IntegerField(null=False,blank=False)
    total = models.IntegerField(null=False, blank=False)

def __str__(self):
    return self.total


class registration_form(models.Model):
    name = models.CharField(max_length=50, null=False, blank=False)
    reg_no = models.IntegerField(null=False,blank=False)
    department = models.CharField(null=False, blank=False)
    email_id = models.EmailField(max_length=50, null=False, blank=False)
    date_of_birth = models.DateField(null=False, blank=False)
    father_name = models.CharField(max_length=100,null=False, blank=False)
    mother_name = models.CharField(max_length=100,null=False,blank=False)
    gender = models.CharField(null=False, blank=False)
    age = models.IntegerField(null=False, blank=False)
    phone_number = models.IntegerField(null=False, blank=False)
    address = models.TextField(max_length=200, null=False, blank=False)

def __str__(self):
    return self.reg_no


class profile(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    profile_pic = models.ImageField(upload_to='bikes/', null=True, blank=True)

def __str__(self):
        return self.profile_picclass


class product(models.Model):
    product_name = models.CharField(max_length=150, null=False, blank=False)
    available = models.BooleanField(null=True,blank=True)

def __str__(self):
    return self.product_name

class bin(models.Model):
    data = models.BinaryField(null=False, blank=False)

def __str__(self):
    return self.data


