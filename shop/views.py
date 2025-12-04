from django.shortcuts import render
from django.http import HttpResponse
from .models import Items

# Create your views here.

def home(request):
    return HttpResponse('Welcome to the ExoMarket!')

def items(request):
    return HttpResponse('This is the items view')

def item_detail(request, id=None):
    return HttpResponse('This is the item_detail view')

def shopping_cart(request):
    return HttpResponse('This is the shopping cart view')
