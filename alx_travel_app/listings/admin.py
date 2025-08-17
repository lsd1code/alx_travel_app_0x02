from django.contrib import admin

from .models import (
    Booking, User, Listing, Location
)

admin.site.register(Booking)
admin.site.register(User)
admin.site.register(Listing)
admin.site.register(Location)
