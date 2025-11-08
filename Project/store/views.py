from django.shortcuts import render,redirect
from django.contrib import messages
from flask import json
from decimal import Decimal
from django.http import JsonResponse
from .models import Register,Product,Feedback, Orderpage
from datetime import datetime
from .decorators import login_Required

#Home
def Home_page(request):
    return render(request,'home.html')

#Register Page
def Register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone_num=request.POST.get('phone_num')
        if Register.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect('/register/')
        if Register.objects.filter(email=email).exists():
            messages.error(request,'Email already exists')
            return redirect('/register/')
        if password != confirm_password:
            messages.error(request,'Password do not match')
            return redirect('/register/')
        Data={'username': username, 'email': email, 'password': password, 'phone_num':phone_num}
        Register.objects.create(**Data)
        messages.success(request,"Registration successfully")
        return redirect('/login/')
    return render(request,'register.html')

#Login Page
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

#Dashboard
def dashboard(request):
    return render(request,'dashboard.html')

#Cart Page
def Cart_page(request):
    cart_items=Product.objects.all()
    return render(request,'cart.html',{'cart_items':cart_items})

#Add Cart
def Addcart(request):
    if request.method == 'POST':
        product_category = request.POST.get('category')
        product_name = request.POST.get('name')
        product_image = request.POST.get('image')
        product_price = request.POST.get('price')
        product={'product_category':product_category,'product_name':product_name,'product_image':product_image,'product_price':product_price}
        if product:
            Product.objects.create(**product)
            return redirect('/cart/')
    category=request.POST.get('category','mobile')
    all_category=['mobile','laptop','kurtis','saree', 'shirts',
                   'bags', 'skincare','toys','helmet','watches',
                   'fruits','nuts'
    ]
    if category not in all_category:
        category='mobile'
    return render(request,f'{category}.html')

# mobile
def mobile(request):
    return render(request,'mobile.html')

# laptop
def laptop(request):
    return render(request,'laptop.html')

# kurtis
def kurtis(request):
    return render(request,'kurtis.html')

# saree
def saree(request):
    return render(request,'saree.html')


# shirts
def shirts(request):
    return render(request,'shirts.html')

# bags
def bags(request):
    return render(request,'bags.html')

# skincare
def skincare(request):
    return render(request,'skincare.html')

# toys
def toys(request):
    return render(request,'toys.html')

# helmets
def helmet(request):
    return render(request,'helmet.html')

# watches
def watches(request):
    return render(request,'watches.html')

# fruits
def fruits(request):
    return render(request,'fruits.html')

# nuts
def nuts(request):
    return render(request,'nuts.html')

#Remove Cart
def Remove_cart(request,id:int):
    if request.method == 'POST':
        item=Product.objects.get(id=id)
        item.delete()
        messages.success(request, "Item removed for cart")
    return redirect('/cart/')

# Logout Page
def Logout_page(request):
    request.session.flush()
    return redirect('/login/')

# About
def About(request):
    return render(request,'about.html')

# Quality
def update_cart_quantity(request, item_id):
    if request.method == "POST":
        data = json.loads(request.body)
        quantity = int(data.get("quantity", 1))
        cart_item = Product.objects.get(id=item_id, user=request.user)
        cart_item.quantity = quantity
        cart_item.save()
        return JsonResponse({"success": True, "quantity": quantity})
    return JsonResponse({"success": False})

# contact
def Contact(request):
    return render(request,'contact.html')

#Account page
def account_page(request):
    user = Register.objects.get(username=request.session['username'])
    if request.method == 'POST':
        new_phone_no = request.POST.get('mobile')
        user.phone_num = new_phone_no
        user.save()
    context = {
        'user': user
    }
    return render(request,'account.html',context)

#Feedback
def Feedback_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        rate= request.POST.get('rating')
        message = request.POST.get('message')
        user={'name':name,'email':email,'rate':rate,'message':message}
        Feedback.objects.create(**user)
        messages.success(request, "Thank you for your feedback!")
        return redirect('/feedback/')
    return render(request,'feedback.html')



# Order
def Buy_now(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        image = request.POST.get('image')
        category = request.POST.get('category')
        quantity = request.POST.get('quantity')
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

#place order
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
        return render( request, "success.html", {"order": order, "total_price": total_amount})
    return redirect("/home/")