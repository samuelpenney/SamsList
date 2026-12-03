from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("MainApp", "0006_post_price"),
    ]

    operations = [
        migrations.AddField(
            model_name="post",
            name="category",
            field=models.CharField(
                choices=[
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
                ],
                default="Other",
                max_length=30,
            ),
            preserve_default=False,
        ),
    ]
