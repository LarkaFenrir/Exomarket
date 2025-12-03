from django.shortcuts import render
from django.http import HttpResponse
from .models import Items, Users

# Create your views here.

def home(request):
    return HttpResponse('Welcome to the ExoMarket!')

def items(request):
    pass

def item_detail(request, id=None):
    pass

def shopping_cart(request):
    pass

def user_profile(request):
    pass