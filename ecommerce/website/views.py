from django.shortcuts import render,redirect,HttpResponse
from datetime import datetime
from django.http import HttpResponse
from .models import Register,Product
from django.contrib import messages

def home(request):
    return render(request,'home.html')

def Register_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if Register.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('/register/')

        if Register.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('/register/')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('/register/')

        user = Register.objects.create(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Registration successful! Please log in.")
        return redirect('/login/')
    return render(request, 'register.html')


def Login_page(request):
    if request.method =='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=Register.objects.filter(username=username,password=password).first()
        if user:
            request.session['username']=username
            request.session['Login_at']=datetime.now().strftime("%y-%m-%d %H:%M:%S")
            return redirect('/dashboard/')
        else:
            messages.error(request,'Invalid username or password')
    return render(request,'login.html')

#---- Logout ----
def Logout_page(request):
    request.session.flush()
    return redirect('/login/')

def dashboard(request):
    return render(request, 'dashboard.html')

def Shirts(request):
    return render(request, 'shirts.html')

def Kurtis(request):
    return render(request, 'kurtis.html')

def Saree(request):
    return render(request, 'saree.html')

def Bags(request):
    return render(request, 'bag.html')

def Mobile(request):
    return render(request, 'mobile.html')

def AddToCart(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        name = request.POST.get('name')
        price = request.POST.get('price')
        image = request.POST.get('image')
        data = {'category':category,'name':name,'price':price, 'image':image}
        if data:
            Product.objects.create(**data)
            return redirect('/cart/')
    category=request.POST.get('category','mobile')
    all_category=['Mobile','Saree','Kurtis','Shirts','Bags']
    if category not in all_category:
        category='Mobile'
    return render(request,f'{category}.html')

def Cart(request):
    cart_items=Product.objects.all()
    return render(request,'cart.html',{'cart_items':cart_items})

def Remove_cart(request,id:int):
    if request.method == 'POST':
        item=Product.objects.get(id=id)
        item.delete()
        messages.success(request, "Item removed for cart")
    return redirect('/cart/')

def Profile(request):
    user = Register.objects.get(username=request.session['username'])
    if request.method == 'POST':
        user.save()
    return render(request,'profile.html',{'user': user})

def Buy_now(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get("price")
        image = request.POST.get("image")
        category = request.POST.get("category")
        quantity = request.POST.get("quantity")
        price = Decimal(price)
        quantity = int(quantity)
        subtotal = price * quantity
        gst = subtotal * Decimal("0.2")
        discount = subtotal * Decimal("0.25")
        total = subtotal + gst - discount

        order = {
            "name": name,
            "price": price,
            "image": image,
            "category": category,
            "quantity": quantity,
            "subtotal": subtotal,
            "gst": gst,
            "discount": discount,
            "total": total
        }

        return render(request, "placeorder.html", {"order": order, 'price':order['price'] * order['quantity']})
    return redirect("/home/")

def Place_order(request):
    if request.method == "POST":
        name = request.POST.get("name")
        price = Decimal(request.POST.get("price"))
        image = request.POST.get("image")
        category = request.POST.get("category")
        quantity = int(request.POST.get("quantity"))
        customer_name = request.POST.get("customer_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        subtotal = price * quantity
        gst = subtotal * Decimal("0.2")
        discount = subtotal * Decimal("0.25")
        total_amount = subtotal + gst - discount

        order = Orderpage.objects.create(
            name=name,
            category=category,
            price=price,
            image=image,
            quantity=quantity,
            customer_name=customer_name,
            email=email,
            phone=phone,
            address=address,
            gst=gst,
            discount=discount,
            total_amount=total_amount
        )
        return render( request, "success.html", {"order": order, "total_price": total_amount,})
    return redirect("/home/")
def Contact(request):
    return render(request,'contact.html')






