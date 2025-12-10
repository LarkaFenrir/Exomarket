from django.db import models
from user.models import User

# Create your models here.

class Item(models.Model):
    name = models.CharField(max_length=255, help_text='The name of the object')
    description = models.CharField(
        max_length=500,
        help_text='Description of the object'
    )
    price = models.FloatField(help_text='The price of the object')
    # rember to use this in templates
    # {{ value|floatformat:2 }}
    image = models.ImageField(
        upload_to='images/',
        help_text='The image of the object'
    )
    # remember to set max width and height for the image
    category = models.CharField(
        max_length=255,
        help_text='The category of the item'
    )
    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    available = models.BooleanField(default=True)