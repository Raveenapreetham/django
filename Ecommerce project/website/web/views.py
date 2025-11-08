from django.shortcuts import render,redirect,HttpResponse
from datetime import datetime
from django.http import HttpResponse
from .models import User
from django.contrib import messages

# Create your views here.
def home(request):
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user_data={
            'username':username,
            'password':password
        }

        User.objects.create(**user_data)
        messages.success(request,"register successfully")
        return redirect('/login/')
    return render(request,'register.html')

    return HttpResponse("Hello Welcome")


sample={
    "username":"raveena",
    "password":123
}

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        admin=User.objects.filter(username=username,password=password).first()
        if username == admin.username and password == admin.password:
            request.session['username'] = username
            request.session['logged_in'] = datetime.now().strftime('%Y-%m-%d %H-%M:%S')
            return redirect('/hello/')
        return HttpResponse("Invalid username and password.")
    return render(request,'login.html')
def hello(request):
    if 'username' in request.session:
        username = request.session.get('username')
        login_in= request.session.get('logged_in')
        return HttpResponse(f'Hello,{username} ! you logged in at{login_in}.')
    return HttpResponse("You are not logged in.")
