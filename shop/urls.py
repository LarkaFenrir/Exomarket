"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import (
    home,
    items,
    item_detail,
    create_item,
    update_item,
    delete_item,
    my_shop,
    shopping_cart,
    add_item_to_shopping_cart,
    remove_item_from_shopping_cart
)

app_name = 'shop'
urlpatterns = [
    path('', home, name='home'),
    path('items/', items, name='items'),
    path('item_detail/<int:item_id>', item_detail, name='item-detail'),
    path('item_detail/', item_detail, name='item-detail'),
    path('create_item/', create_item, name='create-item'),
    path('update_item/<int:item_id>', update_item, name='update-item'),
    path('delete_item/<int:item_id>', delete_item, name='delete-item'),
    path('delete_item/', delete_item, name='delete-item'),
    path('my_shop/', my_shop, name='my-shop'),
    path('shopping_cart/', shopping_cart, name='shopping-cart'),
    path('add_item_to_shopping_cart/<int:item_id>', add_item_to_shopping_cart, name='add-item-to-shopping-cart'),
    path('remove_item_from_shopping_cart/<int:item_id>', remove_item_from_shopping_cart, name='remove-item-from-shopping-cart'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)