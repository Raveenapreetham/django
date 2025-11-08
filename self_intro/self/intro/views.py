from django.shortcuts import HttpResponse

# Create your views here.
def homes(request):
    return HttpResponse(
 
             '<h3>Good morning Sir,</h3>'
             '<h3>First of all, Thank you for giving me this opportunity to introduce myself.</h3>'
             '<h3>My name is:<button>Raveena Preetham</button></h3>'
             '<h3>I am from Villupuram</h3>'
             '<h3>I did my graduation in BSC.Computer Science at Sanghamam college of arts and science from annamalai university(with CGPA of 75%)</h3>'
             '<h3>I am completed Internship on <button>Full Stack Development</button></h3>'
             '<h3>I have completed certification on full stack development, python and excel</h3>'
             '<h3>I have strong knowledge in HTML,CSS,Excel and basic of python,flask</h3><br>'
             '<h4>Thats all about me, Thank you</h4>'
            

             )