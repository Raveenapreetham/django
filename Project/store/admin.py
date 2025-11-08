from django.contrib import admin
from .models import  Register, Product, Feedback, Orderpage

# Register your models here.
admin.site.register(Register)
admin.site.register(Product)
admin.site.register(Feedback)
admin.site.register(Orderpage)

