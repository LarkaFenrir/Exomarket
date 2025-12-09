from django.shortcuts import render
from django.http import HttpResponse
from .models import Items

# Create your views here.

def home(request):
    return render(request, 'shop/home.html')

def create_item(request):
    return HttpResponse('This is the create_item view')

def update_item(request):
    return HttpResponse('This is the update_item view')

def items(request):
    items = Items.objects.all()
    return render(request, 'shop/items.html', {'items': items})

def item_detail(request, id=None):
    return HttpResponse('This is the item_detail view')

def shopping_cart(request):
    return HttpResponse('This is the shopping cart view')
