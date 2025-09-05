from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Contact from {self.name}"

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('clothing', 'Clothing'),
        ('books', 'Books'),
        ('home', 'Home & Kitchen'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        #here applied validator that means digit can be graeter than 0.01
        validators=[MinValueValidator(0.01)]
    )
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    in_stock = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): #This is becuase  whenenever user will the data the name of user wll b= returned
        return self.name

    class Meta:
        permissions = [
            ("can_manage_products", "Can manage products"),
        ]