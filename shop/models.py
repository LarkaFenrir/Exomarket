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
    seller = models.ForeignKey(User, on_delete=models.CASCADE,)
    available = models.BooleanField(default=True)

    def delete(self, *args, **kwargs):
        if self.image:
            self.image.delete(save=False)
        super().delete(*args, **kwargs)


class Cart(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
    )
    items = models.ManyToManyField(Item)

    def total_price(self):
        return sum(item.price for item in self.items.all())

    class Meta:
        ordering = ['user']


class Transaction(models.Model):
    STATES = (
        ('Completed', 'Completed'),
        ('In progress', 'In progress'),
        ('Not completed', 'Not completed')
    )
    buyer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='buyer'
    )
    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='seller'
    )
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    transaction_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=255, choices=STATES)