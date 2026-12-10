# Create your models here.
from django.db import models
from django.urls import reverse 
from django.conf import settings
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
import csv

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

def find_location(zipcode):
    print(zipcode)
    # BASE_DIR so it works no matter which folder the server starts in
    with open(settings.BASE_DIR / 'static/zips/county_zip.csv', mode='r', newline='', encoding='utf-8') as zip_file:
        reader = csv.DictReader(zip_file)
        for row in reader:
            if int(row["ZIP"]) == int(zipcode):
                print("found")
                return int(row["COUNTY FIPS"])
        return 0

class Post(models.Model): 
    title = models.CharField(max_length=200) 
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    zip_code = models.IntegerField(default=0)
    price = models.IntegerField(default=0)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    body = models.TextField() 
    image = models.ImageField(upload_to="post_images/", blank=True, null=True, validators=[validate_image_size])
    county_fips = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if self.zip_code:
            location = find_location(self.zip_code)
            self.county_fips = location
            print(location)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title
    def get_absolute_url(self):  
        return reverse("post_detail", kwargs={"pk": self.pk})
