from django.shortcuts import render
from django.http import HttpResponse
from .models import Item

# Create your views here.

def create_item(request):
    return HttpResponse('This is the create_item view')

def update_item(request, item_id=None):
    return HttpResponse('This is the update_item view')