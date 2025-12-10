from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from forms.models import Item

# Create your views here.

def home(request):
    return render(request, 'shop/home.html')

def items(request):
    items = Item.objects.all()
    return render(request, 'shop/items.html', {'items': items})

def item_detail(request, item_id=None):
    # todo: read the linked resources to proper render the image
    item = get_object_or_404(Item, id=item_id)
    return render(request, 'shop/item_detail.html', context={'item': item})

def shopping_cart(request):
    return HttpResponse('This is the shopping cart view')
