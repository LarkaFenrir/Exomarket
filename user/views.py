from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import CustomUserForm
from django.contrib.auth import authenticate, login, logout


# Create your views here.

def home(request):
    return HttpResponse('Welcome to the customer area!\nPlease register or login')

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('shop:home')
    else:
        return render(request, 'user/login.html')
    
def logout_user(request):
    logout(request)
    return redirect('shop:home')

def register(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(username=username, password=password)
            return redirect('shop:home')
    else:
        form = CustomUserForm()
    return render(request, 'user/register.html', {'form': form})

def user_profile(request):
    pass
    
