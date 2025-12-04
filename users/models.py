from django.db import models
from django.core.exceptions import ValidationError
from django.db.models import UniqueConstraint

# Create your models here.

class Users(models.Model):
    first_name = models.CharField(max_length=255, help_text='Your first name')
    last_name = models.CharField(max_length=255, help_text='Your last name')
    username = models.CharField(
        max_length=255, null=True, help_text='Your username (not required)'
    )
    email = models.EmailField(max_length=255, help_text='Your email')
    password = models.CharField(max_length=255, help_text='Your password')
    # see how to implement phone number

    class Meta:
        db_table = 'users'
        constraints = [
            # add phone number when I know the model
            UniqueConstraint(
                fields=['email'],
                name='unique_email'
                ),
        ]

    # redundant since the fields are by default NOT NULL but it display a msg
    def clean(self):
        if (
            not self.first_name or
            not self.last_name or
            not self.email or
            not self.password
        ):
            raise ValidationError('You must fill all the fields.')
