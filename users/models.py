# from django.db import models

# class User(models.Model):
#     fName = models.CharField(max_length=255)
#     lName = models.CharField(max_length=255)
#     phone = models.IntegerField()
#     email = models.EmailField()
#     userId = models.IntegerField()

# class Product(models.Model):
#     productId = models.IntegerField()
#     category = models.CharField(max_length=255)
#     price = models.FloatField()
#     description = models.TextField()
#     location = models.CharField(max_length=255)
#     image = models.ImageField()
#     booking = models.BooleanField()


from django.db import models
from django.contrib.auth.models import User


class Property(models.Model):
    CATEGORY_CHOICES = [
        ('room', 'Room'),
        ('flat', 'Flat'),
    ]

    title = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    location = models.CharField(max_length=255)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.category})"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('booked', 'Booked'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='booked')

    def __str__(self):
        return f"{self.user.username} → {self.property.title}"
