from django.db import models
from django.core.exceptions import ValidationError
from django.db.models import UniqueConstraint

# Create your models here.

class Items(models.Model):
    STATES = (
        ('New', 'New'),
        ('Like New', 'Like New'),
        ('Refurbished', 'Refurbished'),
        ('Used', 'Used'),
    )
    name = models.CharField(max_length=255, help_text='The name of the object')
    brand = models.CharField(
        max_length=255, help_text='The name of the brand'
        )
    code = models.CharField(
        max_length=10, help_text='The unique code of the object'
        )
    stock = models.PositiveIntegerField(help_text='How many items are in stock')
    state = models.CharField(
        max_length=255, choices=STATES, help_text='State of the object'
        )
    availability = models.BooleanField()
    info = models.CharField(max_length=500, help_text='Info of the object')

    class Meta:
        db_table = 'items'
        constraints = [
        UniqueConstraint(
            fields=['code'],
            name='unique_code'
            ),
        ]
    
    # redundant since the fields are by default NOT NULL but it display a msg
    def clean(self):
        if (
            not self.name or
            not self.brand or
            not self.code or
            not self.stock or
            not self.state or
            not self.availability or
            not self.info
        ):
            raise ValidationError('You must fill all the fields.')