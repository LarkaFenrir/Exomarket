from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Item
from .forms import ProductForm
# from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return render(request, 'shop/home.html')

# it will probably be splitted when I add "catalogue" and "my shop" to the nav
def items(request):
    if request.user.is_authenticated:
        items = Item.objects.filter(seller=request.user)
    else:
        items = Item.objects.all()
    return render(request, 'shop/items.html', {'items': items})

def item_detail(request, item_id=None):
    # todo: read the linked resources to proper render the image
    item = get_object_or_404(Item, id=item_id)
    return render(request, 'shop/item_detail.html', {'item': item})

def shopping_cart(request):
    return render(request, 'shop/shopping_cart.html')

# when I will have the login form:
# @login_required(login_url="shop/login.html")
def create_item(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.seller = request.user
            item.save()
            return HttpResponse(f'Product successfully created!')
        return HttpResponse('Invalid data. Please, correct the product info.')
    else:
        form = ProductForm()
        return render(request, 'shop/create_item.html', {'form': form})
    
def update_item(request, item_id=None):
    item = get_object_or_404(Item, id=item_id)
    if item.seller != request.user:
        return HttpResponse("This is not your item")
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return HttpResponse('Updated')
    else:
        form = ProductForm(instance=item)
        return render(request, 'shop/update_item.html', {'form': form, 'item': item})
    
def delete_item(request, item_id=None):
    if item_id == None:
        return render(request, 'shop/delete_item_no_id.html')
    item = get_object_or_404(Item, id=item_id)
    if item.seller != request.user:
        return HttpResponse("This is not your item")
    item_name = item.name
    item.delete()
    return render(request, 'shop/delete_item.html', {'name': item_name})
