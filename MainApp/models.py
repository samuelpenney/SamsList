# Create your models here.
from django.db import models
from django.urls import reverse 
from django.conf import settings
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError

CATEGORY_CHOICES = [
    ("Appliances", "Appliances"),
    ("Arts and Crafts", "Arts and Crafts"),
    ("Furniture", "Furniture"),
    ("Electronics", "Electronics"),
    ("Kitchen", "Kitchen"),
    ("Free", "Free"),
    ("Cosmetic and Jewelry", "Cosmetic and Jewelry"),
    ("Clothes", "Clothes"),
    ("Toys and Games", "Toys and Games"),
    ("Transportation", "Transportation"),
    ("Other", "Other"),
    ("Bikes", "Bikes"),
    ("Household", "Household"),
    ("Car Parts", "Car Parts"),
    ("Tools", "Tools"),
    ("Books", "Books"),
    ("Media", "Media"),
]

def validate_image_size(f):
    if f.size > 5 * 1024 * 1024:
        raise ValidationError("Image must be under 5 MB.")

class Post(models.Model): 
    title = models.CharField(max_length=200) 
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    zip_code = models.CharField(max_length=10)
    price = models.IntegerField(default=0)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    body = models.TextField() 
    image = models.ImageField(upload_to="post_images/", blank=True, null=True, validators=[validate_image_size])
    
    def __str__(self):
        return self.title
    def get_absolute_url(self):  
        return reverse("post_detail", kwargs={"pk": self.pk})
