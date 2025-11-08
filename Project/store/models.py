from django.db import models

class Register(models.Model):
    username = models.CharField(max_length=50,blank=False,null=False )
    email = models.EmailField(max_length=50,blank=False,null=False)
    password = models.CharField(max_length=50,blank=False, null=False)
    phone_num=models.IntegerField(blank=False,null=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class Product(models.Model):
    product_category=models.CharField(max_length=50,blank=False,null=False)
    product_name=models.CharField(max_length=50,blank=False,null=False)
    product_image=models.ImageField(upload_to='product/')
    product_price=models.IntegerField(blank=False,null=False)
    quantity=models.IntegerField(default=1)
    product_add_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name

class Feedback(models.Model):
    name = models.CharField(max_length=50,blank=False,null=False)
    email = models.EmailField(max_length=50,blank=False,null=False)
    rate = models.IntegerField(blank=False,null=False)
    message = models.TextField(blank=False,null=False)
    Feedback_submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Orderpage(models.Model):
    CATEGORY_CHOICES = [
        ("laptop", "laptop"),
        ("mobile", "mobile"),
        ("nuts", "nuts"),
        ("saree", "saree"),
        ("toys", "toys"),
        ("shirts", "shirts"),
        ("skincare", "skincare"),
        ("watches", "watches"),
        ("fruits","fruits"),
        ("bags","bags"),
        ("helmet","helmet"),
        ("kurtis","kurtis")
    ]
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="other")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.URLField(max_length=500)
    customer_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    quantity=models.IntegerField(default=1)
    gst = models.DecimalField(max_digits=10, decimal_places=2,default=0)
    discount = models.DecimalField(max_digits=10, decimal_places=2,default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2,default=0)
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order: {self.name} ({self.customer_name})"