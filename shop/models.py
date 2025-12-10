from django.db import models
from user.models import User
from forms.models import Item

# Create your models here.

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