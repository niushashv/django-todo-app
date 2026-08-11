from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render



@login_required
def indexView(request):
    return render (request , 'todo/index.html')


def logoutView(request):
    logout(request)
    return redirect('rest_framework:login')
