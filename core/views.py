from django.shortcuts import render
from core.models import Listing


def wardrobe_feed(request):
    #Fetch all listings stored in the database 
    listings = Listing.objects.all()

    #send them to the HTML template for rendering
    return render(request, 'core/wardrobe_feed.html', {'listings': listings})


# Create your views here.
