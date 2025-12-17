from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Customer, Booking , Service
from .serializers import CustomerSerializer, BookingSerializer, ServiceSerializer

# Create your views here.

@api_view(['GET'])
def customer_list(request):
    customers = Customer.objects.all()
    serializer = CustomerSerializer(customers, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def booking_list(request):
    bookings = Booking.objects.all()
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def service_list(request):
    service = Service.objects.all()
    serializer = ServiceSerializer(service, many=True)
    return Response(serializer.data)





