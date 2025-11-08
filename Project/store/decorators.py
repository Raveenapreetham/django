from functools import wraps
from django.shortcuts import redirect

def login_Required(view_func):
    @wraps(view_func)
    def decorator_func(request):
        if 'username' not in request.session:
            return redirect('/login/')
        return view_func(request)
    return decorator_func