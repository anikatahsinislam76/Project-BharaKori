from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User,Listing, RentalRequest

# 1. Register your custom User models here (with the bKash tracker)
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'phone_number', 'bkash_commision_due', 'is_locked')

    #This ensures my custom fields show up when editing a user in the admin panel.
    fieldsets = BaseUserAdmin.fieldsets + (
        ('BharaKori bKash Engine', {'fields': ('phone_number', 'bkash_commision_due', 'is_locked')}),
    )

#2. Register the Wardrobe (Listing Model)
@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'brand', 'daily_rent_price')
    search_fields = ('title', 'brand')
    list_filter = ('brand',)

#3. Registerb the Inbox Engine (RentalRequest Model)
@admin.register(RentalRequest)
class RentalRequestAdmin(admin.ModelAdmin):
    list_display = ('listing', 'renter', 'status')
