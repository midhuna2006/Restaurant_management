from django.db import models

# Create your models here.
CATEGORY_CHOICES=[
    ('Starter','Starter'),
    ('Main Course','Main Course'),
    ('Dessert','Dessert'),
    ('Beverages','Beverages')
]
FOOD_CHOICES=[
    ('Veg','Veg'),
    ('Non-Veg','Non-Veg')
]
class Food(models.Model):
    name=models.CharField(max_length=100)
    category=models.CharField(max_length=100,choices=CATEGORY_CHOICES)
    description=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    food_type=models.CharField(max_length=100,choices=FOOD_CHOICES)
    availability=models.BooleanField(default=True)

def __str__(self):
    return self.name    