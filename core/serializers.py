from rest_framework import serializers
from .models import Customer, Booking, Service

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id','name','email','phone']
        # or fields='__all__'

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id','customer','service','booking_date','status']

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        #fields='__all__'
        fields = ['id','service_name','category','base_price']


