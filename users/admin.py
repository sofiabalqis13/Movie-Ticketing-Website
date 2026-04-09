from django.contrib import admin
from .models import Theater, Booking, Banner

# Register your models here.
# Customize the admin display (Optional)
class TheaterAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'location', 'capacity', 'price', 'duration', 'genre', 'date', 'created_at')
    search_fields = ('name', 'location', 'genre')  # Allow search by these fields
    list_filter = ('genre', 'date')  # Add filter options in the admin panel

# Register the Theater model
admin.site.register(Theater, TheaterAdmin)

# Registering Booking and Theater models in the admin panel
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id_booking', 'first_name', 'last_name', 'email', 'theater', 'quantity', 'total', 'paid', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'theater__name')
    list_filter = ('paid', 'created_at')

admin.site.register(Banner)
