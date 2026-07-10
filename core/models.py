from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. The Custom User Model
class User(AbstractUser):
    #Extending the default user model to include our specific fields.
    phone_number = models.CharField(max_length= 20, unique = True)
    bkash_commision_due = models.DecimalField(max_digits=10, decimal_places=2, default= 0.00)
    is_locked = models.BooleanField(default = False)

    def __str__(self):
        return self.username
    

# 2. The Listing Model(The Wardrobe)
class Listing(models.Model):
    owner = models.ForeignKey(User, on_delete= models.CASCADE, related_name= 'listings')
    title = models.CharField(max_length= 255)
    brand = models.CharField(max_length=255)
    daily_rent_price = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(upload_to = 'listing_photos/')

    def __str__(self):
        return self.title
    

# 3. The RentalRequest Model
class RentalRequest(models.Model):
    STATUS_CHOICES = (
        ('Pending' , 'Pending'),
        ('Approved', 'Approved'),
        ('Declined', 'Declined'),
        ('Ongoing', 'Ongoing'),
        ('Completed', 'Completed'),
    )

    listing = models.ForeignKey(Listing, on_delete= models.CASCADE, related_name = 'requests')
    renter = models.ForeignKey(User, on_delete= models.CASCADE, related_name = 'rentals')
    status = models.CharField(max_length= 20, choices= STATUS_CHOICES, default = 'Pending')

    def __str__(self):
        return f"{self.listing.title} - {self.status}"

