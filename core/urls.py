from django.urls import path
from .views import customer_list, booking_list, service_list

urlpatterns = [
    path('customers/', customer_list),
    path('bookings/', booking_list),
    path('Service/', service_list)
]
