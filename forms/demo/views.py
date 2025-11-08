from django.shortcuts import render,redirect
from datetime import datetime
from django.http import HttpResponse
from .models import user

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Home Page")

 #def get_user_info(request):
    #if request.method == "POST":
       # name = request.post.get('name')
       # email = request.post.get('email')
       # age = request.post.get('age')
       # return_dict = {
           # 'name': name,
           # 'email':email,
           # 'age' : age
      #  }
        #SampleModel.objects.create(** return_dict)

    #return render(request,'user_info.html')

 #def get_all_data_from_db(request):
    #user_data = SampleModel.objects.all()

    #listed_data = []

   # for data in user_data:
        #listed_data. append({
                #'name': data.name,
                #'email': data.email,
                #'age': data.age,
                #'id': data.id
    # })
    #return render(request, 'data.html',{'user_data': listed_data})

#update info
 #def update_user_data(request, id : int):
    #user_data = SampleModel.objects.get(id=id)

    #if request.method =='POST':
       # user_data.name = request.POST.get('name')
       # user_data.email = request.POST.get('email')
        #user_data.age = request.POST.get('age')
        #user_data.save()

        #return render(request, 'update_user.html')
#delete info
 #def delete_user_data(request, id : int):

  #  if request.method == 'POST':
   #     user_data = SampleModel.objects.get(id=id)
    #    user_data.delete()

    #return redirect('/data/')
#session

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        admin= user.objects.filter(username=username, password=password).first()

        if username == admin["username"] and password == admin["password"]:
            request.session['username'] = username
            request.session['logged_in'] = datetime.now().strftime('%Y-%m-%d %H-%M:%S')
            return redirect('/hello/')
        return HttpResponse("Invalid credentials, please try again.")

    return render(request, 'reg.html')

def hello(request):
    if 'username' in request.session:
        username = request.session.get('username')
        login_in = request.session.get('logged_in')
        return HttpResponse(f"Hello, {username} ! you logged in at {login_in}.")
    return HttpResponse("you are not logged in.")