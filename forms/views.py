from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Item
from .forms import ProductForm

# Create your views here.

def create_item(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse(f'Product successfully created!')
        return HttpResponse('Invalid data. Please, correct the product info.')
    else:
        form = ProductForm()
        return render(request, 'forms/create_item.html', {'form': form})


def update_item(request, item_id=None):
    item = get_object_or_404(Item, id=item_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return HttpResponse('Updated')
    else:
        form = ProductForm(instance=item)
        return render(request, 'forms/update_item.html', {'form': form, 'item': item})
