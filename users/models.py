from django.db import models

class Theater(models.Model):
    id = models.AutoField(primary_key=True)  # Unique primary key
    name = models.CharField(max_length=100)  # Theater name
    location = models.CharField(max_length=255)  # Theater location
    capacity = models.IntegerField()  # Theater capacity
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price for booking
    duration = models.IntegerField(help_text="Duration in minutes")  # Duration of event
    genre = models.CharField(max_length=100)  # Genre (e.g., Comedy, Drama)
    image = models.ImageField(upload_to='theater_images/')  # Image field
    date = models.DateField(default='2024-01-01', help_text="Date of the event")  # Default event date
    created_at = models.DateTimeField(auto_now_add=True)  # Auto timestamp when created

    def __str__(self):
        return f"{self.id}"
    
class Booking(models.Model):
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Canceled', 'Canceled'),
    ]

    id_booking = models.AutoField(primary_key=True)  # Unique primary key
    first_name = models.CharField(max_length=100)  # Customer first name
    last_name = models.CharField(max_length=100)  # Customer last name
    phone = models.CharField(max_length=20)  # Customer phone number
    email = models.EmailField()  # Customer email address
    quantity = models.PositiveIntegerField()  # Quantity of tickets booked
    total = models.DecimalField(max_digits=10, decimal_places=2)  # Total cost
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE)  # Foreign key to Theater
    paid = models.BooleanField(default=False)  # Indicates if the booking is paid
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='Active'
    )  # Booking status
    created_at = models.DateTimeField(auto_now_add=True)  # Auto timestamp when created

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.theater.name} - {self.status}"
    
class Banner(models.Model):
    banner_id = models.AutoField(primary_key=True)  # Unique ID
    title = models.CharField(max_length=100)  # Banner title
    image = models.ImageField(upload_to='banners/')  # Upload path for banner images

    def __str__(self):
        return self.title