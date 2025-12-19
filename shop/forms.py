from django import forms
from .models import Item

class ProductForm(forms.ModelForm):

    class Meta:
        model = Item
        fields = [
            'name',
            'description',
            'price',
            'image',
            'category',
            'available'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'The name of the item'}),
            'description': forms.Textarea(attrs={'placeholder': 'The description of the item'}),
            'price': forms.NumberInput(attrs={'placeholder': 'The price of the item'}),
            'category': forms.TextInput(attrs={'placeholder': 'The category of the item'}),
        }