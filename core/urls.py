from django.urls import path
from core import views


urlpatterns = [
    #This points the URL 'feed/' to the wardrobe_feed function in my views.py file
    path('feed/', views.wardrobe_feed, name = 'wardrobe_feed'),
]

