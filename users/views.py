from django.shortcuts import render
from django.http import HttpResponse
from .models import Users

# Create your views here.

def home(request):
    return HttpResponse('Welcome to the customer area!\nPlease register or login')

def login(request):
    return HttpResponse('This is the login view')

def sign_up(request):
    return HttpResponse('This is the sign up view')

def user_profile(request):
    return HttpResponse('This is the user profile view')
