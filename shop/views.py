from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Item, Cart
from .forms import ProductForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# Create your views here.

def home(request):
    return render(request, 'shop/home.html')

def items(request):
    if request.user.is_authenticated:
        items = Item.objects.exclude(seller=request.user)
    else:
        items = Item.objects.all()
    return render(request, 'shop/items.html', {'items': items})

def item_detail(request, item_id=None):
    # todo: read the linked resources to proper render the image
    item = get_object_or_404(Item, id=item_id)
    return render(request, 'shop/item_detail.html', {'item': item})

@login_required(login_url='user:login')
def my_shop(request):
    items = Item.objects.filter(seller=request.user)
    if not items:
        messages.warning(request, 'No items in your shop.')
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.seller = request.user
            item.save()
            messages.success(request, 'Product successfully created!')
            return redirect('shop:my-shop')
        else:
            messages.error(request, 'Invalid data. Please, correct the product info.')
    else:
        form = ProductForm()
    return render(request, 'shop/my_shop.html', {'items': items, 'form': form})    

@login_required(login_url='user:login')
def create_item(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.seller = request.user
            item.save()
            messages.success(request, 'Product successfully created!')
            return redirect('shop:my-shop')
        else:
            messages.error(request,'Invalid data. Please, correct the product info.')
    else:
        form = ProductForm()
    return render(request, 'shop/create_item.html', {'form': form})

@login_required(login_url='user:login')
def update_item(request, item_id=None):
    item = get_object_or_404(Item, id=item_id)
    if item.seller != request.user:
        messages.warning(request, 'This is not your item')
        return redirect('shop:my-shop')
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item successfully updated!')
            return redirect('shop:my-shop')
    else:
        form = ProductForm(instance=item)
        return render(request, 'shop/update_item.html', {'form': form, 'item': item})
    
def delete_item(request, item_id=None):
    if item_id == None:
        return render(request, 'shop/delete_item_no_id.html')
    item = get_object_or_404(Item, id=item_id)
    if item.seller != request.user:
        messages.warning(request, 'This is not your item')

    item_name = item.name
    item.delete()
    return render(request, 'shop/delete_item.html', {'name': item_name})

@login_required(login_url='user:login')
def shopping_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    if not items:
        messages.warning(request, 'No items in your shopping cart.')
    return render(request, 'shop/shopping_cart.html', {'items': items})

@login_required(login_url='user:login')
def add_item_to_shopping_cart(request, item_id=None):
    item = get_object_or_404(Item, id=item_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart.items.add(item)
    messages.success(request, 'Item successfully added from your cart!')
    return redirect(request, 'shop:items')

@login_required(login_url='user:login')
def remove_item_from_shopping_cart(request, item_id=None):
    item = get_object_or_404(Item, id=item_id)
    cart = Cart.objects.get(user=request.user)
    if item in cart.items.all():
        cart.items.remove(item)
        messages.success(request, 'Item successfully removed from your cart!')
        return redirect('shop:shopping-cart')
    else:
        messages.error(request, 'The item is not in your cart.')
        return redirect(request, 'shop:shopping-cart')