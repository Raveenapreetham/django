from django.shortcuts import HttpResponse,render, redirect
from django.contrib import messages
from .models import Register

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Home Page")

def reg(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request,'Passwords do not match')
            return redirect('reg')
        data = {
              'name': name,
              'email': email,
                'password': password
            }
        Register.objects.create(**data)
        messages.success(request,"Registration successful!")
        return redirect('reg')
    return render(request,'index.html')




