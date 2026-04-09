from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import SignUpForm, LoginForm
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm  # Make sure this import is correct
from .forms import SignUpForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Booking, Theater, Banner
from .forms import TheaterForm, BannerForm
from django.db.models import Q, Value, F, Sum
from django.db.models.functions import Concat

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)  # Don't save yet
            user.is_staff = False           # Ensure NOT admin
            user.is_superuser = False       # Ensure NOT superuser
            user.save()                     # Now save
            return redirect('login')        # Go to login page
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:  # already logged in
        if request.user.is_staff:
            return redirect('home')
        else:
            return redirect('customer_home')
    
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_superuser or user.is_staff:
                return redirect('home')
            else:
                return redirect('customer_home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})
@login_required
def admin_home_view(request):
    return render(request, 'admin_home.html')

@login_required
def customer_home_view(request):
    theaters = Theater.objects.all()
    banners = Banner.objects.all()
    return render(request, 'customer_home.html', {'theaters': theaters, 'banners': banners})

def logout_view(request):
    logout(request)
    return redirect('login') 
    
@login_required
def home_view(request):
    query = request.GET.get('q', '')
    if query:
        users = User.objects.filter(
            Q(username__icontains=query) | Q(email__icontains=query)
        )
    else:
        users = User.objects.all()
    return render(request, 'home.html', {'users': users})

# Update user by email
def update_user(request, email):
    user = get_object_or_404(User, email=email)

    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')

        user.save()  # Save the updated user
        return redirect('home')  # Redirect to admin home or user list page

    return render(request, 'update_page.html', {'user': user})

# Delete user by email
def delete_user(request, email):
    user = get_object_or_404(User, email=email)

    if request.method == 'POST':
        user.delete()  # Delete the user
        return redirect('home')  # Redirect to admin home or user list page

    return render(request, 'delete_page.html', {'user': user})

def add_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'User added successfully.')
        return redirect('home')
    return render(request, 'home.html')

def manage_theater(request):
    theaters = Theater.objects.all()
    return render(request, 'manage_theater.html', {'theaters': theaters})

def add_theater(request):
    if request.method == 'POST':
        form = TheaterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('manage_theater')
    else:
        form = TheaterForm()
    return render(request, 'add_theater.html', {'form': form})

def update_theater(request, id):
    theater = get_object_or_404(Theater, id=id)
    if request.method == 'POST':
        form = TheaterForm(request.POST, request.FILES, instance=theater)
        if form.is_valid():
            form.save()
            return redirect('manage_theater')
    else:
        form = TheaterForm(instance=theater)
    return render(request, 'update_theater.html', {'form': form})

def delete_theater(request, id):
    theater = get_object_or_404(Theater, id=id)
    theater.delete()
    return redirect('manage_theater')

def book_theater(request, id):
    theater = get_object_or_404(Theater, id=id)
    return render(request, 'book_theater.html', {'theater': theater})

def confirm_booking(request, id):
    if request.method == 'POST':
        # Handle the booking logic here (e.g., save to database)
        return redirect('success_payment')  # Redirect to a success page
    
def payment_page(request):
    if request.method == 'POST':
        context = {
            'first_name': request.POST['first_name'],
            'last_name': request.POST['last_name'],
            'phone': request.POST['phone'],
            'email': request.POST['email'],
            'theater_id': request.POST['theater_id'],
            'quantity': request.POST['quantity'],
            'total': float(request.POST['theater_price']) * int(request.POST['quantity']),
            'theater_name': request.POST['theater_name'],
        }
        return render(request, 'payment_page.html', context)

def process_payment(request):
    if request.method == 'POST':
        theater = Theater.objects.get(id=request.POST['theater_id'])
        booking = Booking.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            phone=request.POST['phone'],
            email=request.POST['email'],
            theater=theater,
            quantity=request.POST['quantity'],
            total=request.POST['total'],
            paid=True,
            status='Active',
        )
        return redirect('success_payment') 
    
def success_payment(request):
    return render(request, 'success_payment.html')

def booking_history(request):
    # Fetch all bookings for the logged-in user, ordered by date in descending order
    bookings = Booking.objects.filter(email=request.user.email).order_by('-created_at')  # Sort by newest first
    return render(request, 'history_page.html', {'bookings': bookings})

def toggle_status(request, booking_id):
    booking = get_object_or_404(Booking, id_booking=booking_id)
    booking.status = 'Canceled' if booking.status == 'Active' else 'Active'
    booking.save()
    return redirect('booking_history')

def toggle_status_admin(request, booking_id):
    booking = get_object_or_404(Booking, id_booking=booking_id)
    booking.status = 'Refund' if booking.status == 'Active' else 'Active'
    booking.save()
    return redirect('admin_booking_list')


def booking_details(request, booking_id):
    booking = get_object_or_404(Booking, id_booking=booking_id)
    return render(request, 'details_page.html', {'booking': booking})

# View for the admin booking list
def admin_booking_list(request):
    query = request.GET.get('q')  # Get search input from query parameter
    if query:
        bookings = Booking.objects.annotate(
            full_name=Concat(F('first_name'), Value(' '), F('last_name'))
        ).filter(
            Q(theater__name__icontains=query) |  # Search by theater name
            Q(full_name__icontains=query) |      # Search by full name
            Q(first_name__icontains=query) |     # Search by first name
            Q(last_name__icontains=query) |      # Search by last name
            Q(phone__icontains=query)            # Search by phone number
        )
    else:
        bookings = Booking.objects.all()  # Show all bookings if no query

    # Calculate total only if there is a search query
    if query:
        valid_bookings = bookings.filter(paid=True).exclude(status='Cancel')
        total_amount = valid_bookings.aggregate(Sum('total'))['total__sum'] or 0
    else:
        total_amount = 0

    return render(request, 'admin_booking_list.html', {
        'bookings': bookings,
        'total_amount': total_amount,
    })

def banner_list(request):
    query = request.GET.get('q', '')  # Get the search query from the request
    banners = Banner.objects.filter(title__icontains=query)  # Filter by title
    return render(request, 'banner_list.html', {'banners': banners})

def add_banner(request):
    if request.method == 'POST':
        form = BannerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('banner_list')
    else:
        form = BannerForm()
    return render(request, 'add_banner.html', {'form': form})

def edit_banner(request, banner_id):
    banner = get_object_or_404(Banner, banner_id=banner_id)
    if request.method == 'POST':
        form = BannerForm(request.POST, request.FILES, instance=banner)
        if form.is_valid():
            form.save()
            return redirect('banner_list')
    else:
        form = BannerForm(instance=banner)
    return render(request, 'edit_banner.html', {'form': form})

def delete_banner(request, banner_id):
    banner = get_object_or_404(Banner, banner_id=banner_id)
    banner.delete()
    return redirect('banner_list')