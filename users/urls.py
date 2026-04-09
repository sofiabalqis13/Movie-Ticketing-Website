from django.urls import path
from .views import signup_view, login_view, home_view, admin_home_view, customer_home_view, logout_view, add_user, update_user, delete_user,manage_theater, add_theater, update_theater, delete_theater, book_theater, confirm_booking, success_payment, payment_page, process_payment, booking_history,toggle_status, booking_details, admin_booking_list, banner_list, add_banner, edit_banner, delete_banner,toggle_status_admin

urlpatterns = [
    path('', login_view, name='root'),  # ✅ shows login first
    path('home/', home_view, name='home'),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('admin/home/', admin_home_view, name='admin_home'),  # Admin home page
    path('customer/home/', customer_home_view, name='customer_home'),
    path('logout/', logout_view, name='logout'),
    path('add_user/', add_user, name='add_user'),  # Add user URL
    path('update_user/<str:email>/', update_user, name='update_user'),  # Update user
    path('delete_user/<str:email>/', delete_user, name='delete_user'),  # Delete user
    path('manage_theater/', manage_theater, name='manage_theater'),
    path('add_theater/', add_theater, name='add_theater'),
    path('update_theater/<int:id>/', update_theater, name='update_theater'),
    path('delete_theater/<int:id>/', delete_theater, name='delete_theater'),
    path('book_theater/<int:id>/', book_theater, name='book_theater'),
    path('confirm_booking/<int:id>/', confirm_booking, name='confirm_booking'),
    path('payment_page/', payment_page, name='payment_page'),
    path('process_payment/', process_payment, name='process_payment'),
    path('success_payment/', success_payment, name='success_payment'),
    path('history/', booking_history, name='booking_history'),
    path('toggle_status/<int:booking_id>/', toggle_status, name='toggle_status'),
    path('booking_details/<int:booking_id>/', booking_details, name='booking_details'),
    path('bookings/', admin_booking_list, name='admin_booking_list'),  # Booking list

    path('banners/', banner_list, name='banner_list'),
    path('banners/add/', add_banner, name='add_banner'),
    path('banners/edit/<int:banner_id>/', edit_banner, name='edit_banner'),
    path('banners/delete/<int:banner_id>/', delete_banner, name='delete_banner'),
    path('toggle_status_admin/<int:booking_id>/', toggle_status_admin, name='toggle_status_admin'),



]
