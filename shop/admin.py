from django.contrib import admin
from .models import Item
# from .models import Cart, Transaction

# Register your models here.

admin.site.register(Item)
# future admin view for Cart and MAYBE Transaction
# admin.site.register(Cart)
# admin.site.register(Transaction)